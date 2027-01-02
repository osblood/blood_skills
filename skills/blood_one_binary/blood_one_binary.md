# One Binary, in Blood

**A Hero service is one program with everything in it: the server, the command line, the schemas, the screens (happs) and the flows.** That holds for Blood as for Rust. The model is /skill:one_binary, and its specification the book `docs/hero_rpc_update_specs` in home_lhumina_code. This skill says how it is done in Blood.

| You want to | Read |
|---|---|
| the standard commands, and how they are made | [The Command Line](./references/command_line.md) |
| what is packed, and how to put it in your service | [Embedded Metadata](./references/embedded_metadata.md) |
| start a service with all of this | /skill:blood_service |

## What works today

State of 30 December 2026. Update a line when it changes.

| Part | Rust | Blood |
|---|---|---|
| one program, `--server` runs the server | nearly all repos | all services, and the template. The window is a program of its own: see below. Only `blood_office` still has both in one |
| `--start`, `--stop`, `--list`, `--status`, `--logs`, `--delete`, `--health` | works in `serve_service!`, on the libraries of 28 December 2026 or later, but without `--list` | **works**, with the library `command_line` |
| `--debug`: tests and agents see and use the window | not built | **works**, for programs with a window: /skill:blood_ui_debug |
| calls and live streams on `rpc_bin.sock` | works | works |
| the commit in the program | `lab build` | works, from the Makefile. See it with `<name> --version` |
| metadata in the program, `META`, `--meta` | works | **works**, in all services and the template |
| the router asks the service what it can do | works | works |

## The folder that goes in

```text
services/<name>/
├── service.otoml        name, title, what it needs
├── oschemas/<domain>/   what can be called: *.oschema, intent.otoml
├── happs2/<happ>/       the screens, which hnav draws: happ.otoml, views/, widgets/, assets/
├── flows/<flow>/        the flows: flow.otoml, <flow>.hflow
├── oschema              a link to oschemas, only for the router of today. Not packed
└── docs/                not packed
```

It is the same folder as in Rust, with the same files. **Nothing in it is written in Blood**: a happ is hview and a flow is hflow, and both call the service without knowing its language. So a contract with its happs is copied from the Rust repo as it is.

In `service.otoml`: `[[programs]]` has `dir = "server"`, and `[run]` has `args = ["--server"]`.

## Two programs per service: `<svc>` and `<svc>_ui`

**Here Blood differs from Rust**, where the screens are only happs and there is one program (/skill:one_binary). A Blood service with a window has exactly **two installed programs**, and each has its own folder. One without a window, such as `hpub`, has only the first. So do `hlab`, `hfoundry`, `hplanner`, `hbiz` and `hcode`: their screens are happs, which `hnav` draws. The two programs:

| Program | Folder | What it is |
|---|---|---|
| `<svc>` (e.g. `hoffice`) | `server/` | the command line and the server: `--server`, `--start`, `--stop`, `--status`, `--logs`, `--list`, `--health`, and the commands for people (`hoffice list`). **No window code, and no UI package in its dependencies.** |
| `<svc>_ui` (e.g. `hoffice_ui`) | `ui/` | the user interface only. It never starts a server. It calls `<svc>` over RPC, and when the service is needed but not running it shows a clear error that says how to start it (`hoffice --start`). |

Rules for the two:

- `server/` and `ui/` are two packages with their own `package.blood`. `server/` must not depend on `ui`, `ui_debug`, `hero.theme`, `md`, `syntax` or any other package that links macOS or Linux GUI libraries. Check with `otool -L` (macOS) or `ldd` (Linux): the `<svc>` binary links `libSystem` and nothing from a window stack.
- `ui/` depends on `server/` only for its typed clients (the generated `*Api.Remote(peer)` types), never on the server's `run_main`.
- The UI shows a window and talks to the service. It does not start, stop or change the service. If it cannot reach the service it says so and stops with an error, it does not fall back to anything.
- Both are built by the same Makefile and installed in `~/hero/bin` together. Names: the program is named after the folder's package (`hoffice`, `hoffice_ui`).

## Rules

1. **Two programs per service** (above). A client for people is a command of `<svc>`: `hoffice list`, not a third program. Test programs may be apart; they are not installed.
2. **Without arguments it shows its help.** It never starts a server by accident.
3. **All metadata is in `services/<name>/`, and only there.** One folder is one happ or one flow; the folders are the list.
4. **Paths are relative to `services/<name>/`:** `flows/<flow>`, or `<service>/flows/<flow>`. No absolute path, no `../`.
5. **No secrets in that folder.** Everybody who may call the service can read it.
6. **The commit only when all is committed.** Else it is empty, and never the commit below it.
7. **The standard commands open no database and make no file.**
8. **Nothing old is kept working.** Remove the old way when the new one is there.

## Bring an older Blood repo to it

- [ ] split into `server/` (the `<svc>` program: server and command line) and `ui/` (the `<svc>_ui` window), with no window code in `server/`; check with `otool -L` / `ldd`
- [ ] the commands of a client program are commands of `<svc>`; the client program is gone
- [ ] the library `command_line` comes from `blood_lib` (/skill:blood_lib), and `main` calls `command_line.standard(..)` first. A copied `command_line.blood` is gone
- [ ] hero_proc runs `<name> --server`, registered by the program itself
- [ ] name and data folder are no arguments any more. A test that needs another name gets a build of its own, or a variable that only the test sets
- [ ] `hlab.toml` names the programs, and the Makefile is the standard one (/skill:blood_makefile)
- [ ] `gen/carried.*` and `stamp.blood` are not in Git, and `<name> --version` shows the commit after a clean build
- [ ] `hero_repo.toml` has one `[[services.binaries]]`, with `server_args = ["--server"]`
