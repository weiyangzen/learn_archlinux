# Research: sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/usermod.test

Source group: `group-008122-e296064e03d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config.txt`

### Purpose
Defines initial fixture state for the test: two existing users (`foo` UID 1000, `foo2` UID 1001).

### Important symbols/configuration
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`

These lines are declarative preconditions used by the test harness to build `/etc/*` test data.

### Dependencies
- Consumed by the surrounding shadow test framework (via `change_config`/fixture setup in common scripts).

### Integration role
Provides deterministic account state so `usermod -e bar foo` can be tested against a known valid user.

### Risks
- If fixture parsing format changes, this file can silently become ineffective.
- Minimal fixture coverage: only verifies one target user path; no edge UIDs/groups here.

### Study notes
- This file is intentionally sparse; behavior validation is in `usermod.test`, while this file only sets identity baseline.

---

## FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/usermod.test`

### Purpose
Negative test verifying `usermod` rejects an invalid expiry argument (`-e bar`) and does not mutate account databases.

### Important symbols/configuration
- `set -e`: fail-fast shell behavior.
- `save_config` / `change_config` / `restore_config`: test harness lifecycle for `/etc` fixture switching.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on exit.
- Core command:
  - `usermod -e bar foo 2>tmp/usermod.err && exit 1 || { status=$?; }`
  - Expects non-zero and captures status.
- Assertions:
  - `test "$status" = "3"` (expected error code for invalid argument).
  - `diff -au data/usermod.err tmp/usermod.err` (stderr/usage text match).
  - `compare_file.pl` checks `passwd`, `group`, `shadow`, `gshadow` unchanged.

### Dependencies
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- `usermod` binary from shadow toolset
- Baseline files under `config/etc/*` and expected stderr in `data/usermod.err`

### Integration role
Part of shadow’s usermod regression suite; validates argument parsing contract and no-side-effect guarantees on invalid input.

### Risks
- Hard-coded exit status `3` may be brittle across implementations/versions.
- Exact stderr diff can fail on wording/format/localization changes.
- Assumes harness safely redirects `/etc` operations to test fixtures; misconfiguration would be high impact.

### Study notes
- The `&& exit 1 || { status=$?; }` pattern is a deliberate shell idiom to assert failure and still capture the failing code under `set -e`.
- The test validates both behavior (`reject input`) and state integrity (`no file mutation`), which is good negative-test design.

