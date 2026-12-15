# Timed real interview: F1 Lap Lab (ticket #4)

Note added 2026-12-10: details about the app's data source are removed from questions 5 and 9.

Date 2026-11-06. The timed real interview owed on #4 (playbook metric: first message to committed `intent.md`). Plan: `intent/03-interviewer/timed-interview-plan.md`.

Setup: skill `intent-interviewer` and template v1 copied unchanged from this repo at `b68bfb3` into `app-repo`. Fresh Claude Code session in the `app-repo` folder, Sonnet 5.5, Windows PC. One real person (Daniel), no simulation, no judge. Output: `app-repo/intent/01-lap-comparison/intent.md`, commit `57c8a1a` on local branch intent/01-lap-comparison (not published) (not merged to `main`, not pushed, on 2026-11-06).

Sources: the session transcript (Claude's local session store on the Windows PC, not copied here) and the `app-repo` commit time. Measures below are from the transcript timestamps, checked by Claude in the intent-to-spec session. Where they differ from the interviewer's own run log, both are given.

## Result
| Measure | Value |
|---|---|
| First message | 14:34:25 local ("ok let's go") |
| Draft written | 14:40:47 |
| Daniel says final | 14:42:32 |
| Commit | 14:42:45 |
| Interview time (first message to draft) | 6 min 22 s |
| Review time (draft to "it is final") | 1 min 43 s |
| Commit step | 13 s |
| **Total, first message to commit** | **8 min 20 s** |
| Questions asked | 10, the cap. Plus one repeat of question 1 after an off-topic message. The interviewer reported 9, and `intent.md` says "9-question interview". |
| Daniel's edits | 0. The file at commit matched the draft. `status` left at `draft`. |
| Not covered (skill's own line) | "assumptions behind any claim; cases beyond missing data" |

The interviewer timed itself with `Get-Date` 5 seconds after the first message (14:34:30), so its total is about 8.2 minutes. Same result.

## The questions
| # | Question | Daniel's answer, short |
|---|---|---|
| 1 | What do you want to build, and what goes wrong today that makes you want it? | (repeated once, see below) New project, back end works, the UI is next. |
| 2 | What can't you do today without the user interface that you want to do with it? | Friendlier interface, crossed information, different visualizations, maybe animation. |
| 3 | What do you mean by "crossed information"? | Compare drivers, or the same driver across races. |
| 4 | How will you tell that the interface works the way you want? | Learn and increment, no final state in mind. |
| 5 | Who will use this interface, and who gives it the data? | F1 fans and recruiters (portfolio). [Data source removed.] |
| 6 | What should an F1 fan be able to do with the first version of the interface? | "I already answer that question before." |
| 7 | What should the first version not include? | Unsure. |
| 8 | What limits must this work respect, such as cost, time or data rules? | No hard limits. v1 when a few features work and the page is presentable. |
| 9 | How will fans and recruiters get the data? [Part of the question removed.] | The page gets the data, not the fans. |
| 10 | What should the page show when the data for a driver or a race is missing? | Friendly error message and error state. |

## Rule breaks
Checked against `SKILL.md` step 2 and step 3.
- **Asked what was already answered:** question 6. Daniel said so. The interviewer flagged this one itself.
- **Suggested answers:** question 8 lists "cost, time or data rules". The skill says no options and no "for example". The interviewer reported "I suggested no answers". It missed this one.
- **Two asks in one message:** questions 1 and 5 join two questions with "and" under one question mark. The one-question-mark rule holds. The no-sub-questions rule does not. The interviewer did not report these. Question 1's two parts come from the skill's own opening move for a start with no document, so this may be a skill issue, not a model slip.
- One question per message, one question mark per message: kept in all 10.

## Facts in intent.md with no clear source
Every line traced to Daniel's messages or to the setup message.
- **Invented, 1:** "Fans and recruiters only view the page" (Users). Daniel said "the page we will build gets the data not the fans". "Only view" is a new claim about what users can do.
- **Inferred, close to his words, not counted as invented:** "The user interface is not built yet" (from "we need to implement the user interface"). "Friendlier interface than data alone" adds "than data alone".
- **Wrong fact, 1:** History says "9-question interview". It was 10.
- **From the setup message, not from Daniel:** the title "F1 Lap Lab user interface" and the intent id `01-lap-comparison`. The interviewer said where the title came from.

Invented per run: 1 in 1. The scored bar is 0.00. Same weak point as the scored runs (0.06 on Sonnet, 0.12 on Opus), in a different form: an inference written as a fact, not a draft line copied as a rule.

## What it shows
- **Fast.** 8 minutes 20 seconds from first message to commit, 6 minutes 22 of them in the interview. Daniel made no edits.
- **The output is thin, and the cause is the start.** The plan asked Daniel for a starting input of one to three sentences. The first message was "ok let's go", so the skill ran its no-document path. The intent that came out is about the whole UI ("compare drivers", "different visualizations"). It does not hold the problem the run was set up for: comparing drivers' laps on the speed chart is hard. The id says `lap-comparison`; the content does not.
- **The interviewer did not push past vague answers.** Three of ten answers were "unsure", "no final state" or "already answered". It recorded them as open questions, as the skill says, and moved on. With an owner who has not thought it through yet, the skill writes down the gaps but does not close them. Whether that is right is a design question for #44.
- **The stated bias did not show.** Daniel had seen candidate solutions (hover readout, zoom, delta chart, dashed teammate lines). None of them appear in the answers or in `intent.md`.
- **The self-report is not reliable.** The interviewer's own run log missed the question count by one and missed two of the rule breaks. A run log should be checked against the transcript, as done here.
- **Index format v1 (#43) worked.** Front matter, and IDs O1-O6, C1-C2, N1, Q1-Q3, D1-D2, all in the template's shape. First use in a real interview.

## Process notes
- An off-topic message reached the interview session at 14:35:08 (a relay line from the session that started it: "The interview session says it's ready..."). The interviewer did not count it as input and asked question 1 again. It cost about 50 seconds, inside the interview time.
- The plan said the transcript export goes in this repo. It is not copied: it holds local paths and the setup brief, and this repo goes public after #16. The question-and-answer table above carries what the write-up needs.

## Limits
- One run, one person, one topic. No interval is possible.
- The person is the skill's author and knows the coverage model.
- The planned starting input was not given, so this measures the no-document path, not the path with a starting text.
- Review time is short because Daniel made no edits. That does not show the draft was right; question 7 and the thin outcomes suggest it was accepted as a starting point.

## Candidate fixes (for the new ticket, check overlap with #44)
1. History line: count questions from the transcript, not from memory.
2. Step 2: ban "such as" lists, not only "for example".
3. Opening move for no document: one ask, not two joined by "and".
4. Step 5: do not write inferences as facts about users. Use Daniel's words or make it an open question.
5. When the first message has no content, say so in History in plain words ("start was empty"), not as "a start with no document".
