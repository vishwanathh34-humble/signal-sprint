"""Run a deliberate display fault only in a disposable copy."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys, shutil
base = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as tmp:
    work = Path(tmp)
    (work/'tests').mkdir()
    html = (base/'index.html').read_text()
    original = 'points.textContent = player.score'
    assert html.count(original) == 1
    (work/'index.html').write_text(html.replace(original, 'points.textContent = state.players[1-index].score'))
    for name, path in [('Original', 'evidence/before.py.txt'), ('Revised','tests/browser_check.py')]:
        dest = work/'tests/browser_check.py'
        shutil.copy(base/path, dest)
        if name == "Original":
            dest.write_text(dest.read_text().replace("    a, b, c, d =", "    page.clock.fast_forward(400)\n    a, b, c, d ="))
        result = subprocess.run([sys.executable, str(dest)], capture_output=True, text=True)
        if name == 'Original':
            assert result.returncode == 0 and result.stdout.count('PASS') == 3, result.stderr
            print('Original test missed swapped points on all three layouts.')
        else:
            assert result.returncode != 0 and "expected to have text '200 points'" in result.stderr and 'Actual value: 125 points' in result.stderr, result.stderr
            print('Revised test detected the swap on the first layout (1440 x 900).')
            print(result.stderr.split('AssertionError: ')[-1].strip())
