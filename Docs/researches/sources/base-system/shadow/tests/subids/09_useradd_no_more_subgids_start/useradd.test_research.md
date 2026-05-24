# Research: sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/useradd.test

Source group: `group-007010-80e2000e95e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/config.txt`

- **Purpose:** Per-test config payload file; currently empty.
- **Important symbols/configuration:** None defined in this file.
- **Dependencies:** Indirect only (whatever loader reads `config.txt` in this test framework); no direct executable content here.
- **Integration role:** Signals that this test case has no extra inline config overrides in `config.txt`.
- **Risks:** Empty file can be ambiguous during maintenance (intentional “no overrides” vs accidentally missing content).
- **Study notes:** Treat as a sentinel/placeholder artifact for test structure consistency unless neighboring harness code proves otherwise.

## FILE: `sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/useradd.test`

- **Purpose:** Validates `useradd` failure behavior when no subordinate GID ranges are available in `/etc/subgid`.
- **Important symbols/configuration:**
  - `set -e`: abort on command failure unless explicitly handled.
  - `log_start` / `log_status`: test lifecycle logging.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/mutation/reset.
  - `trap '... restore_config' 0`: ensures cleanup on exit; switched off at end after explicit restore.
  - Captures `useradd foo` stderr to `tmp/useradd.err`, expects failure and checks exit status `18`.
  - Verifies stderr exactly with `diff -au data/useradd.err tmp/useradd.err`.
  - Verifies no account DB drift via `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Verifies `/etc/subgid` and `/etc/subuid` unchanged with `diff`.
- **Dependencies:**
  - Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Tooling: `useradd`, `diff`, `cat`, `test`, `../../common/compare_file.pl`.
  - Fixtures: `data/useradd.err`, `config/etc/*`.
- **Integration role:** Negative-path regression in the `subids` test suite, asserting both correct failure signaling and no side effects on identity/subid databases.
- **Risks:**
  - Brittle to exact stderr text changes (localization/wording/version changes).
  - Requires privileged/system-level test environment touching real `/etc/*`; unsafe outside isolated test harness.
  - Exit code expectation (`18`) is policy-coupled and may vary if upstream semantics change.
- **Study notes:**
  - This is a strong “transactionality” test: on allocation failure, all identity files must remain unchanged.
  - Error-output fixture (`data/useradd.err`) is part of contract coverage, not just status-code checking.

