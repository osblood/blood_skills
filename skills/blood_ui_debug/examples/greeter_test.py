#!/usr/bin/env python3
"""Tests a window without Claude, through the same MCP server. Copy it, and change `use`.

    greeter_test.py PROGRAM        the small program that blood_lib/scripts/new_window.sh makes
"""
import os, sys

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui


def use(ui):
    ui("ui_click", on="Your name")
    ui("ui_type", text="Ann")
    ui("ui_click", on="Greet")
    assert "Hello Ann" in ui("ui_elements", find="hello")
    ui("ui_scroll", on="Item 3", dy=400)
    ui("ui_click", on="Item 20")
    ui("ui_wait", find="Item 20 is picked", seconds=2)
    assert "no faults" in ui("ui_check"), ui("ui_check")
    assert ui.picture("ui_screenshot").startswith(b"\x89PNG")


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    with Ui() as ui:
        print(ui("ui_start", window="test_greeter_skill", command=[os.path.abspath(sys.argv[1])]))
        try: use(ui)
        finally: ui("ui_stop", window="test_greeter_skill")
    print("ok: the window works")
