# Research: sources/graphics/mesa/src/util/perf/u_perfetto_renderpass.h

Source group: `group-021783-881d91555a6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/perf/.clang-format`
- **Purpose:** Local formatting policy for `util/perf` code, inheriting parent style with targeted overrides.
- **Important symbols/config:** `ColumnLimit: 78`, `BinPackParameters: false`, `IncludeBlocks: Regroup`, custom `IncludeCategories` that prioritize Mesa internal headers, then `"perfetto"`, then fallback.
- **Dependencies:** `clang-format` behavior plus parent config (`BasedOnStyle: InheritParentConfig`).
- **Integration role:** Keeps tracing/perf code style consistent, especially include ordering for mixed Mesa/Perfetto headers.
- **Risks:** Include regrouping can reorder headers and expose hidden include-order assumptions.
- **Study notes:** Check this file when diffs appear “style-only” in perf code or include order changes unexpectedly.

## FILE: `sources/graphics/mesa/src/util/perf/cpu_trace.h`
- **Purpose:** Unified CPU-side tracing facade over Perfetto, GPUVis, and Sysprof with minimal callsite overhead.
- **Important symbols/config:** `MESA_TRACE_SCOPE*`, `MESA_TRACE_FUNC*`, `MESA_TRACE_SET_COUNTER`, `MESA_TRACE_TIMESTAMP_*`, `mesa_trace_flow`, `util_cpu_trace_init()`.
- **Dependencies:** `u_perfetto.h`, `u_gpuvis.h`, `u_sysprof.h`, `os_time_get_nano`, compiler `cleanup`/`unused` attributes for RAII-style scope ending.
- **Integration role:** Driver code can instrument scopes once; backend-specific behavior is selected by `HAVE_PERFETTO`, `HAVE_GPUVIS`, `HAVE_SYSPROF`.
- **Risks:** Scope name formatting asserts on >4096 bytes; flow IDs lazily initialized and assume valid perfetto path; behavior differs silently by build flags.
- **Study notes:** Key pattern is “conditional trace begin + automatic end via cleanup attribute”; this is the primary instrumentation API used above backend details.

## FILE: `sources/graphics/mesa/src/util/perf/gpuvis_trace_utils.h`
- **Purpose:** Single-header GPUVis userspace trace utility, including declarations, inline helpers, and optional implementation block.
- **Important symbols/config:** `GPUVIS_TRACE_IMPLEMENTATION`, `gpuvis_trace_*` API family, `GPUVIS_TRACE_BLOCK/F`, `GPUVIS_COUNT_HOT_FUNC_CALLS`, tracefs helpers.
- **Dependencies:** Linux tracefs (`trace_marker`, `tracing_on`), `trace-cmd` shell commands, GCC/Clang attributes, optional C++ STL (`unordered_map`) for hot-call aggregation.
- **Integration role:** Provides low-level GPUVis event emission and convenience timed scopes used by Mesa’s `u_gpuvis.c`.
- **Risks:** Uses global mutable state (`g_trace_fd`, tracefs path cache); shelling out to `trace-cmd`/`system` is fragile; TODO/error paths are partial; C hot-call aggregation unimplemented.
- **Study notes:** Header-only split is critical: exactly one TU must define `GPUVIS_TRACE_IMPLEMENTATION`; non-Linux builds collapse to stubs.

## FILE: `sources/graphics/mesa/src/util/perf/u_gpuvis.c`
- **Purpose:** Mesa wrapper around `gpuvis_trace_utils` with thread-local begin/end context IDs.
- **Important symbols/config:** `gpuvis_base_ctx`, `_Thread_local gpuvis_current_ctx`, `util_gpuvis_init_once`, `util_gpuvis_begin/end`.
- **Dependencies:** `threads.h` `call_once`, `gpuvis_trace_begin_ctx_printf`, `gpuvis_trace_end_ctx_printf`.
- **Integration role:** Implements backend used by `cpu_trace.h` macros when `HAVE_GPUVIS` is enabled.
- **Risks:** `gpuvis_current_ctx--` can underflow if end is called without matching begin; context IDs are per-thread depth-based and assume balanced nesting.
- **Study notes:** Base context seed from function address (`>>12`) is collision-mitigation across libraries sharing GPUVis global context space.

## FILE: `sources/graphics/mesa/src/util/perf/u_gpuvis.h`
- **Purpose:** Public Mesa GPUVis wrapper declarations.
- **Important symbols/config:** `util_gpuvis_init`, `util_gpuvis_begin`, `util_gpuvis_end`, `HAVE_GPUVIS` gating.
- **Dependencies:** C/C++ linkage guards; build-time `HAVE_GPUVIS`.
- **Integration role:** Header consumed by higher-level tracing macros; keeps callers backend-agnostic.
- **Risks:** When `HAVE_GPUVIS` is off, only `util_gpuvis_init` stub exists here; direct unguarded calls to begin/end elsewhere would fail.
- **Study notes:** Expected call pattern is through `cpu_trace.h` macros, which no-op begin/end when GPUVis is disabled.

