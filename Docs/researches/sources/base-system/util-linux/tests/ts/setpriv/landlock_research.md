# Research: sources/base-system/util-linux/tests/ts/setpriv/landlock

Source group: `group-009493-09d810499b25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/setpriv/landlock`

- **Purpose:** Integration test for `setpriv` Landlock CLI behavior. It checks that Landlock support exists, then validates deny-by-default behavior, partial permission failures/successes, combined permission parsing, and wildcard rule handling.
- **Important symbols/configuration:**
  - `TS_TOPDIR`, `TS_DESC`: test metadata/bootstrap.
  - `. "$TS_TOPDIR"/functions.sh`, `ts_init`, `ts_finalize`: util-linux test harness lifecycle.
  - `ts_check_test_command "$TS_CMD_SETPRIV"`: ensures `setpriv` test target exists.
  - Early probe command with `--landlock-access fs` + two `--landlock-rule` entries; skips if unsupported.
  - Subtests:
    - `nothing-allowed`: `--landlock-access fs` with no rules.
    - `partial-access-fail`: `fs:write` but no matching write rule; `cp /dev/null /dev/zero`.
    - `partial-access-success`: adds `path-beneath:write:/dev/zero`.
    - `combined-access`: comma-separated access sets.
    - `wildcard-access`: empty access list in rule (`path-beneath::/`) as wildcard form.
- **Dependencies:** Bash, util-linux test harness (`functions.sh`), `setpriv`, kernel/runtime Landlock support, writable test output paths (`$TS_OUTPUT`).
- **Integration role:** Verifies parsing + enforcement paths for `setpriv` Landlock flags in end-to-end execution, guarding against regressions in argument handling and permission model wiring.
- **Risks/fragility:**
  - Kernel/config/environment variability can cause skips or behavior differences.
  - Uses `/dev/zero` write attempt; relies on expected denial/allow semantics in host environment.
  - Coverage mode explicitly skipped (`COVERAGE=yes`).
- **Study notes:** This is primarily black-box CLI coverage; pair with `setpriv` Landlock implementation to map each subtest to parser and rule-compilation branches.

### `sources/base-system/util-linux/tests/ts/setpriv/seccomp`

- **Purpose:** Smoke/integration test for `setpriv --seccomp-filter` using an `enosys`-based syscall filter case (`fallocate`).
- **Important symbols/configuration:**
  - `ts_check_test_command` for `setpriv`, `enosys` tool, and helper binary.
  - `ts_check_enosys_syscalls fallocate`: precondition that syscall is supported in test setup.
  - `FALLOCATE_TEST="$TS_HELPER_ENOSYS fallocate"`: command under test.
  - `"$TS_CMD_ENOSYS" -s fallocate --dump=.../fallocate.seccomp`: generates seccomp filter file.
  - `setpriv --seccomp-filter ... $FALLOCATE_TEST`: executes helper under installed filter.
- **Dependencies:** Bash, util-linux harness, `setpriv`, `enosys` utilities/helpers, seccomp-capable kernel/userspace support, writable `$TS_OUTDIR`/`$TS_OUTPUT`.
- **Integration role:** Confirms `setpriv` can consume externally generated seccomp policy and apply it to child process execution.
- **Risks/fragility:**
  - Strong dependency on helper tooling correctness (`enosys` and helper binary), not just `setpriv`.
  - Environment/kernel seccomp support can affect reliability.
  - Minimal assertions (mostly command success/failure flow + stderr logging), so semantic depth is limited.
- **Study notes:** Follow-on reading should include `enosys` filter format and `setpriv` seccomp parser to understand what policy features are actually exercised versus just load-path smoke testing.

