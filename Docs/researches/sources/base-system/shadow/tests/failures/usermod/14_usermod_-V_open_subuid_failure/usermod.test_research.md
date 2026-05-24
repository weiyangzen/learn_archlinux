# Research: sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/usermod.test

Source group: `group-005636-cdf7fc54a53b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config.txt`

- **Purpose**: Minimal fixture data for this failure test case; defines group state used when test harness rewrites `/etc/*` files.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: creates group `foo` with deterministic GID for reproducible environment.
- **Dependencies**:
  - Consumed indirectly by shared test harness functions (`change_config` from `common/config.sh`) that materialize config into test `/etc` files.
- **Integration role**:
  - Provides baseline group metadata so `usermod -V ... foo` runs against known account/group setup.
- **Risks**:
  - Sparse fixture: if user `foo` definition is expected elsewhere and missing, failures may be ambiguous.
  - Hardcoded GID can conflict if harness isolation is broken.
- **Study notes**:
  - This file is intentionally tiny; value is in deterministic setup, not behavior logic.

## FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/usermod.test`

- **Purpose**: Negative-path regression test ensuring `usermod -V` reports failure when `/etc/subuid` cannot be opened for read/write.
- **Important symbols/configuration**:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/subuid`
  - Expected exit status: `16`
  - Expected stderr checked via `diff -au data/usermod.err tmp/usermod.err`
  - Global trap: on any premature exit, mark failure and `restore_config`.
- **Dependencies**:
  - Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`
  - Fault injection shared object: `open_RDWR_failure.so`
  - File comparison utility: `../../../common/compare_file.pl`
  - Golden error output: `data/usermod.err`
- **Integration role**:
  - Part of `shadow` failure-suite coverage for `usermod` subordinate-ID handling.
  - Verifies both behavior and non-mutation guarantees: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` must remain unchanged.
- **Risks**:
  - Status code `16` and exact stderr text are brittle across message/code refactors.
  - Relies on preload-based syscall failure injection; environment/toolchain differences can cause false negatives.
  - Uses shell `set -e` with compound command flow; subtle changes can alter control behavior.
- **Study notes**:
  - Core assertion is dual: **correct error signaling** + **no side effects** on account databases.
  - Good template for other I/O-failure tests: inject fault, assert code/message, then assert full file invariants.

