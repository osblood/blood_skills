# The Standard Makefile, for Blood

**It is the same file in every Blood repo, and its targets have the names of the Rust one.** So `make build`, `make test` and `make run` do what you expect, in any Hero repo. The Rust one (/skill:one_binary_makefile) builds with `lab` and cargo, which cannot build Blood.

The file: [Makefile](./resources/Makefile).

```bash
cp ~/hero/code/blood_skills/skills/blood_makefile/resources/Makefile ~/hero/code/<repo>/Makefile
cp ~/hero/code/blood_lib/scripts/lib.mk ~/hero/code/<repo>/lib.mk
cd ~/hero/code/<repo> && make && make -n build test run
```

A new service gets it by itself (/skill:blood_service).

## What it can do

| Group | Targets |
|---|---|
| Build | `libs` `gen` `build` `release` `install` |
| Check and test | `libs-check` `gen-check` `lint` `check` `test` `test-integration` `test-compat` `test-all` |
| Run | `run` `run-fg` `start` `stop` `restart` `status` `logs` `info` |
| Repo | `libs-pushed` `push` |

| You want | Command |
|---|---|
| does it compile, and does it work | `make test` |
| the program, quickly built | `make build` |
| the program installed and running | `make run` |
| what must be good before a push | `make check` |
| another branch of the shared libraries | `make build LIB_BRANCH=<name>`: /skill:blood_lib. Nothing is pinned: it is always the newest of the branch |

`make build`, `test`, `lint`, `release` and `check` run `make libs` and `make gen` first, so `lib/` is always what `../blood_lib` has, and `gen/` belongs to the schemas.

## What differs from Rust

| Rust | Blood |
|---|---|
| `lab build`, on the farm if wanted | `blood build`, on this machine. No `WHERE`, `PLATFORMS` or `download`. The farm builds a Blood repo too, by calling this Makefile (`make build`), for Linux x86_64 |
| `lab service` starts and stops | the program does it itself: `<name> --start` |
| `fmt` | none |
| `build-ui` | none: the screens are happs |
| tests in `crates/<name>_tests/` | `*_tests.blood` beside the code, `integration_test/run.sh`, `compatibility_test/run.sh` |

`make push` uses `lab repo push`, as everywhere. It commits **everything** in the checkout: look at `git status` first. It stops when `blood_lib` is not pushed.

## `repo.mk`: what is special here

Optional. Settings and extra targets, never a standard target again.

```make
# blood_router: the contract of hero_router, and another folder for its tests
NAME     = hrouter
CONTRACT = hero_router
INTEGRATION_CMD = $(MAKE) --no-print-directory -C integration_tests

##@ blood_router
.PHONY: contract
contract: ## Copy the contract again from ../hero_router. Commit it by itself
	@rsync -a --delete ../hero_router/services/hero_router/ services/hero_router/
```

| Setting | Default |
|---|---|
| `NAME` | the first folder in `services/`. Set it when that is a contract of a Rust service |
| `DIR`, `PKG` | `server`, and the name in its `package.blood` |
| `ROOT` | `$(PKG)`. Set when the binary entry package (`$(ROOT).main`) is separate from `$(PKG)` (for example `blood_lab`: `PKG = lab`, `ROOT = lab_bin`) |
| `CONTRACT` | `NAME`. The folder in `services/`, when that has the name of the Rust service: `blood_planner` has `CONTRACT = hero_planner` |
| `SCHEMAS` | `services/<CONTRACT>/oschemas` |
| `BUILD_CMD`, `RELEASE_CMD` | `blood build` of `$(ROOT).main` into `target/$(NAME)`. Set both when the one program has the window in it, as `blood_videoconf` does: `build_window.py`, see below. The build machines call `make release`, so a target of your own beside it is not enough |
| `INTEGRATION_CMD`, `COMPAT_CMD` | the two `run.sh` above, when they are there |

Window binaries in `repo.mk` (the `ui` / `app` targets) must call `$(BLOOD_LIB)/scripts/build_window.py <pkg>.main target/<bin>` instead of `$(BLOOD) build` directly so builds work identically on macOS and Linux.

## Rules

1. **Never change the `Makefile` in a repo.** Change it here, raise its version, and copy it to all repos.
2. **The commit goes in only when all is committed.** `make` writes it in `<DIR>/stamp.blood`, and that file is not in Git. Neither is `gen/carried.*`, which has the commit inside: **a file in Git cannot hold its own commit**. When it is tracked, each build changes it, and the next one finds something that is not committed.
3. **A target has a `##` text,** or `make` does not show it.
4. **No secrets, addresses or machine names,** and no target that deletes data.

## Check all repos

```bash
S=~/hero/code/blood_skills/skills/blood_makefile/resources/Makefile
for d in ~/hero/code/blood_*/services; do r=$(dirname $d); cmp -s $S $r/Makefile && echo "ok      $r" || echo "differs $r"; done
```

Of 30 December 2026: `blood_foundry` and `blood_office` have a Makefile of their own with the same target names, and `blood_oschema` makes no service.
