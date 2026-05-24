# Research: sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/data/shadow

Source group: `group-004977-6c83be20848b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/data/shadow`

**Purpose**
- Test fixture for `pwck` validation in the Shadow test suite (`cktools/pwck`).
- Represents a synthetic `/etc/shadow` dataset used by case `14_pwck_duplicate_entry_shadow`.

**Important symbols / configuration**
- Shadow line format present: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a real hash: `$1$...` (`$1$` indicates MD5-crypt format).
- Most system users use `*` (locked / no password login).
- `foo` uses `!` (password locked).
- Aging fields are populated consistently (`min=0`, `max=99999`, `warn=7`) for non-root entries.

**Dependencies**
- Consumed by Shadow project test tooling around `pwck` (likely alongside matching `passwd`/other fixture files in the same case directory).
- Depends on `pwck` parser/validator behavior for `/etc/shadow` semantics.

**Integration role**
- Acts as input data for an automated regression/behavior test.
- File naming suggests duplicate-entry validation context; this specific shadow snippet itself does not visibly contain a duplicate username, so duplicate conditions may be triggered by companion fixture files or broader test setup.

**Risks / edge considerations**
- Uses MD5-crypt hash marker for `root`, which is intentionally legacy-looking for fixture realism but insecure in real deployments.
- Test assumptions may be brittle if `pwck` interpretation of `*` vs `!` or aging defaults changes.
- If duplicate expectation relies on external fixture pairing, isolated reading of this file can be misleading.

**Study notes**
- Good minimal example of mixed password states in shadow entries (`hash`, `*`, `!`).
- To fully understand case `14`, inspect sibling fixtures (especially `passwd`) and expected test assertions/output.

