# Use Blood

**Read Blood's own skill first: /skill:blood**, a copy of what comes with the compiler (`~/.local/blood/share/skill/SKILL.md`). This one holds only what we learned on top of it. Not installed? /skill:blood_install.

## Commands

```bash
blood --all-errors check           # types and ownership; without the flag it stops early
blood test PACKAGE                 # -k WORD for some
blood lint
blood build PACKAGE.main -o target/NAME
blood map --sig 'std.Map.*'        # exact signatures. Look here, do not guess
blood pkg lock                     # after a change of dependencies
```

## A repo

```
workspace.blood      toolchain: "0.0.25", members: [...]
package.lock         in git
core/package.blood   makes the folder a package
core/x.blood         core/x_tests.blood
```

- **There are no imports.** A name is its namespace and its name: `foundry.Repo.open`.
- A file says `namespace NAME` at its top. Files of one package may share one.
- `priv fn` is for the package. `priv fn Type.method` is for its own file only.
- **A dependency must lie inside the workspace**: `../other_repo` is refused, and Git has no login for our Forge. So copy the package into `vendor/`, with a script that updates and compares it. Example: `blood_foundry/vendor/update.sh`.
- A dependency gets only the capabilities that you give it: `caps: [.Fs, .Clock]`. Anything that leads to C also needs `allow_ffi: true`, and `ffi: Ffi { symbols: [] }` in your own package.

## What goes wrong

All of the right column is in [lessons.blood](./examples/lessons.blood), which is compiled by `make test` here.

| Trouble | Do this |
|---|---|
| `[1, 2]` is an array with a fixed length | `let x: Vec<u64> = [1, 2]` |
| `view_escapes`: a part of a text or list is a view | `s[0..3].clone()` |
| a cut in the middle of `é` stops the program | cut with `s.floor_char_boundary(n)` |
| `pop` fails when empty, and so do `find` and `get` | `let x: Option<T> = try v.pop()` |
| `contains_key` does not exist | `m.contains(k)`; go through it with `m.entries()` |
| no `std.u32.cmp` | `a.cmp(b)`; for text `std.text.cmp(a, b)` |
| `Clone` in a derive is refused | leave it out: it is automatic. For a type parameter write `<T: std.Clone>` |
| `call_aliases` at a call with a closure | copy to a local what the closure uses |
| `try f()` where f fails in two ways | `let x: Option<T> = try f()`, or `catch` with both |
| a struct literal in an `if` | put it in parentheses |
| a field named `from` or `service` | `` r#from `` |

## Tests

- A test gives the outside world itself: `provide { std.sys.MemFs, std.sys.Clock.Live, std.sys.Random.Live } { ... }`. Files are then in memory.
- `test "..." (seed: u64) { ... }` runs with several seeds; `--seeds N` for more.
- **Never write `|| true` or a test that cannot fail.** Break the code once, and see it fail.

## A program that runs for long

- **Open `std.sys.Signals` before the first `fork`.** A thread that was made earlier does not hold SIGTERM back: the signal ends the whole program, and nothing is cleaned up. You see exit code 143.
- **Cancelling is a request.** `while true { std.sys.Clock.sleep(...) }` never ends. Use `while (try std.tasks.sleep(...)) is .Ok(_) { ... }`.
- After `kill -9` the socket file is still there. Whether a server runs, you only know when it answers.
- A file that you saw with `exists` can be gone when you read it, when several processes use it. Handle `NotFound`, or lock.
