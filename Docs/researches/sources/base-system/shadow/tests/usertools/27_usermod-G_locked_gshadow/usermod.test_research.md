# Research: sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/usermod.test

Source group: `group-007414-7889ce013b25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config.txt`

### Purpose
Placeholder config file for this test case; currently empty.

### Important symbols/configuration
No content, variables, or directives.

### Dependencies
None directly from this file.

### Integration role
Likely part of the standard per-test directory layout (`config.txt` alongside test script), even when no extra config overrides are needed.

### Risks
- Empty file may confuse maintainers about whether missing setup is intentional.
- If harness expects meaningful content here in some contexts, emptiness could hide misconfiguration (not evidenced in this snippet).

### Study notes
- Verify in broader test framework whether `config.txt` is optional, convention-only, or parsed by shared helpers.


## FILE: `sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/usermod.test`

### Purpose
Regression/behavior test ensuring `usermod -G` fails safely when `/etc/gshadow` is lock-protected (`/etc/gshadow.lock` exists).

### Important symbols/configuration
- `set -e`: fail fast on unexpected command errors.
- Shared helpers:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Logging and lifecycle:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Cleanup trap:
  - `trap '... restore_config; rm -f /etc/gshadow.lock' 0`
- Core assertion flow:
  - Create lock file: `touch /etc/gshadow.lock`
  - Run: `usermod -G bin foo 2>tmp/usermod.err`
  - Expect failure status `10`
  - Diff stderr against golden file: `diff -au data/usermod.err tmp/usermod.err`
  - Verify no account DB mutation via `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- System command: `usermod`
- Writable `/etc` test environment (or isolated test root managed by harness)
- Perl helper: `../../common/compare_file.pl`
- Expected stderr fixture: `data/usermod.err`
- Prepared baseline snapshots under `config/etc/*`

### Integration role
This test validates lock-handling correctness and non-destructive failure semantics in shadow’s usertools suite, specifically for supplementary group modification when gshadow is unavailable due to lock.

### Risks
- Hardcoded expected exit code `10` can break if upstream exit-code policy changes.
- Direct `/etc/gshadow.lock` path assumes harness safely redirects/isolates system files.
- Strict stderr diff is brittle across message wording/format changes (localization or minor text edits).

### Study notes
- Cross-check other `usermod` lock-related tests for consistent status-code mapping.
- Confirm whether lock detection checks `gshadow.lock` specifically vs generalized lock API behavior.
- Review how `change_config` sandboxes `/etc` to ensure host safety during execution.

