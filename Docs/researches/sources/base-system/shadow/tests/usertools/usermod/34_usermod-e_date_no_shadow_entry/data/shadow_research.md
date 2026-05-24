# Research: sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/data/shadow

Source group: `group-008149-afd6226a03fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/data/shadow`

### Purpose
Test fixture for a `usermod` test case (`34_usermod-e_date_no_shadow_entry`) that supplies an `/etc/shadow`-style database snapshot. It models baseline system accounts plus a `foo` user entry used by the scenario.

### Important symbols / configuration
- Shadow record format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `@TODAY@` token in `foo` entry:
  - `foo:oldpass:@TODAY@:0:99999:7::15320:`
  - Indicates template substitution at test runtime (date-dependent fixture).
- `foo` has explicit account expire value `15320` (8th field), relevant to `usermod -e` behavior testing.
- Most system users have locked/no-login password markers (`*` or `!`) and standard aging values (`0:99999:7`).

### Dependencies
- Consumed by shadow test harness under `tests/usertools/usermod/...`.
- Depends on preprocessing/substitution logic that replaces `@TODAY@`.
- Semantics depend on `usermod` parsing and writing of shadow aging/expiry fields.

### Integration role
- Acts as input state for an integration-style CLI test of `usermod`.
- Provides realistic mixed account set so updates can be validated without affecting unrelated entries.
- Supports regression coverage around date/expiry handling when shadow-entry expectations are unusual (as implied by test name).

### Risks / edge cases
- Date-token replacement failures (`@TODAY@` left literal) could produce false negatives.
- Field-position sensitivity: wrong colon alignment breaks test intent.
- Expiry value `15320` is absolute-day based; behavior may differ if test logic assumes timezone/date origin incorrectly.
- Hash/lock markers vary (`$1$...`, `*`, `!`), so parser robustness is implicitly exercised.

### Study notes
- Map `usermod -e` expectations to shadow field 8 (`expire`) and distinguish from field 3 (`lastchg`).
- Verify whether this case intentionally targets a user missing from shadow in companion `passwd` fixture (test name suggests cross-file condition).
- Track how harness normalizes “today” to keep test deterministic across run dates.

