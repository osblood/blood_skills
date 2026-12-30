# The Shared Libraries of Blood

**All shared Blood code is in one repo, `blood_lib`, and lies once on a machine: `~/hero/code/blood_lib`, beside your repo.** Your Makefile names it by a relative path, `../blood_lib`, and `make` brings what you use into `lib/`.

Blood itself takes no package from outside the repo: not `../blood_lib/lib/rpcbin` in `members`, not as a `.Path`, and not through a link. So what comes from `blood_lib` into your `lib/` is a mirror: not in git, read-only, and made again at each `make`. That takes 0.1 second. Libraries of the repo itself are in `lib/` too, beside them: see *Libraries of your own repo*.

| In your repo | What it is | In git |
|---|---|---|
| `lib.mk` | the targets below; the same file in every repo, from `blood_lib/scripts/` | yes |
| `lib/<name>`, shared | the mirror | **no** |
| `lib/<name>`, named in `lib.own` | a library of this repo | yes |
| `lib.own` | the names of those, one on a line. Only when there are any | yes |

**Nothing is pinned.** Every build takes the newest `blood_lib` of the branch, and the branch is the level of quality: a repo on `development`, `integration` or `main` gets that same branch of `blood_lib`, also when the checkout there is on another one. Never add a file or an option that names a commit.

Which libraries there are: `ls ~/hero/code/blood_lib/lib`, and the comment at the top of each `package.blood`. The manual, `~/hero/code/blood_lib/docs/blood_lib_manual/`, says how to use each of them: the command line, RPC and store, a window, web pages. A service that stores rows also takes `foundry_rows`: SQLite is its working copy, Foundry has the rows as files, for each vault apart. See *Rows in Foundry, and vaults* in page 06.

## Use a library

1. Name it in `members` of `workspace.blood`, with the libraries that it needs itself: `"lib/rpcbin", "lib/store"`. Only what is named there is brought in. Do not write `"lib/*"`.
2. Name it in `deps` of your `package.blood`: `Dep { name: "rpcbin" }`.
3. `make libs`, then `blood pkg lock`, then `make check`.

| You want | Command |
|---|---|
| is Blood here, in the right version, with the tools? Install what is missing | `make setup`; `make setup-check` only looks. Every build looks too |
| the newest `blood_lib` | nothing: every build takes it first, unless there is open work in it. `LIB_NEWEST=0` leaves that out |
| `blood_lib` on the branch that lies there, up to date, with changes that are not committed | `make libs`, or any other target |
| `blood_lib` first put on a branch by `lab`, and up to date | `make build LIB_BRANCH=development` |
| and that branch made, when the Forge does not have it | `... LIB_FORCE=1` |
| what is in `lib/` now | `cat lib/.from` |
| is that what `blood_lib` has committed? | `make libs-check` |

`LIB_BRANCH` changes the one checkout that all repos on this machine use, and `lab` pushes what is committed on the branch it leaves. Use it only when you were asked for a branch.

## Change a library

**Change it in `~/hero/code/blood_lib/lib/<name>`, never in the mirror in your repo:** the next `make` writes over that. (A library in `lib.own` you change where it is.)

1. Edit it there. `make test` in your repo uses the change at once, without a commit.
2. Run the tests of `blood_lib` too: other programs use the same code.
3. **Push `blood_lib` first, then your repo.** `make push` refuses when `blood_lib` has changes that are not committed or not pushed.

Other sessions work in the same checkout. Look at `git -C ../blood_lib status` before you start: what somebody else has not finished is in your build too.

## Add a library

Code that two repos need belongs in `blood_lib`. Code of one repo stays there, in its own `lib/`.

1. Make `blood_lib/lib/<name>/package.blood`, with one line on top that says what it is for. Its workspace takes `lib/*`, so nothing else has to know it.
2. A library that needs another one names it with a path: `Dep { name: "rpcbin", source: .Path { path: "../rpcbin" } }`.
3. No `main` in it, and no `provide { std.sys.Host }`: a library asks with `needs`.
4. Put `<name>_tests.blood` beside the code, and say in a `README.md` how to use it when that is not clear from the declarations.

## Libraries of your own repo

**They are in `lib/<name>` too, never in the root of the repo. The programs use them from there.**

1. `git mv <name> lib/<name>`.
2. Write `<name>` in `lib.own`, **before the next `make`**: `make libs` removes or refuses what is in `lib/` and not named there.
3. `.gitignore`: `/lib/*` and not `/lib/`, and a line `!/lib/<name>/` for each. With `/lib/`, Git ignores them all, also with the `!` lines.
4. `workspace.blood`: `"lib/<name>"` in `members`.
5. In `package.blood` of the program: `Dep { name: "<name>", source: .Path { path: "../lib/<name>" } }`. Between two libraries it stays `../<name>`.
6. The Makefile: `blood test` and `blood lint` take the folder, `lib/<name>`.
7. `make libs && blood pkg lock && make check`, and see with `git status` that the files are there.

Does a second repo need it? Move it to `blood_lib`, and take it out of `lib.own` and `.gitignore`.

## Move a repo from `vendor/`

1. Look whether `vendor/` holds changes that `blood_lib` does not have: `diff -r vendor/rpcbin ../blood_lib/lib/rpcbin`. Bring those to `blood_lib` first.
2. `git rm -r vendor`, and take `vendor/` out of scripts and `.Path` lines.
3. In `workspace.blood`: `vendor/rpcbin` becomes `lib/rpcbin`, and so on.
4. Copy `lib.mk` and add `/lib/` to `.gitignore`:
   `cp ../blood_lib/scripts/lib.mk lib.mk && printf '\n/lib/\n' >> .gitignore`
5. The Makefile: take the standard one (/skill:blood_makefile). A Makefile of its own gets `include lib.mk` **after its first target**, and `libs` before every target that calls `blood`.
6. `make libs && blood pkg lock && make check`, the integration tests, and `make push M='...'`.

BloodHeroUI goes the same way: `lib/hero_core`, `lib/hero_theme`, `lib/hero`, `lib/hero_scene` and `lib/hero_capture` come from `poraui`. One with changes of your own goes in `lib.own`.

`lib/mycelium_node` comes from `blood_mycelium`, where it lives with its program: change it there, and push that repo before yours.

A repo that has libraries in `lib/` in git already names them in `lib.own` first: `make libs` stops when it finds files there that it does not know.

## What goes wrong

| It says | Do this |
|---|---|
| `this repo is for Blood  and blood_lib is for 0.0.28` | `workspace.blood` does not say its version: add `toolchain: "0.0.28"` |
| `member ... is not inside the checkout`, `is a symbolic link` | you named `../blood_lib` in `workspace.blood`; write `lib/<name>` |
| a package `rpcbin` is not found, in a new checkout | you called `blood` before `make libs` |
| `blood_lib has no lib/<name>` | another branch lies there, or the name is wrong: `git -C ../blood_lib branch --show-current` |
| `Can't create ...: File exists`, from `make libs` | two `make` ran at the same time in one repo, and both filled `lib/`. Run `make libs` again, alone |
| permission denied in `lib/` | you are changing the mirror; change `blood_lib` |
| `blood_lib has changes that are not committed` at a push | push `blood_lib` first. Are they not yours? Ask that session |
