# Research: sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/useradd.test

Source group: `group-007757-72d4b1ea257f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/config.txt`

**Purpose**
- Scenario description for a negative `useradd` test case (`-f` invalid value), documenting the intended account/group baseline before test execution.

**Important Symbols / Configuration**
- Comments note known passwords for `root` and `myuser` (testsuite password intentionally absent).
- Defines `foo` with mixed group-state conditions:
  - Present in `users` only via `/etc/group`
  - Present in `tty` only via `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

**Dependencies**
- Consumed indirectly by test harness/config generation (`change_config` + config fixtures under `config/etc/*`).
- Relies on shadow test infrastructure interpretation of this textual scenario.

**Integration Role**
- Provides a deliberately non-trivial group/gshadow topology to ensure an invalid `useradd` invocation does not mutate any account databases, even with asymmetric group metadata.

**Risks**
- Human-readable scenario text can drift from actual generated `config/etc/*` fixtures.
- “Only in /etc/group” vs “only in /etc/gshadow” edge states are fragile and easy to misread during maintenance.

**Study Notes**
- This file is specification-like metadata, not executable logic.
- Useful for understanding why post-test file comparisons are strict across passwd/group/shadow/gshadow.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/useradd.test`

**Purpose**
- Verifies `useradd -f '2011f' nobody` fails correctly:
  - exit status is `3`
  - usage/error output matches golden file
  - no changes occur in account-related system files.

**Important Symbols / Configuration**
- `set -e`: fail-fast shell behavior.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
- `save_config`, `change_config`, `restore_config`: environment setup/teardown from shared harness.
- Captures stderr to `tmp/usage.out`.
- Validates:
  - `test "$status" = "3"`
  - `diff -au data/usage.out tmp/usage.out`
  - `compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}`.

**Dependencies**
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Fixture files: `data/usage.out`, `config/etc/*`.
- System command under test: `useradd`.

**Integration Role**
- Part of shadow’s `usertools/useradd` negative-argument coverage.
- Confirms parser/validation behavior for invalid `-f` values and protects against unintended side effects on identity databases.

**Risks**
- Exit code `3` and exact usage text are tightly coupled to `useradd` implementation/version; can create brittle failures across upstream changes or localization differences.
- Assumes deterministic stderr formatting and stable ordering/content.
- Uses real `/etc/*` during run; correctness depends on reliable harness isolation.

**Study Notes**
- Pattern here is canonical for CLI negative tests: provoke invalid input, assert status+message, then assert full state immutability.
- The explicit state comparisons across all four files are the key safety check, not just command failure.