## FILE: `sources/graphics/mesa/src/util/perf/u_perfetto.cc`
- **Purpose:** Mesa Perfetto backend implementation for scoped events, flows, counters, timestamps, and tracks.
- **Important symbols/config:** `UTIL_PERFETTO_CATEGORY_DEFAULT_STR`, `util_perfetto_tracing_state`, `util_perfetto_default_clock`, `util_perfetto_unique_id`, `UtilPerfettoObserver`.
- **Dependencies:** Perfetto SDK (`TRACE_EVENT_*`, `TRACE_COUNTER`, track descriptors), Mesa atomics, `call_once`, POSIX clocks or Windows fallback.
- **Integration role:** Concrete engine behind `u_perfetto.h`/`cpu_trace.h`; also coordinates global tracing-active state for cheap runtime checks.
- **Risks:** Tracing-active state is polled/updated on start/end paths due to missing PostStop callback; clock-domain mismatches can skew correlation if misconfigured.
- **Study notes:** `util_perfetto_init()` must run before meaningful `util_perfetto_is_tracing_enabled()` checks; full begin/end APIs allow external timestamp+clock injection.

## FILE: `sources/graphics/mesa/src/util/perf/u_perfetto.h`
- **Purpose:** C-facing Perfetto backend API with compile-time stubs when Perfetto is unavailable.
- **Important symbols/config:** `perfetto_clock_id` typedef platform split, `util_perfetto_is_tracing_enabled`, trace begin/end/flow/counter/full APIs, `util_perfetto_new_track`.
- **Dependencies:** `util/u_atomic.h`, OS detection, `HAVE_PERFETTO`.
- **Integration role:** Stable interface for Mesa code to emit Perfetto traces without direct C++/Perfetto includes.
- **Risks:** Stub mode returns inert defaults (e.g., IDs 0), so code must tolerate “tracing compiled out” semantics.
- **Study notes:** `util_perfetto_is_tracing_enabled()` is atomics-based and intended for hot-path guards around tracing calls.

## FILE: `sources/graphics/mesa/src/util/perf/u_perfetto_renderpass.h`
- **Purpose:** Template/helper layer for driver Perfetto GPU renderpass data sources, including incremental-state repair and Vulkan debug-name emission.
- **Important symbols/config:** `MesaRenderpassIncrementalState`, `MesaRenderpassDataSource<>`, `EmitClockSync`, `debug_marker_stage`, `SetDebugUtilsObjectNameEXT`, `RefreshSetDebugUtilsObjectNameEXT`.
- **Dependencies:** Perfetto data-source API, Vulkan runtime object helpers, Mesa hash/set/ralloc, `u_trace_perfetto_start/stop`.
- **Integration role:** Bridges driver render-stage events to Perfetto protocols with sequence-aware state re-emission.
- **Risks:** Incremental-state correctness is critical; stale/lost state can break name/stage mapping; comments note protocol limitations around object rename ordering.
- **Study notes:** This file is a partial view ending at “Begin the C API section”; downstream API/details are outside this snippet.

## FILE: `sources/graphics/mesa/src/util/perf/u_sysprof.c`
- **Purpose:** Minimal Sysprof mark backend: start captures begin timestamp/name, end emits mark with duration.
- **Important symbols/config:** `perf_sysprof_entry`, `util_sysprof_begin`, `util_sysprof_end`, `sysprof_collector_mark`.
- **Dependencies:** `sysprof-collector.h`, heap allocation, `SYSPROF_CAPTURE_CURRENT_TIME`.
- **Integration role:** Optional third tracing sink used by `cpu_trace.h` scope macros.
- **Risks:** No malloc-null check before dereference; name truncated to 39 chars; requires begin/end pairing and valid pointer.
- **Study notes:** Very lightweight implementation, but memory/perf behavior depends on high-frequency heap alloc/free.

