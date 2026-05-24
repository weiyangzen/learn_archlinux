# Research: sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/groupadd.test

Source group: `group-006062-4c8fd3e9a878`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config.txt`

**Purpose**
- Describes the test fixture’s account/group state used by the `groupadd` invalid `-K` option test case.

**Important symbols/configuration**
- Commented credentials indicate known test passwords for `root` and `myuser`.
- User/group mapping lines define edge-case membership/admin states across:
  - `/etc/group` only
  - `/etc/gshadow` only
  - both files
- Notable mixed cases:
  - `foo` in `users` only via `/etc/group`
  - `foo` in `tty` only via `/etc/gshadow`
  - admin/member combinations for `disk`, `fax`, `cdrom`

**Dependencies**
- Consumed indirectly by test harness setup (`change_config` / fixture restoration) from common test scripts.

**Integration role**
- Provides a non-trivial baseline for NSS/group DB files so the test can detect unintended mutations when `groupadd` fails.

**Risks**
- Fixture complexity can hide subtle mismatches between `/etc/group` and `/etc/gshadow`; if setup tooling changes, assertions may pass/fail for wrong reasons.
- Password comments may be sensitive if reused outside isolated test environments.

**Study notes**
- This file is fixture metadata, not executable logic.
- The asymmetric group/gshadow entries are intentional and useful for regression coverage around consistency handling.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/groupadd.test`

**Purpose**
- Verifies `groupadd -K FOO=100 foo` rejects an invalid `-K` key, returns exit status `3`, emits expected error text, and leaves account databases unchanged.

**Important symbols/configuration**
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging on premature exit.
- Captures stderr to `tmp/groupadd.err`.
- Explicit status check: `test "$status" = "3"`.
- Message golden-file check: `diff -au data/groupadd.err tmp/groupadd.err`.
- File integrity checks via `compare_file.pl` for:
  - `/etc/passwd`
  - `/etc/group`
  - `/etc/shadow`
  - `/etc/gshadow`

**Dependencies**
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- `groupadd` binary under test
- Expected stderr fixture: `data/groupadd.err`
- Baseline config files under `config/etc/*`

**Integration role**
- Negative-path regression in Shadow’s grouptools suite.
- Confirms argument validation is strict and non-destructive to system account files.

**Risks**
- Hardcoded expected exit code (`3`) may break if upstream semantics change.
- Exact stderr diff is locale/text-sensitive; minor wording changes can fail test without behavioral regression.
- Relies on controlled environment and write access to test-managed `/etc/*` fixtures.

**Study notes**
- Pattern demonstrates robust destructive-command testing: assert failure code + error text + no side effects.
- Good reference for writing other option-validation tests in this suite.

