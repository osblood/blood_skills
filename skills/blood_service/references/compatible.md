# Compatible with Hero

State of 28 December 2026. **Look here before you promise something**, and change the line when it changes.

## The same as in Rust

| What | How it is known |
|---|---|
| method ids and packing | the ids of all methods were compared, and 150 calls gave the same answers |
| INFO, CALL, live streams on `rpc_bin.sock` | with the Rust client |
| sessions: hero_router says who calls | each call; the answer is kept 30 seconds |
| the SQLite file of stored types | each opens the file of the other |
| run by hero_proc, a clean stop, back after `kill -9` | `blood_oschema/integration_test`, and the template |
| the standard commands and exit codes | the template |
| called as JSON through hero_router, on this Hero | the template, `blood_office` and `blood_foundry`. From another Hero it was not tried |

## Not yet

| What | Then |
|---|---|
| **the field `meta` in INFO, and the question `META`** | see below. **This breaks every Blood service when the router is updated** |
| metadata in the program | see /skill:blood_one_binary |
| `lab build`, `lab service`, the build farm | use the Makefile and the program itself. `lab` starts cargo |
| `--info` as `HeroInfo` | hero_proc shows its build as *unanswerable*; it runs all the same |
| calls of more than 2 MB | Rust is going to 64 MB on a local socket |
| `ready` in INFO | always true: a service cannot say that it is still starting |
| rights by group | a named right in `@auth` works only for admins |
| `export`, `seed`, `apply`, `plan` | they answer *not made yet* |
| types from another service, `any`, a choice of types | `oschema` refuses them, with the line |
| a client that adapts to another version | an unknown method is an error |

## INFO gets a field

In hero_lib (28 December, not committed) `ServiceInfo` has a new field that must be there: `meta`, between `methods` and `ready`. A router with that code cannot read the INFO of a Blood service, and the reverse.

To do **once, in `rpcbin` of `blood_lib`**, on the day the new hero_router is installed:

1. `proto.blood`: `pub meta: Bin` in `ServiceInfo`, after `methods`. Empty when there is no metadata.
2. `proto.blood`: `KIND_META = 0x26`, with one byte behind it: 1 is `api`, 2 is `files`.
3. `server.blood`: answer it before a session is asked, as INFO.
4. Push `blood_lib`, then `make check` and `make push` in every Blood repo.

Look first what is in `hero_lib/crates/rpc/src/proto.rs`: that is the truth.

## Called as JSON

hero_router turns JSON-RPC at `/local/<service>/api/<domain>/rpc` into binary calls. It needs the definitions, and finds them by the commit at the build farm, or in the checkouts under `~/hero/code`. For that:

- the repo is in `~/hero/code`, and **the name in `hero_repo.toml` is the name of the service**
- `[[services]]` has `path = "services/<name>"`, and there is a link `services/<name>/oschema` to `oschemas`
- `purpose = ["rpc"]`, `implementation = "other"`
- a service that serves the contract of a Rust one under its own name has a folder `services/<name>` with links to those oschemas: see `blood_foundry/services/blood_foundry`. **Only until metadata is embedded:** packing refuses a link, so then it has to be a copy
- **`sockets = []`.** Do not declare `rpc_bin`: the router then looks for a service `<name>_rpc_bin`
- the schemas in the checkout are those of the running program

`definitions_unknown` says that one of these is wrong. A failed search is kept for two minutes: wait, or you see the old answer. With `META` all of this goes away.

On loopback the router answers only its own account over TCP; over its socket it works:

```bash
curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock \
  http://localhost/local/<service>/api/<domain>/rpc -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"note_list","params":{}}'
```
