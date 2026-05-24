# Research: sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/data/shadow

Source group: `group-008153-246807cb8f1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/data/shadow`

**Purpose**
- Test fixture for `/etc/shadow` state in a `usermod` test case (`35_usermod-f_no_shadow_entry`).
- Provides baseline account aging/password metadata that the test mutates or validates.

**Important symbols / configuration**
- Standard shadow format per line: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a hashed password (`$1$...`), while many system users use locked markers (`*` or `!`).
- Key test subject appears to be:
  - `foo:oldpass:@TODAY@:0:99999:7:42::`
  - Notable fields: `lastchg=@TODAY@` (template token), `inactive=42`.
- `@TODAY@` indicates this fixture is templated, not static.

**Dependencies**
- Consumed by shadow/usermod test harness and file-parsing logic for shadow entries.
- Depends on preprocessing/substitution of `@TODAY@` to current day index before assertions.

**Integration role**
- Acts as input data for a usermod scenario around `-f` (inactive days field), likely validating behavior against preexisting `inactive` data.
- Works alongside sibling fixture files in the same test directory (e.g., likely `passwd`, expected outputs, driver scripts).

**Risks / edge cases**
- If `@TODAY@` is not substituted, parser/behavior may diverge or test may fail non-deterministically.
- Mixed lock markers (`*` vs `!`) can affect expectations if test logic assumes one lock style.
- Test name says “no_shadow_entry”, but this fixture includes `foo`; verify target username and companion fixtures to avoid misreading intent.

**Study notes**
- Confirm which account usermod operates on in this case.
- Trace expected post-command `inactive` field changes vs `foo`’s initial `42`.
- Cross-check harness date handling to ensure deterministic `lastchg` semantics.

