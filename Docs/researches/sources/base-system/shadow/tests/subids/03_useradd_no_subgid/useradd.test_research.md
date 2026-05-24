# Research: sources/base-system/shadow/tests/subids/03_useradd_no_subgid/useradd.test

Source group: `group-006986-3950886c1926`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config.txt`

### Purpose
- Empty per-test config override file; likely indicates this case runs with baseline/common configuration only.

### Important symbols/configuration
- No local key/value settings are defined in this file.

### Dependencies
- Indirectly depends on the test harness (`../../common/config.sh`) to interpret/consume `config.txt` (if present).

### Integration role
- Acts as a placeholder in the test directory so the harness can support per-test config without special-casing this test.

### Risks
- If harness behavior changes to require explicit keys, an empty file could become ambiguous or silently ignored.

### Study notes
- Confirm in `common/config.sh` how empty `config.txt` is handled (no-op vs default mutation).

---

## FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/useradd.test`

### Purpose
- Regression/behavior test: verifies `useradd` still creates `/etc/subuid` entries when `/etc/subgid` is absent, and does **not** recreate `/etc/subgid`.

### Important symbols/configuration
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: structured test logging.
- `save_config`, `change_config`, `restore_config`: harness lifecycle for mutating system account files safely.
- `trap '... restore_config' 0`: ensures cleanup and failure status on early exit.
- Core operation:
  - `rm -f /etc/subgid`
  - `useradd foo`
- Assertions:
  - `compare_file.pl` against expected `passwd/group/shadow/gshadow`.
  - `test ! -f /etc/subgid` (must remain missing).
  - `diff -au data/subuid /etc/subuid` (must match expected subuid allocation).

### Dependencies
- Shell runtime (`/bin/sh`), `useradd`, `rm`, `test`, `diff`.
- Shared harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Expected fixture files under `data/`.

### Integration role
- Part of `shadow` subid test suite, validating robustness when one subordinate-ID database file is missing.
- Guards behavior critical to partial/legacy system states and packaging edge cases.

### Risks
- Test mutates real `/etc/*` paths; relies heavily on harness isolation/restore correctness.
- Assumes deterministic `useradd foo` output and fixture stability (UID/GID/subuid allocation policy can vary by environment/build options).
- Potential fragility if prior test state leaks (existing `foo`, altered defaults).

### Study notes
- This test codifies asymmetry: missing `/etc/subgid` should not block subuid handling.
- Useful follow-up: inspect neighboring subid tests to map expected behavior matrix (missing `subuid`, both missing, preexisting entries, config toggles).

