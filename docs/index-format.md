# Index format for intent.md: findings and decision

Status: DECIDED 2026-11-06 by Daniel ("Accept option A"). Ticket: #43. Intent and plan: `intent/05-index-format/`. Written by Claude.

## Question
How does `intent.md` carry a small machine-readable index, a header and stable item IDs, so #5 (acceptance criteria), #6 (decision log and readiness gate) and #7 (spec generator) can point at its parts? Daniel: "Make sure it follows good practices and standards." Kept light: one analysis ticket, no extra infrastructure.

## Short answer
Use YAML front matter with four flat fields, and short IDs on list items in four sections. One plain-markdown file, no sidecar. This is the most common convention in the sources below, GitHub shows it as a table, and a later Python check can read it without a library. The starting idea holds with two changes: the header goes in front matter, not free text, and it gains a `template` field so later skills can tell v0 files from v1.

## What the sources show

| Source | What it shows | Strength |
|---|---|---|
| Jekyll docs, [front matter](https://jekyllrb.com/docs/front-matter/) | Front matter is YAML between `---` lines and "must be the first thing in the file". | Verified primary |
| GitHub blog, [Viewing YAML metadata](https://github.blog/news-insights/product-news/viewing-yaml-metadata-in-your-documents/) (2013, updated 2019) | GitHub renders front matter in any markdown file as a table. | Verified primary, old post; current behaviour not rechecked |
| [CommonMark 0.31.2](https://spec.commonmark.org/0.31.2/) | Front matter is not part of the markdown standard. It is a convention, not a standard. | Verified primary, part of the page read in full |
| Claude Code docs, [skills](https://code.claude.com/docs/en/skills) | `SKILL.md` uses YAML front matter; all fields optional, `description` recommended; read only if `---` is the first line; unknown fields ignored. | Verified primary (field table read from a summary of a truncated page) |
| [MADR template](https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md) (decision records, docs-as-code) | Optional YAML front matter: `status`, `date`, `decision-makers`, `consulted`, `informed`. Title stays the H1. | Verified primary |
| GitHub Spec Kit, [spec-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md) | No front matter. Header is bold-label lines: Feature Branch, Created, Status, Input. Item IDs `FR-001`, `SC-001`; stories "User Story 1 (Priority: P1)"; `[NEEDS CLARIFICATION: ...]` marker. | Verified primary |
| Spec Kit, [tasks-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/tasks-template.md) | Has front matter. Tasks `T001`, story tags `[US1]`. Tasks do not reference `FR-` IDs: no trace from task to requirement. | Verified primary |
| Kiro docs, [feature specs](https://kiro.dev/docs/specs/feature-specs/) | Three files: requirements, design, tasks. Requirements in EARS ("WHEN ... THE SYSTEM SHALL ..."). No numbering scheme or front matter shown in the docs read. | Verified primary for EARS; numbering not found, unverified |
| [Doorstop](https://doorstop.readthedocs.io/en/latest/) | Sidecar model: one YAML file per requirement, IDs like `SRD002`, child items link to parents by ID. | Verified primary |
| ISO/IEC/IEEE 29148 | Commonly described as asking for uniquely identified, traceable requirements, with identification as a requirement attribute. The standard is paid; the free preview was not readable; clause text not seen. | Secondhand. Do not quote clause numbers or wording. |

None of these sources is on the do-not-cite list in docs/research/ (not published).

What the sources agree on:
- Metadata at the top, in YAML front matter, is the most common convention (Jekyll, MADR, Claude Code skills, Spec Kit tasks). Spec Kit's spec file is the exception and uses bold-label lines.
- Items get short typed IDs with a prefix per kind (`FR-`, `SC-`, `T`, `US`). IDs are what downstream files point at.
- Stable IDs and parent links are the core of traceability (Doorstop; 29148 by reputation).
- Spec Kit shows the gap this project can avoid: its tasks do not point back to requirement IDs.

## Facts from this repo that shape the choice
- Python 3.13 has no YAML parser in the standard library. Flat `key: value` lines can be read in a few lines of code. Nested YAML would need PyYAML.
- The interview runner reads `intent/TEMPLATE.md` live and embeds it in every interview prompt (S, B0, B3, B4). Any template change changes every condition's setup hash. The frozen v1 results stay valid; reproducing them later needs the pre-change commit.
- The judge's quote check strips bullets and numbering but not an ID like `O1:`. A quote inside one item still matches. A quote that spans two items would not, but that was already unlikely across bullets.
- The section check reads headings only. Front matter lines are not headings, so it is unaffected.
- The v0 `Status:` line carries provenance in Daniel's words ("ACCEPTED ... ("Looks right")"). That text is awkward in YAML because of quotes and colons.

## Options

### A. YAML front matter plus item IDs (recommended)
```
---
id: 05-index-format
status: draft
owner: Daniel
template: v1
---
# Increment 5 intent: index format for intent.md

History: Drafted by Claude 2026-11-06 from ticket #43. Accepted <date> by Daniel ("<his words>").
Ticket: #43.

## Proposed outcome
- O1: A findings note in docs/ with 3 to 4 options.
```
- For: the most common convention; GitHub shows it as a table; the same shape as `SKILL.md`, so one convention across the repo; `template: v1` lets later skills tell old files from new.
- Against: front matter is a convention, not a standard; the interviewer must write valid YAML (flat fields keep this easy); the `Status:` line splits into a status keyword and a `History:` line.

### B. Plain bold-label header plus item IDs (Spec Kit style)
```
# Increment 5 intent: index format for intent.md
**ID**: 05-index-format | **Status**: draft | **Owner**: Daniel
```
- For: nothing to learn; reads the same everywhere; close to v0.
- Against: a custom format every reader must parse by pattern; GitHub shows no table; no tool recognises it.

### C. IDs only, no header change
- For: the smallest change.
- Against: #6, the readiness gate, needs the status as a value, not a sentence. The free-text status stays hard to read reliably.

### D. Sidecar index file (Doorstop style)
- For: strong traceability, tooling exists.
- Against: two files that drift; heavy for a one-page intent; out of scope in #43 unless the research showed a strong reason, and it does not at this size.

## Recommendation: option A, with these rules
1. **Front matter**, first line of the file, flat `key: value` only, four fields:
   - `id`: the intent folder name, for example `05-index-format`. The interviewer writes `to be named` if it does not know the folder.
   - `status`: `draft`, `accepted` or `closed`.
   - `owner`: the person who decides on the intent.
   - `template`: `v1`.
2. **Item IDs** on each list item in four sections: `O1` Proposed outcome, `C1` Constraints, `N1` Not in scope, `Q1` Open questions. Decisions so far, if present: `D1`. Problem, Evidence and Affected users stay prose with no IDs; nothing downstream needs to point inside them yet.
3. **Stable IDs.** Numbers are never reused or renumbered. A removed item stays as a one-line stub: `O3: removed <date>, <reason>`.
4. **Pointing from another file**: `<id>#<item>`, for example `05-index-format#O2`.
5. **History line** replaces the v0 `Status:` line in the body. It keeps who drafted and who accepted, with their words. The status value lives only in front matter, so the two cannot disagree.
6. Files in intent/00 (not published) to intent/04 (not published) stay v0. No migration.

Known risk: `O1` can be misread as `01`. The prefix is always a capital letter followed by a number, which keeps it readable in the fonts GitHub uses. If Daniel prefers, `OUT-1` style avoids this at the cost of length.

## Effect on the interviewer score
- The frozen v1 score is not moved: it belongs to the runs already made, with their setup hash.
- The change touches only Step 5 (writing the file). Questions, coverage model and gap ranking are unchanged. The judge labels facts and checks quotes; IDs and front matter add no facts and do not break quotes inside an item. Expected effect on recovered share: none.
- Checked offline on 2026-11-06 with the scorer's own functions: template v1 passes the section check; a quote inside one item matches with or without its ID. A quote that spans two items now fails (the ID sits between them), where v0 bullets let it match. Then the fact counts as missing. Small risk: the judge usually quotes one statement.
- Not verified by a run. A rerun would be a new version anyway, because the template is embedded in every condition's prompt. A one-run smoke test (one case, about 20 CLI calls, subscription quota) would show the interviewer writes valid front matter and IDs. Optional, and only with Daniel's yes.

## Decision
2026-11-06: Option A, with the rules above. Daniel: "Accept option A". Applied in `intent/TEMPLATE.md` (v1) and the interviewer's Step 5. No smoke run chosen yet.
