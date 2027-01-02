# Blood Ledger — Databases & State Modeling

Use this subskill when designing schemas, writing `store` queries, debugging replay/state-root mismatches, or deciding how to combine on-ledger state with off-ledger Hero databases.

## 1. How storage actually works in a ledger app

Ledger apps do **not** connect to an external DB server. Each app process boots with:
- `sql.sqlite.Memory` — in-memory SQLite engine holding OSIS tables and secondary indexes.
- `store.Place.Memory(NAME, mem)` — tracks canonical writes, provides per-call savepoints (`mark()` / `back(mark)`), and emits the deterministic write set (`take_writes()`) per block.
- `ledger.Tree` — applies the block's writes to a Merkle tree, producing `turn.root` (SHA-256) compared across nodes (`hledger dev same <app>`).

On startup, every node replays all committed blocks for the app from block 1 into a fresh in-memory database. Failed calls roll back atomically via `store.Place.back(mark)`. Readers acquire the block gate (`gate` mutex), so reads never see half-applied blocks.

## 2. Defining tables in `.oschema`

```text
# One row per entry. [rootobject]
Entry = {
  full_key:   str @nonblank @index   # composite lookup key "<space>:<key>"
  space:      str @index             # secondary index for listing
  key:        str
  value:      str
  is_deleted: bool
}
```

- `[rootobject]` in the comment above a struct creates an OSIS table with an automatic deterministic `sid: Option<str>` primary key and generated read RPCs (`<row>_get`, `<row>_list`, `<row>_list_full`, `<row>_find`, `<row>_count`).
- Enums use string-union syntax (`Status = "open" | "closed"`), generating PascalCase Blood variants (`.Open`, `.Closed`).
- Generated row **write** RPCs (`*_set`, `*_delete`) are blocked on the ledger because `Work.own()` only admits your service's explicit methods.
- Every new `[rootobject]` must have an `impl store.Rules for MyRow {}` line added manually in `app/<domain>_rules.blood` (created once by `oschema gen`), where you may optionally implement `fn before(mut x: Self) fails { rpcbin.Fault }` to enforce row-level invariants.

## 3. `store` query & mutation reference

| Operation | Pattern | Notes |
|---|---|---|
| Insert/update (get row + `sid`) | `store.put(row)?` | Allocates deterministic `sid` when `row.sid` is `.None`. |
| Insert/update (get `sid` only) | `let _ = store.set(row)?` | Faster when caller does not need the full struct back. |
| Lookup by `sid` | `store.find<Row>(sid)?` | Returns `Option<Row>`. |
| Lookup by `@index` field | `store.having<Row>([store.word_cell("field", val)])?` | Field **must** have `@index` in `.oschema`. |
| Scan all rows | `store.all<Row>()?` | Only for singletons (`Mint`, `Desk`) or tightly bounded tables. |
| Delete by `sid` | `store.delete<Row>(sid)?` | **Never** delete rows exposed via `Work.fact()`. |

### Proven modeling patterns
- **Composite keys:** concatenate normalized parts into a single `@index` string (`"${space}:${key}"`, `"${app}:${payout_sid}"`) and query with `store.word_cell`.
- **Singletons:** `let all = store.all<Mint>()?; if all.len() > 0 { all[0].clone() } else { Mint {} }`.
- **Deterministic pagination:** always call `.sort()` on derived vectors and clamp `limit` (e.g. `<= 1000`) before `.slice(from_, from_ + take)`.
- **Immutable `fact()` rows:** rows returned by `Work.fact(kind, sid)` (e.g. `Payment`, `Payout`) must store `height: on_ledger.Ledger.height()` and must **never** be mutated or deleted—otherwise replaying older blocks in dependent apps will diverge.

## 4. Schema evolution rules

Because new nodes replay from block 1:
- **Safe:** add a new `[rootobject]` struct; add a new method gated with `on_ledger.since(N)?`; branch existing logic on `on_ledger.Ledger.version()`.
- **Forbidden:** change parameter/return types of an existing method (breaks method ID hash) or change/remove fields of an existing `[rootobject]` (breaks binary decoding of historical rows). Add a new method or row type beside the old one instead.

## 5. On-ledger DB vs off-ledger Hero DBs

| Data category | Where to store it |
|---|---|
| Shared balances, ownership, votes, roles, escrow state, audit proofs | **On-ledger** (`sql.sqlite.Memory` + `store`) |
| Private/encrypted records, PII, credentials | **Off-ledger** (`/skill:hero_db` / `blood_db` or `hrouter` secrets) |
| Large files, PDFs, media, Git/Foundry repos | **Off-ledger** (`/skill:blood_foundry`), store only `sha256` + `uri` commitment on-ledger |
| Full-text / vector search, analytics dashboards | **Off-ledger** (`blood_indexer` / `blood_db`) fed by polling ledger `@readonly` methods |
