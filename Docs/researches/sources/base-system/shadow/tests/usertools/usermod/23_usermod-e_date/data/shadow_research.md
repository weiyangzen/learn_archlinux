# Research: sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/data/shadow

Source group: `group-008105-efdbf947b815`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/data/shadow`

### Purpose
Test fixture representing an `/etc/shadow` file for `usermod -e` (account expiration date) behavior.  
It provides baseline account aging state before the test mutates/verifies expiration for user `foo`.

### Important symbols / configuration
- Shadow record format used:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:flag`
- `foo:blahblah:12977:0:99999:7::15320:`
  - Primary test subject.
  - `expire=15320` (days since Unix epoch) is the key value likely targeted by `usermod -e` assertions.
- `root:$1$...` includes an MD5-crypt hash (`$1$`) and no explicit expire value.
- Most system accounts (`daemon`, `bin`, etc.) use `*` or `!` in password field and default aging values (`0:99999:7`), with empty expire/inactive fields.

### Dependencies
- Consumed by the Shadow test harness under `tests/usertools/usermod/...`.
- Semantics depend on Shadow suite parsers and date conversion logic (`usermod` + libshadow aging handling).
- Implicit dependency on epoch-day interpretation and locale-independent date parsing in the tested tool.

### Integration role
- Acts as deterministic input data for test case `23_usermod-e_date`.
- Ensures the test can validate:
  - parsing existing expire values,
  - rewriting expire field for `foo`,
  - preserving unrelated account records.

### Risks / edge cases
- Hardcoded day numbers (`12977`, `15320`) are opaque without conversion, reducing readability and making failures harder to diagnose.
- Mixed password markers (`*`, `!`, hash, plaintext-like `blahblah`) may hide assumptions about lock state vs. authentication format.
- If tool behavior around empty `expire` fields changes, baseline system-account lines could affect unintended assertions.

### Study notes
- Convert key epoch-day values when reviewing failures (e.g., `15320`) to confirm expected calendar date transitions.
- Check whether this test validates only `foo` mutation or full-file exact match; that determines sensitivity to unrelated line normalization.
- Compare with neighboring `usermod -e` test data files to understand accepted input variants (empty expire, set expire, locked accounts).

