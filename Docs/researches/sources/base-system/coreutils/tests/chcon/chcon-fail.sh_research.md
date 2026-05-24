# Research: sources/base-system/coreutils/tests/chcon/chcon-fail.sh

Source group: `group-001172-4a107ff19425`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/chcon/chcon-fail.sh`

**Purpose**
- Negative-path regression test for `chcon`: verifies it exits with status `1` when required operands are missing.
- Explicitly avoids real SELinux syscall dependency (argument-validation coverage only).

**Important symbols / configuration**
- Harness bootstrap: `. "${srcdir=.}/tests/init.sh"`, `path_prepend_ ./src`, `print_ver_ chcon`.
- Assertions use `returns_ 1 ...` and `fail=1` accumulation.
- Cases covered:
  - `chcon` with no args.
  - `chcon CON` (context but no file).
  - `chcon --reference=f` with no target file.
  - `chcon -u anyone` with no target file.

**Dependencies**
- Coreutils test framework helpers from `tests/init.sh`.
- Built `./src/chcon` in test PATH.
- No SELinux runtime requirement for this script.

**Integration role**
- Guards CLI contract/error handling for missing operands.
- Complements functional SELinux-aware tests by isolating parser/usage failures.

**Risks**
- Narrow scope: only checks exit code, not diagnostics text.
- Doesn’t exercise mixed-invalid combinations (e.g., bad option + missing file).

**Study notes**
- Useful template for argument-validation tests in other utilities.
- If expanded, add stderr pattern checks to detect message regressions.

---

### `sources/base-system/coreutils/tests/chcon/chcon.sh`

**Purpose**
- Functional SELinux test for `chcon`: set full context, copy via `--reference`, mutate individual context fields, and verify verbose output.

**Important symbols / configuration**
- Environment gates:
  - `require_root_`
  - `require_selinux_`
  - `skip_if_mcstransd_is_running_`
  - `mls_enabled_ || skip_ 'MLS is disabled'`
- Context components:
  - Initial: `u1=root`, `r1=object_r`, `t1=tmp_t`, `range=s0`, `ctx=$u1:$r1:$t1:$range`
  - Alternate user/role/type: `u2=user_u`, `r2=object_r`, `t2=unlabeled_t`
- Verification strategy:
  - `stat --printf='%C'` captures SELinux context.
  - `compare exp out` validates exact expected transitions.
  - Includes long options (`--user/--role/--type/--range`) and short options (`-u/-r/-t`).
  - Checks `--verbose` output text exactly.

**Dependencies**
- Coreutils test harness helpers (`init.sh`, `framework_failure_`, `compare`, `skip_`, etc.).
- SELinux-enabled system, MLS enabled, root privileges.
- `stat` context format `%C` support.

**Integration role**
- Primary behavior test for `chcon` in SELinux-capable environments.
- Validates both semantic context mutation and user-facing verbose behavior.

**Risks**
- Environment sensitivity: SELinux policy differences can cause `chcon` operations to fail/skip.
- Assumes specific labels (`tmp_t`, `unlabeled_t`) and MLS range `s0` are workable.
- Exact verbose-string comparison may be brittle if message wording changes.

**Study notes**
- Demonstrates a staged context-update model: full set -> reference copy -> per-field mutation -> reversion.
- Good baseline for adding recursive, symlink, or error-path SELinux behavior tests later.

