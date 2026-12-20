# Signal Sprint | Narrated demo guide

Vishwanath Hiremath · Cloud9 × JetBrains · Event Mini Game · 2 min 55 s

Open [the game](index.html) in a browser. [English captions](Signal-Sprint-English.srt) match the narrated cut.

| Time | Evidence | What to look for |
| --- | --- | --- |
| 0:00 | Welcome | Two visitors share a device. |
| 0:08 | Engineering problem | Keep turns short and make both visitors count. |
| 0:21 | Solution | Two 30-second turns with a paused handoff. |
| 0:27 | Edited human gameplay | Read the sequence, choose the next number, build a streak and pass at 0:45. |
| 1:01 | Design | Immediate feedback and the next pattern after a miss. |
| 1:12 | Presentation | [Human result](evidence/player-result.png) shows 400 + 625 = 1,025. No streak survived the pass. |
| 1:17 | Potential Impact | A separate operator test shows local counts, export and recovery. |
| 1:41 | Technological Implementation | [Junie’s scoring proposal](evidence/assist-review.json) compares identical inputs. At 1:54 a deliberate score swap exposes a gap in the [original check](evidence/swap-results.txt). |
| 2:08 | Quality of the Idea | Automated inputs build four hits before the switch. Two more hits earn 400 versus 225 from a fresh start. |
| 2:30 | Five judging criteria | Recap of evidence for each criterion. |
| 2:36 | Analysis | A miss resets both streaks. A final hit pays 100 in both calculations. |
| 2:43 | [Controlled result](evidence/result.png) | Player two earned 500 versus 325. The 175 assist is included in 1,050. |
| 2:51 | Close | One screen. Two fans. One score. |

The two recordings use different answers. Subtracting the team totals cannot measure the assist. It compares the same answers under two starting conditions within a single run. No independent visitor study or queue measurement is claimed.

[Junie workflow](AI_SHOWCASE.md) · [Verification report](REPORT.md)
