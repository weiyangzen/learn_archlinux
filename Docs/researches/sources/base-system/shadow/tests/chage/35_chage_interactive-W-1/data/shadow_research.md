# Research: sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/data/shadow

Source group: `group-004646-36a488ba5ee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/data/shadow`

**Purpose**
- Fixture `shadow` database for a `chage` test case (`35_chage_interactive-W-1`) that appears to validate interactive handling of warning-days (`-W`) and related aging fields.
- Provides multiple account variants so the test can observe how `chage` reads/updates unset vs explicit numeric values.

**Important symbols / configuration**
- Standard `/etc/shadow` layout per line:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- Password markers used:
  - `$1$...` = MD5-crypt hash (real password hash in fixture users).
  - `*` / `!` = locked or non-login system accounts.
- Aging-field variants across `myuser*` are the key test matrix:
  - `myuser1`: trailing aging fields empty (`warn/inactive/expire` unset).
  - `myuser2`: explicit non-default policy (`min=1,max=99996,warn=5`).
  - `myuser3` / `myuser4`: explicit `expire=0` vs `expire=1`.
  - `myuser5` / `myuser6` / `myuser7`: explicit `inactive=0` vs `inactive=1` (with `myuser7` likely duplicate/control).

**Dependencies**
- Consumed by Shadow suite test tooling and `chage` parser/updater logic.
- Semantics depend on shadow-utils interpretation of empty fields, `0`, `1`, and `-1` input behavior in interactive mode.

**Integration role**
- Acts as deterministic input state for this specific test directory.
- Likely compared before/after command execution to verify that `-W -1` maps to expected “unset” behavior without corrupting adjacent aging fields.

**Risks / edge cases**
- Empty vs `0` vs `1` semantics are easy to regress; this fixture targets that risk.
- Uses legacy MD5 hash prefix (`$1$`), acceptable for test data but insecure in production.
- Day counters are historic absolute day numbers; tests must avoid assuming current date context.

**Study notes**
- When analyzing test expectations, map each `myuser*` to only fields 6–8 (`warn/inactive/expire`) first; that is where ambiguity is concentrated.
- Cross-check whether this case expects `-1` to serialize as empty field (common shadow-utils behavior) rather than literal `-1`.

