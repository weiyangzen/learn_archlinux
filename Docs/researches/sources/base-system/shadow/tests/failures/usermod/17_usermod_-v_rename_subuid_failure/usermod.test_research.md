# Research: sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/usermod.test

Source group: `group-005648-cdcd0753f8f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/config.txt`

**Purpose**
- Declares fixture input for the test environment: a single group `foo` with `GID 1000`.

**Important symbols/config**
- `group foo, GID 1000`: minimal identity state needed so `usermod ... foo` can run against a known account/group setup created by shared test harness files.

**Dependencies**
- Consumed indirectly by the shared test setup (`save_config` / `change_config` in common scripts), not by direct shell parsing in this file.

**Integration role**
- Provides deterministic baseline state for `/etc/group`-related checks in the failure scenario.

**Risks**
- If fixture parsing rules in common harness change, this shorthand line could be misread.
- Sparse fixture content means test coverage is narrow (focused on subuid write failure, not broader account topology).

**Study notes**
- This file is intentionally minimal; behavior validation comes from `usermod.test` plus expected stderr fixture (`data/usermod.err`).


### FILE: `sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/usermod.test`

**Purpose**
- Validates that `usermod -v` correctly fails when writing `/etc/subuid` fails (simulated rename failure), returns the expected exit code, emits expected error text, and leaves account databases unchanged.

**Important symbols/config**
- `LD_PRELOAD=../../../common/rename_failure.so` + `FAILURE_PATH=/etc/subuid`: injects fault on rename path for `/etc/subuid`.
- Command under test: `usermod -v 100000-100000 foo`.
- Expected exit status: `16` (`test "$status" = "16"`).
- Error output check: `diff -au data/usermod.err tmp/usermod.err`.
- Integrity checks: `compare_file.pl` compares expected vs live `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- Safety/harness controls:
- `set -e`
- `save_config`, `change_config`, `restore_config`
- trap on exit to restore and mark failure unless success path clears it.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Failure injector library: `../../../common/rename_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected stderr fixture: `data/usermod.err`.
- Runtime tools: `usermod`, `diff`, shell.

**Integration role**
- Part of shadow’s negative/failure test suite for `usermod`, specifically subordinate UID assignment robustness and rollback/no-corruption guarantees when atomic file update fails.

**Risks**
- Exit code `16` is hardcoded; if upstream exit-code mapping changes, test fails even if behavior is still acceptable.
- Depends on exact stderr text; message wording changes can cause false negatives.
- Relies on `LD_PRELOAD` fault injection, which may be environment-sensitive.
- Assumes `foo` account exists via fixture/harness; missing setup causes unrelated failure.

**Study notes**
- Core assertion pattern is strong: fail path + diagnostic check + post-state immutability across all key account files.
- Good example of transactional behavior testing for system account tools.

