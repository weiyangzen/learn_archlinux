# Research: sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/grpconv.test

Source group: `group-005353-49529ffa8e3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/config.txt`

**Purpose**
- Defines initial test fixture data for group state: one group entry `foo` with GID `1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: minimal group dataset used by the test harness when preparing `/etc/group` (via shared setup scripts).

**Dependencies**
- Consumed indirectly by harness helpers (`save_config`, `change_config`, etc.) from shared test infrastructure.

**Integration role**
- Provides deterministic baseline so the rename-failure scenario can validate no unintended group data corruption.

**Risks**
- Very sparse fixture; may not expose edge cases involving multiple groups or nontrivial memberships.

**Study notes**
- Treat this as declarative input, not executable logic.
- Cross-check with expected output files in the same test directory when investigating fixture-to-system mapping.

---

### FILE: `sources/base-system/shadow/tests/failures/grpconv/03_grpconv_rename_group_failure/grpconv.test`

**Purpose**
- Negative test for `grpconv`: verifies behavior when writing/renaming `/etc/group` fails during group-to-gshadow conversion.

**Important symbols/configuration**
- `set -e`: fail fast, except where failure is intentionally captured.
- `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/group grpconv`: injects rename failure for `/etc/group`.
- Expected exit status: `3` (`test "$status" = "3"`).
- Expected stderr comparison: `diff -au data/grpconv.err tmp/grpconv.err`.
- File integrity checks after failure:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`
- Trap-based cleanup:
  - On exit by default: log failure + `restore_config`
  - On success: logs success, restores config, clears trap.

**Dependencies**
- Shared shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Failure injector shared object: `../../../common/rename_failure.so`.
- Comparator script: `../../../common/compare_file.pl`.
- Test data files: `data/grpconv.err`, `data/gshadow`, `config/etc/*`.
- System command under test: `grpconv`.

**Integration role**
- Part of shadow’s failure-path regression suite; ensures atomicity/error handling when group file update fails.
- Confirms both user-visible error reporting and post-failure filesystem consistency.

**Risks**
- Relies on `LD_PRELOAD`; environment/toolchain differences could cause false negatives.
- Hard-coded expected status `3` may be brittle if upstream exit-code contract changes.
- Writes/removes `/etc/gshadow` in test environment; requires strict sandboxing/isolation.

**Study notes**
- Key pattern: deliberate failure injection + exact stderr match + full config rollback verification.
- This test is valuable for validating “fail without partial mutation” guarantees.

