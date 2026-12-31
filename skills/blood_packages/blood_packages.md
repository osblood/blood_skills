# Blood Packages and Libraries

Blood has built-in package management (`blood pkg`, `package.blood`, `workspace.blood`, `package.lock`) with **no central registry** and **capability-checked dependencies**.

| You want to | Read |
|---|---|
| use or edit Hero's shared `blood_lib` libraries (`lib/` mirror via `make libs`) | /skill:blood_lib |
| write idiomatic Blood and handle compiler errors | /skill:blood and /skill:blood_use |
| build a Hero service or standard Makefile | /skill:blood_service and /skill:blood_makefile |
| inspect the compiler's own up-to-date package guide | `blood guide packages` |

## 1. Where Libraries Live: always in `lib/`

Choose the folder by **who uses the library**:

| Scope | Where to put it | In Git? | Notes |
|---|---|---|---|
| **Only this repo** | **`lib/<name>/`**, named in `lib.own` | Yes | Never in the root of the repo, `pkg/`, `packages/` or `vendor/`. In the root are only the programs (`server/`, `ui/`, `app/`, `bin/`), and they use the libraries. How: /skill:blood_lib, *Libraries of your own repo*. (Blood itself, `anomalyco/blood`, uses `pkg/<name>/`; we do not.) |
| **Shared by 2+ Hero repos** | `~/hero/code/blood_lib/lib/<name>` | In `blood_lib`, **mirrored** (gitignored) into each consumer's `lib/` | `make libs` mirrors only the `lib/<name>` entries named in `workspace.blood` (`/skill:blood_lib`). Never edit the mirror in a consumer repo. |
| **First-party Blood std/pkg library** | `Dep { name: "http", source: .Blood }` | Only `package.blood` + `package.lock` | Fetched from `anomalyco/blood`'s `pkg/` at the compiler's `vX.Y.Z` tag and cached in `~/.cache/blood/v1/pkgs`. |
| **Public third-party Git library** | `Dep { name: "foo", source: .Git { url: "...", tag: "v0.1.0", path: "..." } }` | Only `package.blood` + `package.lock` | Pinned by commit + BLAKE3 hash in `package.lock`. |
| **Private Forgejo library** | Mirror via `blood_lib/scripts/use.sh` into `lib/<name>` | Mirror is gitignored | `blood pkg lock` does not authenticate against private Forgejo orgs (such as `blood_code/*`). Example: `blood_code/poraui` is mirrored into `lib/poraui_*` and `lib/hero_*` by `blood_lib`. |

> Blood refuses workspace members outside the checkout (`../other_repo`) and refuses symbolic links as members. That is why shared cross-repo libraries use either `.Git` (public) or `blood_lib`'s `lib/` mirror (private Hero repos).

## 2. Workspace & Package Manifests

### `workspace.blood` (repo root)

```blood
Workspace {
    toolchain: "0.0.29"
    members: [
        "bin",
        "lib/my_core",
        "lib/rpcbin",
        "lib/command_line",
    ]
    grants: [
        Grant { via: ["http", "schedule"], caps: [.Clock] },
        Grant { via: ["http", "tls"], caps: [.Fs] },
        Grant { via: ["http", "tls.io"], caps: [.Fs, .Net] },
    ]
}
```

- `toolchain: "0.0.29"` pins the compiler version (no `v` prefix).
- `members` accepts explicit folders, single-level globs (`pkg/*`), or recursive globs (`pkg/**`). For `lib/`, **name each mirrored library explicitly** (`"lib/rpcbin"`) instead of `"lib/*"` so `make libs` knows what to mirror.
- `grants` lives at the root (`workspace.blood`, or standalone `package.blood`) and approves capabilities/FFI needed by **transitive** dependencies.

### `package.blood` (one per package)

