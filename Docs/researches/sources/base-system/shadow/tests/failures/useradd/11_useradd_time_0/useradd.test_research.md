# Research: sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/useradd.test

Source group: `group-005502-a52fa4b87c5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config.txt`

**Purpose**
- Declares pre-test account state assumptions: `foo` (UID 1000) and `foo2` (UID 1001) already exist.

**Important symbols / configuration**
- Plain-text fixtures:
  - `user foo exists, UID 1000`
  - `user foo2 exists, UID 1001`
- Likely consumed by shared test harness setup to pre-seed `/etc/{passwd,shadow,group,gshadow}` state.

**Dependencies**
- Indirect dependency on test framework parsers in `tests/common` (not shown here) that interpret this config format.

**Integration role**
- Provides deterministic baseline so `useradd foo` behavior under mocked time can be validated against expected output files.

**Risks**
- If harness parser rules change, this free-form text format could silently misconfigure setup.
- UID assumptions may conflict with host/container state if isolation is incomplete.

**Study notes**
- Confirm where this config is parsed and whether format is strict or tolerant.
- Check whether UID allocation logic in expected files depends on both pre-existing users.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/useradd.test`

**Purpose**
- Regression/failure test verifying `useradd` disables password aging when system time is effectively `0` (epoch/unset-time simulation).

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup + failure logging.
- Core test action:
  - `LD_PRELOAD=../../../common/time_0.so useradd foo`
  - `time_0.so` injects mocked time behavior.
- Validation:
  - `compare_file.pl` compares expected `data/{passwd,group,shadow,gshadow}` with live `/etc/*`.

**Dependencies**
- Shell environment with `useradd`.
- Shared test utilities (`config.sh`, `log.sh`, `compare_file.pl`).
- Preload library `time_0.so` for time manipulation.
- Expected fixture files in local `data/`.

**Integration role**
- Fits in Shadow’s failure/regression suite, asserting correct account-file writes under abnormal clock conditions and guarding against aging-field regressions in `/etc/shadow`.

**Risks**
- `LD_PRELOAD` can be blocked/restricted in some runtimes, causing false negatives.
- Test touches real `/etc/*`; relies heavily on harness isolation and reliable `restore_config`.
- `2>/dev/null` hides `useradd` diagnostics, reducing failure observability.

**Study notes**
- Inspect expected `data/shadow` to see exact “aging disabled” representation.
- Review `time_0.so` implementation to confirm whether it forces `time()==0` globally or selectively.
- Verify trap semantics: cleanup runs on all exits; success path explicitly clears trap after restore.

