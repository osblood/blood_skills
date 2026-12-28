# Compatible with Hero

State of 28 December 2026. **Look here before you promise something**, and change the line when it changes.

## The same as in Rust

| What | How it is known |
|---|---|
| method ids and packing | the ids of all methods were compared, and 150 calls gave the same answers |
| INFO, CALL, live streams on `rpc_bin.sock` | with the Rust client |
| sessions: hero_router says who calls | each call; the answer is kept 30 seconds |
| the SQLite file of stored types | each opens the file of the other |
| run by hero_proc, a clean stop, back after `kill -9` | `blood_planner/integration_test`, and the template |
| the standard commands and exit codes | the template |
| called as JSON through hero_router, on this Hero | the template, `blood_office` and `blood_foundry`. From another Hero it was not tried |

## Not yet

| What | Then |
|---|---|
| `lab build`, `lab service`, the build farm | use the Makefile and the program itself. `lab` starts cargo |
| `--info` as `HeroInfo` | hero_proc shows its build as *unanswerable*; it runs all the same |
| calls of more than 2 MB | Rust is going to 64 MB on a local socket |
| `ready` in INFO | always true: a service cannot say that it is still starting |
| rights by group | a named right in `@auth` works only for admins |
| `export`, `seed`, `apply`, `plan` | they answer *not made yet* |
| types from another service, `any`, a choice of types | `oschema` refuses them, with the line |
| a client that adapts to another version | an unknown method is an error |

## Called as JSON

hero_router turns JSON-RPC at `/local/<service>/api/<domain>/rpc` into binary calls. It needs the definitions, and asks the service for them with `META`: see *Embedded Metadata* in /skill:blood_one_binary. Two things in `hero_repo.toml` still count:

- `purpose = ["rpc"]`, `implementation = "other"`
- **`sockets = []`.** Do not declare `rpc_bin`: the router then looks for a service `<name>_rpc_bin`

`definitions_unknown` says that the service gives no definitions, or not those of the methods it has: run `make gen` and build again. A failed search is kept for a minute or two: wait, or you see the old answer.

On loopback the router answers only its own account over TCP; over its socket it works:

```bash
curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock \
  http://localhost/local/<service>/api/<domain>/rpc -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"note_list","params":{}}'
```
