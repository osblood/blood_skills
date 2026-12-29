# One Binary, in Blood

**A Hero service is one program with everything in it: the server, the command line, the schemas, the screens (happs) and the flows.** That holds for Blood as for Rust. The model is /skill:one_binary, and its specification the book `docs/hero_rpc_update_specs` in home_lhumina_code. This skill says how it is done in Blood.

| You want to | Read |
|---|---|
| the standard commands, and how they are made | [The Command Line](./references/command_line.md) |
| what is packed, and how to put it in your service | [Embedded Metadata](./references/embedded_metadata.md) |
| start a service with all of this | /skill:blood_service |

## What works today

State of 28 December 2026. Update a line when it changes.

| Part | Rust | Blood |
|---|---|---|
| one program, `--server` runs the server | nearly all repos | the template. `blood_office` too. `blood_planner` and `blood_business` too. `blood_foundry` too, with its client still a program of its own |
| `--start`, `--stop`, `--list`, `--status`, `--logs`, `--delete`, `--health` | **not built**: use `lab service` | **works**, with the library `command_line` |
| `--debug`: tests and agents see and use the window | not built | **works**, for programs with a window: /skill:blood_ui_debug |
| calls and live streams on `rpc_bin.sock` | works | works |
| the commit in the program | `lab build` | works, from the Makefile |
| metadata in the program, `META`, `--meta` | works | **works**: `blood_planner`, `blood_business`, `blood_publisher`, `blood_office`, `blood_foundry` and the template |
| the router asks the service what it can do | works | works |

## The folder that goes in

```text
services/<name>/
├── service.otoml        name, title, what it needs
├── oschemas/<domain>/   what can be called: *.oschema, intent.otoml
├── happs/<happ>/        the screens: happ.otoml, views/, widgets/, assets/
├── happs2/<happ>/       the screens for the Blood Navigator (hnav), in the same form
├── flows/<flow>/        the flows: flow.otoml, <flow>.hflow
├── oschema              a link to oschemas, only for the router of today. Not packed
└── docs/                not packed
```

It is the same folder as in Rust, with the same files. **Nothing in it is written in Blood**: a happ is hview and a flow is hflow, and both call the service without knowing its language. So a contract with its happs is copied from the Rust repo as it is.

In `service.otoml`: `[[programs]]` has `dir = "server"`, and `[run]` has `args = ["--server"]`.

## Rules

1. **One program per service.** A client for people is a command of the service: `blood_notes list`. Test programs may be apart; they are not installed.
2. **Without arguments it shows its help.** It never starts a server by accident.
3. **All metadata is in `services/<name>/`, and only there.** One folder is one happ or one flow; the folders are the list.
4. **Paths are relative to `services/<name>/`:** `flows/<flow>`, or `<service>/flows/<flow>`. No absolute path, no `../`.
5. **No secrets in that folder.** Everybody who may call the service can read it.
6. **The commit only when all is committed.** Else it is empty, and never the commit below it.
7. **The standard commands open no database and make no file.**
8. **Nothing old is kept working.** Remove the old way when the new one is there.

## Bring an older Blood repo to it

- [ ] one package has a `main`; the commands of the client program are own commands of the service
- [ ] the library `command_line` comes from `blood_lib` (/skill:blood_lib), and `main` calls `command_line.standard(..)` first. A copied `command_line.blood` is gone
- [ ] hero_proc runs `<name> --server`, registered by the program itself
- [ ] name and data folder are no arguments any more. A test that needs another name gets a build of its own, or a variable that only the test sets
- [ ] the Makefile is the standard one, with the rest in `repo.mk` (/skill:blood_makefile)
- [ ] `hero_repo.toml` has one `[[services.binaries]]`, with `server_args = ["--server"]`
