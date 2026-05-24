# Research: sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/useradd.test

Source group: `group-007014-1b2d24a6b125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config.txt`

### Purpose
Placeholder/marker file for this test case directory; no content is provided in this work item.

### Important symbols/configuration
No symbols or configuration are visible here.

### Dependencies
None observable from content alone.

### Integration role
Likely part of the test fixture layout (directory completeness or metadata), but there is no direct behavior in the file itself.

### Risks
- Empty file can be ambiguous: unclear whether intentionally blank or missing expected fixture data.
- Future maintainers may not know if content omission is deliberate.

### Study notes
- Verify in full repository whether this file is consumed by harness scripts or just a convention artifact.
- Check neighboring test directories for non-empty `config.txt` patterns.


## `sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/useradd.test`

### Purpose
Shell regression test validating that `useradd` fails when no subordinate UIDs are available in `/etc/subuid`, and that failure is clean (correct status, message, and no unintended account database changes).

### Important symbols/configuration
- `set -e`: fail fast on unexpected command errors.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging/control:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup and failure logging on premature exit.
- Core assertion flow:
  - `useradd foo 2>tmp/useradd.err && exit 1 || { status=$?; }`
  - Expects `status` to equal `16`.
  - Compares stderr with golden file: `diff -au data/useradd.err tmp/useradd.err`.
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - `diff` for `/etc/subgid` and `/etc/subuid`.

### Dependencies
- Runtime tools: `sh`, `useradd`, `diff`, `cat`, `test`, `rm`.
- Project utilities: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files:
  - `data/useradd.err`
  - `config/etc/{passwd,group,shadow,gshadow,subgid,subuid}`
- Writable temp path: `tmp/useradd.err`.

### Integration role
This test is part of the `shadow` subid test suite, guarding error-path behavior of account creation under subuid exhaustion. It verifies both user-facing diagnostics and system-file non-mutation, which is critical for safe failure semantics.

### Risks
- Hard-coded exit code `16` may be version-dependent if upstream changes error mappings.
- Error message diff is exact-string based; small wording/localization changes can cause brittle failures.
- Relies on environment control from shared scripts; if isolation fails, checks against real `/etc/*` are high-impact.
- `tmp/` directory assumptions are implicit (must exist/writeable).

### Study notes
- Confirm meaning/stability of exit code `16` in `useradd` implementation/docs.
- Inspect `change_config` fixture setup to see how “no more subuids” is induced.
- Check whether test suite enforces locale (`LC_ALL=C`) to stabilize stderr matching.
- Review adjacent subid tests for consistent failure-code and file-integrity assertions.

