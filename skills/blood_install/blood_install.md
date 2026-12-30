# Install Blood

Our repos use **0.0.28**. Blood is pre-alpha: another version may not compile them, so never take "latest".

## In one of our repos: `make setup`

It looks what the machine has, and installs what is missing, without root: Blood, `blood_lib`, and for a program with a window the UI libraries. Every build does the same look. `make setup-check` only looks. The manual, `blood_lib/docs/blood_lib_manual/09_install.md`, has the details, also for a Mac.

What follows is by hand, for a machine without our repos.

## Is it there?

```bash
~/.local/blood/blood --version     # blood 0.0.28 (...)
```

## Install

Needs Linux with glibc 2.27 or newer and Clang 16 or newer, or macOS 15 on Apple Silicon.

```bash
curl -fsSL https://blood-lang.org/install.sh -o blood_install.sh
sh blood_install.sh --version 0.0.28       # checks the SHA-256, installs in ~/.blood
ls -d ~/.local/blood || ln -s ~/.blood/default ~/.local/blood
export PATH=$HOME/.local/blood:$PATH
blood --version
```

The Makefiles in `blood_code` look in `~/.local/blood`, which is why the link is there. `blood toolchain list` and `blood toolchain install VERSION` manage more than one.

## Try it

```bash
blood new hello && cd hello
blood test && blood run
```

## When it does not work

| What you see | Why |
|---|---|
| a clang error while building | no Clang, or older than 16. `blood check` and most tests go without |
| "illegal instruction" on another machine | built for a newer CPU: build with `BLOOD_CPU=generic` |
| definitions refused in a repo that was good | another version: see `toolchain` in its `workspace.blood` |
| the disk fills up | the cache is in `~/.cache/blood` |

## A newer version for a repo

Set `toolchain` in `workspace.blood`, read `~/.blood/default/share/migrations/UPGRADE.md`, and run all tests of the repo. `blood_lib` serves both the version in its own `workspace.blood` and the one before (`BLOOD_BEFORE` in its `scripts/versions.sh`), so repos can move one by one: `blood_lib` first, then `blood_oschema`. What each move asks: /skill:blood_packages, *Upgrading a Repo*.
