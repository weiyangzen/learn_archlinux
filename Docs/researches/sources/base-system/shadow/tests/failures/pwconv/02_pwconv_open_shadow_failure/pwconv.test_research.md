# Research: sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/pwconv.test

Source group: `group-005438-64b8ef5fef88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/config.txt`

**Purpose**
- Provides minimal account database fixture content for this failure test case.
- Declares one group entry: `foo` with `GID 1000`.

**Important symbols / configuration**
- Line format: `group <name>, GID <id>`.
- Here the only explicit config datum is `group foo, GID 1000`.

**Dependencies**
- Consumed by the surrounding shadow test harness (`save_config`/`change_config` flow in the paired `.test` script).
- Assumes parser/fixture loader in common test utilities understands this config syntax.

**Integration role**
- Establishes deterministic baseline group state so `pwconv` failure-path behavior can be validated without unrelated account/group drift.

**Risks**
- Very sparse fixture; if harness defaults change, this file may no longer fully constrain state.
- Syntax coupling to harness parser: format changes could silently break setup.

**Study notes**
- Treat as declarative test input, not shell-executed logic.
- When modifying, keep IDs/names stable unless expected outputs and baseline files are updated together.

---

### FILE: `sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/pwconv.test`

**Purpose**
- Verifies `pwconv` reports and exits correctly when it cannot open `/etc/shadow` for write/open operations.
- Confirms system files are not incorrectly modified under this failure condition.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status` from `../../../common/log.sh`.
- `save_config`, `restore_config`, `change_config` from `../../../common/config.sh`.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup and failure logging on exit unless cleared.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Expected exit status: `3` (`test "$status" = "3"`).
- Expected stderr fixture comparison: `diff -au data/pwconv.err tmp/pwconv.err`.
- File integrity checks via `../../../common/compare_file.pl` plus `test ! -f /etc/shadow`.

**Dependencies**
- External tools: `pwconv`, `rm`, `diff`, `cat`, shell.
- Shared test harness scripts and helper binary/object `open_RDWR_failure.so`.
- Fixture files under `config/etc/*` and expected error text `data/pwconv.err`.
- Writable test environment affecting `/etc/{passwd,group,shadow,gshadow}` (likely isolated test root/chroot/container).

**Integration role**
- Part of `shadow` project negative/failure regression suite for `pwconv`.
- Ensures error-path contract: specific non-zero status, emitted message, and no unintended account database mutation.

**Risks**
- Hard-coded exit code `3`; upstream semantic changes would fail test even if behavior is otherwise acceptable.
- Relies on exact stderr text diff; message wording/localization changes can cause brittle failures.
- Uses `LD_PRELOAD`; environment/toolchain differences may affect hook loading.
- Operates on `/etc/*`; unsafe outside isolated test harness.

**Study notes**
- Sequence is intentional: remove `/etc/shadow`, invoke faulted `pwconv`, then validate status/output/state.
- `&& exit 1 || { status=$?; }` pattern captures expected failure while still running assertions.
- Final `trap '' 0` disables failure trap only after explicit success logging and restore.

