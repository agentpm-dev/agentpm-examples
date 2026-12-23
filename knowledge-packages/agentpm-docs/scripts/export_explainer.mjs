// Render the source-owned static explanation without a Registry request or live card.
// All extraction tooling lives in Examples; website modules are read-only inputs.
import { createRequire } from "node:module";
import { resolve } from "node:path";
import { writeFileSync } from "node:fs";

const [web, output] = process.argv.slice(2);
if (!web || !output)
  throw new Error("Usage: node export_explainer.mjs WEB_ROOT OUTPUT_HTML");
const require = createRequire(resolve(web, "package.json"));
const testRequire = createRequire(require.resolve("vitest/package.json"));
const esbuild = createRequire(testRequire.resolve("vite"))("esbuild");
const { renderToStaticMarkup } = require("react-dom/server");
const stubs = {
  "@/lib/get-public-card": "export const getFeaturedCard=async()=>null;",
  "./ReadingIndex": "export default function ReadingIndex(){return null;}",
  "@/components/packages/AgentPackageCard":
    "export const AgentPackageCard=()=>null;",
  "@/lib/package-card": "export const packageCardModel=x=>x;",
  "@/lib/seo":
    'export const publicMetadata=()=>({});export const packageOverviewPath=()=>"";',
  "@/components/ui/Link":
    "export const AppLink=({children,href})=><a href={href}>{children}</a>;",
  "@/components/ui/CodeBox":
    "export default function CodeBox({options,title}){return <div><p>{title}</p>{options.map((o,i)=><pre key={i}><code>{o.code}</code></pre>)}</div>}",
};
const result = await esbuild.build({
  entryPoints: [resolve(web, "src/app/agent-package-management/page.tsx")],
  bundle: true,
  write: false,
  format: "cjs",
  platform: "node",
  jsx: "automatic",
  alias: { "@": resolve(web, "src") },
  plugins: [
    {
      name: "static-snapshot-boundary",
      setup(build) {
        build.onResolve({ filter: /.*/ }, (args) => {
          const key = Object.keys(stubs).find(
            (key) =>
              args.path === key ||
              (key.startsWith("@/") &&
                args.path === resolve(web, "src", key.slice(2))),
          );
          if (key) return { path: key, namespace: "snapshot" };
          if (/^react(?:\/|$)/.test(args.path))
            return { path: require.resolve(args.path), external: true };
        });
        build.onLoad({ filter: /.*/, namespace: "snapshot" }, (args) => ({
          contents: stubs[args.path],
          loader: "jsx",
          resolveDir: resolve(web),
        }));
      },
    },
  ],
});
const module = { exports: {} };
new Function("require", "module", "exports", result.outputFiles[0].text)(
  require,
  module,
  module.exports,
);
const html = renderToStaticMarkup(await module.exports.default());
writeFileSync(output, html);
