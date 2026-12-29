# Blood Hero Apps & Binary Names

All user-facing Hero applications, services, and CLIs written in Blood under the `blood_code` organization on Forge (`forge.ourworld.tf/blood_code/*`) install into `~/hero/bin` (or `$PATH_BIN`) using short **`h<name>`** binary names.

See `/skill:blood_makefile` for the standard `Makefile` (`make install`) and `/skill:blood_one_binary` for the one-binary service contract.

## 1. Installed Binary Registry (`blood_code/*`)

| Repository | Binary Name(s) | Entry Point(s) | Role |
|---|---|---|---|
| `blood_navigator` | **`hnav`** | `navigator.main` | Native GPU Hero Navigator desktop app (`hero_navigator`) |
| `blood_office` | **`hoffice`** | `office_ui.main` | Native Office suite (Word, Excel, PowerPoint): window + backend |
| `blood_business` | **`hbiz`**<br>**`hbiz_server`** | `business_app.main`<br>`biz.main` | Business CRM, deals, contracts, books, people, and invoices (desktop app & service) |
| `blood_communicator` | **`hcommunicator`**<br>**`hchat`**<br>**`hmail`**<br>**`hcal`**<br>**`hcontacts`** | `comm.main`<br>`chat_app.main`<br>`mail_app.main`<br>`calendar_app.main`<br>`contacts_app.main` | Personal communications service (`hcommunicator`) and four native desktop windows: chat, mail, calendar, and contacts |
| `blood_planner` | **`hplanner`**<br>**`hplanner_server`** | `planner_app.main`<br>`planner.main` | Projects, boards, plans, money, and time (desktop app & service) |
| `blood_lab` | **`hlab`**<br>**`hlab_app`** | `lab.main`<br>`lab_app.main` | Hero Lab workstation CLI (`hlab`) and desktop window (`hlab_app`) in Blood |
| `blood_code` | **`hcode`**<br>**`hcode_server`** | `code_app.main`<br>`workbench.main` | Hero Code workbench: repos, files, changes, jobs, and skills (desktop app & service) |
| `blood_foundry` | **`hfoundry`**<br>**`hfoundry_app`**<br>**`hfoundry_client`** | `foundry_server.main`<br>`foundry_app.main`<br>`foundry_client.main` | Hero Foundry SQLite-backed repository server, desktop window, and CLI client |
| `blood_whiteboard` | **`hboard`**<br>**`hboard_server`** | `whiteboard_app.main`<br>`whiteboard.main` | Collaborative whiteboards: items, connectors, comments, votes, and versions (desktop app & service) |
| `blood_publisher` | **`hpub`** | `publisher.main` | Book discovery and live web publisher service & CLI |
| `blood_buildmaster` | **`blood_buildmaster`** (no short name yet) | `buildmaster.main` | Build master: builds Blood programs and books here, Rust on a builder, and tries a result in a container |
| `blood_doc_generator` | **`blood_doc_generator`** (no short name yet) | `docserver.main` | Books from folders of Markdown: the port of `hero_doc_generator` |
| `blood_oschema` | **`hoschema`** | `oschema.main` | OSchema-to-Blood code, client, and server generator CLI |

> **Single-binary services:** When a repository ships a single unified binary (combining server, CLI, and/or UI per `/skill:blood_one_binary`), it uses the primary short name (`hnav`, `hoffice`, `hbiz`, `hplanner`, `hcode`, `hboard`, `hpub`, `hlab`). When a repository builds separate server and desktop/CLI executables, the primary user-facing name goes to the main entry point (or the service for multi-window suites like `blood_communicator` -> `hcommunicator` + `hchat`/`hmail`/`hcal`/`hcontacts`).

### One name for one thing

- **hero_proc has the same name as the program:** `hboard_server`, `hplanner_server`, `hfoundry`, `hoffice`. The library `command_line` does it. The socket, the folder in `~/hero/var` and the rights keep the name of the service (`blood_whiteboard`): other Heroes know it by that.
- `make install` in a repo puts **all** its programs in `~/hero/bin`.
- The list that programs use is in `blood_lab/packages/build/apps.blood`, with the old names. Change it together with the table above.

| You want | Command |
|---|---|
| what is installed, what runs, what is left of before | `hlab apps list` |
| take old programs and old names in hero_proc away | `hlab apps clean [--dry-run]` |
| build and install one, and restart its service | `hlab build hboard --restart` |
| start, stop, logs by the name of the app | `hlab service start hboard` |
| push all Blood repos, `blood_lib` first | `hlab repo push all -m 'why' [--dry-run]` |
| a new machine, or all again | `blood_lab/scripts/hlab_build.sh` |

## 2. Helper Tools & Non-App Repositories (`blood_code/*`)

These repositories in `blood_code` do not ship end-user `h*` apps:

| Repository | Output | Purpose |
|---|---|---|
| `blood_lib` | Libraries + `blood-ui-mcp` | Shared Blood libraries (`rpcbin`, `store`, `command_line`, `ui_debug`, `webrpc`, `zstd`, `fonts`) and the UI debug MCP helper |
| `blood_skills` | Skills collection | Agent skills for working with Blood in Hero |
| `blood_agent` | Specification | One agent for all work; nothing to build yet |
| `blood_home` | Documentation | Overview and manuals for all `blood_code` repositories |
| `poraui` | UI library | Upstream PoraUI / BloodHeroUI native GPU component library |

## 3. `make install` Convention

Every binary-producing Blood repository installs into `$(BIN)` atomically (copy to `.new`, then `mv -f`, because macOS kills a running binary if overwritten in place):

```makefile
NAME     := hnav
PROGRAM  := $(CURDIR)/target/$(NAME)
BIN      := $(or $(PATH_BIN),$(HOME)/hero/bin)

install: build ## Build and install $(NAME) into ~/hero/bin
	@mkdir -p $(BIN)
	@cp $(PROGRAM) $(BIN)/$(NAME).new && mv -f $(BIN)/$(NAME).new $(BIN)/$(NAME)
```

## 4. Naming Rules for New Blood Apps

1. **Prefix with `h`** followed by a short, memorable lowercase name (`hnav`, `hoffice`, `hbiz`, `hcal`, `hchat`, `hmail`, `hcontacts`, `hplanner`, `hlab`, `hcode`, `hfoundry`, `hboard`, `hpub`, `hoschema`).
2. **Never collide** with an existing name in the table above or with Rust `hero_*` binaries in `~/hero/bin`.
3. **Update this skill** whenever a new `blood_code/*` repository adds an installable binary or renames one.
