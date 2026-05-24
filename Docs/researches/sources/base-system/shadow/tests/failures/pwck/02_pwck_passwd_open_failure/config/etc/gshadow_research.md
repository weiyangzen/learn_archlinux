# Research: sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config/etc/gshadow

Source group: `group-005412-fe5e462465f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `pwck` failure test case (`passwd open failure` scenario).
- **Important symbols/config**:
  - Standard system groups with fixed GIDs (`root:0`, `daemon:1`, …, `nogroup:65534`).
  - Extra test data: `foo:x:1000:` (group exists without a matching user in provided `passwd`).
  - Group password field is uniformly `x` (delegated to `gshadow`).
- **Dependencies**:
  - Must align with `gshadow` group names for group metadata consistency.
  - Indirectly related to `passwd` via users’ primary GIDs.
- **Integration role**:
  - Provides realistic group namespace so `pwck` runs in near-system conditions rather than minimal synthetic data.
- **Risks**:
  - Cross-file inconsistency (`foo` only in group/gshadow) can confuse diagnosis if the test intent is strictly passwd-open error handling.
- **Study notes**:
  - Confirm whether harness also runs `grpck`; if yes, `foo` may be intentional noise to validate error prioritization.

### `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config**:
  - Most entries use `*` in password field (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is atypical and likely deliberate fixture variance.
  - No admins/members listed (empty trailing fields).
- **Dependencies**:
  - Name-level synchronization with `/etc/group` is required for checker consistency.
- **Integration role**:
  - Ensures group-shadow files are present so the failure under test can isolate `passwd` open-path behavior instead of missing ancillary files.
- **Risks**:
  - Non-uniform password markers (`*` vs `x`) may trigger unrelated warnings in stricter tooling.
- **Study notes**:
  - Check test assertions to see whether any gshadow warnings are ignored or expected.

### `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config/etc/passwd`
- **Purpose**: Primary account database fixture that `pwck` is expected to open/validate.
- **Important symbols/config**:
  - Typical Debian-like system/service accounts.
  - No `foo` user despite `foo` group in `group`.
  - `Debian-exim` has `/bin/false` shell and empty GECOS.
- **Dependencies**:
  - Must map to `shadow` by username.
  - GIDs should resolve in `group`.
- **Integration role**:
  - Central file for this failure case; the scenario name implies test logic forces/open-fails this file (likely via permissions/path manipulation outside this snippet).
- **Risks**:
  - If file remains readable in harness, test may not exercise intended failure path.
  - Unclear from snippet alone how open failure is induced.
- **Study notes**:
  - Locate surrounding test driver (script/Makefile) to confirm failure injection method (`chmod`, bind mount, missing file, or chroot path trick).

### `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config/etc/shadow`
- **Purpose**: Shadow password fixture corresponding to `passwd` users.
- **Important symbols/config**:
  - `root` has a legacy MD5 hash format (`$1$...`), others mostly `*` (locked), `Debian-exim` uses `!` (locked).
  - Aging fields are populated consistently (`min=0 max=99999 warn=7`).
- **Dependencies**:
  - One-to-one username alignment with `passwd`.
  - `pwck` typically cross-checks this mapping and field validity.
- **Integration role**:
  - Provides complete credential metadata so passwd-open failure can be tested without unrelated missing-shadow errors.
- **Risks**:
  - Real-looking hash in test data could be mistaken for usable credential material if reused outside isolated tests.
- **Study notes**:
  - Validate whether test expects only the passwd-open error or also tolerates any hash-policy warnings from legacy MD5 format.