## FILE: `sources/graphics/mesa/src/util/perf/u_sysprof.h`
- **Purpose:** Public C API for Sysprof begin/end hooks.
- **Important symbols/config:** `util_sysprof_begin`, `util_sysprof_end`.
- **Dependencies:** C/C++ linkage guards.
- **Integration role:** Included by cross-backend tracing wrapper (`cpu_trace.h`).
- **Risks:** API is untyped `void*` handle; misuse is easy without strict pairing discipline.
- **Study notes:** Intentional minimal ABI to avoid leaking Sysprof types into callers.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace.c`
- **Purpose:** Core trace runtime: event buffering, timestamp/indirect capture, deferred processing/printing, and optional Perfetto dispatch.
- **Important symbols/config:** `u_trace_context_init/fini/process`, `u_trace_appendv`, `u_trace_flush`, printer backends (text/csv/json), env controls `MESA_GPU_TRACES`/`MESA_GPU_TRACEFILE`.
- **Dependencies:** Mesa util queue/dynarray/list/atomics/once/debug, driver callback vtable (create/read/capture/delete), optional Perfetto coordination globals.
- **Integration role:** Central engine used by generated tracepoint code (`u_trace.py` outputs + `u_trace_priv.h` ABI).
- **Risks:** Queueing and flush-data lifetime are subtle; wrong driver callbacks can deadlock/stall or misread timestamps; multi-context perfetto activation relies on global list locking.
- **Study notes:** Understand lifecycle: emit to `u_trace` -> `u_trace_flush` -> `u_trace_context_process` queue job -> print/perfetto callbacks -> cleanup.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace.h`
- **Purpose:** Public API/contracts for Mesa GPU trace system and driver integration callbacks.
- **Important symbols/config:** `u_trace_context`, `u_trace`, `u_trace_type` bitmask flags, callback typedefs, iterator/clone APIs, `u_trace_enabled/should_process/markers_enabled`.
- **Dependencies:** Mesa atomic/queue/dynarray utilities; compile-time `HAVE_PERFETTO` for active-state helpers.
- **Integration role:** Driver-facing interface for creating trace contexts, recording timestamps, flushing traces, and optional marker/perfetto behavior.
- **Risks:** Callback semantics are strict (nanosecond timebase, FIFO assumptions, `U_TRACE_NO_TIMESTAMP` reuse rules); violating contracts corrupts output interpretation.
- **Study notes:** `U_TRACE_TYPE_PERFETTO_ENV` vs `..._ACTIVE` split is key: requested-by-env is distinct from live tracing session state.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace.py`
- **Purpose:** Code generator for tracepoint headers/sources and Perfetto utility glue using Mako templates.
- **Important symbols/config:** `Tracepoint`, `TracepointArg`, `TracepointArgStruct`, `HeaderScope`, templates `hdr_template`, `src_template`, `perfetto_utils_hdr_template`, `utrace_generate*`.
- **Dependencies:** Python `mako`, global registries (`TRACEPOINTS`, `HEADERS`, etc.), output file paths.
- **Integration role:** Defines the declarative tracepoint DSL used by drivers to generate efficient C/C++ tracing code.
- **Risks:** Global mutable registries can leak state across generator invocations in one process; template errors print but do not hard-fail by default.
- **Study notes:** Generated fast-path check is atomic `enabled_traces != 0` plus optional per-toggle gate, minimizing tracepoint overhead when disabled.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace_compare.py`
- **Purpose:** Post-processing tool comparing u_trace CSV results across two aliases (A/B) with per-event statistical diffing.
- **Important symbols/config:** `GPUEventAggregate`, `GPUEventDiff`, `compare`, `details`, KS test via `scipy.stats.ks_2samp`, optional `--filter` lambda.
- **Dependencies:** CSV outputs from gather pipeline, SciPy, Python statistics/csv/dataclasses.
- **Integration role:** Analysis stage after trace collection to identify regressions/improvements at event granularity.
- **Risks:** Uses `eval` for `--filter` (code execution risk); boolean argparse for `--loops-merged` is brittle; hardcoded significance thresholds may misclassify.
- **Study notes:** Event matching assumes aligned event counts/order across aliases and workloads; assertion failures indicate data-shape mismatch.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace_gather.py`
- **Purpose:** Batch runner to collect u_trace CSV traces across workloads/loops with crash-fault detection.
- **Important symbols/config:** `gather_all`, `gather`, `DmesgFailureFinder`, env vars `MESA_GPU_TRACEFILE`, `MESA_GPU_TRACES=print_csv`, `MESA_VK_ABORT_ON_DEVICE_LOSS=1`.
- **Dependencies:** External launcher/replay tool, filesystem layout, `dmesg` access, subprocess execution.
- **Integration role:** Data acquisition stage feeding `u_trace_compare.py`.
- **Risks:** Command splitting via `.split(" ")` breaks quoted args; dmesg regex is narrow (`gpu fault`); failures stop per-trace loop early and may leave partial datasets.
- **Study notes:** `--traces-list` parser only accepts lines starting with alnum; commented/indented entries are skipped by design.

## FILE: `sources/graphics/mesa/src/util/perf/u_trace_priv.h`
- **Purpose:** Internal ABI between generated tracepoint code and core runtime (`u_trace.c`), guarded from public inclusion.
- **Important symbols/config:** `__NEEDS_TRACE_PRIV` gate, `enum u_tracepoint_type`, `struct u_tracepoint`, `u_trace_appendv`, inline `u_trace_append`.
- **Dependencies:** `u_trace.h`, optional Perfetto callback field under `HAVE_PERFETTO`.
- **Integration role:** Carries tracepoint metadata (payload sizes, print hooks, perfetto hook, type/index) used during processing.
- **Risks:** ABI drift between generator templates and this struct breaks trace decoding/emission; strict include guard prevents accidental public use.
- **Study notes:** `tp_idx` links runtime events to generated Perfetto name tables, enabling stable stage-name mapping without repeated strings.

