# Research: sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/default/useradd

Source group: `group-007484-cec4c748526b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `/etc/default/useradd` in the Shadow `usertools` test case `44_usermod-l_existing_username`.
  - Defines deterministic default account-creation parameters so test behavior is controlled and reproducible.

- **Important symbols/config**
  - `SHELL=/bin/foobar`: default login shell (intentionally unusual/nonstandard path).
  - `GROUP=10`: default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default base home directory for new users.
  - `INACTIVE=12`: disable account 12 days after password expiry.
  - `EXPIRE=2007-12-02`: fixed default account expiration date.
  - Commented knobs: `SKEL` and `CREATE_MAIL_SPOOL` indicate optional defaults not enabled here.

- **Dependencies**
  - Consumed by Shadow `useradd(8)` default-file parsing logic.
  - Relies on expected key names and value formats (`YYYY-MM-DD` for `EXPIRE`).
  - Depends on test harness mounting/using this file as `/etc/default/useradd` inside the test environment.

- **Integration role**
  - Supplies environment defaults for account operations that may occur during the test setup/execution.
  - Even though the case targets `usermod -l`, this file ensures any `useradd` calls in setup follow known values.

- **Risks / fragility**
  - `SHELL=/bin/foobar` may fail if a code path validates shell existence.
  - Historical fixed `EXPIRE` date can trigger immediate-expired-account behavior depending on code path.
  - `GROUP=10` assumes group ID semantics that may differ across environments if isolation is weak.

- **Study notes**
  - Check the corresponding test script to confirm whether `useradd` is actually invoked and which defaults are exercised.
  - Compare with sibling test fixtures to identify which fields are intentionally varied for this scenario.
  - Verify parser behavior for absent options (`SKEL`, mail spool) versus explicit defaults.

