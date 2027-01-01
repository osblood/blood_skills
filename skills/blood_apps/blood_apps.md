# Blood Hero Apps & Binary Names

All user-facing Hero applications, services, and CLIs written in Blood under the `blood_code` organization on Forge (`forge.ourworld.tf/blood_code/*`) install into `~/hero/bin` (or `$PATH_BIN`) using short **`h<name>`** binary names.

See `/skill:blood_makefile` for the standard `Makefile` (`make install`) and `/skill:blood_one_binary` for the one-binary service contract.

## 1. Installed Binary Registry (`blood_code/*`)

| Repository | Binary Name(s) | Entry Point(s) | Role |
|---|---|---|---|
| `blood_navigator` | **`hnav`** | `navigator.main` | Native GPU Hero Navigator desktop app (`hero_navigator`) |
| `blood_office` | **`hoffice`** | `office_ui.main` | Native Office suite (Word, Excel, PowerPoint): window + backend |
| `blood_business` | **`hbiz`** | `biz.main` | Business CRM, deals, contracts, books, people, and invoices: the service with its command line. Its window is a happ: `hnav --app blood_business/business` |
| `blood_communicator` | **`hcommunicator`**<br>**`hchat`**<br>**`hmail`**<br>**`hcal`**<br>**`hcontacts`** | `comm.main`<br>`chat_app.main`<br>`mail_app.main`<br>`calendar_app.main`<br>`contacts_app.main` | Personal communications service (`hcommunicator`) and four native desktop windows: chat, mail, calendar, and contacts |
| `blood_planner` | **`hplanner`** | `planner.main` | Projects, boards, plans, money, and time: the service with its command line. Its window is a happ: `hnav --app hero_planner/planner` |
| `blood_lab` | **`hlab`** | `lab.main` | Hero Lab workstation CLI and service, in Blood. Its window is a happ: `hnav --app blood_lab/lab` |
| `blood_code` | **`hcode`** | `workbench.main` | Hero Code workbench: repos, files, changes, jobs, and skills: the service with its command line. Its window is a happ: `hnav --app blood_code/code` |
| `blood_foundry` | **`hfoundry`** | `foundry_server.main` | Hero Foundry SQLite-backed repository server with its command line. Its window is a happ: `hnav --app blood_foundry/foundry` |
| `blood_whiteboard` | **`hboard`**<br>**`hboard_ui`** | `whiteboard.main`<br>`hboard_ui.main` | Collaborative whiteboards: items, connectors, comments, votes, and versions (service & window) |
| `blood_publisher` | **`hpub`** | `publisher.main` | Book discovery and live web publisher service & CLI |
| `blood_buildmaster` | **`hbuildmaster`** | `buildmaster.main` | Build master: builds Blood programs and books here, Rust on a builder, and tries a result in a container |
| `blood_builder` | **`hbuilder`** | `builder.main` | `hero_builder` in Blood, under the name `blood_builder`: builds Rust and Blood repositories. Runs beside the Rust one; no builder of the farm runs it yet |
| `blood_voice` | **`hvoice`**<br>**`hvoice_ui`**<br>**`htts`** | `voice.main`<br>`hvoice_ui.main`<br>`htts.main` | Offline speech to text and text to speech: the service with its command line, the window, and a small program that only speaks |
| `blood_doc_generator` | **`hdocs`** | `docserver.main` | Books from folders of Markdown, the port of `hero_doc_generator` (`hdocs`): service & command line. `hnav --books DIR --alone` shows a book in a window |
| `blood_router` | **`hrouter`** | `router.main` | The router of a Hero, in Blood. The program and its entry in hero_proc are `hrouter`; its service name, socket and store stay `hero_router`. `make take-over` in its repo puts it in the place of the Rust one, or of an older version |
| `blood_proxy` | **`hproxy`** | `proxy.main` | `hero_proxy` in Blood, under the name `blood_proxy`: the web entrance of a Hero. With certificates of its own (Let's Encrypt), over TLS 1.3 only. Runs beside the Rust one, with doors of its own |
| `blood_mycelium` | **`hmycelium`** | `hmycelium.main` | The node of Mycelium in Blood: an encrypted network between machines, with a network interface and messages. The node itself is the library `lib/mycelium_node` there |
| `blood_mycelium` | `hmycelium_edge` | `hmycelium_edge.main` | Brings this machine into our own network of supernodes. `make edge-install` there. Not installed on any machine yet |
| `blood_mycelium` | `hmycelium_supernode` | `hmycelium_supernode.main` | Passes sealed packets on between edges, in the kernel where it can. `make supernode-install` there. Not installed on any machine yet |
| `blood_reflex` | **`hreflex`** | `reflex.main` | `hero_reflex` in Blood. After `make take-over` in its repo, or a new install with `hlab`, it answers as the service `hero_reflex`; the program stays `hreflex` |
| `blood_proc` | **`hproc`** | `proc.main` | The supervisor of a Hero, in Blood: `hproc service list`. The program is `hproc`; its service name, socket and rows stay `hero_proc`. `make take-over` in its repo puts it in the place of the Rust one, or of an older version, while all it keeps runs on |
| `blood_system_sal` | **`hsal`** | `sal.main` | `hero_system_sal` in Blood, files, processes, commands, packages, containers and git as typed calls. After `make take-over` in its repo it answers as the service `hero_system_sal`; the program stays `hsal` |
| `blood_indexer` | **`hindex`** | `indexer.main` | `hero_indexer` in Blood, under the name `blood_indexer`: full-text search with an engine of its own. It runs beside the Rust one |
| `blood_embedder` | **`hembed`** | `embedder.main` | `hero_provider_embedder` in Blood, under the name `blood_embedder`: vectors, reranking, similarity, entities and keywords from local models. It runs beside the Rust one |
| `blood_agent` | **`hagent`** | `agent.main` | The one agent for all work: personas and what they do |
| `blood_oschema` | **`hoschema`** | `oschema.main` | OSchema-to-Blood code, client, and server generator CLI |

> **The service has the plain name, the window has `_ui`:** `hboard` is the server and the command line, `hboard_ui` is the window. **Never `_server`, `_app` or `_client`**, not for the file and not in hero_proc. Why there are two: /skill:blood_one_binary. A repo with one program uses the plain name (`hnav`, `hpub`). `hlab`, `hfoundry`, `hplanner`, `hbiz` and `hcode` have no `_ui` program: `hnav` draws their screens, the happs that the service carries. `blood_communicator` has a window for each of its parts: `hchat`, `hmail`, `hcal`, `hcontacts`.

### One name for one thing

- **hero_proc has the same name as the program:** `hboard`, `hplanner`, `hbiz`, `hcode`, `hfoundry`, `hoffice`. An entry such as `hboard_server` is from before: `hlab apps clean` takes it away. The library `command_line` does it. The socket, the folder in `~/hero/var` and the rights keep the name of the service (`blood_whiteboard`): other Heroes know it by that. One service has the name of the Rust one it replaced: `hplanner`, of the repo `blood_planner`, answers as `hero_planner` since 30 December 2026.
- `make install` in a repo puts **all** its programs in `~/hero/bin`.
- The list that programs use is in `blood_lab/packages/build/apps.blood`, with the old names. The deployments are beside it, in `deployments.blood`. Change them together with the table above.

| You want | Command |
|---|---|
| what is installed, what runs, what is left of before | `hlab apps list` |
| take old programs and old names in hero_proc away | `hlab apps clean [--dry-run]` |
| get, build, install and start a deployment or an app | `hlab install [core \| workstation \| developer \| hboard ...]` |
| the same without building: the programs come from the build master | `hlab service core --download`; `--update` waits for the last commit |
| start, stop, restart or status of a whole deployment | `hlab service core stop` |
| which deployments there are; is all of one well? | `hlab deployments [NAME]` |
| bring all that is installed up to date | `hlab update` |
| take all apps away but `hlab`; data stays | `hlab reset` (shows it), `hlab reset --yes` |
| build and install one, and restart its service | `hlab build hboard --restart` |
| start, stop, logs by the name of the app | `hlab service start hboard` |
| push all Blood repos, `blood_lib` first | `hlab repo push all -m 'why' [--dry-run]` |
| a new machine: downloads `hlab`, which downloads the rest; with `--build` it builds all of it | `blood_lab/scripts/hlab_build.sh` |

## 2. Helper Tools & Non-App Repositories (`blood_code/*`)

These repositories in `blood_code` do not ship end-user `h*` apps:

| Repository | Output | Purpose |
|---|---|---|
| `blood_lib` | Libraries + `blood-ui-mcp` | Shared Blood libraries (`rpcbin`, `store`, `command_line`, `ui_debug`, `webrpc`, `openrpc`, `docgen`, `zstd`, `fonts` and more) and the UI debug MCP helper |
| `blood_skills` | Skills collection | Agent skills for working with Blood in Hero |
| `blood_release` | Packages | The minimal local Hero as `.deb`, `.tar.gz` and for macOS |
| `blood_freeflow` | Specification | Freeflow as a native program; no code yet |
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

## 4. Connect to the Build Master

**Downloads need only `https://builds.twin.tf`. All else goes through `hero_router`:** the build master has no network node and no key of its own, and `hbuildmaster node` and `hbuildmaster at` do not exist.

| You want | Use |
|---|---|
| an app that is built | `curl -fsSL https://builds.twin.tf/latest/install.sh \| sh -s -- hnav`, or `hlab service NAME --download` |
| is my commit there? | `curl -fsS https://builds.twin.tf/latest/development/linux-x86_64/VERSIONS` |
| builds, logs, start one, on its own machine | `hbuildmaster builds`, `log SID`, `build REPO` |
| the same from another Hero | `hnav NAME:blood_buildmaster/builds`, or a call to `/NAME/blood_buildmaster/api/<domain>/rpc` at your own router. That Hero must give your router's key a grant; starting a build needs an admin |

The Rust repos are built by the older farm: /skill:hero_build_farm. Details: `blood_buildmaster/docs/blood_buildmaster_manual/03_feature_guides/08_connect.md`.

## 5. Naming Rules for New Blood Apps

1. **Prefix with `h`** followed by a short, memorable lowercase name (`hnav`, `hoffice`, `hbiz`, `hcal`, `hchat`, `hmail`, `hcontacts`, `hplanner`, `hlab`, `hcode`, `hfoundry`, `hboard`, `hpub`, `hoschema`).
2. **Never collide** with an existing name in the table above or with Rust `hero_*` binaries in `~/hero/bin`.
3. **No ending for the service:** `hboard`, not `hboard_server`. Only the window gets one: `hboard_ui`.
4. **Update this skill** whenever a new `blood_code/*` repository adds an installable binary or renames one.
