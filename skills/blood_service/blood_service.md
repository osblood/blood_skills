# A Hero Service in Blood

**A caller cannot tell a Blood service from a Rust one.** It has the same oschemas, the same bytes on the socket, the same method ids and the same stored file. You write the methods; the rest is generated or shared.

Blood is pre-alpha, and all of this is research: no Hero runs on it.

| You want to | Read |
|---|---|
| write Blood | /skill:blood, and what we learned in /skill:blood_use |
| know what goes in `services/` and in the program, and the command line | /skill:blood_one_binary |
| build, test and run with `make` | /skill:blood_makefile |
| use or change a shared library | /skill:blood_lib |
| write the methods, store rows, call others, stream | [Writing the Service](./references/writing.md) |
| know what a caller can count on, and what is missing | [Compatible with Hero](./references/compatible.md) |
| see the smallest service, in one file | /skill:blood_oschema |
| write the schema | the Hero skills /skill:oschema and /skill:oschema_intent |

## Start

```bash
S=~/hero/code/blood_skills/skills/blood_service
$S/scripts/new_service.sh ~/hero/code/blood_notes blood_notes notes   # folder, service, Blood package
cd ~/hero/code/blood_notes
make build          # generates, then compiles
make run            # installs it and starts it under hero_proc
blood_notes add "hello" && blood_notes list
make test-integration
```

This is a whole service: one stored type, one method of its own, all standard commands. Files that are in the folder already are kept. Then replace the schema in `services/<name>/oschemas/` by yours, and let `make gen` say what to add.

It needs Blood 0.0.28 (/skill:blood_install), the checkouts `blood_oschema` and `blood_lib` beside it, and hero_proc and hero_router running.

## The repo

```text
<repo>/
├── hero_repo.toml, workspace.blood, package.lock, Makefile
├── services/<name>/           what goes in the program: see blood_one_binary
│   ├── service.otoml
│   ├── oschemas/<domain>/     the contract
│   └── oschema -> oschemas    a link: hero_router looks there today
├── server/                    the one Blood package with a `main`
│   ├── main.blood             yours: the wiring, and its own commands
│   ├── <domain>_live.blood    yours: the methods
│   ├── <domain>_rules.blood   yours: what a row must obey
│   ├── gen/                   made by `oschema`, not in Git
│   └── stamp.blood            made by make: the commit, not in Git
├── lib.mk                     where the shared libraries come from: always the newest of the branch
├── lib/{rpcbin,store,command_line}   brought from ../blood_lib by make, not in Git
└── integration_test/run.sh
```

## Rules

1. **The contract comes first.** For a service that exists in Rust, copy its `services/<name>/` and change nothing in it. The Rust repo stays the source.
2. **One program for the service.** Server and command line are the same file; there is no `_server` or `_client` beside it. A window is a second program, `<name>_ui`: /skill:blood_one_binary.
3. **Never edit `gen/` or `lib/`.** Change the schema, or the library in `blood_lib` (/skill:blood_lib).
4. **Only `rpc_bin.sock`.** No HTTP and no JSON in the service: hero_router does that.
5. **Another name, another service.** The name is part of each method id. A Blood service beside a running Rust one has its own name, its own data folder, and is called by that name.
6. **If two services would have the same line, it belongs in `blood_lib`.**
7. **Write the version of Blood in `workspace.blood`,** and move to a new one on purpose.
8. **Never open the file of a running Rust service.** Test on a copy, with a service that has `test_` in its name.

## An existing Rust service in Blood

1. Copy the contract, under its own name, and set `CONTRACT = <name>` in `repo.mk` (/skill:blood_makefile): `rsync -a --delete ~/hero/code/<rust_repo>/services/<name>/ services/<name>/`, and commit that by itself.
2. `target/bin/oschema ids services/<name>/oschemas <name>` in `blood_oschema` gives each method id. They must be those of Rust.
3. `make gen`, then write the methods. What is not written answers *not made yet*, so you can go domain by domain.
4. Let one list of calls run against both, and compare the answers line by line. See `blood_business/compatibility_test`: one Python file for each domain, the same calls to both through hero_router, and a call that both refuse for its form counts as a mistake in the list. Or `blood_planner/compatibility_test`, with a client in Blood.
5. For stored rows: let Rust open a file that Blood wrote, and the reverse.

Examples to read: `blood_planner/server` (14 domains, most stored), `blood_business/server` (13 domains, stored, with a ledger and demo data in the program), `blood_foundry/server` (own storage), `blood_office/ui` (a window and a service in one program). Live streams: see [Writing the Service](./references/writing.md).

## Check your work

- [ ] `make check` and `make test-integration` are good
- [ ] a wrong command gives exit code 2, and `--status` of a stopped service 3
- [ ] a stopped service leaves no `rpc_bin.sock`
- [ ] a call as JSON through hero_router gives the same answer
- [ ] with a Rust twin: the same method ids and the same answers
- [ ] the test service and its data are gone: `<name> --delete`, then its folder in `~/hero/var`
