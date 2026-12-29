#!/usr/bin/env python3
"""Tests the built counter: pictures without a window, and the live window through the MCP server blood_ui.

    counter_test.py PROGRAM SCRIPT FOLDER        FOLDER: where the pictures go, such as target/snaps
"""
import json, os, subprocess, sys

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui, pixels

WINDOW = "test_counter_skill"


def capture(program, *args): return subprocess.run([program, *args], capture_output=True, text=True, timeout=60)


def pictures(program, script, out):
    names = capture(program, "--list-scenes").stdout.split()
    assert names == ["empty", "full"], names
    for name in names:
        file = f"{out}/{name}.png"
        r = capture(program, "--scene", name, "--scale", "2", "--snap", file)
        assert r.returncode == 0, r.stderr
        wide, high, rows = pixels(open(file, "rb").read())
        assert (wide, high) == (720, 480), (wide, high)
        assert len({p for row in rows for p in row}) > 5, f"{file} is empty"
    assert open(f"{out}/empty.png", "rb").read() != open(f"{out}/full.png", "rb").read()

    # The same script twice gives the same pixels in every frame, and the script changes what is seen.
    seen = []
    for n in (1, 2):
        r = capture(program, "--scene", "empty", "--frames", "60", "--script", script, "--trace", f"{out}/trace{n}.json", "--trace-pixels", "--strip", f"{out}/strip.png")
        assert r.returncode == 0, r.stderr
        seen.append([f["rgba_digest"] for f in json.load(open(f"{out}/trace{n}.json"))])
    assert seen[0] == seen[1] and seen[0][0] != seen[0][-1]

    r = capture(program, "--scene", "nothing", "--snap", f"{out}/nothing.png")
    assert r.returncode == 2 and "Unknown scene" in r.stderr, r


def live(program):
    with Ui() as ui:
        ui("ui_start", window=WINDOW, command=[program])
        try:
            ui("ui_click", on="More")
            ui("ui_wait", find="Count: 1", seconds=2)
            for w, h in ((360, 240), (900, 600)):
                ui("ui_resize", width=w, height=h)
                assert "no faults" in ui("ui_check"), ui("ui_check")
            assert ui.picture("ui_screenshot").startswith(b"\x89PNG")
        finally: ui("ui_stop", window=WINDOW)


if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    program, script, out = map(os.path.abspath, sys.argv[1:])
    os.makedirs(out, exist_ok=True)
    pictures(program, script, out)
    live(program)
    print("ok: the pictures and the live window")
