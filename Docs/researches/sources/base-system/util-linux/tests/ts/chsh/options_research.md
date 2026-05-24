# Research: sources/base-system/util-linux/tests/ts/chsh/options

Source group: `group-009406-bc5d400b87f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/chsh/options`

### Purpose
Validates `chsh` option behavior in util-linux test suite:
- `--list-shells` output matches `/etc/shells` entries starting with `/`.
- `--shell` correctly updates a target user’s login shell in `/etc/passwd`.

### Important symbols and configuration
- `TS_TOPDIR`, `TS_DESC`: test metadata and harness path setup.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`: lifecycle control.
- `ts_skip_nonroot`: enforces root execution.
- `TS_CMD_CHSH`: command-under-test resolved by harness.
- `LIBUSER_CONF=/dev/null`: disables libuser config side effects for deterministic behavior.
- `TEST_USERNAME="chsh_test_user"`: temporary fixture user.
- Fixed UID `10000`, home creation, initial shell `/bin/bash`.

### Dependencies
- Runtime tools: `chsh`, `useradd`, `userdel`, `diff`, `awk`, `grep`.
- System files: `/etc/shells`, `/etc/passwd`.
- Root privileges required for account creation/modification/deletion.
- Bash process substitution (`<(...)`) requires bash-compatible shell.

### Integration role
- Sits in util-linux `tests/ts/chsh` option coverage.
- Uses common `ts/*` harness patterns, so it integrates with suite-wide reporting (`$TS_OUTPUT`, `$TS_ERRLOG`) and skip semantics.
- Acts as a functional/system-level test rather than unit test: asserts externally observable account state.

### Risks and fragility
- Uses hardcoded UID `10000`; can collide on systems where it already exists.
- Relies on mutating real local accounts (`useradd/userdel`), which may fail in restricted containers or hardened CI.
- Reads `/etc/passwd` directly; NSS backends beyond local files may make expectations incomplete.
- `userdel --remove` is not trap-protected; interrupted runs may leave a stale test account.
- Assumes `/bin/sh` is valid and permitted by policy.

### Study notes
- Good example of minimal end-to-end CLI verification with fixture setup/teardown.
- `diff <(grep '^/' /etc/shells) <(chsh --list-shells)` encodes exact output contract for list formatting/content.
- Shell-change assertion is indirect but practical: run command, then parse field 7 from `/etc/passwd` for the test user.


