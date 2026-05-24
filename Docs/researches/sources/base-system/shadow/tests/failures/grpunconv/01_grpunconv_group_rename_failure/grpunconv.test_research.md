# Research: sources/base-system/shadow/tests/failures/grpunconv/01_grpunconv_group_rename_failure/grpunconv.test

Source group: `group-005359-c56f7bbe904a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpunconv/01_grpunconv_group_rename_failure/config.txt`

### Purpose
Defines fixture input for this failure-case test scenario: one group entry (`foo`, `GID 1000`).

### Important symbols / configuration
- `group foo, GID 1000`: minimal group dataset used to seed expected `/etc/group` state.

### Dependencies
- Indirectly depends on test harness parsers (likely from shared test utilities) that consume this config format.

### Integration role
- Acts as deterministic baseline data for the paired `grpunconv.test`, enabling before/after file integrity checks.

### Risks
- Very narrow fixture coverage (single group); may miss edge cases around multiple groups, special chars, or conflicting IDs.
- Format is implicit; if parser expectations change, this fixture can silently become invalid.

### Study notes
- Confirm exact parser/loader in shared test infra (`common/config.sh` or related helper scripts) to understand full config grammar.
- Compare with sibling failure tests to see whether fixture complexity varies by failure mode.

---

## FILE: `sources/base-system/shadow/tests/failures/grpunconv/01_grpunconv_group_rename_failure/grpunconv.test`

### Purpose
Validates that `grpunconv` correctly fails when writing `/etc/group` fails (simulated via preload hook), and that system account files remain unchanged.

### Important symbols / configuration
- `set -e`: abort on unhandled command errors.
- Shared harness includes:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
- Expected behavior assertions:
  - Exit status must be `3`.
  - `stderr` must match `data/grpunconv.err` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match fixture copies via `compare_file.pl`.

### Dependencies
- Runtime binary: `grpunconv`.
- Shared test infra scripts/libs in `../../../common/`.
- Preload shim: `rename_failure.so` for syscall/file-op failure simulation.
- Perl comparator: `compare_file.pl`.
- Expected output golden file: `data/grpunconv.err`.
- Writable local temp path: `tmp/grpunconv.err`.

### Integration role
- Negative-path regression test in `tests/failures/grpunconv`.
- Ensures transactional safety/rollback semantics under write failure and stable error reporting contract.

### Risks
- Hardcoded exit code (`3`) may break if upstream error-code mapping changes.
- Exact stderr diff is brittle to wording/localization changes.
- `LD_PRELOAD`-based failure injection is environment-sensitive (loader/security constraints).
- Test assumes path and permissions behavior consistent with harness-controlled `/etc/*` environment.

### Study notes
- Review `rename_failure.so` implementation to verify which operation is forced to fail (`rename` vs broader path-based failures).
- Inspect `data/grpunconv.err` to capture exact user-facing error contract this test pins.
- Cross-check other `grpunconv` failure tests to map exit-code conventions and invariant expectations.