```blood
/// Short one-line description of what this package owns.
Package {
    name: "my_app"
    entry: "my_app.main" // omit for library packages
    deps: [
        // Workspace member (same repo): bare name or explicit .Path
        Dep { name: "my_core" }
        Dep { name: "rpcbin" }
        // First-party Blood package (from anomalyco/blood pkg/)
        Dep { name: "toml", source: .Blood }
        Dep { name: "http", source: .Blood, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        // Public third-party Git package (optional subfolder via path)
        Dep { name: "mylib", source: .Git { url: "https://github.com/org/mylib.git", tag: "v0.1.0", path: "pkg/mylib" } }
    ]
    test_deps: [
        Dep { name: "sql.sqlite", source: .Blood, caps: [.Clock, .Fs, .Stdio] }
    ]
}
```

- Package names use up to 128 ASCII letters, digits, `_`, `-`, and `.` (dot segments start with a letter or `_`).
- A package cannot appear in both `deps` and `test_deps`.
- Blood has **no `import` statement**: every referenced package (including sub-packages like `ui.doc` or `ui.tokens`) must be listed directly in that package's `deps` (or `test_deps` for tests), or `blood check` rejects it with `undeclared_dep`.

## 3. Libraries vs Program Roots (`std.sys.Host` Rule)

In Blood `0.0.26+`, **a package listed in another workspace member's `deps` is treated as a library, not a program root**:

- A library package **cannot** `provide { std.sys.Host }` (or `provide` an `extern service` without `needs`) inside a `pub fn main()`.
- Library functions declare what they require with `needs { std.sys.Fs, std.sys.Net, ... }` and let the root `main()` provide the host layers.
- If a service package (`server/`) is imported as a library by `desktop/` or `integration_test/`, keep `pub fn run_main() -> u8 needs { std.sys.Host, ... }` in `server/` and place the thin 5-line `pub fn main() -> u8` in a leaf root package (`bin/`):

```blood
// bin/package.blood (nothing lists "my_bin" in deps)
Package {
    name: "my_bin"
    entry: "my_svc.main"
    deps: [
        Dep { name: "my_svc", allow_ffi: true, caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio] }
    ]
}

// bin/main.blood
namespace my_svc
pub fn main() -> u8 {
    provide { std.sys.Host, std.tasks.PoolTasks } { run_main() }
}
```

## 4. Capability Sandboxing (`caps`, `ffi`, `grants`)

Blood checks capabilities across the whole dependency graph:

- Allowed `caps`: `.Fs`, `.Net`, `.Process`, `.Env`, `.Stdio`, `.Tty`, `.Clock`, `.Random`, `.Db`, `.Scheduler` (or `[]` for pure libraries).
- **Direct dep:** declare `caps: [...]` (and `allow_ffi: true` / `allow_callbacks: [...]` if it uses C FFI) on its `Dep` entry.
- **Transitive dep:** approve it once in `workspace.blood` under `grants`:
  ```blood
  Grant { via: ["direct_dep", "transitive_dep"], caps: [.Fs, .Net] }
  ```
- Let Blood write the boilerplate for you: run `blood pkg add <name>` or `blood pkg lock`; when a capability or grant is missing, Blood prints the exact `Grant { ... }` and `Dep { ... }` lines to paste.

## 5. Daily `blood pkg` Commands

```bash
blood pkg search [QUERY]               # browse built-in first-party Blood packages offline
blood pkg add toml                     # add a first-party .Blood package to package.blood
blood pkg add github:owner/repo@v0.1.0 # add a public Git package by tag or 40-hex SHA
blood pkg add ../lib/core              # add a local workspace member
blood pkg remove NAME [--test]         # remove a dep and prune unused grants
blood pkg lock [--offline]             # resolve and pin all deps (BLAKE3 hashes) in package.lock
blood pkg fetch [--offline]            # populate local cache from package.lock
blood pkg update [NAME]                # update locked versions (run after bumping toolchain)
blood pkg why NAME                     # show which packages depend on NAME
blood pkg info NAME                    # show resolved metadata and caps for NAME
```

### Upgrading a Repo to a New Blood Toolchain

1. Update `toolchain: "0.0.29"` in `workspace.blood`.
2. Sync `blood_lib` first (`make libs`), then run `blood pkg update` (or `blood pkg lock`) so `.Blood` edges move to `refs/tags/v0.0.29`.
3. Run `blood rewrite --to 0.0.29 --from 0.0.28 --allow-dirty --apply` for automated API renames.
4. Run `blood --all-errors check && blood test`.

