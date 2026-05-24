# Research: sources/base-system/shadow/tests/subids/45_usermod_-v_no_subgid/usermod.test

Source group: `group-007154-797c9e5d2ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/45_usermod_-v_no_subgid/config.txt`

### Purpose
Placeholder for test-specific configuration overrides; currently empty, so this case relies entirely on shared test harness defaults.

### Important symbols/configuration
- None defined in this file.

### Dependencies
- Implicit dependency on the surrounding test framework reading `config.txt` (if present).

### Integration role
- Acts as a no-op config artifact in this test directory, documenting that no extra config is required.

### Risks
- Empty file can hide intent ambiguity (was config intentionally unnecessary, or omitted?).

### Study notes
- Compare with neighboring tests to see whether `config.txt` is conventionally optional or required by tooling.

---

## FILE: `sources/base-system/shadow/tests/subids/45_usermod_-v_no_subgid/usermod.test`

### Purpose
Negative test validating `usermod -v` behavior when `/etc/subuid` is missing: command must fail, return exit status `2`, emit expected stderr, and leave account DB files unchanged.

### Important symbols/configuration
- `set -e`: abort on unhandled command failures.
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Cleanup trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - `rm -f /etc/subuid`
  - `usermod -v 100000-100000 foo` expected to fail
  - capture `$status`, assert `test "$status" = "2"`
  - stderr must match `data/usermod.err` via `diff -au`
- Integrity checks (no unintended mutation):
  - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid` against fixtures
  - assert `/etc/subuid` does not exist

### Dependencies
- External commands: `usermod`, `rm`, `diff`, `cat`, `test`.
- Test utilities: `../../common/compare_file.pl`.
- Fixtures: `config/etc/*`, `data/usermod.err`, temp output `tmp/usermod.err`.
- Requires privileged/isolation-capable test environment (touches `/etc/*`).

### Integration role
- Part of shadow’s `subids` regression suite; enforces failure semantics and no-side-effect guarantees for subordinate UID handling when required backing file is absent.

### Risks
- Filename says `no_subgid` while behavior checks missing `/etc/subuid` and `-v` (subuid) path; naming mismatch may confuse maintainers.
- Exact stderr diff is brittle to wording/localization changes.
- Direct `/etc` mutation is hazardous outside proper sandbox/chroot.
- Test description string has typo (`"fails is there is no subuid file"`), minor clarity issue.

### Study notes
- `-v` targets subordinate UID ranges; this test locks expected failure mode to exit code `2`.
- Pattern `cmd && exit 1 || status=$?` is used to enforce failure while capturing non-zero status under `set -e`.
- Good example of defensive post-failure invariants (state files explicitly verified unchanged).

