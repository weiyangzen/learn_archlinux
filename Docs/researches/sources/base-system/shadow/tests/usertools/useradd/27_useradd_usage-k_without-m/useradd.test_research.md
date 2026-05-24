# Research: sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/useradd.test

Source group: `group-007801-7318029cfdd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config.txt`

**Purpose**
- Defines the initial account/group fixture state for this test case, focused on mixed membership/admin entries across `/etc/group` and `/etc/gshadow`.
- Supports validating that a failed `useradd` invocation leaves account databases unchanged.

**Important symbols / configuration**
- Commented credentials context:
  - root password marker: `rootF00barbaz`
  - `myuser` password marker: `myuserF00barbaz`
- User/group fixture facts for `foo`:
  - In `users` only in `/etc/group`
  - In `tty` only in `/etc/gshadow`
  - In `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed by common test harness setup (`save_config` / `change_config`) via generated `config/etc/*` baseline files.
- Implicit dependency on Shadow test infrastructure that materializes these fixture declarations into actual passwd/group/shadow/gshadow content.

**Integration role**
- Acts as a precise pre-state for consistency checks after negative CLI validation (`useradd -k` without `-m`).
- Ensures no side effects occur even when group/gshadow data has asymmetries.

**Risks**
- Fixture includes deliberately inconsistent `/etc/group` vs `/etc/gshadow` entries; if harness behavior changes, expected “no-change” comparisons may fail for reasons unrelated to `useradd -k`.
- Password comments are informational; if interpreted differently by tooling, setup drift could occur.

**Study notes**
- This fixture is valuable for regression detection around write paths touching group/shadow maps during argument-validation failures.
- The asymmetry cases suggest test authors are guarding against accidental normalization/repair logic in failure paths.

---

## `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/useradd.test`

**Purpose**
- Verifies `useradd` rejects `-k` when `-m` is not provided.
- Confirms:
  - Exit status is `2`
  - Usage text matches golden output
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain unchanged

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/logging:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
  - trap on EXIT: failure logging + restore unless cleared.
- Core command under test:
  - `useradd -k foo 2>tmp/usage.out && exit 1 || { status=$?; }`
- Assertions:
  - `test "$status" = "2"`
  - `diff -au data/usage.out tmp/usage.out`
  - `compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}`

**Dependencies**
- Shell environment with `useradd`, `diff`, Perl script `compare_file.pl`.
- Prebuilt expected output file `data/usage.out`.
- Common test utilities under `tests/common`.
- Writable `tmp/` directory in test path.

**Integration role**
- Negative-argument validation test in Shadow’s `useradd` suite.
- Guards CLI contract (error code + help text) and transactional safety (no account DB mutation).

**Risks**
- Usage-output matching is strict and locale/format sensitive; minor upstream wording changes can break test.
- Exit code assumption (`2`) is implementation-specific; cross-platform variants may differ.
- Relies on trap discipline; early script structural changes could skip cleanup.

**Study notes**
- The `&& exit 1 || status=$?` pattern intentionally flips expectation: success is failure for this test.
- Good example of dual validation: user-facing behavior (stderr usage) plus state invariants (system files unchanged).
- If extending tests, keep this pattern for other invalid option combinations to catch both parser and side-effect regressions.

