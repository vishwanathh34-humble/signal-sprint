# Signal Sprint

[Play Signal Sprint](https://vishwanathh34-humble.github.io/signal-sprint/) · [Demo timeline](DEMO.md) · [AI workflow story](AI_SHOWCASE.md) · [Test report](REPORT.md)

Signal Sprint is an original browser game for visitors sharing a screen at a Cloud9 booth. Two players get 30 active seconds each. The second player inherits the team's score and streak, and the game pauses during the pass. A solo run takes 60 seconds.

## Run the game

Open `index.html` in a current browser. There is no install, login, paid API, network dependency, or collection of names. Choose answers with touch, mouse, or keys 1–4. A correct answer earns 100 points plus a streak bonus. A miss gives immediate feedback and resets the streak. The final screen shows the shared total and each visitor's contribution.

Select **End run** to recover an abandoned turn without reloading. The confirmation keeps the clock running while blocking answer inputs. **End and reset** returns to the welcome screen. **Keep playing** returns to the current turn.

## Check the booth flow

Install Python Playwright and its Chromium browser, then run `python tests/browser_check.py` from this folder. Set `SIGNAL_SPRINT_CHROME` to use an existing compatible Chromium executable. The checks use a controlled browser clock so timer boundaries can be reached without waiting. They cover the worked example, scoring, wrong-answer feedback, blocking input during handoff and after expiry, streak transfer, per-player results, clean replay, solo play, keyboard focus, and horizontal overflow at three screen widths.

Run `python tests/end_run_check.py` to check the confirmation, keyboard behavior, timer expiry, and reset.

For an observed booth trial, ask two people who have not seen the game to start relay without coaching. Record the time to first answer, whether they pass without prompting, and whether the next pair can restart unaided. A browser check can verify controls and state transitions. It cannot establish these visitor outcomes.

## Cloud9 entry

Read [the Junie workflow](AI_SHOWCASE.md) for the prompts, the scoring feature, the correction and the before/after test. See [the demo guide](DEMO.md) for the human relay, controlled comparison and separate fault test.

## Booth session

Use Reset booth during a paused handoff or End run during play. A 320 ms guard after each guess limits accidental double taps. The report is available on the welcome and result screens. Save report exports aggregate counts and milliseconds as JSON. First-answer time is measured from starting a run to its first answer, excluding runs with no answer. Pass time covers completed handoffs, including those followed by a reset. Session best is separate for solo and relay. Refresh to clear all session data. Nothing is sent to a server.

Run python tests/relay_check.py to check the assistance calculation, export and recovery. Run python tests/score_swap.py to exercise a deliberately broken temporary copy.

Run python -m playwright install firefox and python tests/firefox_check.py for the desktop Firefox scenario.
