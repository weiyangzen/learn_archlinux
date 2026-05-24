# Research: sources/virtualization-containers/qemu/scripts/oss-fuzz/instrumentation-filter-template

Source group: `group-036632-1e61d837fb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/oss-fuzz/build.sh`
- **Purpose**: Build and package `qemu-fuzz-i386` for OSS-Fuzz, then materialize per-target fuzzer executables via hard links.
- **Important symbols/config**:
  - `OSS_FUZZ_BUILD_DIR=./build-oss-fuzz/`
  - `EXTRA_CFLAGS="$CFLAGS -U __OPTIMIZE__"` to work around a clang-11 unresolved `qemu_build_not_reached` issue.
  - Env-driven toolchain/output: `CC`, `CXX`, `CFLAGS`, `OUT`, `GITLAB_CI`.
  - Uses `--enable-fuzzing --target-list="i386-softmmu"`.
  - Sets `ASAN_OPTIONS=detect_leaks=0` before target enumeration.
- **Dependencies**: `bash`, `configure`/`make`, `ldd`, `realpath`, `grep`, `awk`, QEMU source tree layout, OSS-Fuzz env conventions.
- **Integration role**: Primary OSS-Fuzz project build entrypoint; produces runtime bundle (`qemu-bundle`) and target-named binaries expected by fuzzing infra.
- **Risks/edge cases**:
  - `ldd | cut -f3 -d' '` parsing is fragile across `ldd` formats.
  - Hard-link creation assumes same filesystem and existing base binary.
  - Linux/ELF-specific behavior (`ldd`, rpath strategy).
  - `detect_leaks=0` can hide leak findings in this flow.
- **Study notes**:
  - Two-pass build is intentional: first to discover shared libs, second to inject `$ORIGIN/lib` rpath.
  - Target discovery is runtime-driven (`./qemu-fuzz-i386` output), not static.

## `sources/virtualization-containers/qemu/scripts/oss-fuzz/instrumentation-filter-template`
- **Purpose**: SanitizerCoverage filter template selecting instrumentation scope for fuzzing.
- **Important symbols/config**:
  - Includes: `src:*/hw/*`, `src:*/include/hw/*`, `src:*/slirp/*`, `src:*/net/*`.
  - Explicitly keeps `src:*/tests/qtest/fuzz/fuzz.c` instrumented so libFuzzer sees coverage at entry.
  - `fun:*` enables all functions within matched files.
- **Dependencies**: Clang SanitizerCoverage allow/blocklist semantics.
- **Integration role**: Coverage-shaping input for fuzz builds; focuses mutation guidance on device/network paths instead of broad codebase noise.
- **Risks/edge cases**:
  - Missing directories/files reduce useful coverage signal.
  - Overly narrow filters can under-explore non-listed bug-relevant code.
- **Study notes**:
  - Intent is “targeted coverage,” not full-instrumented binaries.

## `sources/virtualization-containers/qemu/scripts/oss-fuzz/minimize_qtest_trace.py`
- **Purpose**: Minimize crashing qtest traces by deleting operations, rewriting write forms, splitting bulk writes, and optionally zeroing bits.
- **Important symbols/config**:
  - Env: `QEMU_PATH`, `QEMU_ARGS`, optional `CRASH_TOKEN`.
  - Modes: `-M1` (iterative extra removal loop), `-M2` (bit-clearing minimization).
  - `check_if_trace_crashes()` establishes/uses crash signature token from subprocess output.
  - `remove_lines()`, `split_write_hint()`, `clear_bits()` implement core heuristics.
- **Dependencies**: Python 3 stdlib (`subprocess`, `struct`, etc.), external `timeout` command, QEMU qtest stdio mode.
- **Integration role**: Post-crash reduction utility for making fuzz-discovered qtest reproducer traces smaller and easier to reason about.
- **Risks/edge cases**:
  - Crash identity heuristic (`CRASH_TOKEN`) can conflate/miss variants; script acknowledges dedup limitations.
  - `shell=True` with env-provided args can be unsafe in untrusted contexts.
  - Timeout-based behavior is timing-sensitive and can be flaky.
  - Algorithm may fail to remove isolated unnecessary bytes in certain layouts (documented in comments).
- **Study notes**:
  - Minimizer first proves base trace crashes, then scales timeout to 5x observed crash latency.
  - Supports both command-level and operand-level minimization.

## `sources/virtualization-containers/qemu/scripts/oss-fuzz/output_reproducer.py`
- **Purpose**: Convert plain qtest traces into either copy-pastable Bash reproducers or C/libqtest test code.
- **Important symbols/config**:
  - CLI: `-bash`, `-c`, `-owner`, `-no_comment`, `-name`, `input_trace`.
  - Env: requires `QEMU_PATH` and `QEMU_ARGS`.
  - `c_reproducer()` maps qtest commands to libqtest calls (`qtest_bufwrite`, `qtest_*`, clock stepping).
  - `c_main()` gates test registration by architecture from `qtest_get_arch()`.
- **Dependencies**: Python 3 stdlib (`argparse`, `textwrap`, `datetime`), QEMU/libqtest API expectations.
- **Integration role**: Bridges fuzz artifacts into actionable bug reports and in-tree regression tests.
- **Risks/edge cases**:
  - Command parsing is token-shape dependent; malformed lines may break conversion.
  - `arch` extraction from `QEMU_PATH.split("-")[-1]` assumes naming convention.
  - Removes qtest-related args heuristically via string replacement.
- **Study notes**:
  - Default output is full C source with optional embedded bash reproducer comment.
  - `print_c_function()` appears unused/incomplete and likely legacy.

## `sources/virtualization-containers/qemu/scripts/oss-fuzz/reorder_fuzzer_qtest_trace.py`
- **Purpose**: Reorder DMA-injected qtest log lines so traces can reproduce via normal `-qtest stdio` without DMA hooks.
- **Important symbols/config**:
  - Input: qtest log output file (`QTEST_LOG=1`, often with `FUZZ_SERIALIZE_QTEST=1`).
  - Filters to lines containing `[R +` or `[S +` and excluding `CLOSED`.
  - Adjacent swap heuristic: if next line is `[DMA]`, swap with current line.
  - Warns on `[DOUBLE-FETCH]` tags via stderr.
- **Dependencies**: Python 3 stdlib only.
- **Integration role**: Converts fuzzer-internal logged behavior into replayable plain qtest command sequence.
- **Risks/edge cases**:
  - Heuristic is local/adjacent; complex interleavings may not replay faithfully.
  - Double-fetch scenarios are explicitly known to be unreliable.
  - Filtering logic may drop nonstandard but relevant log lines.
- **Study notes**:
  - Final output strips log prefixes and prints raw qtest commands only.
  - Designed as a pragmatic reproducer aid, not a full semantic trace reconstructor.

