# Test a Blood User Interface

**There are three ways, and a window of ours has all three.** Start with the first: it is the fastest, and shows most mistakes.

| | Harness | Capture | Live |
|---|---|---|---|
| What it is | a unit test that clicks and reads | the program draws a picture and ends | the real program, used from outside |
| Finds | wrong behaviour, missing labels, keys that do nothing | how it looks, in every state and theme; motion | the service, loading, real data, layout faults |
| Needs | nothing: no window, no files | a graphics card | hero_router, hero_proc, `blood-ui-mcp` |
| Takes | milliseconds | about a second | seconds |
| Runs with | `blood test` | `target/x --scene ... --snap x.png` | `ui_...` tools, or a Python script |

All three are in one small program: [main.blood](./examples/counter/app/main.blood), [main_tests.blood](./examples/counter/app/main_tests.blood), [click.json](./examples/counter/click.json) and [counter_test.py](./examples/counter_test.py). `make test-ui` in blood_skills builds and runs it.

The namespace is `poraui.*` here. Repos on the older one write `hero.*`: `hero.scene.Harness`, `hero.capture.command`. The rest is the same.

## 1. Harness: behaviour

```blood
test "a click counts, and the screen says so" {
    let h = poraui.scene.Harness.open<Model, Msg>(scene("empty"), 360.0, 240.0, false)   // width, height, dark
    h.redraw()                                  // always once before the first click
    assert h.click("root/more")                 // false when it is not there
    h.redraw()
    assert h.model.count == 1                   // what the program knows
    assert h.speak("root/count").contains("1")  // what a person is told
}
```

| Call | For |
|---|---|
| `click(path)`, `key(.Tab)`, `input(event)` | use it, by the same way as real input |
| `speak(path)`, `flags(path)`, `find(path)` | its spoken text, its state, its place |
| `redraw()` | draw again, at the same time |
| `frame(ns)`, `settle(limit)` | let time pass; let a movement finish. `settle` gives false when it does not end |
| `model` | the state itself |

**A path is the keys from the outside in, with `/` between: `root/shell/nav_rail/nav_books`.** A row of a list is its number from 0: `items/#1`. So give everything a fixed key.

Check the model **and** `speak`: a model can be right while the screen says nothing.

## 2. Capture: how it looks

A program names its scenes, and gives the state for each: `poraui.capture.command(title, size, ["empty", "full"]) { o => scene(o.scene) }`. Make a scene for every state that is hard to reach by hand: empty, full, an error, a dialog that is open.

```bash
x --list-scenes
x --scene full --theme dark --size 900x700 --scale 2 --snap target/snaps/full_dark.png
x --scene empty --frames 60 --script click.json --strip target/snaps/click.png
x --scene empty --frames 60 --script click.json --trace target/t.json --trace-pixels
```

| Option | What you get |
|---|---|
| `--snap F.png` | the last frame |
| `--strip F.png` | four pictures side by side, at 0, 25, 50 and 100%. **The best one to look at for an agent** |
| `--out DIR` | every frame as PNG |
| `--video F.mp4` | a film; only this needs FFmpeg |
| `--trace F.json` | per frame: time, nodes, focus, allocations. With `--trace-pixels` a hash of the picture |
| `--theme light\|dark`, `--accent`, `--size WxH`, `--scale 1\|2` | how it is drawn |
| `--motion full\|reduced\|instant` | how much moves |
| `--fps 60\|120`, `--frames N`, `--redraw` | how long, and every frame drawn again |

A script has events in order, with the time in seconds:

```json
{ "events": [
  { "t": 0.1, "type": "tap", "key": "root/more", "hold": 0.06 },
  { "t": 0.5, "type": "key", "name": "Tab" },
  { "t": 0.6, "type": "type", "text": "Ann" }
] }
```

- `type` is `tap`, `move`, `down`, `up`, `scroll` (with `dx`, `dy`), `focus`, `activate`, `key`, `type` or `cancel`.
- `key` is the path of a control; `x` and `y` are then counted from its middle. Without `key` they are from the corner of the window.
- `name` is `Tab`, `Enter`, `Escape`, `ArrowDown` and so on, or one character, with `shift`, `ctrl` or `cmd` as `true`.

**The clock is not the real one, so the same script gives the same pixels each time** on the same machine. That makes a test: compare the hashes of two traces, as the example does. Do not keep hashes in Git: another graphics card or font gives others. A scene that shows live data, such as the state of a service, is not the same each time either.

When something is wrong it ends with 2 and says why.

## 3. Live: the real program

`--debug NAME` opens the window in memory, with a socket on which it can be used. The tools, and how to make a program ready for it: /skill:blood_ui_debug. Use it for what the other two cannot see: the service behind it, waiting, reconnecting, `ui_check` at several sizes.

Keep it as a script, as in `counter_test.py`:

```python
with Ui() as ui:
    ui("ui_start", window="test_mine", command=[program])
    try:
        ui("ui_click", on="More")
        ui("ui_wait", find="Count: 1", seconds=2)      # never sleep
        assert "no faults" in ui("ui_check")
    finally: ui("ui_stop", window="test_mine")
```

Larger ones to learn from, in `blood_navigator/examples/test`: `tour_test.py` opens every page and looks for faults, `walk_test.py` walks over them, `use_test.py` does the work of a person, `apps_test.py` fills in forms and reads books, and `screen.py` is what they share.

**A happ (`happs2/`) is checked first without a window**: `hnav --check FOLDER...` says `file:line what` for each component, property, event or slot that does not exist. It cannot see a value of the wrong kind or a press that does nothing: only looking and pressing finds those.

