# Blood Ledger — Caller Identity & App Security

Use this subskill whenever implementing authorization, auditing write methods, setting up client spending rules, or writing security tests for a `blood_ledger` app.

## 1. How caller identity is proven

Every write call enters a committed block signed with **both** Ed25519 and ML-DSA-65 by the caller's `hledger client` or `hrouter`. Every node independently re-verifies both signatures during block execution, derives the 64-hex address from the public keys, checks the app's on-ledger `admins` list, and constructs `rpcbin.SessionInfo` via `on_ledger.signed_by(address, admin)`.

**Key invariants:**
- A 64-hex address identifies a **keypair** (a client or Hero router), not a login name.
- Local OS root, validator node ownership, or `hrouter` admin rights grant **zero** privileges inside a ledger app.
- Read methods (`@readonly` and generated `*_get`/`*_list`) are **unsigned**; `on_ledger` passes `on_ledger.a_reader()` (`user_key = .None`, `anonymous = true`). Calling `on_ledger.caller()?` in a read always fails. Pass queried addresses as explicit parameters.
- **Nothing on a ledger is secret.** Every validator and follower stores all rows in plaintext. Never gate privacy behind a read method; keep confidential data off-ledger (`/skill:blood_ledger_db`).

## 2. Caller helpers (`lib/on_ledger/who.blood`)

| Helper | Purpose |
|---|---|
| `on_ledger.caller()?` | Returns the verified 64-hex signer address; fails with `-32054` on unsigned reads. |
| `on_ledger.is_admin()` | `true` iff signed AND signer is in the app's on-ledger `admins` list (`app_set`). |
| `on_ledger.only_admin()?` | Rejects unless `is_admin()` is `true`. |
| `on_ledger.only(addrs)?` | Rejects unless `caller()?` is in `addrs`; returns `caller()`. |
| `on_ledger.is_address(s)` | Validates 64 lowercase hex characters before transferring funds or ownership. |

## 3. Standard authorization patterns

1. **App-wide admin (`coin.mint`, `coin.app_add`):** start method with `on_ledger.only_admin()?`.
2. **Owner-only mutation:** store `owner: on_ledger.caller()?` on create; guard mutations with `let _ = on_ledger.only([row.owner.clone()])?`.
3. **Caller-funded actions:** never accept a trusted `from`/`sender` parameter—always derive the actor from `on_ledger.caller()?`.
4. **Payment fact checks (`names_live.blood`):** verify `p.receiver == "app:<app>"`, `p.sender == on_ledger.caller()?`, and record `UsedPayment` so nobody can front-run or replay another user's payment sid.
5. **Multi-admin resources (`examples/registers/kvs_live.blood`):** store `admins: [str]`, check `s.admins.contains(on_ledger.caller()?)`, and enforce `s.admins.len() > 1` on removal so no resource becomes permanently orphaned.
6. **Nested role groups (`examples/registers/groups_live.blood`):** use roles (`Observer` / `Member` / `Coordinator`), prevent sub-group cycles (`holds`), and enforce a manageability invariant (`stay_managed`) before removing/demoting coordinators.

## 4. Mandatory security audit checklist

Before shipping any ledger app, verify every single item:

- [ ] Every non-`@readonly` method begins with an explicit caller check (or is intentionally public and bounded).
- [ ] `Work.own()` exposes **only** explicit service methods—never generated `*Rows` write methods.
- [ ] No write method trusts a caller-supplied `sender`/`owner` field without matching `on_ledger.caller()?`.
- [ ] All recipient/owner address inputs are validated with `on_ledger.is_address(...)` (or explicit `app:<allowed_name>`).
- [ ] Cross-app `coin` payments verify `sender == caller()`, `receiver == "app:<this_app>"`, and mark `UsedPayment`.
- [ ] All string lengths, vector counts, and pagination limits are bounded; arithmetic checks for overflow before add/mul.

## 5. Client spending limits & `-32090` approvals

Local processes under the same OS account share access to client sockets (`~/hero/var/sockets/<name>/`) and `hrouter`. Protect keys with:
- `hledger client add <name> --start start.json --free <N> --pay-a-day <AMT>`
- `hrouter` group `rules`: `ask_above`, `most_a_day`, `calls_a_day` (unlisted write methods always ask).
- Separate untrusted users onto separate OS accounts (or separate Heroes); every `hledger client add <name> --start start.json` already creates its own keypair, limits, and built-in Mycelium node for separate identities on one machine.
- Handle `-32090` (waiting for user yes — approve via `hledger client yes <name> <id>` or `hnav --app hero_router/ledgers` and retry within 10 minutes) and `-32091` (denied — abort).

## 6. Required negative tests

Use `on_ledger.signed_by(addr, admin)` and `on_ledger.a_reader()` in `app/<app>_tests.blood`:
1. Non-admin calling admin methods → rejected.
2. Non-owner mutating another user's row → rejected, row unchanged.
3. `on_ledger.a_reader()` calling a write method → fails with `"nobody signed this"`.
4. Attacker attempting to claim another user's `coin` payment sid or replay an already-used sid → rejected.
5. Error mid-method after a partial write → `store.Place.back(mark)` leaves database completely unchanged.
