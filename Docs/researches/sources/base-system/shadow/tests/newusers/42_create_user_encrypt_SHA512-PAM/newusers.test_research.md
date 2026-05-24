# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/newusers.test

Source group: `group-006756-f322b62cb771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/config.txt`

- **Purpose**: No executable/content logic here; file is empty (`0` bytes).
- **Important symbols/configuration**: None defined in this file.
- **Dependencies**: None directly; behavior comes from sibling `config/etc/*` files consumed by shared test helpers.
- **Integration role**: Acts as a manifest placeholder in the test-case directory layout used across `tests/newusers/*` cases.
- **Risks**: Easy to misread as missing data; actual test configuration is in `config/etc/pam.d/*` and baseline account files, not this file.
- **Study notes**: Treat as structural metadata for consistency with the suite, not as a source of runtime settings.

## FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/newusers.test`

- **Purpose**: End-to-end functional test verifying `newusers` creates user entries and stores password hashes using SHA512 when PAM config requests it.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`: imports `save_config`, `change_config`, `restore_config`.
  - `. ../../common/log.sh`: imports `log_start`, `log_status`.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on abnormal exit.
  - `newusers data/newusers.list`: primary action under test.
  - `../../common/compare_file.pl ...`: validates `passwd`, `group`, `shadow`, `gshadow` against expected templates (including hash verification and `@TODAY@` expansion in shadow).
- **Dependencies**:
  - External binaries: `newusers`, shell utilities, and tools invoked by `compare_file.pl` (`openssl`, `mkpasswd`, `diff`).
  - Test fixtures under this case directory:
    - PAM setup (`config/etc/pam.d/common-password` with `pam_unix.so ... sha512`; `config/etc/pam.d/newusers` includes `common-password`).
    - Expected outputs in `data/*`.
- **Integration role**: One case in a large numbered `newusers` matrix; this variant specifically validates PAM-driven SHA512 hashing path (distinct from non-PAM SHA512 case).
- **Risks**:
  - Host-coupled test: writes real `/etc/*` during run and relies on successful restore.
  - Environment sensitivity: depends on PAM/module behavior and availability of hash tools.
  - Trap on signal/exit edge cases could still leave partial state if restore fails.
- **Study notes**:
  - The actual SHA512 policy is asserted indirectly through fixture + `compare_file.pl` hash checks, not by parsing PAM output.
  - Read this together with `tests/common/config.sh` and `tests/common/compare_file.pl` to understand state management and password-hash validation semantics.

