# Blood Ledger in Hero OS

Use this subskill when connecting `blood_ledger` into Hero OS: `hrouter` (`blood_router`), `hnav` (`blood_navigator`), `hproc` (`blood_proc`), `hflow` (`blood_reflex`), `hproxy` (`blood_proxy`), `blood_db`, `blood_foundry`, and multi-Hero Mycelium clusters.

## 1. A client on the Hero: nothing to register

**`hledger client` signs; `hrouter` has no key and only passes calls on.** Every client that runs on a Hero is shown by its router by itself, so each app gets `/<client>/<app>/api/<domain>/rpc`:

```bash
hledger client add workledger --start start.json --free 200 --pay-a-day 10000000000
```

- Above `--free` (other writes) or `--pay-a-day` (`coin/transfer`) a call returns `-32090` until you say yes in `hnav --app hero_router/ledgers`, with `hledger client yes workledger 1`, or with `hrouter call hero_router ledgers call_answer '{"req":{"group":"workledger","id":1,"yes":true}}'`.
- Only this Hero and its own admins get through the router; other Heroes and visitors through a proxy are refused.

```bash
hrouter call hero_router ledgers ledger_group_list_full                 # clients: address, apps, limits
hrouter call hero_router ledgers group_copies '{"name":"workledger"}'   # copies, the fastest first
hrouter call hero_router ledgers calls_last '{"name":"workledger"}'     # what it signed
hrouter call hero_router ledgers key_out '{"req":{"text":"","password":""}}'  # the key of a router that still signed, as a file for `client add --key`
```

`ledger_group_set`, `key_copy`, `key_restore` and rules for each method are gone.

## 2. Embedded `hnav` screens (`happs2/`)

Place screens in `services/<app>/happs2/<screen>/` (`happ.otoml` + `views/main.hview`; see `/skill:hview_write`). `make build`/`make release` embeds them into the app binary.

```bash
hnav --check services/<app>/happs2/<screen>
hnav --app workledger:<app>/<screen>       # opens screen straight from the ledger
hnav --app hero_router/ledgers             # wallet, address, pending -32090 approvals
```

Key rules for ledger `hview` screens:
- `happ.otoml` uses OTOML (`O:` on line 1, `format = "hero.happ/1"`, `[needs]` listing `services = ["<app>", "hero_router"]`, `rpc = ["<app>.<domain>.*", "hero_router.ledgers.key_address"]`, `mutating = true`).
- Fetch the user's address in an `action` via `hero_router.ledgers.key_address()` (polled with `every 1s` while `me == ""`) and guard user queries with `when me != ""`.
- Map error `-32090` on a single-line `fn`: `fn told(code: int, m: string) -> string = code == -32090 ? "Say yes in Ledgers, then click again." : m`.
- Use `on click` on buttons (not form `on submit`), and always validate with `hnav --check services/<app>/happs2/<screen>`.
- Security model: the client takes the screen that so many nodes carry that at least one of them is honest. A screen can only call the apps of its ledger, `key_address` and `calls_last`: never approve its own calls or reach other Hero services.

## 3. One client for each identity

- It is the same `hledger client` with or without a Hero; each has its own keypair, limits and Mycelium node.
- Give an automation agent a client of its own with small `--free` and `--pay-a-day`.

## 4. Programming on the ledger with `hflow` (`hero_reflex`)

Ledger Blood apps cannot make network calls, read private data, or span two separate apps in one call. Use `.hflow` flows (`/skill:hflow`) on `hero_reflex` whenever you need off-ledger orchestration, multi-block cross-app workflows, or Hero OS integrations:
- **Discover typed signatures:** `curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock http://local/<client>/<app>/hflow/<domain>/interface.hflow`.
- **Target the client with `node <client>`** on each ledger step (e.g. `paid = coin.coin.transfer(...)` with `node workledger`, followed by `escrow.escrow.open_job(...)` with `node workledger` and `after paid` so it runs in a later block).
- **Never embed `bash`/`curl`/`python` scripts in `.hflow`:** call typed OpenRPC methods directly and verify with `check.check_document` before `define.flow_import` / `run.run_flow`.
- **Guardrails:** set the limits of the client first; pass `"allow_mutating": false` for read-only agent flows; pass `"sealed": true` when mixing private `blood_db` data with ledger data (blocks AI services); use `loop ... max N delay 2s until ...` instead of sleeps.
- **Multi-Hero oracles:** run the same `.hflow` flow on `N` independent Heroes so each submits a signed observation to an M-of-N Blood ledger app.
- **Ledger → Off-chain:** poll `@readonly` endpoints, mirror into `blood_db` (`/skill:hero_db`) or `blood_indexer`, store large artifacts in `blood_foundry`, or send alerts via `blood_communicator`.

## 5. `hproxy` safety & production operations

- **Never expose the route of a ledger client behind an open `hproxy` door (`/skill:hero_proxy`).** Public web portals must go through a dedicated read-only mirror service; real signing users connect with their own Hero (`hrouter`/`hnav`) or `hledger client` over Mycelium.
- **Quorum sizing:** run at least **4 validator nodes** on separate Heroes (4 tolerates 1 down; 7 tolerates 2; 10 tolerates 3). Supervise with `hproc` or `systemd` (`Restart=always`, `loginctl enable-linger`).
- **Backups:** always back up client `key` files (`~/hero/var/hledger_client_<name>/key`)—lost signing keys permanently lose access to that address.
