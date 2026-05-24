# Research: sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/useradd.test

Source group: `group-007038-8204426c01a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/config.txt`

### Purpose
Placeholder config artifact for this test case; in the provided snapshot it is empty.

### Important symbols/configuration
- No content is available, so no direct configuration knobs can be inferred from this file alone.

### Dependencies
- None visible from file content.

### Integration role
- Likely part of the test fixture directory layout, but this specific file contributes no runtime behavior in the shown state.

### Risks
- Empty fixture files can be misleading if future maintainers expect active configuration here.
- If test logic implicitly relies on this file existing (not its content), accidental deletion could still break harness assumptions.

### Study notes
- Treat as structural/placeholder unless cross-references elsewhere confirm semantic use.

---

## FILE: `sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/useradd.test`

### Purpose
Shell regression test validating that `useradd` fails when subgid configuration is invalid, with:
- exact exit status `18`
- exact stderr output match (`data/useradd.err`)
- no mutation of account databases or subordinate ID files.

### Important symbols/configuration
- `set -e`: fail-fast behavior for unexpected command errors.
- `log_start`, `log_status`: test lifecycle logging.
- `save_config`, `change_config`, `restore_config`: harness helpers for staging and restoring `/etc`-like state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup + failure logging on early exit.
- Captured failure path:
  - `useradd foo 2>tmp/useradd.err && exit 1 || { status=$?; }`
  - Ensures success from `useradd` is treated as test failure.
- Assertions:
  - `test "$status" = "18"`
  - `diff -au data/useradd.err tmp/useradd.err`
  - file integrity checks on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

### Dependencies
- Shell + core utilities: `diff`, `cat`, `test`, `rm`.
- Shadow test framework files:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Expected output fixture: `data/useradd.err`.
- Fixture baseline files under `config/etc/*`.

### Integration role
- Part of Shadow’s `tests/subids` suite; acts as a negative-path guard for subordinate GID config validation in `useradd`.
- Protects both user-facing behavior (status/message) and system integrity (no partial writes on failure).

### Risks
- Hardcoded exit code `18` may cause fragility if upstream error-code mapping changes.
- Exact stderr diff is locale/wording sensitive.
- Reliance on harness side effects (`change_config`) means hidden fixture changes can alter test semantics.
- Uses trap on `0` (EXIT); unexpected shell differences could affect cleanup behavior in non-POSIX environments.

### Study notes
- This test encodes an atomicity contract: invalid subgid config must abort before any account DB modification.
- To diagnose failures, compare `tmp/useradd.err` and inspect any unexpected drift in `/etc/subuid`/`/etc/subgid` first, then core account files.