## One program with all three

`main` looks at its arguments: a scene or a picture goes to `capture`, all else to `ui_debug.run`. Both take the same `Model`, `draw` and `on`. See [main.blood](./examples/counter/app/main.blood).

In `package.blood`, `poraui.scene` needs no rights. `poraui.capture` needs `allow_ffi: true, caps: [.Env, .Fs, .Process, .Stdio]`. The libraries come with `make libs`: /skill:blood_lib.

## When a test fails

| You see | Do this |
|---|---|
| `click` gives false | `redraw()` first. Else the path is wrong: look with `ui_elements`, or try the parts from the front with `find` |
| `No presented control at ...` | the same, in a script. It may come only after the click before it: a later `t` |
| `Script events must be ordered and fit inside the recording` | more `--frames`: 60 at 60 fps is one second, and `t` + `hold` must fit in it |
| `--frames requires an output option` | add `--snap`, `--strip` or `--trace`. `--script` needs one too |
| `Unknown scene` | `--list-scenes` |
| the picture is right, the click does nothing | something lies over it. `ui_check` names overlaps |
| the harness is good, the live window is not | the service or the time: `ui_log`, then `ui_wait` in place of a direct check |
| `settle` gives false | something moves for ever, such as a loading sign. Use `frame(ns)` |
| two traces differ | the scene uses the real time, chance or live data. Give these to the model |

## 4-Stage Effect-Driven UI/UX Killer Flow

For any screen that talks to an external process, network endpoint, or backend service, combine Blood's typed effects (`service` / `layer`) with the three test layers above. Live reference implementation: `blood_navigator` (`app/openrouter.blood`, `app/model.blood`, `app/app_tests.blood`, `Makefile` `ui-qa`).

### Stage 1: Typed Effect Boundary (`Live` vs `Preview` / `Fault`)

Put every external I/O call behind a `service` with a production `.Live` layer and deterministic in-memory `.Preview` / `.Fault` layers covering success, long stress payloads, auth errors, and timeouts:

```blood
@derive(Copy, Eq)
pub enum ProviderScenario { Connected, Auth401, Timeout30s, LongReply }

pub shareable service ProviderIo {
    fn test_connection(cfg: Config) -> Answer
    fn send_prompt(cfg: Config, prompt: str) -> Answer
}

pub layer ProviderIo.Live: ProviderIo needs { std.sys.Process } {
    fn test_connection(cfg: Config) -> Answer { run_live_test(cfg) }
    fn send_prompt(cfg: Config, prompt: str) -> Answer { run_live_prompt(cfg, prompt) }
}

pub layer ProviderIo.Preview(sc: ProviderScenario): ProviderIo {
    fn test_connection(cfg: Config) -> Answer { preview_test(sc, cfg) }
    fn send_prompt(cfg: Config, prompt: str) -> Answer { preview_prompt(sc, cfg, prompt) }
}
```

### Stage 2: 4-State x Theme x Size Harness Matrix

Drive the real `Model`, `draw`, and `on` in `hero.scene.Harness` across:
- **4 UX states:** `empty` (unconfigured), `loading` (busy/spinner), `populated` / stress (`connected` + `long_reply`), and `error` (`401`, `timeout_30s`)
- **2 themes:** `light` (`dark = false`) and `dark` (`dark = true`)
- **2+ viewport sizes:** narrow (e.g. `900x700`) and desktop (`1280x820`)

Assert BOTH `model` state AND `speak(path)` accessibility text, layout bounds via `find(path)`, keyboard navigation (`Ctrl+K`, `Escape`, `Tab`), and `settle(30)` on non-spinning states (`frame(ns)` while spinners run), swapping `provide { ProviderIo.Preview(...) }` and `provide { ProviderIo.Fault(...) }` with zero network or disk calls.

### Stage 3: Headless Capture Strips + Vision UX Review

Register a named scene for every UX state (`--list-scenes`), render `light` and `dark` PNGs plus `--frames N --strip` contact sheets into `target/snaps/`, verify every PNG is valid and non-empty (`make ui-qa`), and inspect the rendered PNGs/strips (manually or via a vision model) against this checklist:
1. **Contrast:** labels, muted hints, status chips, and error/success badges remain legible in both `light` and `dark`.
2. **Clipping:** long replies, error messages, and narrow-viewport cards wrap cleanly without truncated text.
3. **Overlap:** buttons, spinners, badges, and overlays never collide.
4. **Alignment:** card headers, inputs, and action rows align across columns and themes.
5. **Empty and error clarity:** empty state shows clear next action; error state explains failure without leaking secrets.

### Stage 4: Live `--debug` `ui_check` Smoke Gate

Start the built binary under `--debug test_<name>` with `blood-ui-mcp`, drive the real window (`ui_click`, `ui_type`, `ui_wait`), resize across target viewports, and assert `"no faults" in ui("ui_check")` before landing.

## Rules

1. **Every main workflow has a harness test:** the click, the key and the text.
2. **After a change that can be seen, look at a picture,** in light and dark, small and large. A test that passes does not say that it looks good.
3. **Every new state gets a scene.**
4. **See a new test fail once.** Break the code, run it, put it back.
5. **Pictures go in `target/snaps/`,** not in Git and not in `/tmp`.
6. **A live test cleans up:** its window has a name with `test_`, and is stopped in `finally`.

The source of the capture part is [Headless gallery](https://porabuild.com/poraui/docs/getting-started/headless) of PoraUI. Whether a person can work with it well is another question: /skill:hero_ui_usability.
