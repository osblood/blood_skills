# Blood Hero Apps & Binary Names

All user-facing Hero applications, services, and CLIs written in Blood under the `blood_code` organization on Forge (`forge.ourworld.tf/blood_code/*`) install into `~/hero/bin` (or `$PATH_BIN`) using short **`h<name>`** binary names.

See `/skill:blood_makefile` for the standard `Makefile` (`make install`) and `/skill:blood_one_binary` for the one-binary service contract.

## 1. Installed Binary Registry (`blood_code/*`)

| Repository | Binary Name(s) | Entry Point(s) | Role |
|---|---|---|---|
| `blood_navigator` | **`hnav`** | `navigator.main` | Native GPU Hero Navigator desktop app (`hero_navigator`) |
| `blood_office` | **`hoffice`** | `office_ui.main` | Native Office suite (Word, Excel, PowerPoint): window + backend |
| `blood_business` | **`hbiz`**<br>**`hbiz_ui`** | `biz.main`<br>`biz_ui.main` | Business CRM, deals, contracts, books, people, and invoices (service & window) |
| `blood_communicator` | **`hcommunicator`**<br>**`hchat`**<br>**`hmail`**<br>**`hcal`**<br>**`hcontacts`** | `comm.main`<br>`chat_app.main`<br>`mail_app.main`<br>`calendar_app.main`<br>`contacts_app.main` | Personal communications service (`hcommunicator`) and four native desktop windows: chat, mail, calendar, and contacts |
| `blood_planner` | **`hplanner`**<br>**`hplanner_ui`** | `planner.main`<br>`planner_ui.main` | Projects, boards, plans, money, and time (service & window) |
| `blood_lab` | **`hlab`**<br>**`hlab_ui`** | `lab.main`<br>`lab_ui.main` | Hero Lab workstation CLI and service (`hlab`) and its window, in Blood |
| `blood_code` | **`hcode`**<br>**`hcode_ui`** | `workbench.main`<br>`code_ui.main` | Hero Code workbench: repos, files, changes, jobs, and skills (service & window) |
| `blood_foundry` | **`hfoundry`**<br>**`hfoundry_ui`** | `foundry_server.main`<br>`foundry_ui.main` | Hero Foundry SQLite-backed repository server with its command line, and its window |
| `blood_whiteboard` | **`hboard`**<br>**`hboard_ui`** | `whiteboard.main`<br>`hboard_ui.main` | Collaborative whiteboards: items, connectors, comments, votes, and versions (service & window) |
| `blood_publisher` | **`hpub`** | `publisher.main` | Book discovery and live web publisher service & CLI |
| `blood_buildmaster` | **`blood_buildmaster`** (no short name yet) | `buildmaster.main` | Build master: builds Blood programs and books here, Rust on a builder, and tries a result in a container |
| `blood_doc_generator` | **`hdocs2`**<br>**`hdocs2_ui`** | `docserver.main`<br>`hdocs2_ui.main` | Books from folders of Markdown, the port of `hero_doc_generator` (`hdocs`): service & command line, and a window that shows books |
| `blood_router` | **`hrouter`** | `router.main` | `hero_router` in Blood, under the name `blood_router`. Runs beside the Rust one and does not replace it yet |
| `blood_reflex` | **`hreflex`** | `reflex.main` | `hero_reflex` in Blood, under the name `blood_reflex`. Not finished: do not run it in place of the Rust one |
| `blood_oschema` | **`hoschema`** | `oschema.main` | OSchema-to-Blood code, client, and server generator CLI |

> **The service has the plain name, the window has `_ui`:** `hboard` is the server and the command line, `hboard_ui` is the window. **Never `_server`, `_app` or `_client`**, not for the file and not in hero_proc. Why there are two: /skill:blood_one_binary. A repo with one program uses the plain name (`hnav`, `hpub`). `blood_communicator` has a window for each of its parts: `hchat`, `hmail`, `hcal`, `hcontacts`.

### One name for one thing

- **hero_proc has the same name as the program:** `hboard`, `hplanner`, `hbiz`, `hcode`, `hfoundry`, `hoffice`. An entry such as `hboard_server` is from before: `hlab apps clean` takes it away. The library `command_line` does it. The socket, the folder in `~/hero/var` and the rights keep the name of the service (`blood_whiteboard`): other Heroes know it by that.
- `make install` in a repo puts **all** its programs in `~/hero/bin`.
- The list that programs use is in `blood_lab/packages/build/apps.blood`, with the old names. `hrouter` and `hreflex` are not in it yet, so `hlab apps` does not show them. Change it together with the table above.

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
| `blood_lib` | Libraries + `blood-ui-mcp` | Shared Blood libraries (`rpcbin`, `store`, `command_line`, `ui_debug`, `webrpc`, `openrpc`, `docgen`, `zstd`, `fonts` and more) and the UI debug MCP helper |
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
3. **No ending for the service:** `hplanner`, not `hplanner_server`. Only the window gets one: `hplanner_ui`.
4. **Update this skill** whenever a new `blood_code/*` repository adds an installable binary or renames one.
