# Embedded Metadata

**Works since 28 December 2026.** A Blood program carries its `services/<name>/`, in the same form as a Rust one: the same folder gives the same hash, and the same schemas give the same documents.

## Put it in a service

1. `server/package.blood`: name the C file that is generated.

   ```blood
   ffi: Ffi { symbols: ["hero_carried_*"], common: Link { c_sources: ["gen/carried.c"], include_dirs: ["gen"] } }
   ```

2. `main.blood`: read it once, and give it to the command line and to the server.

   ```blood
   let about = about(provide { Inside } { carried() })
   // command_line.About { .., carried }     for --meta
   // rpcbin.Server { .., carried }          for hero_router
   ```

3. The Makefile: nothing. `make gen` of the standard one sees the line in `package.blood`, and packs.

4. `.gitignore`: `gen/carried.*` stays out of Git, for it holds the commit. A repo that keeps the rest of `gen/` in Git names these files apart: `/server/gen/carried*`.

A repo with a Makefile or script of its own must pass `meta` on with all its arguments, **the commit too**. With `""` there the program never knows its commit; `blood_foundry` had that until 30 December 2026.

`<name> --meta` then shows the files. hero_router can call the service about a minute after it starts, without a checkout and without the build farm.

A service that runs under another name than its contract, such as blood_business with `services/hero_business`, needs nothing special: the documents do not hold the name.

## What goes in

From `services/<name>/`: `service.otoml`, `oschemas/`, `happs/`, `happs2/` and `flows/`. Not `docs/`, no hidden files. **A link inside those parts is an error**: copy the files.

`happs/` are the screens for Hero Navigator, `happs2/` those for the Blood Navigator, `hnav`. What they are, how `hnav` gets them and how to add one is the same for Rust and Blood: /skill:one_binary, *happs and happs2*. `blood_planner` is the example: `services/hero_planner/happs2/planner`.

| Part | Form |
|---|---|
| the list | `_manifest.tsv`, a line for each file, sorted: path, size, BLAKE3, `644`, with tabs between. Paths start with `services/<name>/` |
| the files | one `tar` (ustar, time 0, mode 644), the list first, packed with zstd |
| **the metadata hash** | BLAKE3 of the list. It does not depend on how zstd packed it |
| **the commit** | only when all in the repo was committed |
| the mark in the program | `\0HeroSvcMeta/1\r\n`, length of the commit in 1 byte, commit in 32, hash in 32, length of the files in 4 (low byte first), then the files |
| largest | 8 MB packed, 64 MB unpacked, 20,000 files |

The truth is `hero_lib/crates/rpc/src/meta.rs`.

## What the service answers

The question `META` (kind `0x26`) and one byte. The answer is a binary message like any other.

| Part | Answer |
|---|---|
| 0 | the hash |
| 1 | all methods: a JSON object of each domain to its OpenRPC document. **Only this content is JSON**, because the router and AI read OpenRPC. Calls are binary |
| 2 | the files, packed |

## How it is made

| Where | What |
|---|---|
| `rpcbin/meta.blood` in blood_lib | pack, unpack, the mark, `--meta`, the answers |
| `oschema docs` in blood_oschema | the OpenRPC documents, with `x-hero-intent` from `intent.otoml` |
| `oschema meta` | writes `gen/carried.*`: the bytes, a C file with `.incbin`, and `carried()` |

Blood 0.0.26 cannot read a file while it compiles, and C can. Bytes behind the finished program also work on Linux, but fall outside the signature on a Mac.

A wrong `intent.otoml` stops nothing: then no intents are used, and `make gen` prints a warning.

`make -C compatibility_test meta` in blood_oschema lets Rust read a Blood program and compare every document.
