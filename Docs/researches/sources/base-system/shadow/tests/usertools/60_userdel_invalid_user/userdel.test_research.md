# Research: sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/userdel.test

Source group: `group-007546-c7fd4f1c97a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config.txt`

### Purpose
Placeholder config file for this test case; currently empty.

### Important symbols/configuration
- No settings or fixtures are defined in this file as provided.

### Dependencies
- None visible from file contents.

### Integration role
- Likely part of the standard per-test directory layout, but this specific test appears to rely on shared helpers and existing baseline files instead.

### Risks
- Empty config means all behavior depends on external/common setup; assumptions are less explicit locally.

### Study notes
- Verify whether this file is intentionally empty across similar test directories or if missing fixture content was expected.

---

## `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/userdel.test`

### Purpose
Validates that `userdel` fails correctly when asked to delete a non-existent user (`fooo`), including exit code, error message, and no mutation of account databases.

### Important symbols/configuration
- `set -e`: fail fast on unexpected command errors.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default-on-exit failure handler until success path disables it.
- `save_config` / `change_config` / `restore_config`: test environment lifecycle.
- Expected return code: `6` (`test "$status" = "6"`).
- Expected stderr fixture: `data/userdel.err` compared via `diff -au`.
- Integrity checks after failure:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`
- Utility script: `../../common/compare_file.pl`
- Runtime tools: `userdel`, `diff`, `cat`, shell builtins.
- Fixture paths: `data/userdel.err`, `tmp/userdel.err`, `config/etc/*`.

### Integration role
- Negative-path user management regression test in Shadow’s `usertools` suite.
- Ensures error semantics and state immutability when target user does not exist.

### Risks
- Error-text match is strict; locale/message wording changes can break test.
- Exit code expectation (`6`) is implementation-specific and may vary across versions/patches.
- Uses real `/etc/*` paths; relies heavily on `change_config` isolation to avoid host contamination.
- Test username typo (`fooo`) is intentional but brittle if fixtures/scripts assume other names.

### Study notes
- Cross-check neighboring `userdel` tests to map full exit-code matrix and message patterns.
- Inspect `config.sh` to understand how `/etc` redirection/sandboxing is achieved.
- Confirm whether stderr fixture normalization (whitespace/newlines/localization) is handled elsewhere.

