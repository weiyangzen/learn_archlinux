# Research: sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config.txt

Source group: `group-005007-46a1ac893163`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config.txt`
- **Purpose:** Present but empty; acts as a placeholder metadata/config artifact for this test case directory.
- **Important symbols/configuration:** None defined (0-byte file).
- **Dependencies:** No in-repo references found to `config.txt` in `tests/` or `shadow/`; likely harness- or convention-level placeholder, or unused legacy artifact.
- **Integration role:** Does not directly affect `pwck.test` behavior; test behavior is driven by `config/etc/*` fixtures, `data/pwck.err`, and shared scripts.
- **Risks:** Ambiguous intent can mislead maintainers into expecting hidden config semantics.
- **Study notes:** If test infra docs exist outside this tree, verify whether empty `config.txt` has contractual meaning; otherwise candidate for cleanup/documentation.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/pwck.test`
- **Purpose:** Validates `pwck` CLI option exclusivity: `-r` (read-only) and `-s` (sort) together must fail.
- **Important symbols/configuration:**
  - `set -e` for fail-fast shell behavior.
  - Shared helpers: `. ../../../common/config.sh`, `. ../../../common/log.sh`.
  - Lifecycle functions: `save_config`, `change_config`, `restore_config`.
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures restoration on failure/exit.
  - Core assertion path:
    - `pwck -r -s 2>tmp/pwck.err` must fail.
    - Captured `status` must equal `1`.
    - `diff -au data/pwck.err tmp/pwck.err` enforces exact stderr text.
  - Post-checks: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*` via `compare_file.pl`.
- **Dependencies:**
  - External binary: `pwck`.
  - Test fixtures: `config/etc/{passwd,group,shadow,gshadow}`, `data/pwck.err`.
  - Shared scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
  - Host filesystem writes to `/etc/*` and lock cleanup (`rm -f /etc/passwd.lock`).
- **Integration role:** Negative-usage regression test in the `cktools/pwck` suite; parallels neighboring usage tests (e.g., invalid option handling) and enforces stable CLI contract + no unintended file mutation on argument error.
- **Risks:**
  - Exact stderr diff is brittle across wording changes, localization, or upstream message formatting updates.
  - Assumes exit code `1`; behavior differences across versions/platform patches can cause false failures.
  - Requires privileged/system-level test environment due to direct `/etc` mutation.
- **Study notes:** Good safety pattern: verify both failure semantics and state immutability. If future portability is needed, consider matching key error token(s) instead of full stderr text.

