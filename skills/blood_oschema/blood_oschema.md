# A Service in Blood from an OSchema

You write the schema and the methods. `oschema` makes the types and the declarations, the library `rpcbin` does the packing, the sessions and the socket.

**A whole service that works is in [examples/notes](./examples/notes/notes/main.blood).** `make test` in `blood_skills` builds it by these steps and calls it. A large one is `blood_foundry/server`.

This is the smallest one, with its data in memory. For a real service, with stored rows, the standard commands and a repo around it, start from the template in /skill:blood_service.

It speaks **binary RPC only** (`rpc_bin.sock`). hero_router turns JSON calls into it.

## Steps

Build the generator once: `make generator` in `~/hero/code/blood_oschema`. Then, in your repo:

```bash
G=~/hero/code/blood_oschema/target/bin/oschema
# 1. the library, as a copy: a dependency must lie inside the workspace
#    (blood_foundry/vendor/update.sh does this, and `check` tells when it is old)
O=~/hero/code/blood_oschema; at=rpcbin; git -C $O cat-file -e HEAD:lib/rpcbin 2>/dev/null && at=lib/rpcbin
mkdir -p vendor/rpcbin && git -C $O archive HEAD:$at | tar -x -C vendor/rpcbin
# 2. the declarations:  <oschemas> <service> <folder> <package>
$G gen services/notes/oschemas notes notes notes
# 3. package.blood and workspace.blood: see the example. Then
blood pkg lock && blood --all-errors check
```

`<service>` is the name in the method ids. For a service that Rust has too, take the Rust name, or its clients get other ids.

| File | Who writes it |
|---|---|
| `gen/*_api.blood`, `gen/all-domains.blood` | `oschema`, each time. Never change them |
| `<domain>_live.blood` | `oschema` once, with methods that answer "not written yet". From then on it is yours |
| `main.blood`, `package.blood` | you |

## The schema

Its language is in /skill:oschema. Easy to get wrong: a type is `Note = { ... }` with the `=`, and every error after `error:` must be a type too.

## The methods

A layer holds them. What it `needs` is what it may touch.

```blood
pub layer NotesApi.Memory(all: std.sync.Mutex<Vec<Note>>): NotesApi needs { rpcbin.Caller } {
    fn note_add(text: str) -> Note fails { rpcbin.Fault } {
        rpcbin.Caller.who().require_admin()?
        ...
    }
}
```

- **Every method asks first who calls**: `rpcbin.Caller.who()` has `box` (this Hero), `admin`, and `user_key`. The router has checked them. A new method that forgets this is open to all who have a session.
- `fail rpcbin.declared(0, "why", .None)` is the first error of `error: A | B`, code -32000; `1` is the second.
- A layer takes a lock only as a `view` parameter. So `main` makes it, and another function provides the layer.

## Start and stop

`rpcbin.serve_until_told(server, bus, watch)` listens until SIGTERM and removes its socket. `watch` comes from `rpcbin.stop_signals()`: call that before the first `fork`, see /skill:blood_use.

The socket is `rpcbin.socket_of(NAME)`: `~/hero/var/sockets/local/NAME/rpc_bin.sock`. Do not use another place. Beside a Rust service, take another name.

Under hero_proc the program registers and starts itself, with `NAME --start`: see /skill:blood_one_binary.

## Call a service

The same declarations are the client:

```blood
let opened = provide { rpcbin.Sessions.Remote(rpcbin.router()) } { rpcbin.Sessions.session_open_local(rpcbin.LocalSession { service: NAME })? }
let peer = rpcbin.Peer { service: NAME, path: rpcbin.socket_of(NAME), session: opened.rpc_session.bytes }
provide { notes.notes.NotesApi.Remote(peer) } { notes.notes.NotesApi.note_add("hello")? }
```

Code that `needs { NotesApi }` does not know whether it is a client or the service itself. That is how methods are tested without a socket.

## When the schema changes

Run `gen` again, then `blood --all-errors check`: it names each method that no longer fits. `$G check ...` with the same arguments fails when `gen/` is old. Put that in the checks of the repo.

More: `~/hero/code/blood_oschema/docs/blood_oschema_manual/`.
