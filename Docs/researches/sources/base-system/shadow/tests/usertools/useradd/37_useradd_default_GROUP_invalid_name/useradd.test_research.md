# Research: sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/useradd.test

Source group: `group-007841-2b9e4b9037c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config.txt`

**Purpose**
- Defines the fixture state for a `useradd` test case where default `GROUP` handling is expected to fail due to an invalid group name setup.

**Important symbols / configuration**
- Declares pre-existing memberships/admin roles for `user foo` across `group`/`gshadow` variants:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` only in `/etc/gshadow`
- Includes commented credential notes (testsuite/root/myuser passwords), likely for test harness context.

**Dependencies**
- Consumed by surrounding test harness/config staging (`change_config`, `restore_config`) rather than executed directly.
- Relies on mirrored `config/etc/*` files used later for file comparison.

**Integration role**
- Acts as declarative input for the test environment before `useradd` is invoked.
- Ensures edge-case consistency between `/etc/group` and `/etc/gshadow` entries.

**Risks**
- Split definitions between `/etc/group` and `/etc/gshadow` can hide sync issues and make fixture intent hard to verify at a glance.
- Human-readable prose format is fragile if parser expectations change.

**Study notes**
- Focus on how this textual fixture maps to generated `config/etc/group` and `config/etc/gshadow`.
- The mismatch patterns are intentional and likely validate robust error/usage handling rather than successful account creation.

---

### `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/useradd.test`

**Purpose**
- Verifies `useradd -N foo` behavior when default `GROUP` is invalid: command should emit expected usage/error output and leave account databases unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run `useradd -N foo 2>tmp/usage.out`
  - Diff stderr against golden file: `diff -au data/usage.out tmp/usage.out`
  - Compare system files with expected snapshots via `../../../common/compare_file.pl`:
    - `/etc/passwd` vs `data/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- External binaries/scripts: `useradd`, `diff`, `cat`, `rm`, `compare_file.pl`.
- Test data files under `data/` and `config/etc/`.
- Common harness behavior from `config.sh`/`log.sh`.

**Integration role**
- Negative-path regression test in Shadow’s `useradd` suite.
- Confirms both message contract (usage text) and non-mutation contract (auth/group files unchanged).

**Risks**
- Usage-message diff is brittle to wording/format changes across versions/locales.
- Assumes deterministic stderr ordering/content.
- Requires privileged/system-like test environment where `/etc/*` is safely sandboxed by harness.

**Study notes**
- Key intent is “fail safely”: detect invalid default group handling without partial writes.
- `trap` strategy ensures cleanup on failure; explicit `restore_config` + `trap '' 0` marks clean success path.

