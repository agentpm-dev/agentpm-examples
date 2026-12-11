import { resolve } from "node:path";

import { load, loadSkill } from "@agentpm/sdk";

if (process.argv[2]) process.chdir(resolve(process.argv[2]));
const skill = await loadSkill("@zack/research-brief-playbook@0.1.1");
const refs = [...skill.resolvedTools];
const expected = new Map([
  ["@zack/web-page-extract", "0.1.4"],
  ["@zack/robots-aware-crawl", "0.1.3"],
  ["@zack/document-convert", "0.1.1"],
  ["@zack/table-extract", "0.1.1"],
  ["@zack/markdown-chunk", "0.1.2"],
  ["@zack/summarize-text", "0.1.11"],
]);
if (
  refs.length !== expected.size ||
  refs.some((ref) => expected.get(ref.name) !== ref.version)
) {
  throw new Error(
    "Installed research Skill graph differs from the selected published versions.",
  );
}
const summary = refs.find((ref) => ref.name === "@zack/summarize-text");
if (!summary)
  throw new Error(
    "Installed research Skill does not reference summarize-text; reinstall the exact Skill version.",
  );
const spec = `${summary.name}@${summary.version}`;
const invoke = await load(spec, { env: { OPENAI_API_KEY: "" } });
const result = await invoke({ text: "SDK dependency smoke", max_words: 50 });
if (
  !result ||
  typeof result !== "object" ||
  Array.isArray(result) ||
  result.ok !== false ||
  !result.error ||
  typeof result.error !== "object" ||
  Array.isArray(result.error) ||
  result.error.code !== "INPUT_MISSING_API_KEY"
) {
  throw new Error("Expected the Tool's no-model validation result");
}
console.log(
  JSON.stringify({ skill: skill.manifest.version, tool: spec, output: result }),
);
