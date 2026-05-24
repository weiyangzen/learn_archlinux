# Research: sources/base-system/shadow/tests/convtools/01/run

Source group: `group-005029-ea0094bc7313`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/01/run`

### Purpose
End-to-end shell test for shadow-utils conversion tools: `pwconv`, `grpconv`, `pwunconv`, `grpunconv`.  
It validates file content transitions between split (`passwd`+`shadow`, `group`+`gshadow`) and merged forms, plus basic `/etc/shadow` ownership/mode expectations.

### Important symbols / configuration
- `set -e`: fail fast on first command error.
- `save()`:
  - Backs up `/etc/{passwd,group,shadow,gshadow}` and `-` backups into `tmp/`.
  - Builds expected `tmp/shadow.2` from `data/2/shadow`, injecting:
    - current day count (`DATE` from epoch seconds / 86400),
    - `PASS_WARN_AGE` parsed from `/etc/login.defs`.
- `restore()`:
  - Restores backed-up system account files and cleans `tmp`.
- `trap 'restore' 0`: always restore on exit.
- Test data roots:
  - `data/1/*`: unconverted baseline.
  - `data/2/*`: converted expected state.

### Dependencies
- External tools: `pwconv`, `grpconv`, `pwunconv`, `grpunconv`, `diff`, `stat`, `grep`, `cp`, `rm`, `mkdir`, `rmdir`, `date`.
- Requires writable real `/etc` and group name `shadow` for permission check (`stat -c "%a %u %G"` equals `440 0 shadow`).

### Integration role
This script is a privileged integration test in shadow’s test suite. It verifies that conversion utilities mutate canonical account DB files exactly as expected and that reverse conversions restore baseline structure.

### Risks / fragility
- Modifies live `/etc` files; unsafe outside isolated test environment (container/chroot/VM).
- Hard-coded permission expectation may fail on systems not using group name `shadow`.
- Parsing `PASS_WARN_AGE` assumes a straightforward `login.defs` line format.
- Comment/rationale mentions `su` switching users, but body tests conversion tools, indicating stale/misaligned test header.

### Study notes
- The dynamic rewrite of expected `shadow` (date + warn age) explains why static fixture comparison is still possible.
- Sequence verifies forward conversion (`pwconv`/`grpconv`) then reverse conversion (`pwunconv`/`grpunconv`) with strict presence/absence checks for `shadow` and `gshadow`.
- Cleanup robustness relies on `trap`; any interruption bypassing shell exit handling could still leave `/etc` altered.

