# Research: sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/config.txt

Source group: `group-004813-6d17791f3f2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/chsh.test`

- **Purpose**
  - Regression test for `chsh` behavior when requested shell path does not exist (`/tmp/bash`).
  - Verifies emitted warning/usage output and confirms no account database files are modified.

- **Important symbols / configuration**
  - `set -e`: aborts on first failing command.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness functions.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config` / `restore_config` / `change_config`: snapshot, switch, and restore test environment.
  - `trap 'log_status ...; restore_config' 0`: cleanup guard on script exit.
  - Core action: `chsh -s /tmp/bash bin 2>tmp/chsh.err`.
  - Output assertion: `diff -au data/chsh.err tmp/chsh.err`.
  - State assertions: `compare_file.pl` checks `passwd`, `group`, `shadow`, `gshadow` against expected baselines.

- **Dependencies**
  - Shell test framework in `tests/common/` (`config.sh`, `log.sh`, `compare_file.pl`).
  - Fixture files: `data/chsh.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
  - Runtime expects writable temp path `tmp/` and access to `/etc/*` test-controlled files (via harness redirection/setup).

- **Integration role**
  - Part of `shadow` `chsh` test suite validating negative-path UX + safety:
    - user-facing diagnostics are stable,
    - no unintended persistence to identity databases on invalid shell selection.

- **Risks / fragility**
  - Message diff is strict; small wording/format changes in `chsh` can fail test even if behavior is acceptable.
  - Relies on harness correctly isolating `/etc` state; misconfigured environment could touch host files or produce false failures.
  - `trap ... 0` plus later `trap '' 0` is deliberate but easy to misread during maintenance.

- **Study notes**
  - Test title string says “usage message”; exact expected output is externalized in `data/chsh.err`.
  - Uses stderr capture only, implying warning/usage is expected on stderr for this scenario.
  - Good example of combining behavioral assertion (stderr) and non-mutation assertion (system db files).

## FILE: `sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/config.txt`

- **Purpose**
  - Placeholder/optional per-test configuration file; currently empty.

- **Important symbols / configuration**
  - No entries; no local overrides declared.

- **Dependencies**
  - None in-file; may still be discovered/consumed by surrounding harness conventionally.

- **Integration role**
  - Signals this test case does not require additional config knobs beyond shared defaults.

- **Risks**
  - If harness expects specific keys here for future behavior, emptiness could become a silent mismatch.

- **Study notes**
  - Keep under observation when comparing sibling tests; non-empty `config.txt` in nearby cases may reveal optional controls this case intentionally omits.

