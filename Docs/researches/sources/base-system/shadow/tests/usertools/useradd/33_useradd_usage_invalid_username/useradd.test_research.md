# Research: sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/useradd.test

Source group: `group-007825-3d324b898b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config.txt)

**Purpose**
- Defines the pre-test account/group state fixture used by this test case.

**Important symbols / configuration**
- Commented credential notes:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Fixture user: `foo`
- Deliberate group database edge cases for `foo`:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed by the test harness/config tooling (`change_config`, fixture materialization into `config/etc/*`).

**Integration role**
- Provides a non-trivial baseline so `useradd` failure-path testing can also verify no unintended changes across passwd/group/shadow/gshadow files.

**Risks**
- Asymmetric group/gshadow entries can be fragile if helper scripts normalize data unexpectedly.
- Credential comments imply sensitive-style data, though clearly test-only.

**Study notes**
- The fixture intentionally stresses consistency boundaries between `/etc/group` and `/etc/gshadow`; useful when studying shadow-utils behavior around side effects on failure.

---

## `useradd.test` (sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/useradd.test)

**Purpose**
- Verifies `useradd` rejects an invalid username (`user:name`), returns the expected exit code, prints the expected usage/error output, and leaves account databases unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- Imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit
- Core assertions:
  - `useradd user:name` must fail; captured `status` expected `3`
  - `diff -au data/usage.out tmp/usage.out` checks exact emitted message
  - `compare_file.pl` validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs fixture copies

**Dependencies**
- Runtime tools: `useradd`, `diff`, shell utilities.
- Project helpers: `config.sh`, `log.sh`, `compare_file.pl`.
- Expected-output artifact: `data/usage.out`.
- Writable `tmp/` directory for captured stderr.

**Integration role**
- Negative-path regression test in shadow’s `usertools/useradd` suite, ensuring CLI validation behavior and side-effect safety are stable.

**Risks**
- Exact output diff can be brittle across locale/build/message wording changes.
- Expected exit code `3` is contract-sensitive; upstream semantic changes would break test.
- Relies on robust fixture swap/restore; cleanup failure can contaminate later tests.

**Study notes**
- Good example of strict failure-path testing:
  - Validate error code
  - Validate user-facing diagnostics
  - Validate system state immutability after rejection.

