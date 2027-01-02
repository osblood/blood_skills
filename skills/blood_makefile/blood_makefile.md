# Building a Blood repo: `hlab make`

**`hlab.toml` says what is in a repo, and `hlab` knows how it is built.** There are no rules in a repo any more: `Makefile` is the same few lines everywhere and hands each word on, so `make build` and `hlab make build` are one and the same. The Rust repos have the same words (/skill:one_binary_makefile), with `lab` and cargo behind them.

```bash
hlab make                      # what there is to do in this repo
hlab make check                # what must be good before a push
hlab make release --dry-run    # the commands, without running them
```

A new service gets both files by itself (/skill:blood_service). In a repo that is there: write `hlab.toml`, then `cp ../blood_lib/scripts/thin.mk Makefile`.

## What it can do

| You want | Word |
|---|---|
| does it work | `test`. `test PACKAGE`, or `-k TEXT` for some |
| the programs, quickly built; or as they go to others | `build`, `release`. Only windows: `windows`; only for a browser: `web` |
| installed and running | `install`, `run`; `start` `stop` `restart` `status` `info` `logs` |
| good before a push | `check` = `gen` `gen-check` `lint` `test` and types |
| against what runs here; beside Rust; all | `test-integration`, `test-compat`, `test-all` |
| the tests of a window; each scene as a picture | `test-windows`, `pictures` |
| the books in `docs/` | `docs-check`, `docs-build` |
| what is missing on this machine | `setup`, `setup-check` |
| another branch of the shared libraries | `make build LIB_BRANCH=<name>`: /skill:blood_lib. Nothing is pinned |
| commit and push | `make push M='why'`. It commits **everything** in the checkout: look at `git status` first. It stops when `blood_lib` is not pushed |

`build`, `test`, `lint`, `release` and `check` bring `lib/` and `gen/` up to date first.

## `hlab.toml`

```toml
# blood_cad: the service and its window.

[[program]]
name = "hcad"
dir = "server"

[[program]]
name = "hcad_ui"
dir = "ui"
kind = "window"

[[pictures]]
program = "hcad_ui"
scenes = ["empty", "part"]

[[task]]
name = "contract"
line = "Copy the contract again from ../hero_cad. Commit it by itself"
run = [["rsync", "-a", "--delete", "../hero_cad/services/hero_cad/", "services/hero_cad/"]]
```

| Key of a `[[program]]` | What it says |
|---|---|
| `name`, `dir` | the program in `target/`, and the folder of its package |
| `kind` | `server` (default), `window`, `web`, `tool` (a program without a contract), `schemas` (only `gen/`, no program) |
| `contract` | the folder in `services/`. Only when there is more than one |
| `root` | the package with `main`, when it is another than the one in `dir` and is not found by itself |
| `only`, `install`, `late` | `"linux"` or `"macos"`; `false` leaves it out of `install`; a window that also starts without the window libraries |

On top of the file, before the first `[`: `lint = "errors"`, `guard = true`, `oschema = "scripts/x.sh"` and `after_gen = [["scripts/x.sh"]]`. `[env]` has names and values for every step. All keys: page *Daily workflows* in the manual of `blood_lab`.

**What only this repo does is a `[[task]]`.** `run` is a list of programs with their arguments, and no shell. Needs it a shell, then it is a file in `scripts/`. `after` names what has to be done first. A task named `test-integration`, `test-compat` or `test-windows` takes the place of the usual one.

## Rules

1. **Never change the `Makefile` of a repo.** It is `blood_lib/scripts/thin.mk`, the same everywhere.
2. **Two repos need the same step? Then it belongs in hlab** (`blood_lab/packages/build`), not in two files `scripts/`.
3. **The commit goes in only when all is committed.** It is in `<dir>/stamp.blood`, which is not in Git. Neither is `gen/carried.*`.
4. **No secrets, addresses or machine names,** and no task that deletes data.

## Which hlab builds

`blood_lib/scripts/hlab.sh` finds it: `HLAB`, then `~/hero/bin/hlab`, then the newest of the farm, kept in `~/.cache/hlab`. So a machine with nothing on it, as a builder of the farm, can build a repo too.

`blood_lab` (hlab itself), `blood_lib` and `blood_oschema` have a full Makefile and no `hlab.toml`: when hlab does not work, those still can be built. `blood_foundry` and `blood_office` have one of their own.

## Check all repos

```bash
cd ~/hero/code; for f in blood_*/hlab.toml; do d=${f%/*}; cmp -s blood_lib/scripts/thin.mk $d/Makefile && echo "ok      $d" || echo "differs $d"; done
```
