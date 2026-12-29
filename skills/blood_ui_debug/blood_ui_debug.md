# See and Use a Blood Window

A program made with Blood's `ui` toolkit is native: there is no page for a browser to open. The MCP server `blood_ui` gives you the same as a browser tool does, and needs no screen.

This is the live window. For unit tests that click, and for pictures and replayed scripts without a server, see /skill:blood_ui_testing.

For an `.hview` app in Hero Navigator use /skill:hero_navigator_debug, for a web page /skill:hero_browser.

## Are the tools there?

You need tools named `mcp__blood_ui__ui_...`. Claude Code may list them by name only: load them with ToolSearch (`blood_ui`) first. If they are nowhere:

```bash
make setup       # in any Blood repo with a window: builds the tools
make claude      # shows the command that gives them to Claude Code
```

**A session that is open already does not get them.** Start a new one, or use [greeter_test.py](./examples/greeter_test.py), which calls the same server from a script.

## Work like this

1. **Start** the program with `ui_start`: `command` with full paths, and a `window` name. Do not add `--debug`; the tool does. Give it a **copy** of a document: a test window saves over its file like any other.
2. **Read** with `ui_elements`. It is cheaper and more exact than a picture, and gives the labels to click on.
3. **Act** with `on: "label or id"` instead of x and y. An action answers when the result is drawn, so do not sleep. For something that comes later, use `ui_wait`.
4. **Look** with `ui_screenshot`, or `picture: true` on the action. Text tells you what is there, only the picture tells how it looks.
5. **Check** with `ui_check`, also after `ui_resize` to a small and a large window.
6. **Stop** with `ui_stop`, always. Otherwise it keeps running.

After a change in the code: stop, build, start again. A running window is the old program.

| Tool | What it does |
|---|---|
| `ui_start` `ui_stop` `ui_list` `ui_log` | run a program, and read what it wrote |
| `ui_screenshot` | the window, or one element or part. `save` writes a PNG |
| `ui_elements` | id, role, label, value, state and place; `find` for some |
| `ui_click` `ui_hover` `ui_drag` `ui_scroll` | by label or id, or by x and y |
| `ui_type` `ui_key` | text into what has the focus; keys such as `ctrl+s` |
| `ui_resize` `ui_check` `ui_wait` | another size, faults in the layout, wait for a text |

## When it does not work

| You see | Do this |
|---|---|
| `ran, but did not answer in 15 seconds` | the program does not know `--debug`: see below |
| `ended before it answered` | the message has its log. Often a wrong path |
| `is out of view: scroll first` | `ui_scroll` with `on` the list itself or an element that you do see in it, then click |
| typing does nothing | click the field first; `ui_elements` must say `focused` |
| the label is not found | `ui_elements` without `find`. What a program paints by itself is only there if it says so |
| `ui_check` reports something that looks right | it is a hint. Look at the picture, then decide |

## Make a program testable

**In most programs one word changes:** `ui.run` becomes `ui_debug.run`, with the same arguments. Nothing is different until the program is started with `--debug NAME`.

```bash
~/hero/code/blood_lib/scripts/new_window.sh ~/hero/code/my_app greeter    # a new repo, with a small program that works
cd ~/hero/code/my_app && make
```

**A repo with a window already:** take the libraries `rpcbin`, `command_line`, `ui_debug_api` and `ui_debug` from `blood_lib` (/skill:blood_lib), and change `main` as in [Inside a Program](./references/program.md).

Then the program can start its own window for tests, with the commands of every Blood program (/skill:blood_one_binary):

```bash
target/greeter --start --debug test_one      # under hero_proc, or in screen without it
target/greeter --list
target/greeter --stop --debug test_one
```

`ui_list` and the other tools find it.

How it works inside, a program with its own loop or its own painting, and what the machine needs: [Inside a Program](./references/program.md).

## Rules

1. **Never leave a window with `--debug` running.** Who can reach it can press every button. Only programs on this Hero can, with a session of hero_router.
2. **Say what you saw, not what should be there.** A window counts as tested when you looked at a picture of it.
3. **Name test windows `test_...`.**
4. **What you tested with the tools, keep as a script**, so the next change is tested too.
