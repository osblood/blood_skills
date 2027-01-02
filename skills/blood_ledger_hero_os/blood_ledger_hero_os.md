# Blood Ledger in Hero OS

Use this subskill when connecting `blood_ledger` into Hero OS: `hrouter` (`blood_router`), `hnav` (`blood_navigator`), `hproc` (`blood_proc`), `hflow` (`blood_reflex`), `hproxy` (`blood_proxy`), `blood_db`, `blood_foundry`, and multi-Hero Mycelium clusters.

## 1. Registering a ledger group in `blood_router`

Register the ledger once so every app on it gets a standard Hero Router route (`/<group>/<app>/api/<domain>/rpc`):

```bash
hrouter call hero_router ledgers ledger_group_set '{"data":{
  "name": "workledger",
  "ledger": "hledger",
  "nodes": [{"hero": "", "service": "hledger", "apps": "{app}"}],
  "apps": [],
  "rules": [
    {"method": "coin/transfer", "amount": "input.amount",
     "ask_above": 1000000000, "most_a_day": 10000000000, "calls_a_day": 200}
  ]
}}'
```

- `hero: ""` targets a local `hledger` node (one local node advertises the rest). For remote nodes, pass each remote Hero's 64-hex router key and grant access on the remote Hero.
- `apps: []` auto-discovers all apps on the ledger (~30s).
- Any write method not listed in `rules` returns `-32090` until approved via `hnav --app hero_router/ledgers` or `hrouter call hero_router ledgers call_answer '{"id":1,"allow":true}'`.

Essential router commands:
```bash
hrouter call hero_router ledgers key_address '{}'                       # Hero's 64-hex ledger address
hrouter call hero_router ledgers key_copy '{"password":"strong-pass"}'  # encrypted key backup (CRITICAL!)
hrouter call hero_router ledgers group_copies '{"name":"workledger"}'   # fastest nodes + skipped reasons
hrouter call hero_router ledgers calls_last '{"name":"workledger"}'     # audit log of signed calls
```

Failover guarantee: if a node drops mid-write, `hrouter` queries another node for the call ID before retrying, preventing duplicate payments.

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
- Security model: `hrouter` trusts local node screens (binary hash-checked) or requires a strict majority of remote nodes to match. Ledger screens are sandboxed to `/<group>/hero_router/` and can only call apps of their ledger plus read-only wallet status—never approve their own calls or access other Hero services.

## 3. Standalone `hledger client` vs `hrouter`

- Use **`hrouter` ledger groups** on Hero OS machines for unified routing, `hnav` UIs, and Hero tooling.
- Use **`hledger client`** on headless servers/CI or when an automation agent needs an isolated signing identity with a tight `--free`/`--pay-a-day` budget.
- Use multiple named **`hledger client add <name> --start start.json`** processes (each gets its own keypair, limits, and Mycelium node) when you need separate identities alongside a Hero OS machine's default `hrouter` key.

## 4. Programming on the ledger with `hflow` (`hero_reflex`)

Ledger Blood apps cannot make network calls, read private data, or span two separate apps in one call. Use `.hflow` flows (`/skill:hflow`) on `hero_reflex` whenever you need off-ledger orchestration, multi-block cross-app workflows, or Hero OS integrations:
- **Discover typed signatures:** `curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock http://local/<group>/<app>/hflow/<domain>/interface.hflow`.
- **Target the ledger group with `node <group>`** on each ledger step (e.g. `paid = coin.coin.transfer(...)` with `node workledger`, followed by `escrow.escrow.open_job(...)` with `node workledger` and `after paid` so it runs in a later block).
- **Never embed `bash`/`curl`/`python` scripts in `.hflow`:** call typed OpenRPC methods directly and verify with `check.check_document` before `define.flow_import` / `run.run_flow`.
- **Guardrails:** set `hrouter` spending `rules` first; pass `"allow_mutating": false` for read-only agent flows; pass `"sealed": true` when mixing private `blood_db` data with ledger data (blocks AI services); use `loop ... max N delay 2s until ...` instead of sleeps.
- **Multi-Hero oracles:** run the same `.hflow` flow on `N` independent Heroes so each submits a signed observation to an M-of-N Blood ledger app.
- **Ledger → Off-chain:** poll `@readonly` endpoints, mirror into `blood_db` (`/skill:hero_db`) or `blood_indexer`, store large artifacts in `blood_foundry`, or send alerts via `blood_communicator`.

## 5. `hproxy` safety & production operations

- **Never expose a signing `hrouter` ledger route behind an open `hproxy` door (`/skill:hero_proxy`).** Public web portals must go through a dedicated read-only mirror service; real signing users connect with their own Hero (`hrouter`/`hnav`) or `hledger client` over Mycelium.
- **Quorum sizing:** run at least **4 validator nodes** on separate Heroes (4 tolerates 1 down; 7 tolerates 2; 10 tolerates 3). Supervise with `hproc` or `systemd` (`Restart=always`, `loginctl enable-linger`).
- **Backups:** always back up client `key` files (`~/hero/var/hledger_client_<name>/key`) or `hrouter` `key_copy` exports—lost signing keys permanently lose access to that address.
