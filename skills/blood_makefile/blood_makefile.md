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
| Repo | `libs-pin` `push` |

| You want | Command |
|---|---|
| does it compile, and does it work | `make test` |
| the program, quickly built | `make build` |
| the program installed and running | `make run` |
| what must be good before a push | `make check` |
| another branch or commit of the shared libraries | `make build LIB_BRANCH=<name>`, or `LIB_REV=<commit>`: /skill:blood_lib |

`make build`, `test`, `lint`, `release` and `check` run `make libs` and `make gen` first, so `lib/` is always what `../blood_lib` has, and `gen/` belongs to the schemas.

## What differs from Rust

| Rust | Blood |
|---|---|
| `lab build`, on the farm if wanted | `blood build`, on this machine only. No `WHERE`, `PLATFORMS` or `download` |
| `lab service` starts and stops | the program does it itself: `<name> --start` |
| `fmt` | none |
| `build-ui` | none: the screens are happs |
| tests in `crates/<name>_tests/` | `*_tests.blood` beside the code, `integration_test/run.sh`, `compatibility_test/run.sh` |

`make push` uses `lab repo push`, as everywhere. It commits **everything** in the checkout: look at `git status` first. It also writes `lib.rev`, and stops when `blood_lib` is not pushed.

## `repo.mk`: what is special here

Optional. Settings and extra targets, never a standard target again.

```make
# blood_foundry: another folder for its tests
INTEGRATION_CMD = integration_tests/server/run.sh
COMPAT_CMD      = integration_tests/compatibility/run.sh

##@ blood_foundry
.PHONY: test-compat-big
test-compat-big: ## With very large files (slow)
	integration_tests/compatibility/run.sh big
```

| Setting | Default |
|---|---|
| `NAME` | the first folder in `services/`. Set it when that is a contract of a Rust service |
| `DIR`, `PKG` | `server`, and the name in its `package.blood` |
| `ROOT` | `$(PKG)`. Set when the binary entry package (`$(ROOT).main`) is separate from `$(PKG)` (for example `blood_lab`: `PKG = lab`, `ROOT = lab_bin`) |
| `CONTRACT` | `NAME`. The folder in `services/`, when that has the name of the Rust service: `blood_planner` has `CONTRACT = hero_planner` |
| `SCHEMAS` | `services/<CONTRACT>/oschemas` |
| `INTEGRATION_CMD`, `COMPAT_CMD` | the two `run.sh` above, when they are there |

Window binaries in `repo.mk` (the `ui` / `app` targets) must call `$(BLOOD_LIB)/scripts/build_window.py <pkg>.main target/<bin>` instead of `$(BLOOD) build` directly so builds work identically on macOS and Linux.

## Rules

1. **Never change the `Makefile` in a repo.** Change it here, raise its version, and copy it to all repos.
2. **The commit goes in only when all is committed.** `make` writes it in `<DIR>/stamp.blood`, and that file is not in Git.
3. **A target has a `##` text,** or `make` does not show it.
4. **No secrets, addresses or machine names,** and no target that deletes data.

## Check all repos

```bash
S=~/hero/code/blood_skills/skills/blood_makefile/resources/Makefile
for d in ~/hero/code/blood_*/services; do r=$(dirname $d); cmp -s $S $r/Makefile && echo "ok      $r" || echo "differs $r"; done
```
