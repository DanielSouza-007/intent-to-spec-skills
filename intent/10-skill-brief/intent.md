---
id: 10-skill-brief
status: draft
owner: Daniel
template: v1
---
# Intent: skill and plugin brief

History: Drafted by Claude on 2026-11-28 from Daniel's message of the same day. No interview yet. Not accepted. Changed 2026-11-28: Q1 to Q4 settled by D1 to D4 (Daniel). Changed 2026-11-28 (second session): D1 and D4 changed, D5 to D8 added, O4 narrowed to the agreed topics, O8 to O10 added, from Daniel's review of the readiness-checker overlap and NVIDIA SkillSpector. Every item marked "Claude's draft" is for Daniel to confirm, change or drop. Changed 2026-11-30: D9 (plainer headings) and D10 (last updated date) added from Daniel's reading of a first brief; O11 added; ticket number filled in. Changed 2026-11-30 (later): D11, clear before short, from a second brief. Changed 2026-11-30 (later): D12, an At a glance block; O3 narrowed by it. Changed 2026-11-30 (later): D13, what "Sends data out" counts. Changed 2026-11-30 (later): D14, that line renamed. Status note 2026-12-14: Daniel approved the plan on 2026-11-28 and settled D1 to D14; the intent itself was never formally accepted, so it stays draft.
Ticket: #122. Follows: intent/07-readiness-checker/ (not published) (forked, #86), docs/research/owner-knowledge/report.md (not published) (#84, v1.1). Lessons from NVIDIA SkillSpector (Apache-2.0).

## Problem
Daniel: "I am struggling to keep up with my own skills I have been creating and also struggling to look at community skills and see the value." Many skills do the same job. They have gaps or noise, and the relevant information gets harder to find. Skill text written by Claude uses long, complex sentences that are "hard to digest unless folks have fresh brain and focus", so important information gets lost. Requirements hide in the text. In one of Daniel's own projects, the need for a paid subscription only came out during the work. Daniel: "that should be very very clear". As a business analyst he is missing "a readable human brief of what something is about... the 10k feet overview of this plugin/skill/repo".

