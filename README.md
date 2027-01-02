# blood_skills

What an agent has to know to work with the language Blood in Hero.

| Skill | For |
|---|---|
| [blood_apps](skills/blood_apps/blood_apps.md) | which repo makes which program, and what it is called |
| [blood](skills/blood/blood.md) | the language: the copy of what comes with the compiler |
| [blood_install](skills/blood_install/blood_install.md) | install Blood at our version |
| [blood_use](skills/blood_use/blood_use.md) | write, check, test and build; what goes wrong |
| [blood_lib](skills/blood_lib/blood_lib.md) | the shared libraries: use, change and add one, choose a branch or commit, move away from `vendor/` |
| [blood_packages](skills/blood_packages/blood_packages.md) | Blood package management (`blood pkg`, `pkg/`, `package.blood`, `workspace.blood`, `grants`, publishing, and `lib/` mirroring) |
| [blood_oschema](skills/blood_oschema/blood_oschema.md) | make a service from an oschema, and call one |
| [blood_service](skills/blood_service/blood_service.md) | a whole Hero service that callers cannot tell from a Rust one: template, stored rows, what is missing |
| [blood_one_binary](skills/blood_one_binary/blood_one_binary.md) | what is in `services/`, what is embedded, `--server`, `--start`, `--stop`. Counterpart of `one_binary` in hero_skills |
| [blood_makefile](skills/blood_makefile/blood_makefile.md) | the standard Makefile. Counterpart of `one_binary_makefile` |
| [blood_hero_ui](skills/blood_hero_ui/blood_hero_ui.md) | build native GPU desktop UIs in Blood with BloodHeroUI / PoraUI (`poraui.*`) |
| [blood_ui_testing](skills/blood_ui_testing/blood_ui_testing.md) | test a window in three ways: harness, headless capture, live |
| [blood_e2e](skills/blood_e2e/blood_e2e.md) | test a service in containers, whole Heroes of their own, and measure performance there |
| [blood_ui_debug](skills/blood_ui_debug/blood_ui_debug.md) | see and use a Blood window as you would a web page, and make a program testable |
| [blood_foundry](skills/blood_foundry/blood_foundry.md) | run and use the Foundry server in Blood |
| [blood_ledger](skills/blood_ledger/blood_ledger.md) | build, secure, store data in, and operate Blood Ledger (`hledger`) nodes, clients, and apps |
| [blood_ledger_app](skills/blood_ledger_app/blood_ledger_app.md) | scaffold, implement, test, upgrade (`v1`→`v2`), and release OSchema apps on Blood Ledger |
| [blood_ledger_security](skills/blood_ledger_security/blood_ledger_security.md) | caller identity (`on_ledger.caller`), authorization patterns, client limits (`-32090`), and security testing |
| [blood_ledger_db](skills/blood_ledger_db/blood_ledger_db.md) | in-memory SQLite + `store`, `[rootobject]`/`@index`, Merkle roots, immutable `fact()` rows, and off-ledger DB splits |
| [blood_ledger_hero_os](skills/blood_ledger_hero_os/blood_ledger_hero_os.md) | integrate Blood Ledger with `hrouter`, `hnav` screens, `hflow`, `hproxy`, `hproc`, and multi-Hero Mycelium clusters |
| [svg_create](skills/svg_create/svg_create.md) | the pictures of a book for `hdocs`: a Python script in `.svg_src/` writes `images/*.svg`; change the script, never the SVG |

What is the same for Rust and Blood (oschema, intent, hview, hflow, sockets) is only in `hero_skills`.

`make test` compiles and runs the examples, so a skill that is no longer true shows. It needs Blood, a hero_router that runs, and beside this repo `blood_lib`, and `blood_oschema` with its generator built; for the windows also the tools of `make mcp` in `blood_lib`; for the containers hero_reflex and Podman.

Each skill is a folder with `NAME.md` and `NAME.toml`, as in `hero_skills`, with `skills/.collection_skills` marking the collection. `lab skills sync` syncs them alongside `hero_skills` into `~/.claude/skills` and `~/.gemini/config/skills`. Run it after each change here. `make install` (`scripts/skills.py`) stays as a standalone fallback when `lab` is not installed (`make uninstall` removes its old links).
