# The Shared Libraries of Blood

**All shared Blood code is in one repo, `blood_lib`, and lies once on a machine: `~/hero/code/blood_lib`, beside your repo.** Your Makefile names it by a relative path, `../blood_lib`, and `make` brings what you use into `lib/`.

Blood itself takes no package from outside the repo: not `../blood_lib/lib/rpcbin` in `members`, not as a `.Path`, and not through a link. So `lib/` in your repo is a mirror: not in git, read-only, and made again at each `make`. That takes 0.1 second.

| In your repo | What it is | In git |
|---|---|---|
| `lib.mk` | the targets below; the same file in every repo, from `blood_lib/scripts/` | yes |
| `lib.rev` | the commit of `blood_lib` this repo was pushed with; `make` writes it | yes |
| `lib/` | the mirror | **no** |

Which libraries there are: `ls ~/hero/code/blood_lib/lib`, and the comment at the top of each `package.blood`. The manual, `~/hero/code/blood_lib/docs/blood_lib_manual/`, says how to use each of them: the command line, RPC and store, a window, web pages.

## Use a library

1. Name it in `members` of `workspace.blood`, with the libraries that it needs itself: `"lib/rpcbin", "lib/store"`. Only what is named there is brought in. Do not write `"lib/*"`.
2. Name it in `deps` of your `package.blood`: `Dep { name: "rpcbin" }`.
3. `make libs`, then `blood pkg lock`, then `make check`.

| You want | Command |
|---|---|
| is Blood here, in the right version, with the tools? Install what is missing | `make setup`; `make setup-check` only looks. Every build looks too |
| the newest `blood_lib` | `make libs-update` |
| `blood_lib` as it lies there, on any branch, with changes that are not committed | `make libs`, or any other target |
| `blood_lib` first put on a branch by `lab`, and up to date | `make build LIB_BRANCH=development` |
| and that branch made, when the Forge does not have it | `... LIB_FORCE=1` |
| exactly what this repo was pushed with | `make build LIB_REV=pinned` |
| another commit | `make build LIB_REV=<commit>` |
| what is in `lib/` now | `cat lib/.from` |
| is that what `blood_lib` has committed? | `make libs-check` |

`LIB_BRANCH` changes the one checkout that all repos on this machine use, and `lab` pushes what is committed on the branch it leaves. Use it only when you were asked for a branch.

## Change a library

**Change it in `~/hero/code/blood_lib/lib/<name>`, never in `lib/` of your repo:** the next `make` writes over that.

1. Edit it there. `make test` in your repo uses the change at once, without a commit.
2. Run the tests of `blood_lib` too: other programs use the same code.
3. **Push `blood_lib` first, then your repo.** `make push` writes `lib.rev`, and refuses when `blood_lib` has changes that are not committed or not pushed.

Other sessions work in the same checkout. Look at `git -C ../blood_lib status` before you start: what somebody else has not finished is in your build too. `LIB_REV=pinned` leaves it out.

## Add a library

Code that two programs need belongs in `blood_lib`. Code of one program stays there.

1. Make `blood_lib/lib/<name>/package.blood`, with one line on top that says what it is for. Its workspace takes `lib/*`, so nothing else has to know it.
2. A library that needs another one names it with a path: `Dep { name: "rpcbin", source: .Path { path: "../rpcbin" } }`.
3. No `main` in it, and no `provide { std.sys.Host }`: a library asks with `needs`.
4. Put `<name>_tests.blood` beside the code, and say in a `README.md` how to use it when that is not clear from the declarations.

## Move a repo from `vendor/`

1. Look whether `vendor/` holds changes that `blood_lib` does not have: `diff -r vendor/rpcbin ../blood_lib/lib/rpcbin`. Bring those to `blood_lib` first.
2. `git rm -r vendor`, and take `vendor/` out of scripts and `.Path` lines.
3. In `workspace.blood`: `vendor/rpcbin` becomes `lib/rpcbin`, and so on.
4. Copy `lib.mk` and add `/lib/` to `.gitignore`:
   `cp ../blood_lib/scripts/lib.mk lib.mk && printf '\n/lib/\n' >> .gitignore`
5. The Makefile: take the standard one (/skill:blood_makefile). A Makefile of its own gets `include lib.mk` **after its first target**, and `libs` before every target that calls `blood`.
6. `make libs && blood pkg lock && make check`, the integration tests, and `make push M='...'`.

A repo that has its own `lib/` in git moves that folder first: `make libs` stops when it finds files there that are not from `blood_lib`.

## What goes wrong

| It says | Do this |
|---|---|
| `this repo is for Blood  and blood_lib is for 0.0.25` | `workspace.blood` does not say its version: add `toolchain: "0.0.25"` |
| `member ... is not inside the checkout`, `is a symbolic link` | you named `../blood_lib` in `workspace.blood`; write `lib/<name>` |
| a package `rpcbin` is not found, in a new checkout | you called `blood` before `make libs` |
| `blood_lib has no lib/<name>` | another branch lies there, or the name is wrong: `git -C ../blood_lib branch --show-current` |
| permission denied in `lib/` | you are changing the mirror; change `blood_lib` |
| `blood_lib has changes that are not committed` at a push | push `blood_lib` first. Are they not yours? Ask that session |