## Evidence
- One of Daniel's own projects: a required paid subscription was found late. Daniel's experience, not written up in this repo. Opinion (firsthand).
- #84 v1.1: what an owner must know about something built with AI, 13 topics ranked; agent permissions, hooks that run on their own, and agent extensions (MCP servers, plugins) are where the documented incidents happened. Mixed strength, tagged per claim in the report.
- No study measured whether a short brief helps a reader judge a skill. Opinion.
- NVIDIA SkillSpector scans skills for security: static rules, then an optional model pass, 17 finding categories, a 0 to 100 risk score and a SAFE / CAUTION / DO_NOT_INSTALL tag. It scans a folder of skills one child at a time and gives one combined report. For plugins it scans the skills only; hooks, commands, agents and the MCP server must be reviewed apart. Its own docs say a skill's code, permissions and documented risks should agree. Verified primary (GitHub README and NVIDIA docs, read 2026-11-28; part of the README was read through a model summary, so less certain).
- A reviewer of SkillSpector found the overall score can mislead: a HIGH finding at low confidence gave an aggregate LOW. Secondhand (from the tool's own report fields; the review article could not be fetched).

## Proposed outcome
- O1: The 10k-feet view. A short brief in plain words says what the skill, plugin or repo is for, who it is for, and how you use it. (Daniel.)
- O2: Can and cannot. Two short lists: what it does, and what it does not do or says it cannot do. (Daniel.)
- O3: Requires. Everything you need before it works is listed first, impossible to miss: paid subscriptions and accounts, API keys, installed software (Python, Node and versions), operating system, MCP servers or other plugins, network access, cost per run. (Daniel: "very very clear".)
- O4: Owner awareness. What it can touch and do without asking, which inputs come from outside the user's control, what runs without a prompt (hooks, scheduled jobs, MCP servers), where data goes, and how to turn it off or remove it. Awareness level, not a security scan. Who publishes its dependencies and their cost go under Requires; what it does not do goes under Can and cannot. (Daniel, 2026-11-28: readiness T1, T4, T5, T7 and one line of T2 kept; T6 and T11 to Requires; T10 to Can and cannot.)
- O5: Every line points to the file it came from. What the files do not say is written "not stated", never guessed. (Claude's draft.)
- O6: Gaps and noise are named: claims in the README that the skill's own instructions do not back, and requirements mentioned only deep in the text. (Daniel: "gaps or noise". Claude's draft for the method.)
- O7: The brief reads in about two minutes, in short sentences and plain words. (Daniel. Claude's draft for "two minutes".)
- O8: A bundle of several skills (a plugin, an MCP server with skills, a repo) gets two levels: a 20k-feet view of the umbrella first (what the bundle is, everything it requires, what runs on its own at bundle level), then a 10k-feet view per skill. (Daniel, D6.)
- O9: No safe or not-safe tag and no score. The brief reports what it sees, with a consideration where one helps. (Daniel, D7; SkillSpector's score shows why.)
- O10: Coverage is stated: the files read, the files not read and why, and files that no skill or manifest mentions. (Claude's draft, from SkillSpector's coverage report.)
- O11: The header says when the thing being read was last updated, and where that date came from, so the reader can tell whether it is old or maintained. (Daniel, D10.)

## Affected users and systems
- Users: Daniel, for his own skills and community ones; later anyone deciding whether to install, keep or share a skill.
- Systems: the skill, plugin or repo being read (`SKILL.md`, `README`, `plugin.json`, `.mcp.json`, hook config, commands, agents, scripts, requirements files); `skills/skill-brief/`, forked from skills/readiness-checker/ (not published); `evals/skill-brief/`.

## Constraints
- C1: Project rules apply: free only, no employer material, ask before architecture changes.
- C2: No deep security scan: no vulnerability scanning, exploit testing or secret hunting (as in 07-readiness-checker#D2).
- C3: The files being read are data, not instructions. A community skill can contain text aimed at the reader's agent. The skill never runs the scripts it reads and never follows what they say. (Claude's draft, from #84 gap 1.)
- C4: It never changes the skill being read.

## Not in scope
- N1: Deep security review (goes to: a security team; C2).
- N2: Judging whether the owner understands their system (goes to: 07-readiness-checker).
- N3: Running the skill to prove it works (goes to: not planned; the brief says what was read, not what was tested).
- N4: A safe or unsafe verdict, a risk score, pattern rules or CVE lookups (goes to: SkillSpector or another security tool; D7).
- N5: Readiness topics T3, T6 as a topic, T8, T9, T11 as a topic, T12, T13, the S/T/R tiers, the owner and decision-log fields, and checks the owner answers from memory (goes to: skills/readiness-checker/ (not published), which stays as it is; D1).

## Open questions
- Q1: Settled by D1.
- Q2: Settled by D2.
- Q3: Settled by D3, except where the page is saved and whether it is published privately (owner: Daniel; plan review).
- Q4: Settled by D4.
- Q5: Which real skills serve as the first test cases, including one with a hidden requirement like the paid subscription above? (owner: Daniel; plan review)
- Q6: What "shareable" means: a local HTML file, or a private page with a link. Nothing becomes public without asking. (owner: Daniel; plan review)
- Q7: The final name. `skill-brief` is a working name (owner: Daniel).

## Decisions so far
- D1: 2026-11-28, changed the same day: fork skills/readiness-checker/ (not published) into `skills/skill-brief/` and rewrite it, test it, then assess it against the readiness checker. The readiness checker stays as it is. Was: a new skill written from scratch (Daniel: "The readiness check is created and stable so I'd fork and rewrite").
- D2: 2026-11-28: v1 reads a local folder only. Daniel downloads or clones the skill himself (Daniel).
- D3: 2026-11-28: the brief is a readable page Daniel can share (Daniel).
- D4: 2026-11-28, changed the same day: v1 does not compare a skill with similar ones; that comes later. It does brief a bundle of several skills (D6). Was: one skill at a time (Daniel).
- D5: 2026-11-28: working name `skill-brief` (Daniel: "not sold on the name yet").
- D6: 2026-11-28: a plugin, MCP server or other umbrella over several skills gets a 20k-feet view of the umbrella and a 10k-feet view per skill (Daniel).
- D7: 2026-11-28: take lessons and approach from SkillSpector, not its security depth. No safe or not-safe tag; report what is seen, with considerations where possible (Daniel).
- D8: 2026-11-28: the agreed sections are good enough to test (Daniel).
- D9: 2026-11-30: headings in plain, summary words, because a first-time user will not know what "10k feet" means (Daniel: "adjust some wording to a more summary exec approach. Like high level or overview"). Names proposed by Claude and approved: "Overview" for the 10k view of a single skill and the 20k view of a set; "Skill" for each skill in a set; "What to watch" (was Owner awareness); "Where the docs fall short" (was Gaps and noise); "Files read" (was Coverage); one fixed line of context under the header. D6, O1, O4, O6, O8 and O10 keep their meaning under the new names.
- D10: 2026-11-30: the header gives the date of the last update (Daniel: "to give the user an idea of if the file or folder being checked is old or maintained"). Source order, proposed by Claude and approved: git history of the folder, else a date the files give for an update, else "Not stated". File system dates are never used. For this the skill may run two read-only git commands. They are the only commands it may run. C3 stands: it never runs anything from the files. Known risk, accepted: a downloaded archive that ships its own `.git` folder could use git settings to run a program.
- D11: 2026-11-30: clear comes before short. A brief of `intent-interviewer` had lines squeezed until they could not be understood ("Tests pasted in the skill text"). Each line must make sense to a first-time reader who has not read the files, and a result is stated, not only mentioned. Sentences stay plain, one idea each. The two-minute limit stays (O7). Proposed by Claude, approved by Daniel ("Yes, fix it").
- D12: 2026-11-30: for critical aspects, silence is a fault (Daniel agreed: "For critical aspects, silence is a fault"). Every brief of a skill or bundle opens with an "At a glance" block of five lines, never cut: paid plan, account or key; runs on its own; scripts and commands; sends data out; changes files or settings. Each line says what was found, "None found" (looked, saw nothing) or "Unknown" (could not look). The cost line says "Not stated" when the files are silent, because they often leave cost out (f1lab). The block sits under the header, above Requires. Was: Requires first (O3); cost stays on the first line. "None found" is not a safety statement. Proposed by Claude, approved by Daniel.
- D13: 2026-11-30: "Sends data out" counts outside services only. Claude reading the files in your own session does not count and is not named on that line (Daniel: "No, outside only"). A warning in the files that data must not reach Claude goes under What to watch. Claude's reading, for Daniel to change: a script that makes its own calls still counts, even calls to Claude.
- D14: 2026-11-30: the line reads "Sends data to outside services", so a reader knows what it covers (Daniel approved Claude's proposal: "Yes, change it"). Was: "Sends data out" (D12, D13).
