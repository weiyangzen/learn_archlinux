# Research: sources/base-system/coreutils/tests/id/gnu-zero-uids.sh

Source group: `group-001195-90ed45b82699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/id/context.sh`
- **Purpose:** Verifies `id` prints `context=` (SELinux security context) for implicit current-user invocation, but not when an explicit user argument is given.
- **Important symbols/config:** `require_selinux_`; `name=$(id -nu)` with special handling for nameless users (`id -nu` may exit `1`); checks `id` output via `grep context=`.
- **Dependencies:** Test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `fail`, `Exit`), runtime SELinux support, working `id`.
- **Integration role:** Guards GNU `id` behavior around security-context emission rules and argument-sensitive formatting.
- **Risks:** Environment-sensitive (SELinux disabled => skipped); nameless-user edge case can hide part of assertion.
- **Study notes:** Compare with `no-context.sh`/`smack.sh` to see policy-module parity and POSIX mode suppression behavior.

### `sources/base-system/coreutils/tests/id/gnu-zero-uids.sh`
- **Purpose:** Confirms GNU behavior: `id` must fail when real/effective/saved UIDs are all zeroed via `sush`.
- **Important symbols/config:** `require_gnu_`; probe `sush - true` then `returns_ 1 sush - id`.
- **Dependencies:** GNU-specific test gating, `sush` utility availability/functionality.
- **Integration role:** Regression check for unusual credential-state handling in GNU `id`.
- **Risks:** Strongly platform/tooling dependent; failure may come from `sush` behavior differences rather than `id` core logic.
- **Study notes:** Useful for understanding how tests encode expected non-portable GNU semantics behind explicit gating.

### `sources/base-system/coreutils/tests/id/no-context.sh`
- **Purpose:** Ensures `id` includes `context=` by default (with SELinux available) but omits it when `POSIXLY_CORRECT=1`.
- **Important symbols/config:** `require_selinux_`; environment toggle `POSIXLY_CORRECT`; `grep context=` positive then negative assertion.
- **Dependencies:** Test harness, SELinux runtime witness, shell env propagation.
- **Integration role:** Validates standards-conformance mode alters output format as required.
- **Risks:** Depends on security labeling support and exact output token presence; brittle if formatting token changes.
- **Study notes:** Key example of “default GNU extension vs POSIX mode” pattern used across coreutils tests.

### `sources/base-system/coreutils/tests/id/setgid.sh`
- **Purpose:** Verifies correct group reporting for set-GID execution contexts (`id -G` and default `id` output).
- **Important symbols/config:** `require_root_`; `getlimits_`; constructs `gp1=$NON_ROOT_GID+1`; skips if `gp1 >= GID_T_MAX`; uses `chroot --skip-chdir --user=... --groups='' / env PATH="$PATH"`.
- **Dependencies:** Root privileges, `chroot` supporting `--user/--groups`, harness-provided user/group fixtures (`NON_ROOT_*`, `GID_T_MAX`).
- **Integration role:** Regression coverage for historically wrong group emission (comments cite pre-8.16 and pre-8.22 behaviors).
- **Risks:** Highly environment-sensitive (container/chroot capability, account setup); assumptions about available adjacent GID.
- **Study notes:** Good historical-regression test: inline comments document previous bugs and exact incorrect outputs.

### `sources/base-system/coreutils/tests/id/smack.sh`
- **Purpose:** SMACK analogue of SELinux context tests: checks `context=` default presence, POSIX suppression, and explicit-user suppression.
- **Important symbols/config:** `require_smack_`; `POSIXLY_CORRECT=1`; `id -nu` gating before explicit-user check.
- **Dependencies:** SMACK-enabled system, harness helpers, functioning `id`.
- **Integration role:** Ensures LSM-specific context output semantics remain consistent beyond SELinux.
- **Risks:** LSM availability and policy configuration can cause skips or unexpected output differences.
- **Study notes:** Mirrors structure of `context.sh` + `no-context.sh`; useful for comparing SELinux vs SMACK test parity.

### `sources/base-system/coreutils/tests/id/uid.sh`
- **Purpose:** Validates user lookup by name, numeric UID, and forced numeric (`+UID`), including multi-argument error handling.
- **Important symbols/config:** `uid=$(id -u)`, `user=$(id -nu)`; `returns_ 1 id ''`; verifies `id '' $user` still processes `$user`; loops modes `''`, `-G`, `-g` and compares outputs.
- **Dependencies:** Harness helpers (`returns_`, `compare`), local passwd/group resolution.
- **Integration role:** Protects parsing and lookup semantics for mixed/empty user specs and numeric-vs-name equivalence.
- **Risks:** Name service variability (missing name for UID) may alter behavior; relies on current user having stable mappings.
- **Study notes:** Highlights subtle CLI contract: invalid earlier operand should not prevent processing later valid operands.

### `sources/base-system/coreutils/tests/id/zero.sh`
- **Purpose:** Exhaustively tests `id --zero`/`-z` output framing across option combinations, user sets, and multi-user records.
- **Important symbols/config:** 
  - Asserts `--zero` is rejected in default format with exact error text.
  - Builds `users` list from current user + common accounts if present.
  - Cross-checks `id -<opts>` vs `id -<opts>z` after NUL normalization (`tr '\0'`).
  - Special handling for multi-user `-G`/`-Gr` because records end with **double NUL**.
- **Dependencies:** Harness (`compare`, `returns_`, `framework_failure_`), standard text tools (`head`, `tr`, `sed`), predictable stderr message.
- **Integration role:** Deep serialization/format-compatibility test for machine-readable delimiters and multi-record boundaries.
- **Risks:** Brittle to wording changes in diagnostics; transformation logic (`head -c-1`, `sed "s/  /.../"`) assumes precise delimiter behavior.
- **Study notes:** This is the most comprehensive `id` formatting test here; useful reference for delimiter semantics and backward-compatible CLI behavior.

