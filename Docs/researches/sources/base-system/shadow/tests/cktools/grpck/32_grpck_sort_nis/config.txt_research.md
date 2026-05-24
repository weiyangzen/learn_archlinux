# Research: sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config.txt

Source group: `group-004928-b8a8cdfa17c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config.txt`

- **Purpose:** Scenario note for test case `32_grpck_sort_nis`; documents account/password assumptions and one membership fact (`user foo, in group users`).
- **Important symbols/configuration:** Commented lines for “no testsuite password”, root/myuser passwords, plus a plain-text membership statement.
- **Dependencies:** Indirect only; this file is likely consumed by surrounding test harness/process docs, but no parser/loader is shown in the provided snippet.
- **Integration role:** Provides case-specific setup context for the `grpck` sorting test directory, helping align fixture expectations with account/group state.
- **Risks:** Human-readable text can drift from actual fixture files if not validated automatically; unclear from snippet whether this file is enforced or informational.
- **Study notes:** Check how `config.txt` is used across sibling tests (read by scripts vs. documentation only), and verify it matches `config/etc/*` + `data/*` fixtures.

### `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/grpck.test`

- **Purpose:** End-to-end shell test validating that `grpck -s` sorts group-related entries and leaves unrelated account files matching expected fixtures.
- **Important symbols/configuration:** `set -e`; `save_config`/`change_config`/`restore_config`; `trap` for failure-safe cleanup; `log_start`/`log_status`; `grpck -s`; `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:** POSIX shell, `grpck` executable, shared harness scripts (`../../../common/config.sh`, `../../../common/log.sh`), Perl comparator script, and fixture files under `config/etc/*` and `data/*`.
- **Integration role:** Acts as a regression test in Shadow’s `cktools/grpck` suite, specifically for sort behavior (directory name suggests NIS-oriented ordering expectations).
- **Risks:** Mutates system-style files via harness (`/etc/*` in test environment), so correctness depends on isolation; brittle relative paths; trap only reports failure by default until success path clears it.
- **Study notes:** Inspect `data/group` and `data/gshadow` to understand exact sorted order criteria; confirm whether NIS markers/order are explicitly covered by fixture content.

