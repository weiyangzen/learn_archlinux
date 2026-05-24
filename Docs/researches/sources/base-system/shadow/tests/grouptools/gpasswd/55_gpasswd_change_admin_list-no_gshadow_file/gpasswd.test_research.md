# Research: sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/gpasswd.test

Source group: `group-005954-f10cb24f46b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config.txt`

- **Purpose**: Defines the test fixture state for a `gpasswd -A` scenario where `/etc/gshadow` is absent.
- **Important symbols/configuration**:
  - Commented credentials indicate known test account passwords (`root`, `myuser`) used by broader suite setup.
  - Group membership/admin matrix for `foo` is intentionally mixed across `/etc/group` and `/etc/gshadow`:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `cdrom` admin/member only in `/etc/gshadow`
    - Others present normally (`floppy`, `disk`, `fax`)
- **Dependencies**: Consumed by suite config-generation helpers (via `change_config` in common scripts), not directly executable.
- **Integration role**: Provides a nontrivial baseline to ensure the test validates missing-`gshadow` behavior independent of existing group/admin complexity.
- **Risks**:
  - If fixture-generation logic diverges from these declarations, the test may pass/fail for the wrong reason.
  - Mixed “only in one file” entries can mask regressions if normalization logic changes elsewhere.
- **Study notes**: This fixture is crafted to prove that `gpasswd -A` must hard-fail specifically on missing `/etc/gshadow`, not due to malformed group topology.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/gpasswd.test`

- **Purpose**: Verifies `gpasswd -A foo users` fails when `/etc/gshadow` does not exist.
- **Important symbols/configuration**:
  - `set -e`: strict failure mode.
  - `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, and cleanup.
  - `trap '...FAILURE...restore_config' 0`: ensures restoration on early exit.
  - Explicit deletion: `rm -f /etc/gshadow`.
  - Expected failure code: `17` (`E_GSHADOW_NOTFOUND`).
  - Error output must match golden file: `diff -au data/gpasswd.err tmp/gpasswd.err`.
  - Post-check invariants:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow` unchanged (`compare_file.pl`)
    - `/etc/gshadow` still absent.
- **Dependencies**:
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Test artifact expectation: `data/gpasswd.err`.
  - Runtime binary under test: `gpasswd`.
- **Integration role**: Negative-path regression test in shadow’s grouptools suite, asserting correct errno-style exit code and message contract for missing gshadow.
- **Risks**:
  - Fragile against wording/localization changes in stderr (`diff` exact match).
  - Exit-code assertion uses string comparison; shell portability is generally fine but tightly coupled to suite conventions.
  - Requires privileged/system-level file manipulation semantics in test environment.
- **Study notes**:
  - Pattern worth reusing: assert **both** status code and filesystem immutability on failure.
  - Good example of failure-mode testing that protects against partial writes or silent fallback behavior.