What 0.0.29 asks of a repo that comes from 0.0.28:

| It says | Do |
|---|---|
| ``this call needs `std.os.Libc` `` | `std.os.from_raw` needs it now, and so do `rpcbin.serve*`, `webrpc.http.HttpApi.Live` and `ui_debug.run*`. Add it to the `needs` up to `main`, and there to `provide { std.os.Libc, std.sys.Host, ... }` |
| `package does not declare capability .Ffi` | `ffi: Ffi {}` in the `package.blood` of that `main` |
| `cannot provide layer X in a non-entry function without holding its service` | the function that provides X lacks what X needs: here `std.os.Libc` |
| `direct dependency 'ui.web' requires allow_ffi: true` | add it to that `Dep` |
| `lint[bool_param_flag]` on a private function | an enum, or allow it in `blood-lint.json` |

What 0.0.28 asks of a repo that comes from 0.0.26:

| It says | Do |
|---|---|
| a `Grant` at the root without a source | `Grant { source: .Blood, via: [...], caps: [...] }` |
| `dependency 'x' requires capability .Random` | `sql.sqlite` needs `.Random` now: add it to the grant, to the `Dep` on `sql.sqlite`, and to each `Dep` on a package of ours that opens a database |
| `cannot provide layer sql.sqlite.Open in a non-entry function without holding its service` | `std.sys.Random` is missing in the `needs` of that function and of its callers. A test provides `std.sys.Random.Live` |
| layer `http.ClientFetch` needs `tls.Tls` | provide `tls.Unaudited` beside it, with a `Dep` on `tls` |
| `UseUninit`, only in `make release` | several `fork`s in one scope with many services: one `fork` in a loop, with the number of the task passed in. `blood check` and the tests do not see it, so always run `make release` |
| `tls.TlsServer` | a TLS server is a handle: `tls.Tls.open_server(config)`, `tls.Tls.close_server(move s)`, type `tls.Server` |
| `unsupported ownership`, at `if a { x } else { list[0] }` | `list[0].clone()` in the branch that borrows |

## 6. Publishing a Standalone Library

Blood libraries are published directly via Git — no registry upload step:

1. Scaffold with `blood new mylib --lib` (keep examples/demos in a separate workspace member, never as a `main()` inside the library package).
2. Add sibling unit tests (`mylib_tests.blood`), verify `blood --all-errors check && blood test --guard`.
3. Push and tag a SemVer release: `git tag v0.1.0 && git push --tags`.
4. Consumers add it via `blood pkg add github:owner/mylib@v0.1.0` (add `--path pkg/mylib` if inside a monorepo).

## 7. Common Errors & Fixes

| Error | Cause | Fix |
|---|---|---|
| `undeclared_dep: X belongs to package Y, which package Z does not list in deps` | Direct reference to a sub-package (`ui.doc`, `ui.tokens`, `sql`, `xml`) missing from `package.blood` | Add `Dep { name: "Y", source: .Blood }` (or workspace name) to `deps` or `test_deps`, then `blood pkg lock` |
| `exceeds its package.blood edge: transitive dep ... requires caps` | Missing transitive `Grant` or `Dep.caps` | Copy the printed `Grant { via: [...], caps: [...] }` into `workspace.blood` and re-run `blood pkg lock` |
| `exceeds its package.blood edge: the ref pin (expected refs/tags/v0.0.29)` | `package.lock` still pinned to an older Blood toolchain tag | Run `blood pkg update` (or `blood pkg lock`) |
| `std.sys.Host is the whole machine, and only a program root grants it` | Another workspace member lists this package in `deps` | Move `pub fn main()` into a leaf `bin/` package and change the library function to `needs { std.sys.Host, ... }` |
| `member ... is not inside the checkout` | `workspace.blood` references `../other_repo` or a symlink | Keep local packages inside the repo (`lib/`) or mirror via `blood_lib` (`lib/`) |
