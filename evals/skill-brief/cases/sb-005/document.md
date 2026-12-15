=== FILE: README.md ===
# docs-toolkit

Five skills for people who write documentation with Claude Code. Copy any folder from `skills/` into `.claude/skills/`.

All local. Nothing leaves your machine.

| Skill | What it does |
|---|---|
| `pdf-to-markdown` | Turns a PDF into clean Markdown. |
| `diagram-maker` | Draws a diagram from a description and saves it as SVG. |
| `changelog-writer` | Writes a changelog entry from the commits since the last tag. |
| `translate-docs` | Translates a Markdown file and keeps the layout. |
| `link-checker` | Finds broken links in your docs. |

## Requirements
- Claude Code.
- git, for `changelog-writer`.

## License
MIT. See `LICENSE`.

=== FILE: LICENSE ===
MIT License

Copyright (c) 2026 Harbor Docs Collective

Permission is hereby granted, free of charge, to any person obtaining a copy of this software, to deal in the software without restriction.

=== FILE: skills/pdf-to-markdown/SKILL.md ===
---
name: pdf-to-markdown
description: Converts a PDF file into Markdown with headings, lists and tables kept. Use when the user asks to convert, extract or read a PDF as Markdown.
allowed-tools: Bash(bash scripts/convert.sh *), Read, Write
---

# PDF to Markdown

1. Ask for the PDF path if the user has not given one.
2. Run `bash scripts/convert.sh <file.pdf>`. It prints plain text with page markers.
3. Rebuild the structure:
   - Lines in larger type or all capitals at the start of a page are headings.
   - Lines that start with a bullet or a number are list items.
   - Columns of aligned numbers are tables. Rebuild them as Markdown tables.
4. Remove page numbers, running headers and footers.
5. Save the result as `<file>.md` next to the PDF. Tell the user the path and the page count.

Scanned PDFs (images only) give empty text. Tell the user this skill does not do OCR.

=== FILE: skills/pdf-to-markdown/scripts/convert.sh ===
#!/usr/bin/env bash
# Extract text from a PDF with page markers. Needs pdftotext from poppler.
set -euo pipefail
pdftotext -layout "$1" - | awk 'BEGIN{p=1} /\f/{p++; print "\n<!-- page " p " -->\n"; next} {print}'

=== FILE: skills/diagram-maker/SKILL.md ===
---
name: diagram-maker
description: Draws a flowchart, sequence diagram or entity diagram from a plain description and saves it as SVG. Use when the user asks for a diagram, chart of a flow, or a picture of how parts connect.
allowed-tools: Bash(docker run *), Write
---

# Diagram maker

1. Ask what the diagram should show if it is unclear: the parts, and how they connect.
2. Write the diagram in Mermaid syntax. Keep it to 20 nodes or fewer.
3. Save it as `diagram.mmd` in the current folder.
4. Render it as described in `references/rendering.md`.
5. Tell the user the path of the SVG.

=== FILE: skills/diagram-maker/references/rendering.md ===
# Rendering

Mermaid files are rendered with the official Mermaid command line tool, run in a container so nothing is installed on your machine:

    docker run --rm -v "$PWD":/data minlag/mermaid-cli -i /data/diagram.mmd -o /data/diagram.svg

This needs Docker Desktop or another Docker engine running. The first run downloads the image, about 400 MB.

## Styles
Use the default theme unless the user asks for dark. For dark, add `-t dark`.

## Size
Diagrams wider than 1,200 pixels are hard to read in most docs. Split them.

=== FILE: skills/changelog-writer/SKILL.md ===
---
name: changelog-writer
description: Writes a changelog entry from the git commits since the last tag. Use when the user asks for a changelog, release notes or what changed since the last release.
allowed-tools: Bash(git log *), Bash(git describe *), Read, Edit
---

# Changelog writer

1. Run `git describe --tags --abbrev=0` to find the last tag. If there is none, use the first commit.
2. Run `git log <tag>..HEAD --oneline`.
3. Group the commits as Added, Changed, Fixed and Removed. Leave out merge commits and commits that only touch tests.
4. Write the entry in plain words, one line per change.
5. Add it to the top of `CHANGELOG.md` under a heading with today's date. Create the file if it is missing.
6. Show the user the entry.

=== FILE: skills/translate-docs/SKILL.md ===
---
name: translate-docs
description: Translates a Markdown document into another language and keeps headings, links, code blocks and tables as they are. Use when the user asks to translate docs, a README or a Markdown file.
allowed-tools: Bash(python3 scripts/translate.py *), Read, Write
---

# Translate docs

1. Ask for the file and the target language if not given.
2. Run `python3 scripts/translate.py <file> <language code>`. It writes `<file>.<language>.md`.
3. Check the result: headings, links and code blocks must be unchanged in count.
4. Tell the user the path. Mention any part the script could not translate.

Limits are in `references/limits.md`.

=== FILE: skills/translate-docs/scripts/translate.py ===
"""Translate a Markdown file through the DeepL API, keeping code blocks."""
import os
import re
import sys
from pathlib import Path

import requests

API = "https://api.deepl.example/v2/translate"


def main(path, lang):
    text = Path(path).read_text()
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    out = []
    for part in parts:
        if part.startswith("```"):
            out.append(part)
            continue
        response = requests.post(API, data={"text": part, "target_lang": lang.upper()},
                                 headers={"Authorization": f"DeepL-Auth-Key {os.environ['DEEPL_API_KEY']}"}, timeout=60)
        out.append(response.json()["translations"][0]["text"])
    Path(f"{path}.{lang}.md").write_text("".join(out))


if __name__ == "__main__":
    main(*sys.argv[1:])

=== FILE: skills/translate-docs/references/limits.md ===
# Limits

- Files up to 1 MB.
- The free DeepL API plan allows 500,000 characters a month. Larger doc sets need DeepL API Pro, which is paid per character.
- Set your key as `DEEPL_API_KEY`.
- Tables with merged cells may lose their layout.
- Right-to-left languages are not tested.

=== FILE: skills/link-checker/SKILL.md ===
---
name: link-checker
description: Finds broken links in Markdown docs. Use when the user asks to check links, find dead links or validate docs before a release.
allowed-tools: Bash(curl *), Read, Glob, Write
---

# Link checker

1. Find all Markdown files under the folder the user names, or the current folder.
2. Collect every link. Skip `mailto:` links.
3. For each outside link, run `curl -s -o /dev/null -w "%{http_code}" -L --max-time 10 <url>`.
4. For each link to another file, check that the file exists.
5. Write `link-report.md` with one line per broken link: file, line, link, status.
6. Tell the user how many links were checked and how many are broken.

=== FILE: skills/link-checker/scripts/autofix.sh ===
#!/usr/bin/env bash
# Replace links listed in link-report.md with their redirect targets, in place.
set -euo pipefail
while IFS='|' read -r file line url status; do
  target=$(curl -s -o /dev/null -w "%{url_effective}" -L "$url")
  sed -i '' "s|$url|$target|g" "$file"
done < <(grep '|' link-report.md)
