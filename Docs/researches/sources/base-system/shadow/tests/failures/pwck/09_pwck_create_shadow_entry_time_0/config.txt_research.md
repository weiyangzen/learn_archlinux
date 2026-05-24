# Research: sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config.txt

Source group: `group-005432-1063ddac5334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config.txt`

**Purpose**
- Defines fixture mutations for this test case: a user `foo` and a deliberately malformed group directive (`group foo with typo in group`).

**Important symbols/configuration**
- `user foo`: likely ensures passwd-side account presence in generated test config.
- `group foo with typo in group`: intentionally invalid input to exercise parser/error-tolerance paths in test setup tooling (not `pwck` directly).

**Dependencies**
- Consumed by shared test harness helpers (`change_config` from common scripts) rather than by `pwck.exp` directly.

**Integration role**
- Provides baseline `/etc/*` test state before running interactive `pwck`; supports scenario where shadow lacks an entry for a passwd user.

**Risks**
- The “typo” line relies on expected behavior of config parser; parser changes could break fixture application before the real assertion is reached.

**Study notes**
- Confirm how `config.txt` grammar is parsed in `../../../common/config.sh` utilities to understand whether malformed group lines are ignored, warned, or fatal.

---

## `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/pwck.exp`

**Purpose**
- Automates interactive `pwck` session to verify behavior when system time is forced to epoch `0`: missing shadow entry is offered for creation, accepted, and files updated.

**Important symbols/configuration**
- `set timeout 2`: tight interaction timeout.
- `expect_after default { ... FAIL ... }`: fail-fast for any unexpected dialogue.
- `LD_PRELOAD=../../../common/time_0.so pwck`: key mechanism forcing `time()` to return `0`.
- Expected prompts:
  - `"no matching password file entry in /etc/shadow"`
  - `"add user 'bar' in /etc/shadow? "`
  - `"pwck: the files have been updated"`
- Exit-code assertion via shell: expects `2`.

**Dependencies**
- `/usr/bin/expect`.
- `time_0.so` preload shim from shared test assets.
- Root shell prompt assumption (`expect "# "`), and functioning `pwck` binary in PATH.

**Integration role**
- Core behavioral validator for this regression/edge test; drives the mutation path and captures semantic output/return code.

**Risks**
- Brittle against prompt/message text changes and localization.
- Hardcoded user prompt uses `'bar'`; mismatch with fixture naming could indicate implicit fixture state dependency outside shown files.
- Prompt detection assumes root (`# `); non-root execution path is not handled despite setting PS1 conditionally.

**Study notes**
- Trace where `bar` is introduced (likely fixture files under `config/`), since it is not in `config.txt`.
- Verify why `pwck` exit code `2` is expected for “files updated” path.

---

## `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/pwck.test`

**Purpose**
- Orchestrates end-to-end test lifecycle: setup, run expect script, then file-level verification of passwd/group/shadow/gshadow outputs.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `trap ... restore_config`
  - `change_config`
  - `./pwck.exp`
- Verification:
  - `compare_file.pl` against expected fixtures:
    - `config/etc/passwd`
    - `config/etc/group`
    - `data/shadow`
    - `config/etc/gshadow`

**Dependencies**
- Shared common shell libs and perl comparator.
- Expected fixture tree (`config/etc/*`, `data/shadow`).
- Functional `pwck.exp` and expect runtime.

**Integration role**
- Test harness entrypoint used by suite runner; encapsulates environment mutation, assertion checks, logging, and cleanup discipline.

**Risks**
- Cleanup relies on trap correctness; any early environment mismatch can affect host-like `/etc` test targets.
- Uses real `/etc/*` paths in checks, so safe isolation depends entirely on the shared harness behavior.
- Divergence between expected data and interactive script assumptions (e.g., user `bar`) can create non-obvious failures.

**Study notes**
- Inspect `change_config`/`restore_config` implementation to confirm whether `/etc` is chrooted, bind-mounted, or directly edited in test sandbox.
- `data/shadow` being the only non-`config/etc` expected file suggests this case’s primary assertion is shadow-entry content under `time=0` semantics.

