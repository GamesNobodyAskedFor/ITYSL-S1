"""Build the game and run Mesen controller routes, optionally for named stages only."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

tests = Path(__file__).resolve().parent
root = tests.parent
stages = ['turbo', 'cafe', 'mud', 'baby', 'gp', 'nachos', 'biker', 'hog', 'tug', 'wilson', 'pink', 'carol', 'hotdog']
cases = stages + ["gallery","records"]
selected = sys.argv[1:] or cases
if not set(selected).issubset(cases):
    sys.exit('Choose from ' + ', '.join(cases))
output = Path(tempfile.mkdtemp(prefix='season-one-', dir='/tmp'))
print('Screenshots and logs in', output, flush=True)
symbols = output / 'game.symfull'
subprocess.run([root / 'build-season-1'], check=True, env=dict(os.environ, ITYSL_SYMBOLS=str(symbols)))
labels = re.findall(r'^(007e[\da-f]+) tccs_game\.asm_(\w+)$', symbols.read_text(), re.M)
addresses = ', '.join(k+'=0x'+v for v,k in labels)
mesen = root / '.snes-tools/Mesen.app/Contents/MacOS/Mesen'
source = root / 'build/I Think You Should Leave - Season 1.sfc'


def run(case):
    stage, mode = case
    folder = output / (stage + '-' + mode)
    folder.mkdir()
    rom = folder / (output.name + '-' + folder.name + '.sfc')
    shutil.copyfile(source, rom)
    lua = folder / 'run.lua'
    if stage == "records":
        index = len(stages)
        parts = ("head","baby","records","tail")
    elif stage == "gallery":
        index = 6 if mode == "early" else len(stages)
        parts = ("head", "gallery")
    else:
        index = stages.index(stage)
        parts = ("head", stage, "tail")
    gallery_flag = "true" if stage == "gallery" else "false"
    records = "true" if stage == "records" else "false"
    lua.write_text(f"local records={records}\nlocal galleryTest={gallery_flag}\nlocal A={{{addresses}}}\nlocal dir='{folder}/'\n"
                   f"local mode='{mode}'\nlocal idx={index}\n" +
                   '\n'.join((tests / (part+'.lua')).read_text() for part in parts))
    with (folder / 'mesen.log').open('w') as log:
        result = subprocess.run([mesen, '--testRunner', '--timeout=150', '--doNotSaveSettings',
                                 '--Debug.ScriptWindow.AllowIoOsAccess=true', lua, rom],
                                stdout=log, stderr=subprocess.STDOUT)
    trace = folder / 'log.txt'
    passed = result.returncode == 0 and trace.exists() and trace.read_text().rstrip().endswith(' WIN')
    print(folder.name, 'PASS' if passed else 'FAIL', flush=True)
    return passed


with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(run, [(s,m) for s in selected for m in ('early','late')]))
sys.exit(0 if all(results) else 1)
