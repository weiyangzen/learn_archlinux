# Research: sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/chpasswd.test

Source group: `group-007688-ab8ed2b168bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/chpasswd.test`

### Purpose
Validates `chpasswd` behavior when `/etc/shadow` is absent: password updates should be written into `/etc/passwd` (traditional non-shadow mode) without unintentionally altering group databases or recreating shadow.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: run relative to test directory.
- `.` `../../../common/config.sh`, `../../../common/log.sh`: shared test helpers.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle around `/etc/*` test state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit trap ensures cleanup and failure logging unless explicitly cleared.
- Core action:
  - `rm -f /etc/shadow`
  - `echo 'nobody:test\nlp:test2' | chpasswd`
- Assertions:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl config/etc/group /etc/group`
  - `test ! -f /etc/shadow`
  - `compare_file.pl config/etc/gshadow /etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `rm`, `test`, `chpasswd`.
- Local test framework scripts:
  - `common/config.sh`
  - `common/log.sh`
  - `common/compare_file.pl`
- Test data fixtures:
  - `data/passwd`
  - `config/etc/group`
  - `config/etc/gshadow`

### Integration role
Part of `shadow` usertools `chpasswd` regression suite; specifically exercises fallback semantics when shadow support is unavailable at runtime (missing file), helping ensure compatibility with non-shadow passwd environments and preventing collateral changes to group files.

### Risks / edge cases
- Requires privileged access to manipulate `/etc/*`; hazardous if fixture isolation fails.
- Assumes deterministic hashing/output format in expected `data/passwd`; algorithm/config drift could cause brittle failures.
- `trap ... 0` (EXIT trap) is shell-dependent but standard in POSIX-like `/bin/sh`; portability still worth watching.
- Only tests missing-file case, not permission-denied/corrupt shadow scenarios.

### Study notes
- This test encodes an important contract: **absence of `/etc/shadow` should not block password updates**.
- Group and gshadow comparisons act as non-regression guards for unintended side effects.
- Cleanup discipline (`save_config` + trap + explicit success path) is central to safe system-file mutation tests.

