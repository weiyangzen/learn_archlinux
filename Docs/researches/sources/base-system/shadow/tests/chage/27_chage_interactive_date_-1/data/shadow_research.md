# Research: sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/data/shadow

Source group: `group-004628-182c4eda7886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/data/shadow`

**Purpose**
- Static `/etc/shadow` fixture for a `chage` interactive test focused on date input `-1` (directory name indicates this case).
- Encodes multiple account states so the test can verify how `chage` handles clearing vs setting date-related fields.

**Important symbols/configuration**
- Shadow field layout used throughout:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- System accounts (`root`, `daemon`, etc.) provide realistic background entries.
- Test-specific accounts (`myuser1`..`myuser7`) cover key combinations:
  - Empty `lastchg` (`myuser1`)
  - Non-default min/max/warn (`myuser1`, `myuser2`)
  - `expire` set to `0`/`1` (`myuser3`, `myuser4`)
  - `inactive` set to `0`/`1` (`myuser5`, `myuser6`, `myuser7`)
- Distinction between empty field (`::`) and numeric zero (`:0:`) is central.

**Dependencies**
- Consumed by shadow test harness for `chage` (interactive mode).
- Relies on shadow-utils parser semantics for:
  - signed/negative date inputs,
  - empty field handling,
  - numeric epoch-day interpretation.

**Integration role**
- Acts as input state before interactive `chage` operations.
- Supports assertions that `-1` maps to “unset/clear” behavior for date-like fields rather than being stored as a literal invalid date.
- Multiple `myuser*` variants let one test scenario validate several field transitions.

**Risks / fragility**
- High sensitivity to colon placement; a single missing/extra colon changes field meaning.
- Empty vs `0` semantics are easy to regress and can produce subtle behavioral bugs.
- Uses password hashes in fixture text (test-only), which may trigger security scanners/noise.

**Study notes**
- When reviewing related expected-output files, track per-user before/after at field index level, not by visual diff alone.
- Focus on transitions involving `inactive` and `expire` because `-1` behavior is most error-prone there.
- `myuser6` and `myuser7` are identical here, likely intentional for separate interactive paths leading to the same baseline.

