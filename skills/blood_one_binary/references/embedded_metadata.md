# Embedded Metadata

**Not made for Blood yet.** This page says what it must be, so that it is made once and in one way.

## What it is

From `services/<name>/`: `service.otoml`, `oschemas/`, `happs/` and `flows/`. Not `docs/`, no hidden files, and a link inside those parts is an error. The link `oschema` stands beside them, so it does no harm.

| Part | Form |
|---|---|
| the list | `_manifest.tsv`, a line for each file, sorted: path, size, BLAKE3, `644`, with tabs between. Paths start with `services/<name>/` |
| the files | one `tar` (ustar, time 0, mode 644), the list first, packed with zstd |
| **the metadata hash** | BLAKE3 of the list. Always there |
| **the commit** | only when all in the repo was committed |
| the mark in the program | `\0HeroSvcMeta/1\r\n`, length of the commit in 1 byte, commit in 32, hash in 32, length of the files in 4 (low byte first), then the files |
| largest | 8 MB packed, 64 MB unpacked |

The truth is `hero_lib/crates/rpc/src/meta.rs`. The hash does not depend on how zstd packed it, so Blood's own zstd is good enough.

## Getting it into a Blood program

Rust does it with a macro. Blood 0.0.25 cannot read a file while it compiles: `@include_bytes` is inside the compiler only. Three ways:

| Way | Good | Bad |
|---|---|---|
| **put it behind the finished program** | no C, no large source; readers search the whole file for the mark, so they find it | after the build, one step more. `strip` would remove it |
| a generated source file with the bytes as text | plain Blood | readers do not find the mark; slow to compile |
| a C file with `.incbin` | in the program itself | C, so `allow_ffi` in every service |

**Advice: the first.** Tried on 28 December 2026: bytes behind the program of the template do not disturb it, and the mark is found. The program reads its own file, `/proc/self/exe`, once at the start.

## To make, in `blood_oschema`

1. `meta pack <services/name> <program>`: checks the folder, packs it, and puts it behind the program. Blood has what it needs: the package `tar`, `std.compress.zstd`, `std.hash.blake3`. **Compare it with Rust**: the same folder must give the same hash.
2. In `rpcbin`: read it at the start, put the hash in INFO, and answer `META` (see *Compatible with Hero* in /skill:blood_service).
3. `META` part `api` needs the OpenRPC document of each domain. `oschema` does not make those yet.
4. The Makefile calls it after `build` and `release`, and `--meta [dir]` shows or writes the files.

Until then: do not make a form of your own, and do not write a program that says it has metadata.
