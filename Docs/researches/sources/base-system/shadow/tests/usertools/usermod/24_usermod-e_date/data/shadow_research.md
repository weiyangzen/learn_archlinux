# Research: sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/data/shadow

Source group: `group-008109-d7c38840866f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/data/shadow`

### Purpose
Test fixture for a `usermod -e` (account expiration date) scenario. This file is a synthetic `shadow` database snapshot used as input to the test case.

### Important symbols / configuration
- Format matches `/etc/shadow`: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- Most system users (`daemon`, `bin`, etc.) have locked password markers (`*` or `!`) and no explicit expire date.
- `root` has a hashed password (`$1$...`, MD5-crypt style) and no expire date.
- Target-looking account:  
  - `foo:blahblah:12977:0:99999:7::42424:`
  - Key test value is `expire=42424` (days since Unix epoch), likely used to validate date handling by `usermod -e`.
- Password field for `foo` is plaintext-like (`blahblah`) because this is test data, not production auth data.

### Dependencies
- Consumed by shadow test harness for `usermod` usertools tests.
- Parsed by code paths that read/write shadow entries (likely via shadow library/parser utilities in the project).
- Semantics depend on epoch-day conversion logic for `-e` date input/output.

### Integration role
- Acts as deterministic baseline state before running test actions.
- Ensures only intended account fields (especially `expire`) are changed/validated while unrelated entries remain stable.

### Risks / edge cases
- Fragile if parser behavior changes around empty fields (`::`) or trailing fields.
- Epoch-day interpretation can vary if test code mixes local date assumptions vs UTC day math.
- Legacy hash format in `root` line could confuse future readers, though harmless for fixture use.
- Non-hashed `foo` password may accidentally normalize differently if stricter validation is introduced.

### Study notes
- To understand expected behavior, pair with:
  - test driver/script in `24_usermod-e_date` (expected output/assertions),
  - `usermod -e` implementation handling of shadow `expire` field.
- Focus review on:
  - conversion between date strings and shadow epoch days,
  - preservation of untouched fields for non-target users.

