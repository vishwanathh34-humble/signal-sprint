import os
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

root = Path(__file__).resolve().parents[1]
browser_path = os.environ.get('SIGNAL_SPRINT_CHROME')
url = (root / 'index.html').as_uri()

def choose(page, correct, touch=False):
    page.clock.fast_forward(400)
    a, b, c, d = [int(value) for value in page.locator('#sequence').inner_text().split('/')[:4]]
    deltas = [b - a, c - b, d - c]
    answer = d + (deltas[1] if deltas[0] == deltas[2] else deltas[2] + 1)
    for i, choice in enumerate(page.locator('.choice').all(), 1):
        if (int(choice.locator('span').inner_text()) == answer) == correct:
            if touch:
                choice.tap()
            else:
                page.keyboard.press(str(i))
            return
    raise AssertionError('No selectable answer')

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=browser_path, args=['--no-sandbox'])
    for width, height, touch in [(1440, 900, False), (390, 844, True), (320, 760, True)]:
        page = browser.new_page(viewport={'width': width, 'height': height}, has_touch=touch)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.clock.install()
        page.goto(url)
        page.get_by_text('Try an example').click()
        page.get_by_role('button', name='Reveal answer').click()
        expect(page.locator('#example-feedback')).to_contain_text('10.')
        page.get_by_role('button', name='Play 60-second relay').click()
        expect(page.locator('#turn')).to_be_focused()
        choose(page, True, touch)
        choose(page, False, touch)
        expect(page.locator('#feedback')).to_contain_text('Streak reset')
        choose(page, True, touch)
        expect(page.locator('#score')).to_have_text('200')
        page.clock.fast_forward(30_100)
        expect(page.locator('#resume')).to_be_focused()
        expect(page.locator('#handoff-score')).to_have_text('Player one earned 200 points. Current streak: 1.')
        page.keyboard.press('1')
        page.clock.fast_forward(61_000)
        expect(page.locator('#time')).to_have_text('30s')
        expect(page.locator('#score')).to_have_text('200')
        page.get_by_role('button', name='Start player two').click()
        choose(page, True, touch)
        expect(page.locator('#score')).to_have_text('325')
        page.clock.fast_forward(30_100)
        expect(page.locator('#summary')).to_have_text('325 points · 3/4 correct')
        rows = page.locator('#breakdown li')
        expect(rows).to_have_count(2)
        for number, points, accuracy in [(1, 200, '2/3'), (2, 125, '1/1')]:
            row = rows.nth(number - 1)
            expect(row).to_contain_text(f'Player {number}')
            expect(row.locator('strong')).to_have_text(f'{points} points')
            expect(row).to_contain_text(f'{accuracy} correct')
        page.keyboard.press('1')
        expect(page.locator('#score')).to_have_text('325')
        page.get_by_role('button', name='Play again').click()
        expect(page.locator('#score')).to_have_text('0')
        page.clock.fast_forward(30_100)
        page.get_by_role('button', name='Start player two').click()
        page.clock.fast_forward(30_100)
        page.get_by_role('button', name='Change mode').click()
        expect(page.get_by_role('button', name='Play 60-second relay')).to_be_focused()
        page.get_by_role('button', name='Play 60-second solo').click()
        choose(page, True, touch)
        page.clock.fast_forward(60_100)
        expect(page.locator('#summary')).to_have_text('100 points · 1/1 correct')
        expect(page.locator('#breakdown')).to_be_hidden()
        assert page.evaluate('document.documentElement.scrollWidth === window.innerWidth')
        assert not errors, errors
        print(f'PASS {width}×{height}: onboarding, scoring, timeout, handoff, streak carryover, per-player score, replay, solo, keyboard focus, responsive width, no JS errors')
        page.close()
    browser.close()
