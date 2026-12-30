# Writing the Service

## What is generated

`make gen` runs `oschema gen <oschemas> <service> <folder> <package>`.

| File | Written |
|---|---|
| `gen/<domain>_api.blood` | each time: types, methods, their ids, the client |
| `gen/<domain>_rows.blood` | each time: how the stored types are kept and found |
| `gen/all-domains.blood` | each time: `rpc_dispatch` and `rpc_methods` |
| `<domain>_live.blood`, `<domain>_rules.blood` | once, when not there. Then it is yours |

A type with `[rootobject]` has all its methods (`_set`, `_get`, `_delete`, `_list`, `_find`, `_page`, ...) without a line of yours. You write only what stands in a `service` block.

## A method

```blood
pub layer NotesApi.Live: NotesApi needs { sql.Db, store.Place, std.sys.Clock } {
    fn note_pin(note_sid: str) -> Note fails { rpcbin.Fault } {
        let n = store.get<Note>(note_sid)?
        n.pinned = true
        store.put(n)?
    }
}
```

| Call | Does |
|---|---|
| `store.get<T>(sid)?`, `store.find<T>(sid)?` | the row, or the error *not found*; the row, or nothing |
| `store.set(x)?`, `store.put(x)?` | writes; gives the sid, or the row as stored |
| `store.delete<T>(sid)?` | whether it was there |
| `store.refused(text)` | the error *invalid params* |
| `rpcbin.Caller.who()` | who asks. The router was asked already |
| `rpcbin.Caller.who().require_admin()?` | stops anybody else |
| `rpcbin.declared(0, ..)` | the first error of `error: A \| B` in the schema |

- **`needs` says what a method may touch.** Without `sql.Db` in it, it cannot reach the store.
- **A call that writes is one transaction.** When it fails halfway, nothing is kept.
- `@auth` of the schema is checked before your method runs, stricter than in Rust.

## Rows in and out of a folder

Each domain with stored types also has `export`, `seed`, `apply` and `plan`: one OTOML file for each row. They come by themselves.

| | Does |
|---|---|
| `export(dir)` | writes all rows there. Only for a caller of this Hero itself |
| `seed(dir)` | adds what is there; a wrong file is left out |
| `apply(dir)` | makes the rows what the folder says, **and removes what is not in it** when its `MANIFEST.toml` says it is a snapshot |
| `plan(dir)` | only counts what `apply` would change |

They read and write files, so `App` and `answer` in `main.blood` need `std.sys.Fs` and `std.sys.Stdio`. A service from before 30 December 2026 stops compiling at `cannot provide layer ...Rows.Stored`: add these two to both.

## The rules of a row

They hold for each write, also the generated `_set`:

```blood
impl store.Rules for Note {
    fn before(mut x: Self) fails { rpcbin.Fault } {
        x.text = std.text.trim(x.text)
        if x.text.len() > 1000 { fail store.refused("text: at most 1000 bytes") }
    }
}
```

## A new domain

After `make gen`, three places in `main.blood`: `<pkg>.<domain>.<Domain>Rows.Stored` and `<pkg>.<domain>.<Domain>Api.Live` in `answer`, and `<pkg>.<domain>.open_rows()?` in `serve`. Forget a layer and the compiler names it. **Forget `open_rows` and nothing warns you.** A domain without stored types has no `Rows`, and one without own methods no `Api`.

## Call another service

The declarations of a service are also its client. Take a session at the router, and name the layer `Remote`:

```blood
let peer = command_line.connect("hero_planner")?
defer { command_line.disconnect(peer) ?? () }
provide { planner.todo.TodoApi.Remote(peer) } { planner.todo.TodoApi.todo_complete(sid)? }
```

Generate that client from the oschemas of the other service. Own commands work the same way: they call the running server and never open its rows.

## A live stream

A method with `@sse` gives a topic; who has news publishes on it.

```blood
fn log_stream_job(job_sid: str) -> rpcbin.Follow { rpcbin.Follow { topic: "lines/$job_sid" } }
// elsewhere
rpcbin.Live.publish("lines/$job_sid", "log.line", json)
```

In the `Handler`, `follow` then calls the generated dispatch in place of `rpcbin.no_stream()?`. Examples: `changes_watch` in `blood_business/server/business_live.blood`, with one topic; `blood_reflex/server/logging_live.blood`, with a topic for each caller. `rpcbin.is_followed(bus.state, topic)` says whether anybody listens now.

## When the schema changes

| Change | What happens |
|---|---|
| a new method | `make gen` prints the lines to paste. Until then it does not compile |
| other params or result | the compiler points at your method. An old caller gets *unknown method* |
| `@index` on a field | the index is made again at the next start |
| a new field | old rows are read, with that field empty |
| a field goes or gets another name | **its value is gone at the next write of that row** |
| a field gets another type | **old rows may not be readable.** Move the data first |

## Traps

- **`rpcbin.stop_signals()` before the first `fork`.** Else a stop breaks the program off, and it leaves its socket.
- `std.sys.Host` can only be provided in `main` or a `test`. A helper asks with `needs`.
- `sid` of a stored type is an `Option<str>`: write `n.sid ?? ""`.
- `provide` and `scope` in one function can pass `blood check` and fail in `blood build`. Use two functions.
- A folder with a `package.blood` is a package. No extra files in `gen/`: `oschema check` refuses them.
- A new package in `package.blood` needs `blood pkg lock`; commit `package.lock`.
- `blood` itself does not bring in `lib/`: after a change in `blood_lib`, call `make`, not `blood`.
