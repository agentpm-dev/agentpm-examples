"""Run with the Registry's Python environment; export its actual compiler output."""

import argparse
import hashlib
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.registry.resolve()))
    from app.docs.edition_compiler import compile_edition

    snapshot = compile_edition(args.registry / "docs/v0.2")
    entries = {entry["id"]: entry for entry in snapshot["manifest"]["pages"]}
    pages = []
    for page in snapshot["pages"]:
        if page["scaffold"]:
            raise ValueError(f"Unfinished page: {page['id']}")
        pages.append(
            {
                key: page[key]
                for key in [
                    "id",
                    "slug",
                    "title",
                    "markdown",
                    "headings",
                    "source_format",
                    "compiled",
                    "sha256",
                ]
            }
        )
        pages[-1]["navigation_title"] = entries[page["id"]].get(
            "navigation_title", page["title"]
        )
        pages[-1]["description"] = page["description"]
        entry = entries[page["id"]]
        if entry.get("source"):
            source = "docs/v0.2/" + entry["source"]
        else:
            identity, revision = entry["recipe_ref"].split("@", 1)
            source = f"guide-recipes/{identity}/{revision}.json"
        pages[-1]["authored_source"] = source
        pages[-1]["authored_sha256"] = hashlib.sha256(
            (args.registry / source).read_bytes()
        ).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(
            {
                "digest": snapshot["digest"],
                "compiler": snapshot["compiler"],
                "compiler_inputs": snapshot["sources"],
                "pages": pages,
            },
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    main()
