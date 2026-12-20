# How much did the handoff help?

**Signal Sprint · Vishwanath Hiremath · Cloud9 × JetBrains · Event Mini Game**  
Best AI-Powered Workflow Story · 20 December 2026

A relay should reward teamwork. But if the second player scores 625 points, how many came from the first player’s streak? The answer in my recorded run was zero. The streak had already broken. I wanted the results screen to explain that just as clearly as a spectacular handoff.

![Recorded relay showing 1,025 team points and zero assist](evidence/player-result.png)

The design question was how to isolate one effect without claiming we knew how a person would play a second time. I used JetBrains Junie CLI to review the scoring rule and design a reproducible example. Codex implemented the feature and its tests. The demo shows the design question at 01:20, the controlled run at 01:31 and the separate score attribution check at 02:23.

## A scoring feature designed with hosted Junie Lite

The booth build now answers a question both players can verify. How many points came from sharing a streak? [Junie’s follow-up response and exact prompt](evidence/assist-review.json) suggested scoring the same answers twice. Codex implemented that idea by tracking player two’s own streak alongside the team streak. Each hit adds only the difference between those rewards to the assist counter. The team total already includes the assist.

| Player two after four inherited hits | Hit | Hit | Miss | Hit | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Shared streak | 200 | 200 | 0 | 100 | 500 |
| Fresh streak | 100 | 125 | 0 | 100 | 325 |

The difference is **175 points**. The first two answers hit the scoring cap. After the miss the two calculations agree. The [touch test](tests/relay_check.py) reproduced the case and checked the report export. This is an exact scoring comparison for identical inputs. It cannot predict how a player would behave in solo mode.

![The updated booth demo after four hits, then two hits, a miss and a hit](evidence/result.png)

The earlier 325-point example below uses a separate regression fixture. In that fixture 325 is the team total.

![Browser capture of the real relay result showing each player's contribution](evidence/relay.png)

## One wrong screen, three green tests

The original test looked for “200 points” and “125 points” anywhere in the results list. I wanted to know whether it could tell who earned them. In a disposable copy, Codex swapped the two displayed scores. The team total stayed at 325 and **the original test passed on all three layouts**. The fault was deliberately injected to measure test quality. The game distributed here is unchanged.

## What Junie contributed

I used JetBrains Junie CLI 26.12.2 (4327.8) with a JetBrains account and hosted Junie Lite. The [prompt](evidence/hosted-prompt.txt) supplied the timer code and asked for an assertion that could catch a swap. Junie proposed checking the ordered score elements.

```js
await expect(page.locator('#breakdown li strong')).toHaveText(['200 points', '125 points']);
```

The [original response](evidence/hosted-review.json) also called 125 the summary score. The excerpt showed the summary but omitted the scoring update. Checking [the full implementation](index.html) revealed that each correct answer increments the shared state.score. The browser confirmed 325 points and 3/4 correct. We kept the ordered check and corrected the interpretation.

Codex translated Junie’s idea into Python Playwright and added checks for the player label and accuracy in each row. Junie worked in review mode and made no file edits.

| Display | Original check | Revised check |
| --- | --- | --- |
| Player 1 earns 200 (2/3), player 2 earns 125 (1/1) | Passed | Passed at 1440, 390 and 320 px |
| Injected swap, total still 325 | Missed at all three widths | Caught on the first layout, expected 200 and saw 125 |

[Before](evidence/before.py.txt) · [After](tests/browser_check.py) · [Fault detection log](evidence/swap-results.txt) · [Clean run](evidence/browser-results.txt)

## What happens at the last second?

An earlier [local Junie review](evidence/junie-review.txt) using Qwen3-1.7B identified a missing test for player two’s deadline while the operator’s End run dialog was open. It suggested another handoff. Only player one hands off. The hosted review correctly identified the final screen and replay focus. The [deadline test](tests/end_run_check.py) verifies that the dialog closes, Play again receives focus, and the clock stays at zero with the score unchanged after another simulated minute.

## Reproduce the experiment

From the project directory, with Python and Playwright installed, run the following.

```sh
python -m playwright install chromium
python tests/browser_check.py
python tests/end_run_check.py
python tests/relay_check.py
python tests/score_swap.py
```

Both test versions allow 400 ms between guesses for the new 320 ms input guard. The last command tests a temporary copy and succeeds only when the original test misses the swap and the revised test detects it. These controlled-clock browser checks measure regression coverage. Visitor engagement and booth throughput still need live measurement.
