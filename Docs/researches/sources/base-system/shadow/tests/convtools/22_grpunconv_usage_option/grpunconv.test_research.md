# Research: sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/grpunconv.test

Source group: `group-005090-f7942c364532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/config.txt`
**Purpose**
- Test fixture description for account/group state used by this test case set.
- Documents expected group membership/admin relationships, including asymmetric entries between `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- Commented password notes (`root`, `myuser`) indicate baseline test credentials context.
- Key fixture lines focus on `user foo` across groups:
  - membership only in `/etc/group` (`users`)
  - membership/admin only in `/etc/gshadow` (`tty`, `cdrom`)
  - normal membership (`floppy`)
  - admin-only (`disk`)
  - admin+member (`fax`, `cdrom`)

**Dependencies**
- Consumed indirectly by test harness setup (`save_config`/`change_config`) that stages `config/etc/*` files.

**Integration role**
- Provides edge-case group/gshadow topology so convtools tests can verify behavior under inconsistent or split authority/membership data.

**Risks**
- Fixture semantics rely on harness correctly materializing described state; mismatch between prose and actual `config/etc/*` content would make diagnostics misleading.

**Study notes**
- This file is descriptive metadata, not executable logic; treat it as intent documentation for the paired test assets.

---

### `sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/grpunconv.test`
**Purpose**
- Validates `grpunconv` behavior on invalid option usage (`-Z`): must fail with exit code `2`, print expected usage text, and avoid modifying account databases.

**Important symbols/configuration**
- `set -e`: fail-fast for unexpected command errors.
- `cd $(dirname $0)`: ensures relative paths resolve from test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Harness flow:
  - `save_config`, `change_config`, `restore_config`
  - trap on exit: logs failure + restores config unless test completes and clears trap.
- Core assertions:
  - run `grpunconv -Z 2>tmp/usage.out` and capture nonzero status
  - `test "$status" = "2"`
  - `diff -au data/usage.out tmp/usage.out` for exact usage output match
  - verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.

**Dependencies**
- External binary: `grpunconv`.
- Test data/output files: `data/usage.out`, `tmp/usage.out`, staged `config/etc/*`.
- Perl comparator script: `../../common/compare_file.pl`.
- Logging/config utilities from shared test framework.

**Integration role**
- Negative-path contract test in `shadow` convtools suite: enforces CLI UX and non-destructive behavior on argument errors.

**Risks**
- Exact `diff` on usage output is brittle to wording/format/version changes.
- Potential locale sensitivity if usage text is translated and environment is not forced.
- Assumes ability to inspect real `/etc/*` in test environment and that harness safely virtualizes/restores them.

**Study notes**
- Exit code `2` is treated as the canonical “usage error” signal.
- This case is primarily regression protection for argument parsing and side-effect safety.

