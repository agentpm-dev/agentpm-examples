"""Freeze the approved, version-pinned public text inputs. Never reads credentials."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parents[2]
PLAN = ROOT / "source-plan.json"


def sha(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=root)


def pinned(root: Path, revision: str, path: str) -> bytes:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Source revision must be a complete Git commit")
    if Path(path).is_absolute() or ".." in Path(path).parts:
        raise ValueError("Unsafe source path")
    return git(root, "show", f"{revision}:{path}")


def verify_worktree(root: Path, revision: str, paths: list[str]) -> None:
    result = subprocess.run(
        ["git", "diff", "--quiet", revision, "--", *paths], cwd=root
    )
    if result.returncode:
        raise ValueError(f"Source differs from its approved commit: {root.name}")


def write_text(path: Path, text: str) -> str:
    payload = (text if text.endswith("\n") else text + "\n").encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return sha(payload)


def absolute_links(text: str, origin: str) -> str:
    return re.sub(
        r"(?<!!)\]\(([^\s)]+)\)",
        lambda match: "](" + urljoin(origin, match.group(1)) + ")",
        text,
    )


def static_explainer(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for node in soup.select("svg, button, nav, aside, script, style, .sr-only"):
        node.decompose()
    # A null curated selection suppresses the live card. Its unavailability
    # fallback is selector state too; retain the surrounding educational copy.
    for node in soup.find_all("p"):
        if node.get_text(" ", strip=True).startswith("No curated public example"):
            node.decompose()
    for link in soup.find_all("a", href=True):
        link["href"] = urljoin(
            "https://agentpackagemanager.com/agent-package-management", link["href"]
        )
    text = markdownify(str(soup), heading_style="ATX", bullets="-", strip=["img"])
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def explainer_headings(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    result = []
    for node in soup.find_all(re.compile(r"^h[1-6]$")):
        target = node if node.get("id") else node.find_parent(id=True)
        result.append(
            {
                "text": node.get_text(" ", strip=True),
                "level": int(node.name[1:]),
                "id": target.get("id", "") if target else "",
            }
        )
    return result


def source_record(
    identity, title, config, source_path, payload, uri, output, text, **extra
):
    role = config["role"]
    if not config.get("license") and not config.get("permission"):
        raise ValueError(f"No redistribution basis for {identity}")
    normalized_hash = write_text(output, text)
    return {
        "id": identity,
        "title": title,
        "role": role,
        "owner": "agentpm-dev",
        "repository": config["repository"],
        "revision": config["revision"],
        "source_path": source_path,
        "source_sha256": sha(payload),
        "normalized_path": output.relative_to(ROOT).as_posix(),
        "normalized_sha256": normalized_hash,
        "public_uri": uri,
        "license": config.get("license"),
        "redistribution_basis": config.get(
            "permission", "MIT license at the pinned repository revision"
        ),
        **extra,
    }


def freeze(registry: Path, web: Path, cli: Path, examples: Path) -> dict:
    plan = json.loads(PLAN.read_bytes())
    configs = {name: plan[name] for name in ["docs", "explainer", "apds", "examples"]}
    verify_worktree(
        registry,
        configs["docs"]["revision"],
        ["docs/v0.2", "app/docs", "app/guide_contracts.py", "guide-recipes"],
    )
    verify_worktree(
        web,
        configs["explainer"]["revision"],
        ["src/app/agent-package-management", "src/components", "src/lib"],
    )
    verify_worktree(
        examples,
        configs["examples"]["revision"],
        configs["examples"]["paths"] + ["LICENSE"],
    )
    apds_commit = git(cli, "rev-parse", "apds-v1.0.0^{commit}").decode().strip()
    if apds_commit != configs["apds"]["revision"]:
        raise ValueError("APDS tag does not identify the approved immutable commit")
    cache = ROOT / ".source-cache"
    cache.mkdir(exist_ok=True)
    exported = cache / "docs.json"
    subprocess.run(
        [
            str(registry / ".venv/bin/python"),
            str(ROOT / "scripts/export_docs.py"),
            str(registry),
            str(exported),
        ],
        check=True,
    )
    edition = json.loads(exported.read_bytes())
    if (
        edition["digest"] != plan["expected_edition_digest"]
        or len(edition["pages"]) != 85
    ):
        raise ValueError("Documentation no longer matches the approved 85-page edition")
    records = []
    seen = set()
    for page in edition["pages"]:
        identity = page["id"]
        if identity in seen:
            raise ValueError("Duplicate canonical page")
        seen.add(identity)
        markdown = page["markdown"]
        if re.search(
            r"<(?:FirstRunAgent|FirstRunTemplate|DocsObservedTrace|DocsLearningBlock)\b",
            markdown,
        ):
            raise ValueError(f"Unexpanded component in canonical export: {identity}")
        uri = "https://agentpackagemanager.com/docs/v0.2" + (
            "/" + page["slug"] if page["slug"] else ""
        )
        relative = (page["slug"] or "index") + ".md"
        compiled = page.get("compiled")
        records.append(
            source_record(
                identity,
                page.get("navigation_title") or page["title"],
                configs["docs"],
                page["authored_source"],
                markdown.encode(),
                uri,
                ROOT / "knowledge/source-docs/v0.2" / relative,
                markdown,
                edition="v0.2",
                edition_digest=edition["digest"],
                headings=page["headings"],
                source_format=page["source_format"],
                description=page.get("description", ""),
                source_sha256=page["authored_sha256"],
                authored_sha256=page["authored_sha256"],
                compiled_markdown_sha256=page["sha256"],
                recipe_provenance=compiled["provenance"] if compiled else None,
                source_hash_kind="authored source bytes; normalized content is complete compiler Markdown",
            )
        )

    html_path = cache / "explainer.html"
    subprocess.run(
        ["node", str(ROOT / "scripts/export_explainer.mjs"), str(web), str(html_path)],
        check=True,
    )
    config = configs["explainer"]
    raw = pinned(web, config["revision"], config["path"])
    records.append(
        source_record(
            "category.agent-package-management",
            "Agent Package Management",
            config,
            config["path"],
            raw,
            "https://agentpackagemanager.com/agent-package-management",
            ROOT / "knowledge/source-text/category/agent-package-management.md",
            static_explainer(html_path.read_text()),
            headings=explainer_headings(html_path.read_text()),
            transformation="Actual source SSR with live card/selector/sidebar/chrome excluded; static definitions, tables, headings, code and links retained.",
        )
    )

    config = configs["apds"]
    for name in config["files"]:
        path = config["path"] + "/" + name
        raw = pinned(cli, config["revision"], path)
        original = ROOT / "knowledge/source-originals/apds-1.0.0" / name
        original.parent.mkdir(parents=True, exist_ok=True)
        original.write_bytes(raw)
        output = ROOT / "knowledge/source-text/apds-1.0.0" / name
        if name.endswith(".json"):
            output.with_suffix(".json").parent.mkdir(parents=True, exist_ok=True)
            output.with_suffix(".json").write_bytes(raw)
            output = output.with_suffix(".md")
            text = (
                "# APDS 1.0.0 manifest JSON Schema\n\nThe following schema is normative. JSON Schema defaults are annotations.\n\n```json\n"
                + raw.decode().strip()
                + "\n```\n"
            )
        else:
            text = absolute_links(
                raw.decode(),
                f"https://github.com/{config['repository']}/blob/{config['revision']}/{path}",
            )
        identity = "apds." + name.replace("/", ".").replace(".md", "").replace(
            ".json", ""
        )
        source_config = (
            {**config, "role": "reference"}
            if name in ("conformance/README.md", "conformance/semantic-cases.md")
            else config
        )
        records.append(
            source_record(
                identity,
                "APDS 1.0.0 " + name,
                source_config,
                path,
                raw,
                f"https://github.com/{config['repository']}/blob/{config['revision']}/{path}",
                output,
                text,
                original_path=original.relative_to(ROOT).as_posix(),
                citation_fragments=not name.endswith(".json"),
                standard={"id": "agentpm", "version": "1.0.0"},
            )
        )
    index_path = config["path"] + "/conformance/fixture-index.json"
    index_raw = pinned(cli, config["revision"], index_path)
    index = json.loads(index_raw)
    selections = []
    lines = [
        "# Representative APDS 1.0.0 conformance cases",
        "",
        "These are published fixture expectations, not new semantic test results. The pinned schema and semantics remain normative. Resolved and packaged cases require their declared graph/content context.",
        "",
    ]
    for identity in config["representative_cases"]:
        case = next(row for row in index["cases"] if row["case_id"] == identity)
        path = config["path"] + "/conformance/" + case["root"]
        raw = pinned(cli, config["revision"], path)
        selections.append(
            {"case": case, "manifest_path": path, "manifest_sha256": sha(raw)}
        )
        lines += [
            "## " + identity,
            "",
            case["description"],
            "",
            f"Evaluation level: {case['level']}. Schema-valid expectation: {case['schema_valid']}. Rules: {', '.join(case['rules'])}.",
            "",
            "Fixture root manifest:",
            "```json",
            raw.decode().strip(),
            "```",
            "",
            "Expected evaluation (with the declared context):",
            "```json",
            json.dumps(case["expected"], indent=2),
            "```",
            "",
            f"[Original fixture](https://github.com/{config['repository']}/blob/{config['revision']}/{path})",
            "",
        ]
        if case.get("graph"):
            lines += [
                "Declared graph context (manifest paths are relative to the pinned conformance directory):",
                "```json",
                json.dumps(case["graph"], indent=2),
                "```",
                "",
            ]
    records.append(
        source_record(
            "apds.representative-cases",
            "Representative APDS conformance cases",
            {**config, "role": "reference"},
            index_path,
            index_raw,
            f"https://github.com/{config['repository']}/blob/{config['revision']}/{index_path}",
            ROOT / "knowledge/source-text/apds-1.0.0/representative-cases.md",
            "\n".join(lines),
            role_scope="illustrative fixture expectations under normative APDS; not an independent normative override",
            selected_cases=selections,
            citation_fragments=False,
            citation_targets={
                case["case"][
                    "case_id"
                ]: f"https://github.com/{config['repository']}/blob/{config['revision']}/{case['manifest_path']}"
                for case in selections
            },
        )
    )

    config = configs["examples"]
    for path in config["paths"]:
        raw = pinned(examples, config["revision"], path)
        uri = f"https://github.com/{config['repository']}/blob/{config['revision']}/{path}"
        identity = "example." + path.split("/")[0]
        records.append(
            source_record(
                identity,
                path.split("/")[0] + " guide",
                config,
                path,
                raw,
                uri,
                ROOT / "knowledge/source-text/examples" / path,
                absolute_links(raw.decode(), uri),
                verification_basis=config["verification"],
            )
        )

    # Identical complete normalized sources are aliases, never competing records.
    unique = {}
    for record in records:
        key = record["normalized_sha256"]
        if key in unique:
            unique[key].setdefault("aliases", []).append(record["public_uri"])
        else:
            unique[key] = record
    records = list(unique.values())
    license_root = ROOT / "LICENSES"
    license_root.mkdir(exist_ok=True)
    (ROOT / "LICENSE").write_bytes(pinned(examples, config["revision"], "LICENSE"))
    (license_root / "EXAMPLES-MIT.txt").write_bytes(
        pinned(examples, config["revision"], "LICENSE")
    )
    (license_root / "APDS-license.txt").write_bytes(
        pinned(cli, configs["apds"]["revision"], "LICENSE")
    )
    payload = {
        "schema_version": 1,
        "package_version": plan["package_version"],
        "frozen_at": datetime.now(timezone.utc).isoformat(),
        "edition_digest": edition["digest"],
        "edition_compiler": edition["compiler"],
        "edition_compiler_inputs": edition["compiler_inputs"],
        "source_plan_sha256": sha(PLAN.read_bytes()),
        "authority": plan["authority"],
        "exclusions": [
            {
                "candidate": value,
                "disposition": "excluded",
                "reason": "M17A approved corpus boundary",
            }
            for value in plan["exclusions"]
        ],
        "sources": records,
        "transformations": {
            path.name: sha(path.read_bytes())
            for path in (ROOT / "scripts").glob("export_*.*")
        },
        "publication_state": "prepared from owner-approved staged v0.2; publication and public route cutover remain owner-controlled",
    }
    path = ROOT / "knowledge/provenance/frozen-sources.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(
        f"Frozen {len(records)} sources; 85 canonical pages; edition {edition['digest']}"
    )
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=WORKSPACE)
    args = parser.parse_args()
    root = args.workspace.resolve()
    freeze(
        root / "agentpm-api",
        root / "agentpm-web",
        root / "agentpm",
        root / "agentpm-examples",
    )


if __name__ == "__main__":
    main()
