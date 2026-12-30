# Compatible with Hero

State of 30 December 2026. **Look here before you promise something**, and change the line when it changes.

## The same as in Rust

| What | How it is known |
|---|---|
| method ids and packing | the ids of all methods were compared, and 150 calls gave the same answers |
| INFO, CALL, live streams on `rpc_bin.sock` | with the Rust client |
| sessions: hero_router says who calls | each call; the answer is kept 30 seconds |
| the SQLite file of stored types | each opens the file of the other |
| run by hero_proc, a clean stop, back after `kill -9` | `blood_planner/integration_test`, and the template |
| the standard commands and exit codes | the template |
| called as JSON through hero_router, on this Hero | the template, `blood_office`, `blood_foundry` and `blood_planner`. From another Hero it was not tried |
| a call of up to 64 MB on a socket of this Hero; 2 MB from elsewhere | the same limits in both |
| INFO, and the metadata with `META` | eight running services answered both. The OpenRPC documents are those of Rust, word for word |
| `export`, `seed`, `apply`, `plan` | the same text in the files as from Rust. Translations in a file are not stored |

## Not yet

| What | Then |
|---|---|
| `lab build`, `lab service` | use the Makefile and the program itself, or `hlab build` and `hlab service` (/skill:blood_apps). `lab build` refuses a Blood repo. The build farm does build one, for Linux x86_64 |
| `--info` as `HeroInfo` | hero_proc shows its build as *unanswerable*; it runs all the same |
| `ready` in INFO | always true: a service cannot say that it is still starting |
| rights by group | a named right in `@auth` works only for admins |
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
