# Research: sources/base-system/coreutils/tests/runcon/runcon-no-reorder.sh

Source group: `group-001218-843679fc5dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/runcon/runcon-compute.sh`

**Purpose**  
Validates that `runcon -c` computes/uses an absolute executable path correctly, by ensuring execution targets the locally created `./true` script (which exits `1`) rather than accidentally resolving another `true` from `PATH`.

**Important symbols/configuration**  
- `. "${srcdir=.}/tests/init.sh"`: loads coreutils test harness helpers and `fail` handling.
- `path_prepend_ ./src`: prioritizes freshly built binaries (`runcon`) from the repo.
- `print_ver_ runcon` and `runcon --version`: sanity check that tested binary is callable.
- Local fixture:
  - creates `true` script with `exit 1`,
  - marks it executable.
- `runcon -c true; ret=$?`:
  - `125` => test skipped (`runcon setup failed` via `skip_`),
  - expected non-skip result is `1` (script’s exit code),
  - any other status sets failure.

**Dependencies**  
Shell (`/bin/sh`), coreutils test harness functions (`path_prepend_`, `print_ver_`, `framework_failure_`, `skip_`, `Exit`), built `runcon`, and runtime behavior that may vary with SELinux availability/configuration.

**Integration role**  
Regression guard for argument/path handling in `runcon` execution flow, specifically around `-c` behavior and command resolution semantics.

**Risks / edge cases**  
- Environment-dependent skip path (`125`) can hide regressions if SELinux/runcon setup is consistently unavailable.
- Test assumes local writable directory and executable permission changes succeed.
- Relies on precise exit-code semantics (`1` from test script) to detect correct target resolution.

**Study notes**  
This is a minimal behavioral probe: it does not inspect diagnostics, only exit code. The key invariant is “`runcon -c true` must execute the intended local program instance.”

---

## `sources/base-system/coreutils/tests/runcon/runcon-no-reorder.sh`

**Purpose**  
Ensures `runcon` preserves command argument ordering and does not reinterpret trailing command arguments as its own options (historical regression around `-j`).

**Important symbols/configuration**  
- Harness setup: `init.sh`, `path_prepend_ ./src`, `print_ver_ runcon`.
- `diag='runcon: runcon may be used only on a SELinux kernel'` establishes expected non-SELinux diagnostic baseline.
- Main check:
  - `runcon $(id -Z) true -j 2> out && > exp`
  - If invocation unexpectedly succeeds, `exp` is emptied to match success path.
- Explicit invalid-option check:
  - `returns_ 125 runcon -j true || fail=1`
  - Confirms `-j` is rejected when actually parsed as a `runcon` option.
- Diagnostic normalization:
  - Maps `runcon: invalid context: ...` to `$diag` for chroot/no-context environments.
- `compare exp out || fail=1` enforces expected stderr outcome.

**Dependencies**  
Coreutils test harness (`returns_`, `compare`, `framework_failure_`, `Exit`), `id -Z` (SELinux context query), `runcon`, and SELinux/kernel/chroot-specific runtime diagnostics.

**Integration role**  
Compatibility/regression test for CLI parsing boundaries: verifies separation between `runcon` options and the target command’s arguments.

**Risks / edge cases**  
- Output-string matching is brittle if diagnostics change wording/punctuation.
- Behavior depends on host SELinux state and context files; test compensates with conditional normalization but still environment-sensitive.
- Uses `id -Z`; if unavailable or nonstandard, test reliability may degrade.

**Study notes**  
This script intentionally supports both SELinux and non-SELinux systems. Core assertion is differential: `runcon ... true -j` should not fail as “invalid option,” while `runcon -j true` must fail as invalid `runcon` usage.

