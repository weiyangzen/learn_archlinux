# Research: sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/usermod.test

Source group: `group-005644-0fbac8f97f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/config.txt`

- **Purpose**
  - Defines fixture data for this failure test case: a single group entry `foo` with GID `1000`.

- **Important symbols / configuration**
  - `group foo, GID 1000`: minimal identity context likely used alongside other test fixture files under `config/etc/*`.

- **Dependencies**
  - Consumed indirectly by the test harness (`save_config`, `change_config`, `restore_config`) sourced in `usermod.test`.

- **Integration role**
  - Provides deterministic baseline state so the failure-path assertions can focus on `/etc/subgid` open failure behavior rather than unrelated account/group differences.

- **Risks**
  - Very sparse fixture: if surrounding expected files evolve, this minimal config may miss needed preconditions and cause brittle failures.

- **Study notes**
  - Useful as a “smallest possible” setup pattern for negative tests in this suite.


### `sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/usermod.test`

- **Purpose**
  - Verifies `usermod -W` reports the correct failure when `/etc/subgid` cannot be opened for read/write, and that no account databases are modified.

- **Important symbols / configuration**
  - `set -e`: fail-fast shell behavior.
  - `log_start` / `log_status`: standardized test logging.
  - `save_config`, `change_config`, `restore_config`: test environment snapshot/restore lifecycle.
  - `trap '... restore_config' 0`: guarantees cleanup on exit/failure.
  - Fault injection:
    - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
    - `FAILURE_PATH=/etc/subgid`
  - Command under test: `usermod -W 100000-100000 foo`.
  - Expected exit status: `18`.
  - Expected stderr checked via `diff -au data/usermod.err tmp/usermod.err`.
  - Post-condition integrity checks via `../../../common/compare_file.pl` for:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

- **Dependencies**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared failure shim: `open_RDWR_failure.so`.
  - Shared comparator: `compare_file.pl`.
  - Golden error output: `data/usermod.err`.
  - Fixture tree under `config/etc/*`.

- **Integration role**
  - Part of shadow’s `usermod` failure-regression coverage; specifically guards error handling for subordinate ID file access and atomicity (no partial writes to identity databases).

- **Risks**
  - Exit code coupling (`18`) is strict; upstream semantic changes could break test despite acceptable behavior changes.
  - Depends on exact stderr text in `data/usermod.err`, making it sensitive to wording/localization changes.
  - Uses `LD_PRELOAD`; environment/toolchain differences can affect reliability.

- **Study notes**
  - Good template for syscall/open failure simulation in shell tests.
  - Demonstrates a robust negative-test pattern: inject failure, assert status/message, then assert full-file immutability across all related account files.

