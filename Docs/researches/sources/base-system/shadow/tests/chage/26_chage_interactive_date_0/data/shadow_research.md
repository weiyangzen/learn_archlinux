# Research: sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/data/shadow

Source group: `group-004625-9e6539074d46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/26_chage_interactive_date_0/data/shadow`

**Purpose**
- Test fixture for `shadow`’s `chage` test case `26_chage_interactive_date_0`.
- Represents a synthetic `/etc/shadow` database used to validate how interactive `chage` handles date-like inputs involving `0`.

**Important symbols / configuration**
- Standard shadow format per line: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- System accounts mostly use `*`/`!` passwords and long-lived aging defaults (`0:99999:7` style), serving as background noise/stability.
- Target test users encode edge-case aging values:
  - `myuser1`: `lastchg=0`, plus tight aging window (`min=13`, `max=14`, `warn=9`, `inactive=35`, `expire=0`).
  - `myuser3` vs `myuser4`: differ mainly in `expire=0` vs `expire=1`.
  - `myuser5` vs `myuser6`/`myuser7`: exercise `inactive=0` vs `inactive=1`.
- These `0/1` values are the key knobs for boundary behavior in date/expiry logic.

**Dependencies**
- Consumed by the shadow test harness for `chage` (likely copied as test `/etc/shadow` input).
- Depends on `chage`/shadow parser semantics for day-count fields (days since Unix epoch for relevant date fields).

**Integration role**
- Acts as deterministic input state so the test can verify exact `chage` interactive transformations and interpretations of `0`.
- Complements command-driven tests by targeting prompt-based flow and parsing.

**Risks / gotchas**
- `0` in aging/expiry fields is historically sensitive and may be interpreted differently across tools/versions; this fixture is explicitly probing that.
- Date interpretation can be brittle if test expectations assume one strict semantic for `0`.
- Contains real-looking password hashes (test-only), which is fine in fixture scope but should never be reused elsewhere.

**Study notes**
- Focus review on how `chage` maps interactive `0` to `inactive`/`expire` fields and whether it preserves, clears, or normalizes values.
- Compare behavior across users with only one-field delta (`0` vs `1`) to isolate intended semantics.
- Keep in mind empty field (`""`) vs literal `0` distinction; this fixture includes both patterns.

