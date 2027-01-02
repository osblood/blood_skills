# Blood Ledger (`hledger`)

`blood_ledger` (`hledger`) is a quantum-safe (Ed25519 + ML-DSA-65), permissioned BFT ledger written in Blood. Every app on the ledger is an ordinary OSchema Blood service running beside `hledger` with a deterministic in-memory SQLite + `store` state machine, cryptographic caller identity, and optional embedded `happs2/` UI screens.

## Two ways to program on Blood Ledger (choose the right layer)

| Layer | Where it runs | Use it for |
|---|---|---|
| **Blood app** (`/skill:blood_ledger_app`) | Inside consensus on every validator node (`sql.sqlite.Memory` + `store`, Merkle root) | Shared rules, `coin` custody/escrow, `on_ledger.caller()` auth, roles/groups, M-of-N quorums, immutable `fact()` proofs. Zero network/secrets/IO; updates require versioned binary rollout (`on_ledger.since`). |
| **`hflow` flow** (`/skill:hflow` + `/skill:blood_ledger_hero_os`) | Off-ledger on your Hero's `hero_reflex` engine, targeting `<client>` via `node <client>` through `hrouter` | Multi-step cross-app orchestration (`coin.transfer` → `escrow.open_job` → `hero_db`), external APIs/email/AI/`blood_foundry`, private data, reporting, and multi-Hero oracle workers. Instant `check_document` → `flow_import` → `run_flow`; bounded by the limits of the client (`-32090`). |

Best practice for real products: keep minimal custody and verification rules in a small **Blood app**, and orchestrate external services, private DBs, and multi-block workflows in **`hflow`** beside it.

## Subskills (load what your task needs)

| Subskill | Load when you need to… |
|---|---|
| `/skill:blood_ledger_app` | Scaffold a new app (`new_app.sh`), write `.oschema` + `*_live.blood` + `Work`, accept/release `coin` payments (`Ledger.fact`), test without a ledger, upgrade `v1` → `v2` (`on_ledger.since`), or release to a ledger. |
| `/skill:blood_ledger_security` | Identify callers (`on_ledger.caller()`, `only_admin()`, `only()`), design roles/groups, enforce client spending limits & `-32090` approvals, audit write methods, or write negative security tests (`signed_by`, `a_reader`). |
| `/skill:blood_ledger_db` | Model `[rootobject]` tables and `@index` queries (`sql.sqlite.Memory` + `store.Place.Memory`), use atomic rollbacks, expose immutable `fact()` rows, or split on-ledger state vs off-ledger DBs (`blood_db`, `blood_foundry`, SQLite). |
| `/skill:blood_ledger_hero_os` | Use a ledger client behind `hrouter` (`blood_router`), open/verify `happs2/` screens in `hnav`, bridge off-chain workflows via `hflow` (`blood_reflex`), protect `hproxy` doors, or run multi-Hero Mycelium clusters with `hproc`. |

Related language and platform skills: `/skill:blood`, `/skill:blood_use`, `/skill:blood_oschema`, `/skill:blood_service`, `/skill:blood_mycelium`, `/skill:hview_write`.

## Mental model in 60 seconds

1. **Smart contracts = OSchema Blood apps:** on Blood Ledger, an OSchema app *is* a smart contract (deterministic state machine + typed ABI + `msg.sender` = `on_ledger.caller()` + `block.timestamp` = `TurnClock` + `block.number` = `Ledger.height()` + atomic rollback + zero gas fees + zero reentrancy). OSchema Blood apps work today; dynamic user-authored CEL rule rows are a planned design and NOT built yet.
2. **Consensus (`hledger`):** permissioned writers (use at least 4 nodes; BFT quorum needs `> 2/3` of writers) agree on ordered blocks of signed calls and verify every app binary by SHA-256 before spawning it.
3. **Identity:** every write call is signed by `hledger client` (never by `hrouter`) with **both** Ed25519 and ML-DSA-65. Every node re-verifies both signatures during block execution and passes the verified 64-hex address to `on_ledger.caller()?`. Reads (`@readonly` and generated `*_get`/`*_list` row queries) are unsigned and anonymous.
4. **Database:** each app replays committed blocks from block 1 into `sql.sqlite.Memory` + `store.Place.Memory` and computes a SHA-256 Merkle root (`ledger.Tree`) per block. Failed calls roll back atomically via `store.Place.back(mark)`.
5. **Determinism:** `Work.answer` strips network, host filesystem, randomness, and wall clock. Time comes from `TurnClock` (committed block timestamp); `std.sys.Fs` is `MemFs`.
6. **Hero OS & standalone:** works standalone (`hledger client` exposing `rpc.sock` + `rpc_bin.sock` with built-in Mycelium) or inside Hero OS (`hrouter` `/<client>/<app>/api/<domain>/rpc` + `hnav --app <client>:<app>/<screen>`).

## Reference examples in `blood_ledger`

- `blood_ledger/template/` — minimal voting app scaffolded by `blood_ledger/scripts/new_app.sh`.
- `blood_ledger/examples/coin/` — fungible token (`mint`, `transfer`, `burn`, `app_add`, `collect`, `fact("payment", sid)`).
- `blood_ledger/examples/names/` — domain registry & auctions with `coin` payment verification (`Ledger.fact`), payouts, and time-based unit tests (`names_tests.blood`).
- `blood_ledger/examples/registers/` — multi-domain app (`groups` + `kvs` + `providers`) showing intra-block cross-domain calls, role hierarchies, and structured `rpcbin.declared` errors.

## Essential CLI & test commands

```bash
# In ~/hero/code/blood_ledger: check, unit tests, crypto tests, integration tests
blood --all-errors check
blood test
make test-real        # 4 nodes + 4 clients on localhost
make test-members     # membership changes, multi-admin apps, crash voting
make test-apps        # app rules + live upgrade under load
make test-manual      # verifies manual app-building steps
make test-e2e         # 5 isolated containers (3 nodes + Ann + Bob)

# Local 4-node dev ledger (built straight into hledger — no shell scripts)
hledger dev up [--nodes 4] [--ledger NAME] [--client NAME] [--port 47820]
hledger dev app coin target/hcoin [VERSION [LATER]]
hledger dev me
hledger dev money <ADDRESS> [AMOUNT]
hledger dev call coin total_supply '{}'
hledger dev same coin
hledger dev status
hledger dev screens
hledger dev down

# Standalone client lifecycle
hledger client add alice --start start.json --free 100 --pay-a-day 5000000000
hledger client list
hledger client call alice coin balance_of '{"owner":"<64-hex>"}'
hledger client asked alice
hledger client yes alice 1
```

## Documentation

Full manual, specs, and research live in `blood_ledger/docs/` and are published live at `https://publisher.twin.tf/ledger/`.
