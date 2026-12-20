# Signal Sprint | Verification report

20 December 2026 · Event Mini Game · Vishwanath Hiremath

All five automated checks completed successfully on this build. The browser tests use controlled time. Screen widths are simulated in browsers. A separate human recording shows one relay. These observations do not establish visitor preferences or real event throughput.

| Check | Observation |
| --- | --- |
| Chromium | 1440, 390 and 320 px wide. Onboarding, scoring, expiry, turn changes, replay and keyboard focus passed. |
| Recovery | End-run confirmation blocks guesses. Escape restores focus. Timers expire correctly and scores remain stable. |
| Relay | 32 generated patterns solved with all four answer positions observed. A second scenario exported two starts, one finish and one reset. |
| Fault injection | The old check missed a deliberate swap at three widths. The new check rejected a 125-point row where 200 was expected. |
| Firefox | Desktop at 1280 × 720. Reset, handoff, expiry and replay passed. This separate scenario earned 225 including 25 assist. |

## How the assist works

In the controlled relay the first player earned 100 + 125 + 150 + 175 = 550. The second player's answers were hit, hit, miss, hit.

| Starting condition | Hit | Hit | Miss | Hit | Player two |
| --- | ---: | ---: | ---: | ---: | ---: |
| Four hits inherited | 200 | 200 | 0 | 100 | 500 |
| Fresh streak | 100 | 125 | 0 | 100 | 325 |

The assist equals 500 − 325 = 175. The team total is 550 + 500 = 1,050. The result quantifies scoring rules for identical inputs. A booth trial would be needed to measure engagement and handoff friction.

## Reproduction and output

Follow the [run instructions](README.md). Each heading below names the test run from the tests directory.

### browser_check.py

```text
PASS 1440×900: onboarding, scoring, timeout, handoff, streak carryover, per-player score, replay, solo, keyboard focus, responsive width, no JS errors
PASS 390×844: onboarding, scoring, timeout, handoff, streak carryover, per-player score, replay, solo, keyboard focus, responsive width, no JS errors
PASS 320×760: onboarding, scoring, timeout, handoff, streak carryover, per-player score, replay, solo, keyboard focus, responsive width, no JS errors

```

### end_run_check.py

```text
PASS: End run dialog, blocked key input, confirm/reset, Escape/focus, both relay deadlines, stable final score, 320px touch recovery

```

### relay_check.py

```text
PASS cap and miss · P1 550, P2 500, fresh 325, assist 175 included in 1050
PASS handoff cancel/reset and JSON export · two starts, one finish, one reset
PASS all four numeric ranks observed, 32/32 patterns solved from displayed steps
PASS solo hides assist and 320px results fit available width

```

### score_swap.py

```text
Original test missed swapped points on all three layouts.
Revised test detected the swap on the first layout (1440 x 900).
Locator expected to have text '200 points'
Actual value: 125 points 
Call log:
  - Expect "to_have_text" with timeout 5000ms
  - waiting for locator("#breakdown li").first.locator("strong")
    14 × locator resolved to <strong>125 points</strong>
       - unexpected value "125 points"

Aria snapshot:
- strong: 125 points

```

### firefox_check.py

```text
PASS Firefox 153.0 1280×720 · relay, reset, handoff, expiry with dialog, 225 total, 25 assist, replay

```
