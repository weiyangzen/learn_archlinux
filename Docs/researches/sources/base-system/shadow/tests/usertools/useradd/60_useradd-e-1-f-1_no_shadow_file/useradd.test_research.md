# Research: sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/useradd.test

Source group: `group-007933-90d816ebf6b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/config.txt`

**Purpose**
- Defines the initial account/group fixture for a `useradd` test case focused on missing shadow-file behavior.

**Important symbols / configuration**
- Password hints are documented in comments (root/myuser), but test says “no testsuite password,” indicating credentials are not the primary assertion surface here.
- Group membership/admin matrix for `foo` is intentionally asymmetric across `/etc/group` vs `/etc/gshadow`:
- `users` only in `/etc/group`
- `tty` only in `/etc/gshadow`
- `floppy` regular membership
- `disk` admin-only
- `fax` admin + member
- `cdrom` admin + member, only in `/etc/gshadow`
- This fixture stresses group/gshadow reconciliation edge cases when creating/updating user entries.

**Dependencies**
- Consumed by shared test harness helpers (`save_config` / `change_config`) from common scripts.
- Relies on canonical expected files under the test’s `data/` directory for later comparison.

**Integration role**
- Provides deterministic pre-test state so `useradd` behavior can be validated independently of host defaults.

**Risks**
- If fixture semantics drift from expected `data/*` snapshots, test may fail for fixture mismatch rather than `useradd` regression.
- Asymmetric group/gshadow definitions can hide or expose parser/merge assumptions in tools under test.

**Study notes**
- Useful case for understanding how shadow-utils handles incomplete or divergent group metadata across group databases.


## FILE: `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/useradd.test`

**Purpose**
- Verifies `useradd` accepts `-e -1` (no expiry) and `-f -1` (no inactivity lock) even when `/etc/shadow` is absent.

**Important symbols / configuration**
- `set -e`: fail-fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: harness-managed system file staging/rollback.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging on premature exit.
- Core operation: `useradd -e -1 -f -1 foo`.
- Assertions:
- `/etc/passwd` equals `data/passwd`
- `/etc/group` equals `data/group`
- `/etc/shadow` must not exist
- `/etc/gshadow` equals `data/gshadow`

**Dependencies**
- Shell harness files: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected output fixtures in local `data/`.

**Integration role**
- Regression coverage for a compatibility edge case in shadow-utils user creation path when shadow database is missing.

**Risks**
- High coupling to exact file text snapshots; benign formatting/order changes could break test.
- Test mutates real `/etc/*` within test environment, so isolation/containerization is required to avoid host damage.
- `trap ... 0` pattern is shell-sensitive; behavior assumes this suite’s shell semantics.

**Study notes**
- This test is more about fallback behavior and file-presence logic than password aging math.
- Good anchor for tracing `useradd` code paths that conditionally touch shadow vs passwd/gshadow backends.

