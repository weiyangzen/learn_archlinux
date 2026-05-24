# Research: sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/pwconv.test

Source group: `group-005447-8037a56b1174`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config.txt`

**Purpose**
- Declares required account fixtures for this test case: `foo` (UID 1000) and `foo2` (UID 1001).

**Important symbols / configuration**
- Two user entries act as preconditions the harness must satisfy before running `pwconv.test`.

**Dependencies**
- Consumed by the surrounding shadow test framework (not directly executable).
- Implicitly depends on account setup logic in shared test infrastructure.

**Integration role**
- Provides deterministic identity state so expected `/etc/passwd`/`/etc/shadow` outputs can be compared reliably.

**Risks**
- If fixture parsing/setup changes, this file may silently stop matching actual test state.
- Hardcoded UIDs can conflict with host/container assumptions if isolation is weak.

**Study notes**
- Treat this as declarative test input, not shell syntax.
- Cross-check with expected `data/passwd` and `data/shadow` when debugging mismatches.

---

## `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/pwconv.test`

**Purpose**
- Validates that `pwconv` disables aging fields when system time is effectively unset (`time=0` simulation).

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test helpers.
- `save_config`, `change_config`, `restore_config`: manage system file fixture state.
- `trap '... restore_config' 0`: ensures cleanup and failure logging on exit.
- `LD_PRELOAD=../../../common/time_0.so pwconv`: injects fake time behavior for `pwconv`.
- `compare_file.pl` checks:
  - `data/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Runtime tools: `pwconv`, `rm`, shell.
- Test utilities: shared `common/*.sh`, `common/compare_file.pl`, `common/time_0.so`.
- Expected-output fixtures under `data/` and `config/etc/`.

**Integration role**
- Part of the shadow “failures/pwconv” suite, specifically covering a time-edge-case regression path.
- Exercises end-to-end conversion flow by deleting `/etc/shadow`, running conversion, then snapshot-validating all auth DB files.

**Risks**
- Uses real `/etc/*` paths; requires isolated test environment (container/chroot) to avoid host damage.
- `2>/dev/null` on `pwconv` suppresses diagnostics, making failures less transparent.
- Depends on preload behavior; platform/loader differences can make it flaky.

**Study notes**
- Core assertion is encoded in expected fixture files, especially `data/shadow`.
- When investigating failures, first verify `LD_PRELOAD` actually affected `pwconv`, then inspect diffs from `compare_file.pl`.
- Trap handling indicates cleanup is critical; interrupted runs may leave altered account files if harness isolation is broken.

