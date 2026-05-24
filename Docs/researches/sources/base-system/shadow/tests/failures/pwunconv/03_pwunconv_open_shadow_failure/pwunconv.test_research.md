# Research: sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/pwunconv.test

Source group: `group-005456-a2b72513143c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config.txt`

### Purpose
Defines minimal test fixture input for this failure scenario: a single group entry (`foo`, GID `1000`).

### Important symbols / configuration
- `group foo, GID 1000`
  - Likely consumed by the test harness’s config mutation/setup step (`change_config` in the test script).

### Dependencies
- Indirect dependency on shared test framework parsing logic (from `../../../common/...` scripts), not shown here.

### Integration role
- Provides deterministic baseline account/group state so the `pwunconv` failure test runs against known files.

### Risks
- If parser expectations for this config format change, fixture setup may silently fail or produce different `/etc/group` content.
- Minimal fixture may miss edge cases (multiple groups, unusual GIDs/names).

### Study notes
- Confirm where this format is parsed (likely in common setup scripts) to understand full fixture capabilities and constraints.


## FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/pwunconv.test`

### Purpose
Validates that `pwunconv` correctly reports failure and exits with status `1` when `/etc/shadow` cannot be opened.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- Shared harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDONLY_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Assertions:
  - exit status must be `1`
  - stderr must match `data/pwunconv.err` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged (`compare_file.pl`)

### Dependencies
- Dynamic preload fault injector: `open_RDONLY_failure.so`
- Shared harness scripts: `config.sh`, `log.sh`
- File comparator: `../../../common/compare_file.pl`
- Expected stderr fixture: `data/pwunconv.err`
- Runtime command under test: `pwunconv`

### Integration role
- Negative-path regression test in Shadow’s failure suite, ensuring error handling and non-destructive behavior when shadow-file access fails.

### Risks
- `LD_PRELOAD`-based fault injection can be environment-sensitive (loader behavior, hardening flags, libc differences).
- Exact stderr diff is brittle to message wording/format changes (localization, upstream text changes).
- Relies on trap cleanup; premature termination outside expected paths can still leave residue if harness is interrupted harshly.

### Study notes
- Compare neighboring `pwunconv` failure tests to map status-code and message consistency across different injected failures.
- Review `open_RDONLY_failure.so` behavior to confirm it only targets intended open calls and path matching semantics.

