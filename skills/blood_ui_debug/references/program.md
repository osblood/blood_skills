# Inside a Program

## What goes in the repo

| Folder | What it is |
|---|---|
| `vendor/rpcbin` | binary RPC, a copy from `blood_office`, which has it from `blood_oschema` |
| `vendor/command_line` | the words `--start`, `--stop`, `--list`, `--debug` and the others, a copy of the same kind |
| `vendor/ui_debug/api` | the calls, without `ui` |
| `vendor/ui_debug/window` | the package `ui_debug`: what your program uses |
| `build_window.sh` | builds with the libraries in `~/.local/blood-ui` |

Never change the copies: change `blood_office`, and run `add_window.sh` again. It writes the copies anew and keeps your own files.

## The package

```blood
Package {
    name: "greeter"
    entry: "greeter.main"
    ffi: .Some { value: Ffi { symbols: [] } }
    deps: [
        Dep { name: "ui", source: .Blood, allow_ffi: true, allow_callbacks: ["blood_ui_live_relayout_cb"] }
        Dep { name: "command_line", source: .Path { path: "../vendor/command_line" } }
        Dep { name: "ui_debug", source: .Path { path: "../vendor/ui_debug/window" } }
    ]
}
```

Keep each `Dep` on one line: `build_window.sh` changes those lines in its own copy. All four folders in `vendor` are members in `workspace.blood`. Run `blood pkg lock` after a change.

```blood
pub fn main() -> u8 {
    provide { std.sys.Host, ui.WindowHost, std.tasks.PoolTasks } {
        if command_line.standard(command_line.About { name: "greeter", version: "0.1.0", line: "Greets who is named", serves: false, window: true }, std.os.args()) is .Some(code) { return code }
        ui_debug.run("Greeter", 360.0, 420.0, State {}, draw, on)
    }
}
```

`std.tasks.PoolTasks` is needed: the calls come in on a task of their own.

## A loop of your own

The office has one; read `ui/debug.blood` and `ui/main.blood` in `blood_office`. In short:

1. `command_line.debug_of(args, usual)` reads `--debug NAME` and `--visible`, and `ui_debug.surface(..)` says what kind of window to open.
2. Take the signals first, **then open the window**, then fork the server. The window starts threads, and a thread from before the signals ends the whole program on SIGTERM, so its socket stays behind.
3. After drawing, call `probe.turn(asks, answers, mut sh, mut w, own)`.
4. Is `probe.copy` set, then draw on that instead: it is the picture of a window on a screen, which cannot be read back.

`own` is what your program painted by itself. Nobody can see it as an element unless you say so: `ui_debug.element(id, role, label, rect)`. Give what a test wants to click or read: tools, pages, lines, the caret.

## The options

| | |
|---|---|
| `--debug NAME` | a window in memory. Its socket is `$PATH_SOCKETS/local/ui_NAME/rpc_bin.sock` |
| `--debug NAME --visible` | a window on the screen, which tests can use too |
| neither | no socket, and no way in |

Input goes the way of the system's own, through the loop of the program. So a test meets what a person meets.

## What the machine needs

- Blood 0.0.25 (/skill:blood_install), and its source in `~/hero/code/blood`, with the tag `v0.0.25`.
- hero_router, running: it says who may use the window. hero_proc too, else windows run in screen.
- `~/.local/blood-ui`: Clang 19, wgpu-native 29, a graphics card in software, the UI libraries and fonts. **It was put together by hand on one machine, and there is no installer yet.** What is in it is in `docs/blood_office_manual/03_build_and_test.md` of `blood_office`. With the libraries in the system, plain `blood build` should do; that was not tried.

Tested on Linux only.

## How fast

With the graphics card in software, on 28 December 2026: start 1.2 s, a picture 19 ms, a key 39 ms in the office.
