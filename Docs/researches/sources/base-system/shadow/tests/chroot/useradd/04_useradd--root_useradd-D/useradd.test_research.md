# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/useradd.test

Source group: `group-004760-7e97fbb2c2a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config.txt`

**Purpose**
- Human-readable fixture notes describing expected account/group topology and test credentials for this scenario.

**Important symbols / configuration**
- Documents passwords for `root` and `myuser` (commented metadata, not executable config here).
- Defines user/group edge cases for `foo`:
  - Membership present only in `/etc/group` for `users`.
  - Membership present only in `/etc/gshadow` for `tty`.
  - Normal member of `floppy`.
  - Group admin of `disk`.
  - Admin+member of `fax`.
  - Admin+member of `cdrom`, but only in `/etc/gshadow`.

**Dependencies**
- Consumed indirectly by test setup tooling (`change_config`/fixture generation) in surrounding test framework, not directly parsed in this file itself.

**Integration role**
- Encodes mismatch/partial-presence cases between `group` and `gshadow`, supporting chroot/useradd default-listing tests that must not accidentally normalize or mutate account DB files.

**Risks**
- If fixture interpretation changes, these nuanced “only in one file” cases can silently stop being exercised.
- Password notes could be mistaken for active secrets; they are test-only metadata.

**Study notes**
- This file is primarily specification-by-comment: useful for understanding *why* fixture files differ, especially around `group` vs `gshadow` divergence cases.

---

## FILE: `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/useradd.test`

**Purpose**
- Verifies `useradd -D --root <chroot>` lists defaults correctly from a chroot and does not alter host/chroot account databases unexpectedly.

**Important symbols / configuration**
- `set -e`: fail-fast execution.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`.
- Failure trap:
  - `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
- Core assertion:
  - `useradd -D --root $PWD/tmp/root > tmp/useradd.out`
  - `diff -au data/useradd.out tmp/useradd.out`
- File integrity checks via `../../../common/compare_file.pl` against both host `/etc/*` and chroot `tmp/root/etc/*`.
- Cleanup of lock/backup artifacts (`.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`).

**Dependencies**
- External commands: `useradd`, `diff`, `cat`, `rm`.
- Project utilities: `compare_file.pl`, harness shell libs.
- Fixture directories: `config`, `config_chroot`, `data`, `tmp`.

**Integration role**
- Part of shadow’s chroot test matrix for `useradd`; specifically validates the `-D` (defaults listing) path under `--root`, ensuring read behavior and filesystem side effects remain controlled.

**Risks**
- Host `/etc/*` comparisons assume controlled test environment; brittle if environment is not isolated.
- Path typo-like string `config_chroot/etc//group` likely harmless on POSIX but can hide real path mistakes.
- Trap on signal `0` only; abnormal termination paths outside shell cleanup semantics may leave temp artifacts.

**Study notes**
- Good example of invariant-style testing: one functional output check (`data/useradd.out`) plus multiple non-regression file checks.
- The explicit post-run artifact deletion suggests `useradd -D` may still touch lock/backup files in chroot, a behavior worth remembering when auditing side effects.

