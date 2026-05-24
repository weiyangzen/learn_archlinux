# Research: sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/data/shadow

Source group: `group-004631-8e345186c5e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/data/shadow`

**Purpose**
- Fixture `shadow` database for a `chage` test focused on interactive date handling around `EPOCH`-like values (`0`, `1`) in account-aging fields.
- Provides both baseline system users and crafted test users (`myuser1`..`myuser7`) to validate parsing/serialization behavior.

**Important symbols / configuration**
- Standard `/etc/shadow` colon format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- System accounts mostly use `lastchg=12977` and `min=0,max=99999,warn=7` (stable defaults).
- Targeted edge cases:
- `myuser1`: multiple low/zero values (`lastchg=0`, `expire=0`) plus small numeric limits.
- `myuser3`/`myuser4`: `expire` set to `0` vs `1`.
- `myuser5`/`myuser6`/`myuser7`: `inactive` set to `0`/`1`, with other fields constant.
- Password hashes use `$1$...` (MD5-crypt style), while some system users are locked (`*` or `!`).

**Dependencies**
- Consumed by Shadow suite test harness and `chage` account-aging logic.
- Semantics depend on Shadow’s interpretation of numeric day fields (days since Unix epoch) and empty vs zero-valued fields.

**Integration role**
- Acts as deterministic input state for test `28_chage_interactive_date_EPOCH`.
- Lets the test compare how interactive `chage` updates dates when existing records already contain epoch-boundary values.

**Risks**
- `0` can be semantically tricky (epoch date vs “special/unset” depending on field and implementation path).
- Date behavior can vary if code paths mix raw day counts with formatted dates.
- Fixture contains real-looking hashes; even in tests, this can normalize weak hash formats.

**Study notes**
- Track each field independently: `lastchg`, `inactive`, and `expire` are the key differentiators here.
- For this test family, verify round-trip behavior: interactive input → stored numeric day value → display output.
- Compare accounts differing by only one field (`myuser3` vs `myuser4`, `myuser5` vs `myuser6`) to isolate parser behavior.

