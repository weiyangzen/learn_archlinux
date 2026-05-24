# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/data/shadow

Source group: `group-005216-b7f625f38941`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/data/shadow`

**Purpose**
- Test fixture `shadow` file for a **failure-path** case in `chpasswd-PAM` (`05_chpasswd-e_time_0`).
- Provides controlled account-aging/password-state data for the test harness.

**Important symbols / configuration**
- Uses standard `/etc/shadow` 9-field format:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- Notable password field values:
  - `*` and `!` (locked/non-login accounts).
  - `root` has a hash-like value (`$1$...`), while `lp` and `nobody` have literal `test2` / `test` strings (intentionally non-production-like test data).
- Aging fields vary:
  - Most system users: `lastchg=12977`, `min=0`, `max=99999`, `warn=7`.
  - `root`: `lastchg=12991`.
  - `lp` and `nobody`: empty `lastchg` (`::0:99999:7:::`), likely significant for the failure scenario.

**Dependencies**
- Consumed by Shadow test framework under `tests/failures/chpasswd-PAM/...`.
- Semantics depend on shadow-utils parsing plus PAM path used by `chpasswd`.

**Integration role**
- Acts as baseline identity database input for this specific failure case.
- The mix of locked accounts, hashed entry, plaintext-like entries, and empty aging fields is likely designed to trigger/validate error handling around `chpasswd -e` and time/aging behavior.

**Risks**
- Easy to misread as real credential policy; this is synthetic test data.
- Plaintext-like password fields (`test`, `test2`) are unsafe outside isolated tests.
- Empty `lastchg` behavior can be implementation-sensitive; brittle if parser assumptions change.

**Study notes**
- Cross-check this fixture with the test driver/expected output in the same case directory to confirm exactly which field combination causes the intended failure.
- Verify how `chpasswd -e` treats non-hash password tokens and empty aging fields in PAM mode.

