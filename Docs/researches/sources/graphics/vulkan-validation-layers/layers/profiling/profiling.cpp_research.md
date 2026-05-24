# Research: sources/graphics/vulkan-validation-layers/layers/profiling/profiling.cpp

Source group: `group-022047-310822aba3f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/profiling/compare.py`
- **Purpose:** CLI diff tool for two zone-stat CSVs (reference vs comparison), printing per-zone count/latency deltas with ANSI color intensity based on percent change.
- **Important symbols/config:**
  - `strip_ansi`, `pad_ansi`: keep table alignment correct despite color escapes.
  - `read_overall_data`: parses `Zone Name`, `Count`, `Avg/Median/Min/Max (ms)`.
  - `format_diff`: returns `±X% (±Y ms)` or `N/A` when ref is zero.
  - Positional args: `reference_csv`, `comparison_csv`.
- **Dependencies:** stdlib only (`csv`, `argparse`, `re`, `sys`).
- **Integration role:** Downstream comparator for CSVs produced by profiling workflows (notably `stats.py --csv` output).
- **Risks/quirks:**
  - Docstring says it ignores rows like `"(top 25%)"`, but code currently does **not** filter them.
  - Truecolor ANSI may render poorly on limited terminals/CI logs.
  - No handling for malformed headers beyond per-row parse errors.
- **Study notes:** Good quick regression view for performance changes; sort is lexical by zone name, not by worst regressions.

## `sources/graphics/vulkan-validation-layers/layers/profiling/profiling.cpp`
- **Purpose:** Tracy runtime integration for VVL: CPU scopes, optional global memory allocation tracing, and Vulkan GPU timing/collection orchestration.
- **Important symbols/config:**
  - Compile guards: `TRACY_ENABLE`, `VVL_TRACY_CPU_MEMORY`, `TRACY_MANUAL_LIFETIME`, `VVL_TRACY_GPU`.
  - Global `new/delete` overrides (including aligned variants) feed `VVL_TracyAlloc/Free`.
  - `TracyVkCollector`: per-queue async collection thread, collect command buffer/fence management, static Vulkan PFN dispatch hooks.
  - `InitTracyVk`/`CleanupTracyVk`, `GetTracyVkCtx`, `TracyVkZoneStart`/`TracyVkZoneEnd`.
  - `ZoneProfilingCommandPool`: ring of 32 command buffers + fences for manual GPU zone begin/end submissions.
- **Dependencies:** Tracy headers/runtime, Vulkan APIs + dispatch table, `vku::InitStructHelper`, `vvl::concurrent_unordered_map`, C++ threading primitives.
- **Integration role:** Core implementation behind profiling macros/APIs declared in `profiling.h`; bridges VVL layer dispatch with Tracy CPU/GPU timelines.
- **Risks/quirks:**
  - `assert(tracy_collect_result)` / `assert(submit_result)` treat `VK_SUCCESS (0)` as false in debug builds (likely assertion bug).
  - Fixed `tracy_vk_contexts` size (8) with modulo assignment can alias contexts across devices/queues.
  - `GetTracyVkCollector` explicitly “not thread safe”.
  - Cleanup loop swaps+shrinks while incrementing index, which can skip moved entries when multiple collectors match.
  - Custom Linux aligned allocator path exists due noted corruption concerns with `aligned_alloc`.
- **Study notes:** Lifecycle is mostly explicit and assert-heavy; behavior in release vs debug can differ significantly due assert-only checks.

## `sources/graphics/vulkan-validation-layers/layers/profiling/profiling.h`
- **Purpose:** Compile-time profiling facade: maps VVL macros to Tracy calls when enabled, otherwise no-ops; declares GPU profiling interfaces/classes.
- **Important symbols/config:**
  - CPU macros: `VVL_ZoneScoped`, `VVL_TracyMessage*`, `VVL_TracyPlot`, etc.
  - Memory macros: `VVL_TracyAlloc/Free` gated by `VVL_TRACY_CPU_MEMORY`.
  - GPU API: `InitTracyVk`, `CleanupTracyVk`, `GetTracyVkCtx`, `TracyVkCollector`, `VVL_TracyVkNamedZoneStart/End`.
- **Dependencies:** Tracy (`Tracy.hpp`, `TracyC.h`, Vulkan Tracy extension), Vulkan headers, generated dispatch table, C++ threading/optional.
- **Integration role:** Single include point for instrumentation across the layer; keeps non-profiling builds free of runtime cost via no-op macros.
- **Risks/quirks:**
  - Macro-based API can hide side effects and debugging context.
  - `VVL_TracyMessageMap` can emit high-volume logs (iterates map).
  - Header ties to Tracy internal include path (`../client/TracyProfiler.hpp`), potentially brittle to layout changes.
- **Study notes:** Most code should call VVL-prefixed macros/functions, not raw Tracy APIs, to preserve build-flag portability.

## `sources/graphics/vulkan-validation-layers/layers/profiling/profiling.md`
- **Purpose:** Operational documentation for enabling/using Tracy profiling in VVL, with caveats and GPU-model notes.
- **Important symbols/config:**
  - CMake flags: `VVL_ENABLE_TRACY`, `VVL_ENABLE_TRACY_CPU_MEMORY`, `VVL_TRACY_CALLSTACK`, `VVL_ENABLE_TRACY_GPU`.
  - Notes custom Tracy fork for queue-submit-level GPU profiling.
- **Dependencies:** Tracy toolchain (`tracy-csvexport`, profiler UI), Vulkan extensions/features for GPU timing, environment permissions for sampling.
- **Integration role:** Explains assumptions behind the implementation in `profiling.cpp/.h` (single-instance bias, manual profiler lifetime, feature hacks in state tracker).
- **Risks/quirks:**
  - Explicitly documents shutdown stalls and incomplete GPU query retrieval near app exit.
  - States CPU memory profiling conflicts with Mimalloc.
  - Several assumptions are environment-specific (driver features, elevated privileges).
- **Study notes:** Treat this as design-intent/limitations doc; verify against code for drift (it references active hacks and fork behavior).

## `sources/graphics/vulkan-validation-layers/layers/profiling/stats.py`
- **Purpose:** Batch stats generator from `.tracy` via `tracy-csvexport`; aggregates matched zones and outputs table/CSV with overall, top 25%, top 10% timing stats.
- **Important symbols/config:**
  - Inputs: `tracy_csvexport_path`, `tracy_file`, plus `--zones` or `--zones_json`.
  - `validate_json` enforces `{"zone": [<str>, ...]}`.
  - `run_tracy_export` executes `-g` (GPU) and `-u` (CPU unwrap) exports per substring.
  - Parallel collection via `ThreadPoolExecutor`.
- **Dependencies:** stdlib + `pandas`; external `tracy-csvexport` executable.
- **Integration role:** Primary producer of summarized CSVs/tables; natural upstream for `compare.py`.
- **Risks/quirks:**
  - GPU and CPU times are merged into one `results` bucket per zone name; interpretation depends on units/semantic intent.
  - Substring overlaps can double-count same zone events across filters.
  - `subprocess.run` has no `check=True`; failures can silently produce empty/partial stats.
  - CSV parsing assumes fixed tracy-csvexport format (`skiprows=1`, fixed columns).
  - Output ordering is not explicitly stabilized (depends on insertion/concurrency effects).
- **Study notes:** Use non-overlapping zone filters for cleaner aggregates; prefer `--csv` for reproducible downstream diffing.

