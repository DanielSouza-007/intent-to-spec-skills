# Detector score drop: read of the saved runs (#157)

2026-12-08. No model calls. No key, scorer or skill changed. Scores at a 6-flag cap, strict then location matching.

## Findings
**1. The drop is not chance** [verified primary]. All five run sets of 2026-12-07 (0.574 to 0.648) are below all five earlier sets (0.704 to 0.741). The five new sets use different wordings, but one of them is the identical text of 2026-12-01 (same prompt hash).

**2. Combined anchors are scored as misses** [verified primary]. A flag anchored "P2, P6" matches no paragraph. None in the 2026-12-01 v1.1 runs; 3 to 16 per set on 2026-12-07. `anchors.py` lets such a flag count once, for a paragraph it names. It picks the one that matches a flaw, so read it as an upper bound.

| Run set | Combined | Recall | Recall, counted | High | High, counted |
|---|---|---|---|---|---|
| 12-01 S5br (v1.1) | 0 | 0.731 | 0.731 | 0.967 | 0.967 |
| 12-07 S5br (v1.1) | 3 | 0.639 | 0.657 | 0.833 | 0.900 |
| 12-07 S6 | 14 | 0.639 | 0.694 | 0.800 | 1.000 |
| 12-07 S6b | 9 | 0.611 | 0.657 | 0.800 | 0.933 |
| 12-07 S6c (v1.2) | 16 | 0.574 | 0.648 | 0.733 | 0.900 |
| 12-07 S6cr | 6 | 0.648 | 0.676 | 0.833 | 0.900 |

**3. This changes the reading of #152.** Counted this way, S6c against S5br is -0.009 on recall and equal on high severity. Both lines of the pass rule that it failed would hold. This is a rescoring chosen after seeing the results.

**4. Most of the drop between the days is still unexplained** [verified primary]. For the identical text it is 0.731 to 0.657 even when counted this way. The 2026-12-07 replies are shorter: about 1,990 characters against 2,290, questions 145 against 185 characters, and fewer questions that cite two paragraphs (17 against 25). Fewer side issues are asked, for example "what if the email bounces".

## Not isolated
- CLI 2.1.318 to 2.1.332, macOS to Windows, `--restricted`, any change on the model side. Only 2.1.332 is installed on this PC.
- `--restricted`: its help text names tools, settings files and permissions. Tools were already off and settings limited, so an effect seems unlikely (opinion).
