# Research: sources/virtualization-containers/qemu/tests/tsan/suppressions.tsan

Source group: `group-036986-55020e050617`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tsan/ignore.tsan`

- **Purpose**: Compile-time ThreadSanitizer ignore list example for QEMU, used to blacklist specific source files from TSan instrumentation/reporting.
- **Important symbols/configuration**:
  - Configure flag pattern: `--extra-cflags=-fsanitize-blacklist=<src path>/tests/tsan/ignore.tsan`
  - Ignored files:
    - `src:bitops.c`
    - `src:bitmap.c`
  - Comments reference dirty-bit paths (e.g., `physical_memory_set_dirty_range`, `physical_memory_get_dirty`) as noisy under TSan.
- **Dependencies**:
  - Requires building with TSan (`-fsanitize=thread`) and compiler support for blacklist/ignorelist behavior via extra CFLAGS.
  - Tied to QEMU build-system `configure` flow.
- **Integration role**:
  - Sits in test/sanitizer tooling; acts as a temporary mitigation to reduce known false-positive/low-value findings while sanitizer runs remain usable.
- **Risks**:
  - Can hide real races in ignored files, reducing bug-detection coverage.
  - Comment says “example ignore list”; may drift from current compiler flag naming/behavior if not maintained.
- **Study notes**:
  - Treat as debt register: each ignored file should map to tracked issues and periodic re-validation.
  - Prefer narrowing ignores over file-wide suppression when feasible.

## `sources/virtualization-containers/qemu/tests/tsan/suppressions.tsan`

- **Purpose**: Runtime TSan suppression list for specific warning classes judged intentional/outside QEMU control.
- **Important symbols/configuration**:
  - `mutex:pthread_mutex_lock` (suppresses recursive-lock double-lock reports)
  - `race:pthread_mutex_init`
  - `race:pthread_mutex_lock` (suppresses init/lock race reports in pthread internals)
  - File comments state policy intent: keep only non-fixable items, with rationale.
- **Dependencies**:
  - Consumed by TSan runtime suppression mechanism (toolchain/runtime support required).
  - Depends on pthread/libc behavior that triggers these reports.
- **Integration role**:
  - Complements compile-time ignore list by filtering specific runtime report signatures, helping keep sanitizer CI signal actionable.
- **Risks**:
  - Broad function-level suppressions may mask legitimate synchronization bugs that manifest through same functions.
  - Suppression creep can normalize ignored races and weaken sanitizer effectiveness.
- **Study notes**:
  - Keep rationale comments aligned with current behavior and platform/toolchain versions.
  - Re-test periodically with suppressions minimized to confirm assumptions still hold.

