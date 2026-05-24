# Research: sources/base-system/coreutils/tests/nice/nice-fail.sh

Source group: `group-001204-e08193ca3bf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/nice/nice-fail.sh`

**Purpose**
- Verifies `nice` returns exact, contractually expected exit statuses on internal/usage failures and command-launch failures.

**Important symbols / configuration**
- `. "${srcdir=.}/tests/init.sh"`: imports test harness helpers.
- `path_prepend_ ./src`: ensures the just-built `nice` is tested.
- `print_ver_ nice env`: emits version info for reproducibility.
- `returns_ <code> <cmd>` assertions:
  - `125` for `nice` internal/option/parse failures (missing command, bad option, bad adjustment).
  - `2` for child exit propagation (`sh -c 'exit 2'`).
  - `126` for found-but-not-executable command (`.`).
  - `127` for command not found.
- `fail` accumulator and `Exit $fail` finalize pass/fail.

**Dependencies**
- Coreutils test framework (`tests/init.sh`, `returns_`, `fail`, `Exit`).
- External commands: `env`, `sh`.
- Runtime behavior relies on POSIX-like exit code conventions.

**Integration role**
- Guards CLI/error-path semantics of `nice`, especially stable exit-code mapping expected by scripts/automation.
- Complements functional tests by focusing narrowly on failure status fidelity.

**Risks / edge cases**
- Assumes environment where `env .` behavior is valid before testing `nice .` (`returns_ 126 env . && ...` short-circuits).
- Exit-code conventions are platform-sensitive; this test enforces GNU/coreutils expectations.

**Study notes**
- Key invariant: `nice` uses `125` for its own failures, while preserving child process semantics (`2/126/127` patterns).
- Good reference for shell-level contract tests of wrapper commands.

---

### `sources/base-system/coreutils/tests/nice/nice.sh`

**Purpose**
- Broad behavioral test suite for `nice`: option parsing variants, niceness arithmetic, privilege-dependent behavior, platform quirks (notably GNU/Hurd), and overflow/clamping.

**Important symbols / configuration**
- Harness/bootstrap:
  - `init.sh`, `path_prepend_ ./src`, `print_ver_ nice`, `getlimits_`.
- Table-driven parser tests in `tests` triple format (`test_name`, `args`, `expected_result`), with `:`-delimited arg encoding transformed by `tr`/`sed`.
- Precondition: requires current niceness `0`, else `skip_`.
- `VERBOSE` controls per-case progress output.
- Platform/privilege branches:
  - If `nice -n -1 nice` prints `0`: handles “cannot lower niceness” path, with special GNU/Hurd checks.
  - GNU/Hurd branch tests max niceness handling, clamping, and workaround for glibc bug (PR33614).
  - Non-GNU unprivileged branch checks advisory stderr consistency and fatal handling when stderr write fails (`/dev/full` case, expect `125`).
  - Else (superuser) verifies negative niceness succeeds and stderr stays empty.
- Final overflow test: `nice -n $UINTMAX_OFLOW nice` must succeed via clamping logic.

**Dependencies**
- Test framework helpers: `getlimits_`, `skip_`, `compare`, `returns_`, `framework_failure_`, `Exit`.
- System tools: `uname`, `tr`, `sed`, `mv`; devices `/dev/full`.
- Kernel/libc niceness semantics (`nice(2)` behavior differs by OS/libc).

**Integration role**
- Main regression coverage for `nice` CLI semantics and cross-platform robustness.
- Encodes historical bug guards (coreutils and glibc interactions), preventing reintroduction.

**Risks / edge cases**
- Environment-sensitive:
  - Must start at niceness 0.
  - Behavior varies by privilege and OS (`GNU` vs others).
  - `/dev/full` and device writability assumptions.
- Some assertions depend on exact stderr behavior; localization/message-format changes could affect comparisons.

**Study notes**
- Demonstrates legacy-compatible argument spellings (`-n:1`, `--1`, mixed forms) and cumulative adjustment behavior.
- Valuable example of combining deterministic parser tests with conditional runtime/OS capability probes.

