# Research: sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/useradd.test

Source group: `group-007753-71ed57427a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — Test Fixture Metadata (`15_useradd_usage-e_no_shadow_file`)
- **Purpose**
  - Documents the account/group baseline expected by this test scenario, including deliberate inconsistencies between `/etc/group` and `/etc/gshadow`.
  - Serves as human-readable context for the `config/etc/*` fixture files used in file comparisons later.

- **Important symbols / configuration**
  - Password comments:
    - root: `rootF00barbaz`
    - myuser: `myuserF00barbaz`
  - `user foo` group-state notes:
    - member in `users` only in `/etc/group`
    - member in `tty` only in `/etc/gshadow`
    - member in `floppy`
    - admin of `disk`
    - admin+member of `fax`
    - admin+member of `cdrom` only in `/etc/gshadow`
  - These lines imply intentional split-brain group/gshadow data to validate tool robustness.

- **Dependencies**
  - Indirectly tied to fixture files under `config/etc/` consumed by `compare_file.pl` in the test script.

- **Integration role**
  - Provides scenario rationale: the test is not only about missing `/etc/shadow`, but also about preserving existing passwd/group/gshadow state exactly.

- **Risks**
  - If fixture files diverge from this text, maintainers may misread expected behavior.
  - The mixed `/etc/group` vs `/etc/gshadow` membership/admin state is subtle and easy to break in future fixture edits.

- **Study notes**
  - Treat this file as narrative documentation, not executable input.
  - Cross-check with actual `config/etc/{group,gshadow,passwd}` when investigating failures.

---

### `useradd.test` — Functional Negative Test for `useradd -e` Without `/etc/shadow`
- **Purpose**
  - Verifies `useradd` fails with **usage error** when called with `-e` while `/etc/shadow` is absent.
  - Confirms failure is non-destructive to account/group databases.

- **Important symbols / configuration**
  - `set -e`: aborts on unhandled command failures.
  - Common harness:
    - `. ../../../common/config.sh`
    - `. ../../../common/log.sh`
    - `save_config`, `change_config`, `restore_config`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core action:
    - `rm -f /etc/shadow`
    - `useradd -e '2011-09-11' nobody 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Assertions:
    - exit code must be `2`
    - stderr must match `data/usage.out` via `diff -au`
    - `/etc/passwd`, `/etc/group`, `/etc/gshadow` unchanged via `compare_file.pl`
    - `/etc/shadow` remains absent (`test ! -f /etc/shadow`)

- **Dependencies**
  - Shell environment and test harness scripts (`config.sh`, `log.sh`).
  - Fixture and oracle files:
    - `data/usage.out`
    - `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`
  - Perl comparator: `../../../common/compare_file.pl`
  - System binary under test: `useradd`

- **Integration role**
  - Part of the shadow `usertools/useradd` suite, specifically guarding CLI/error-path behavior tied to shadow-file availability.
  - Helps ensure consistent error messaging and no unintended state mutation on invalid invocation context.

- **Risks**
  - Exact stderr diff is brittle across localization/version/message wording changes.
  - Hard-coded exit code `2` assumes stable error-code contract.
  - Directly touching `/etc/*` requires strong sandbox/isolation; unsafe outside test harness.
  - The `set -e` plus `&& exit 1 || ...` pattern is intentional but can be misread and accidentally “simplified” incorrectly.

- **Study notes**
  - This is a regression-style negative test: behavior correctness is defined by both **status** and **no side effects**.
  - When debugging failures, inspect:
    - `tmp/usage.out` mismatch cause (message drift vs functional drift),
    - whether `change_config` correctly staged fixture files,
    - and whether `/etc/shadow` removal semantics differ in the execution environment.

