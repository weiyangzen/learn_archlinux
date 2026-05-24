# Research: sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config.txt

Source group: `group-004985-ca937df8f9c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — invalid username fixture
- **Purpose:** Provides a minimal test fixture that should trigger `pwck` username validation failure.
- **Important content:**  
  - `user foo`  
  - `group foo with typo in group`  
  The spacing/wording appears crafted so resulting account data yields an invalid username representation (`'f o o'` seen in expect script).
- **Dependencies:** Consumed indirectly by test harness config-switching (`change_config` in `pwck.test`) that stages `config/etc/*` files.
- **Integration role:** Input data for a negative-path `pwck` test; expected behavior is detection-only, no file modification.
- **Risks / caveats:** Fixture intent is implicit; if parser behavior changes, exact invalid-name rendering may differ and break assertion matching.
- **Study notes:** Cross-check staged `config/etc/passwd` generation path to confirm how this text maps to `'f o o'` in `pwck` output.

## `pwck.exp` — interactive assertion script
- **Purpose:** Drives `pwck` in an interactive shell and validates exact stderr/stdout behavior and exit code.
- **Important symbols/config:**
  - `set timeout 2`: aggressive timeout; keeps test fast but brittle under load.
  - `expect_after default { ... FAIL ... exit 1 }`: global fail-fast on unexpected output/timeouts.
  - Root prompt setup via `id -u` and `PS1` assignment; script expects `# ` prompt.
  - Assertions:
    - `expect "invalid user name 'f o o'"`
    - `expect "pwck: no changes"`
    - exit code check via `echo $?` expecting `2`.
- **Dependencies:** `/usr/bin/expect`, `/bin/sh`, `id`, `pwck`.
- **Integration role:** Core behavioral oracle for this case: invalid username is reported, no modifications are made, command exits with nonzero diagnostic code.
- **Risks / caveats:** Exact-string matching is fragile (localization, wording, punctuation, spacing). Prompt assumption (`# `) and timeout can cause false failures in atypical environments.
- **Study notes:** If porting, prefer locale-stable env (`LC_ALL=C`) and potentially regex-based expectations for message variants.

## `pwck.test` — harness wrapper and file-integrity checks
- **Purpose:** Orchestrates fixture setup, runs `pwck.exp`, then verifies account database files remain unchanged.
- **Important symbols/config:**
  - `set -e`: immediate abort on command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - `trap '... restore_config' 0`: ensures cleanup/logging on exit (success or failure) until trap cleared.
  - Post-run integrity checks with `../../../common/compare_file.pl` for:
    - `/etc/passwd`
    - `/etc/group`
    - `/etc/shadow`
    - `/etc/gshadow`
- **Dependencies:** Shared test framework scripts/perl comparator plus system account files.
- **Integration role:** Validates not only `pwck` diagnostics but also non-destructive behavior across all relevant account DB files.
- **Risks / caveats:** Test description says `"grpck check the validity of usernames"` while executing `pwck` (likely copy/paste inconsistency). Running against real `/etc/*` requires correct sandbox/staging from `change_config`; misconfiguration could be high impact.
- **Study notes:** Confirm how `change_config` redirects `/etc/*` for safe testing; this file assumes that isolation is already guaranteed by common framework.

