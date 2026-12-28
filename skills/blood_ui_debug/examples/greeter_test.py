#!/usr/bin/env python3
"""Tests a window without Claude, through the same MCP server. Copy it, and change `use`.

    greeter_test.py PROGRAM        the small program that add_window.sh makes
"""
import base64, json, os, subprocess, sys

SERVER = os.environ.get("BLOOD_UI_MCP") or os.path.expanduser("~/hero/code/blood_office/target/blood-ui-mcp")


class Ui:
    def __init__(self):
        self.p = subprocess.Popen([SERVER], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.n = 0
        self.ask("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "test", "version": "1"})
        self.send(method="notifications/initialized")

    def send(self, **m):
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", **m}) + "\n")
        self.p.stdin.flush()

    def ask(self, method, **params):
        self.n += 1
        self.send(id=self.n, method=method, params=params)
        for line in self.p.stdout:
            r = json.loads(line)
            if r.get("id") == self.n:
                if "error" in r: raise RuntimeError(r["error"])
                return r["result"]
        raise RuntimeError("the server ended")

    def __call__(self, tool, **args):
        """Gives the text of the answer, or the bytes of a PNG for a picture."""
        r = self.ask("tools/call", name=tool, arguments=args)
        text = "\n".join(c["text"] for c in r["content"] if c["type"] == "text")
        if r.get("isError"): raise RuntimeError(text)
        pictures = [base64.b64decode(c["data"]) for c in r["content"] if c["type"] == "image"]
        return pictures[0] if pictures else text


def use(ui):
    ui("ui_click", on="Your name")
    ui("ui_type", text="Ann")
    ui("ui_click", on="Greet")
    assert "Hello Ann" in ui("ui_elements", find="hello")
    ui("ui_scroll", on="Item 3", dy=400)
    ui("ui_click", on="Item 20")
    ui("ui_wait", find="Item 20 is picked", seconds=2)
    assert "no faults" in ui("ui_check"), ui("ui_check")
    assert ui("ui_screenshot").startswith(b"\x89PNG")


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    ui = Ui()
    print(ui("ui_start", window="test_greeter_skill", command=[os.path.abspath(sys.argv[1])]))
    try: use(ui)
    finally: ui("ui_stop", window="test_greeter_skill")
    print("ok: the window works")
