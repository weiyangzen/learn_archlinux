# Research: sources/base-system/shadow/tests/cktools/03_grpck_sort/grpck.test

Source group: `group-004833-33b6123d2073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/03_grpck_sort/config.txt`

- **Purpose**: Human-readable fixture notes for the `03_grpck_sort` test case, documenting expected account/group setup before running `grpck -s`.
- **Important symbols/configuration**:
  - Commented credential notes:
    - `root password: rootF00barbaz`
    - `myuser password: myuserF00barbaz`
  - Setup note: `user foo, in group users`.
  - `# no testsuite password` indicates no separate testsuite account password is required in this scenario.
- **Dependencies**: Consumed indirectly by test harness tooling (`change_config`/fixture staging in shared scripts), not executed itself.
- **Integration role**: Acts as fixture metadata aligned with `config/etc/*` and `data/*` expected files used by `grpck.test`.
- **Risks**:
  - Contains plaintext password hints (even if test-only); could be copied into non-test contexts.
  - If fixture comments drift from actual staged files, debugging becomes misleading.
- **Study notes**:
  - Treat this as documentation for fixture intent, not source of truth for verification (verification is file-compare based in `grpck.test`).

## `sources/base-system/shadow/tests/cktools/03_grpck_sort/grpck.test`

- **Purpose**: End-to-end regression test ensuring `grpck -s` sorts `/etc/group` entries without unintended changes to passwd/shadow data.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `cd $(dirname $0)`: run relative to test directory.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle calls:
    - `log_start`, `log_status`
    - `save_config`, `change_config`, `restore_config`
  - Safety trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` (on exit, mark failure + restore unless cleared).
  - Core action: `grpck -s`.
  - Verification via `../../common/compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
  - Success path clears failure trap with `trap '' 0`.
- **Dependencies**:
  - External binary: `grpck`.
  - Shared shell libraries in `tests/common/`.
  - Perl comparator script `compare_file.pl`.
  - Prepared fixture files under `config/` and `data/`.
- **Integration role**:
  - One scenario in `shadow` cktools tests validating group-file normalization behavior.
  - Confirms only group/gshadow sorting-related outputs change as expected, while passwd/shadow remain stable.
- **Risks**:
  - Operates on `/etc/*` paths, so correctness depends on sandboxed fixture redirection inside `change_config`; if misconfigured, could touch host files.
  - `trap ... 0` marks failure on any early exit; relies on explicit success path to avoid false failure logs.
  - Test is exact-file-compare based; benign formatting differences can fail it.
- **Study notes**:
  - Read `config.sh` first to understand how `/etc/*` is virtualized/staged.
  - Investigate `data/group` and `data/gshadow` to see expected sort order rules enforced by `grpck -s`.

