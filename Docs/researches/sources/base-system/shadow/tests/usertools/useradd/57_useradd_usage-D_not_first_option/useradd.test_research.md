# Research: sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/useradd.test

Source group: `group-007921-90464a7e7087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/config.txt`

**Purpose**
- Defines the fixture state for account/group databases used by this `useradd` negative-usage test case.

**Important symbols / configuration**
- Password comments document known credentials for test environment setup (`root`, `myuser`), likely for shared test harness assumptions.
- User/group topology for `foo` is intentionally inconsistent across files:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal membership
  - `disk` admin-only
  - `fax` admin + member
  - `cdrom` admin + member only in `/etc/gshadow`
- These asymmetries help detect unintended write/normalization side effects.

**Dependencies**
- Consumed by test framework helpers (`change_config`, `restore_config`) to materialize `config/etc/*` snapshots.

**Integration role**
- Baseline for post-run integrity checks in `useradd.test`; if `useradd -f 12 -D` fails correctly, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must remain byte-equivalent to fixture.

**Risks**
- Fixture encodes edge-case inconsistency; maintainers may “fix” it and accidentally weaken regression coverage.
- Credential comments are test-only but could be misread as real secrets if copied outside isolated CI.

**Study notes**
- Read alongside generated `config/etc/*` files to confirm exact expected deltas (here: none).
- This case is about **no mutation on CLI misuse**, not group semantics correctness.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/useradd.test`

**Purpose**
- Verifies `useradd` rejects `-D` when it is not the first option (`useradd -f 12 -D`), returning usage text and exit status `2`, with zero account DB changes.

**Important symbols / configuration**
- `set -e`: fail fast for unexpected command failures.
- `save_config` / `change_config` / `restore_config`: test sandbox lifecycle from shared harness.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on early exit.
- Core assertion flow:
  - Run invalid command, capture stderr to `tmp/usage.out`.
  - Expect non-zero; capture `$status`.
  - Assert `status == 2`.
  - `diff -au data/usage.out tmp/usage.out` for exact usage output.
  - Compare all four DB files against fixture with `compare_file.pl`.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Utility script: `../../../common/compare_file.pl`.
- Golden output file: `data/usage.out`.
- Fixture files under `config/etc/*`.

**Integration role**
- Negative CLI contract test in shadow’s `usertools/useradd` suite; protects argument parsing behavior and ABI-like exit/message expectations relied on by scripts/distros.

**Risks**
- Exact stderr diff is brittle across localization, wording tweaks, or formatting changes.
- Assumes exit code `2` is stable and documented; parser refactors may change it unintentionally.
- Uses real `/etc/*` paths inside harness context; isolation correctness is critical.

**Study notes**
- If this test fails, classify failure type first: status-code drift, usage-text drift, or unintended file mutation.
- Review nearby `useradd` usage tests to understand option-order policy consistency (`-D` special handling).

