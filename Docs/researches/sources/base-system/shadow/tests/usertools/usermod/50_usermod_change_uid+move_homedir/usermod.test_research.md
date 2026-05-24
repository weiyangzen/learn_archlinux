# Research: sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/usermod.test

Source group: `group-008212-2246e5c4013b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config.txt`
- **Purpose:** Declares the test precondition that user `foo` must exist before the scenario runs.
- **Important symbols/config:** Single directive: `user foo exists`.
- **Dependencies:** Consumed by the surrounding test harness (likely via shared `config.sh` flow), not directly executable itself.
- **Integration role:** Provides environment setup contract for `usermod.test`, ensuring ownership/chown operations on `/home/foo` can resolve account/group metadata.
- **Risks:** If harness ignores or misparses this config, the test will fail later in less-obvious places (`chown`, `usermod`) rather than at setup.
- **Study notes:** This file is a fixture declaration, not assertion logic; behavior details are in the shell test.

### `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/usermod.test`
- **Purpose:** Validates that `usermod -m -d /home/foo2 -u 1001 foo` correctly changes UID and moves home directory while preserving expected account files and file ownership/group semantics.
- **Important symbols/configuration:**
  - `set -e` enforces fail-fast behavior.
  - Sources shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config` to isolate and revert system account files.
  - Exit trap performs cleanup and marks failure unless explicitly cleared.
  - Core command under test: `usermod -m -d /home/foo2 -u 1001 foo`.
  - Verifies `/etc/{passwd,group,shadow,gshadow}` against fixtures via `compare_file.pl`.
  - Validates moved home contents via deterministic `stat ... | sort` then `diff` against `data/home_ls-a`.
- **Dependencies:**
  - System tools: `usermod`, `mkdir`, `chown`, `chgrp`, `stat`, `diff`, `rm`, `test`, `sort`.
  - Test harness utilities and fixture files (`data/passwd`, `config/etc/*`, `data/home_ls-a`).
  - Requires privileges to modify `/etc/*` account DBs and `/home/*`.
- **Integration role:** End-to-end regression test in Shadow’s usermod suite, checking both account DB updates and filesystem migration side effects in one scenario.
- **Risks:**
  - Environment-coupled paths (`/home/foo`, `/home/foo2`, `/etc/*`) can conflict on non-isolated hosts.
  - Trap always logs `FAILURE` on unexpected exit; if cleanup is interrupted, residue may affect later tests.
  - `stat /home/foo2/.*` may vary by platform/tooling behavior; fixture strictness can cause portability issues.
  - Assumes UID `1001` availability and deterministic fixture state.
- **Study notes:**
  - Test intentionally sets mixed ownership (`foo`, `root`) before move to verify preservation after UID/home change.
  - Account-file checks and filesystem-content checks are both required to pass, so this case covers functional correctness plus metadata integrity.

