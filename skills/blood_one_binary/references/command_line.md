# The Command Line

The words and exit codes are those of every Hero program, so people and `lab` need to know only one set.

| Command | Does |
|---|---|
| none, `--help` | the help |
| `--server` | runs the server in the foreground. Only hero_proc and `make run-fg` use it |
| `--register` | tells hero_proc how to run it, starts nothing |
| `--start [WORDS]` | registers, starts, and waits until it answers. Other words go to the program |
| `--stop` | stops, and waits until it is gone. Good as well when it did not run |
| `--restart` | both, so a new program file is used |
| `--status` | does it run, and where |
| `--list` | all that runs of this program: the service, and its windows for tests |
| `--logs [-n 200] [-f]` | the last lines, or follow |
| `--delete` | stops it and takes it out of hero_proc. Data and program stay |
| `--health` | asks the running service |
| `--version`, `--info` | name, version, commit |
| `--meta` | which schemas, happs, happs2 and flows are in the program, as JSON. Without any it says so, and gives 1 |
| `--screen` | with `--start`: in screen, also when hero_proc answers |
| `--debug [NAME] [--visible]` | only when the program has a window: tests and agents can see and use it. Goes with `--start`, `--stop`, `--restart`, `--status`, `--logs`, `--delete`, or alone. See /skill:blood_ui_debug |

`--status`, `--list`, `--health`, `--version` and `--info` take `--json`.

Exit codes: `0` good, `1` failed, `2` wrong command, `3` for `--status` when it does not run.

## In Rust and in Blood

In Rust they are in `serve_service!`. Blood has a library: **`lib/command_line` in `blood_lib`** (/skill:blood_lib). Change it there, never in a repo. `main` is then:

```blood
pub fn main() -> u8 {
    provide { std.os.Libc, std.sys.Host, std.tasks.PoolTasks } {
        let args = std.os.args()
        // First the standard commands: none of them opens the rows or makes a file.
        let about = about(provide { Inside } { carried() })
        if command_line.standard(about, args) is .Some(code) { return code }
        if args == ["--server"] { provide { std.sys.Signals.Live } { serve(about) } } else { call(args) }
    }
}
```

`about(..)` gives a `command_line.About`: name, version, one line, commit, the help of its own words, and what the program carries ([Embedded Metadata](./embedded_metadata.md)). `window: true` allows `--debug`, and `serves: false` is for a window without a server.

`std.os.args()[0]` is the first argument, not the name of the program.

## Your own commands

A command of the service is a word, a standard one starts with `--`. Write it in `own` in `main.blood`, with a line in `OWN` for the help. It calls the running server over `rpc_bin.sock`, with a session of the router. It does not open the rows.

## How it talks to hero_proc

Through the program `hero_proc`: `service add`, `service add-job`, `start`, `stop`, `remove`. The job is `exec '<path of this program>' --server`, and the path is read from `/proc/self/exe`. So `~/hero/bin/x --start` runs `~/hero/bin/x`.

Rust will do this with one call on `rpc_bin.sock` of hero_proc, `service_quick_submit`. Blood can do that too when the contract of hero_proc is generated for it; the words stay the same.

- **Its name in hero_proc is the name of the program file**: `hboard`, not `hboard_server` and not `blood_whiteboard`. The socket has the name of the service. An entry with the name of the service is from before; `--start`, `--restart`, `--stop` and `--delete` take it away.
- hero_proc restarts it after a failure, not after a clean stop.
- **When hero_proc does not answer, the program goes in `screen`**, and `--status` says so. It is then not started again after a failure or a reboot. `screen -r blood.NAME` shows it, its log is `$PATH_VAR/command_line/NAME.log`. `--start --screen` does this in any case.
- A program in screen stays there until `--restart`, also when hero_proc is back.
- Do not write pid files, or `screen` or `nohup` scripts of your own: the library does it.
- To start another program than your own, use `command_line.start_and_wait`, `find`, `stop` and `remove`.
