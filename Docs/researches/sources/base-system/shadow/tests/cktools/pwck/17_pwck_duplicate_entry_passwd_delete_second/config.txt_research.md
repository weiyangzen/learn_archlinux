# Research: sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config.txt

Source group: `group-004982-00dc7f9308a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config.txt`

- **Purpose**: Declares test fixture identities for this scenario: a `user foo` and a malformed group declaration (`group foo with typo in group`), likely used by shared test setup helpers to materialize `/etc/*` inputs before `pwck` runs.
- **Important symbols/config**: Literal tokens `user foo` and `group foo with typo in group`; this file is pure data, no control flow.
- **Dependencies**: Consumed indirectly by the common test harness (`change_config`/`save_config`/`restore_config` in shared scripts), not by `pwck.exp` directly.
- **Integration role**: Seeds the environment so the test can focus on duplicate passwd-entry handling while keeping group-related fixtures explicit.
- **Risks**: The free-form phrase “with typo in group” suggests parser-specific semantics; if parser behavior changes, setup may silently diverge from intent.
- **Study notes**: Confirm how `common/config.sh` parses this mini-DSL and whether this line intentionally creates invalid group content or is only metadata.

---

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/pwck.exp`

- **Purpose**: Drives an interactive `pwck` session with Expect to validate duplicate passwd-entry remediation, choosing to keep the first duplicate and delete the second.
- **Important symbols/config**: `set timeout 2`; `expect_after default` hard-fails; exact prompt/message matches; answers `no` to first delete prompt and `yes` to second; expects `pwck` exit status `2`.
- **Dependencies**: Requires `expect`, `/bin/sh`, `id`, and `pwck`; depends on exact English `pwck` output strings and specific duplicate lines (`.../bin/sh` then `.../bin/bash`).
- **Integration role**: Core behavioral assertion for this test case, validating both interactive decision flow and resulting non-zero status when files were corrected.
- **Risks**: Brittle to localization, message wording changes, prompt format, timeout slowness, and environment assumptions (script always `expect "# "` even though PS1 is conditionally set).
- **Study notes**: Exit code check (`2`) is important semantics; verify against `pwck` docs/changelog if return-code policy changes.

---

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/pwck.test`

- **Purpose**: Shell harness that prepares fixtures, runs `pwck.exp`, and verifies resulting `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected files.
- **Important symbols/config**: `set -e`; sources `../../../common/config.sh` and `../../../common/log.sh`; uses `save_config`, `change_config`, `restore_config`; `trap` ensures restoration on failure; `compare_file.pl` performs assertions.
- **Dependencies**: Shared common test infrastructure, Perl compare script, expected data files under `data/` and `config/etc/`.
- **Integration role**: End-to-end test orchestrator tying interactive behavior (`pwck.exp`) to filesystem state verification and logging.
- **Risks**: Description string says “grpck checks...” while test runs `pwck` (likely copy/paste drift); relies on mutable `/etc` test environment and strict file equality.
- **Study notes**: The trap strategy is robust for cleanup; check whether final `restore_config` plus `trap '' 0` ordering is consistent with other tests to avoid duplicate restore side effects.

