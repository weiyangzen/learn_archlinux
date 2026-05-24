# Research: sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/gpasswd.test

Source group: `group-005866-84fe6cf0e1f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config.txt`

- **Purpose**
  - Defines the test fixture assumptions for case `33_gpasswd_add_user_to_group-no_gshadow_file`: a user `foo` exists and is currently in group `users`.
  - Documents known credentials used by the broader test harness image/setup (comments only).

- **Important symbols / configuration**
  - `user foo, in group users`: key precondition for `gpasswd -a foo bin`.
  - Commented passwords (`root`, `myuser`) are informational and not parsed by this script.

- **Dependencies**
  - Relies on harness behavior in `common/config.sh` to materialize expected `/etc/*` state from fixture data.
  - Implicit dependency on a prepared test system where `foo` exists before execution.

- **Integration role**
  - Serves as human-readable scenario metadata paired with `gpasswd.test` and expected output files under `config/` and `data/`.
  - Helps maintainers understand initial identity/group topology for deterministic assertions.

- **Risks / edge cases**
  - If fixture provisioning changes (e.g., `foo` missing or initial groups differ), test can fail for setup reasons rather than `gpasswd` behavior.
  - Password comments can drift from real fixture credentials, causing operator confusion during manual debugging.

- **Study notes**
  - Treat this file as scenario documentation, not executable config.
  - Verify actual fixture truth in `config/etc/*` and harness scripts when failures occur.

---

## `gpasswd.test` — `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/gpasswd.test`

- **Purpose**
  - Validates that `gpasswd -a foo bin` succeeds when `/etc/gshadow` is absent, and that no unintended account database files are modified.

- **Important symbols / flow**
  - `set -e`: aborts on first failing command.
  - `save_config` / `change_config` / `restore_config`: harness lifecycle for sandboxing `/etc` state.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on abnormal exit.
  - `rm -f /etc/gshadow`: core precondition for this test variant.
  - `gpasswd -a foo bin`: action under test.
  - `compare_file.pl` checks:
    - `/etc/passwd` equals `config/etc/passwd`
    - `/etc/group` equals `data/group`
    - `/etc/shadow` equals `config/etc/shadow`
  - `test ! -f /etc/gshadow`: asserts no gshadow recreation.
  - Success path logs `SUCCESS`, restores config, clears trap.

- **Dependencies**
  - Shell utilities: `rm`, `test`, POSIX `sh`.
  - Shadow tool binary: `gpasswd`.
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Fixture files: `config/etc/passwd`, `config/etc/shadow`, `data/group`.

- **Integration role**
  - One targeted regression/behavior test within Shadow’s `grouptools/gpasswd` suite.
  - Confirms behavior under degraded state (`/etc/gshadow` missing), which is important for robustness across partially configured systems.

- **Risks / edge cases**
  - Assumes command is run with privileges sufficient to edit `/etc/group`; otherwise false negatives.
  - Strong exact-file compares may fail on harmless formatting/order differences if fixtures/harness evolve.
  - Assertion `test ! -f /etc/gshadow` encodes a specific policy (do not recreate file); if upstream behavior changes intentionally, this test becomes outdated.
  - Uses `/etc` paths directly, so isolation correctness depends entirely on harness implementation.

- **Study notes**
  - This is a **state-transition test**: precondition (`no gshadow`) → operation (`gpasswd -a`) → full-state invariants.
  - Key invariant pattern:
    - `passwd` unchanged
    - `shadow` unchanged
    - `group` changed exactly as expected
    - `gshadow` still absent
  - For debugging, inspect diff output from `compare_file.pl` first to separate functional vs fixture drift issues.

