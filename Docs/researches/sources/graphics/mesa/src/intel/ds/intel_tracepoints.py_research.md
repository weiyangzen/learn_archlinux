# Research: sources/graphics/mesa/src/intel/ds/intel_tracepoints.py

Source group: `group-021524-4b14f5cce46c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/ds/.clang-format`
- **Purpose:** Local C/C++ formatting policy for the Intel DS subtree.
- **Important config:** `BasedOnStyle: WebKit`, `BreakBeforeBraces: Linux`, `ColumnLimit: 100`, 3-space indentation (`TabWidth/IndentWidth/ContinuationIndentWidth`), `PointerAlignment: Right`, `Standard: c++11`.
- **Dependencies:** Consumed by `clang-format`; no runtime dependency.
- **Integration role:** Keeps generated/handwritten DS code style consistent with Mesa’s Intel DS conventions.
- **Risks:** 3-space indentation and Linux brace style can conflict with wider-repo defaults if contributors auto-format with different profiles.
- **Study notes:** Useful baseline when reviewing diffs in this directory; expect nonstandard (vs common 2/4-space) formatting.

### `sources/graphics/mesa/src/intel/ds/intel_driver_ds.cc`
- **Purpose:** Core Intel GPU datasource runtime: converts `u_trace` begin/end tracepoints into Perfetto GPU render stage events, with queue/stage lifecycle and timestamp correlation.
- **Important symbols/configuration:** `IntelRenderpassDataSource`, `sync_timestamp`, `setup_incremental_state`, `begin_event`, `end_event`, `end_event_dyn`, `CREATE_DUAL_EVENT_CALLBACK(_DYN)` macros, queue/device init/fini/flush/process APIs, `intel_queue_stage_desc`.
- **Dependencies:** `intel_gem` timestamp IOCTL helpers, `intel_perf`, `u_trace`, Mesa util/list/mutex/once helpers, generated tracepoint tables (`intel_tracepoints.h`, `intel_tracepoints_perfetto.h`), Perfetto APIs under `HAVE_PERFETTO`.
- **Integration role:** Bridge layer between driver instrumentation (ANV/iris tracepoints) and Perfetto UI model (interned stage specs, event IDs, queue rows, Vulkan submit events, debug utils names).
- **Risks:**  
  - Event nesting depth capped by `start_ns[5]`; deeper nesting is dropped silently.  
  - Multiple `snprintf` concatenations into fixed 256-byte buffers can truncate reason strings.  
  - `iid` global increment is not synchronized; assumes init path/threading discipline.  
  - Behavior is heavily compile-flag gated (`HAVE_PERFETTO`), so non-Perfetto builds lose most tracing behavior.
- **Study notes:** Dynamic-name path (`end_event_dyn`) is specifically to avoid lambda-captured dangling stack pointers; this is a key correctness pattern in this file.

### `sources/graphics/mesa/src/intel/ds/intel_driver_ds.h`
- **Purpose:** Public C API/types for Intel DS tracing device/queue/flush plumbing and optional Perfetto hooks.
- **Important symbols/configuration:** `intel_ds_device`, `intel_ds_queue`, `intel_ds_stage`, `intel_ds_flush_data`; enums for API/stall/barrier/stages/tracepoint flags; init/flush/process functions; Perfetto name APIs with no-op stubs when `!HAVE_PERFETTO`.
- **Dependencies:** Mesa util (`u_trace`, macros, vectors, mutex/list types via included headers), Intel device info, Vulkan forward decls.
- **Integration role:** Shared contract between tracepoint-generated code, driver backends, and datasource implementation.
- **Risks:**  
  - Typo in enum name `INTEL_DS_TRACEPOINT_FLAG_REPEAST_LAST` (spelling) propagates to generator/use sites.  
  - Fixed-size arrays (`tracepoint_iids[96]`, `start_ns[5]`, `name[80]`) impose hard limits.
- **Study notes:** Header is C-compatible; C++ callers still route through `extern "C"` API surface.

### `sources/graphics/mesa/src/intel/ds/intel_pps_driver.cc`
- **Purpose:** Intel implementation of PPS sampling driver using OA/perf queries; reads metric stream, parses records, accumulates counter deltas.
- **Important symbols/configuration:** `IntelDriver::init_perfcnt`, `enable_perfcnt`, `dump_perfcnt`, `parse_perf_records`, `gpu_next`, `cpu_gpu_timestamp`, `get_min_sampling_period_ns`, `close_enough`.
- **Dependencies:** `IntelPerf` wrapper, Intel perf query APIs, GEM timestamp/correlation helpers, PPS base interfaces/logging, env var `INTEL_PERFETTO_METRIC_SET`.
- **Integration role:** Provides datasource-facing counter stream with GPU clock correlation for Perfetto/PPS consumers.
- **Risks:**  
  - `get_min_sampling_period_ns()` appears dimensionally suspicious (`freq/1e9` instead of `1e9/freq`).  
  - `last_gpu_timestamp` is read in parsing path but not obviously updated in this unit, risking bad duration gating/rollover handling.  
  - Buffer growth strategy is unbounded under sustained unread data bursts.  
  - `records.erase(begin)` is O(n) per sample; can become costly at high rates.
- **Study notes:** Query selection falls back to `RenderBasic`; explicit metric-set mismatch logs all available sets then fatals.

### `sources/graphics/mesa/src/intel/ds/intel_pps_driver.h`
- **Purpose:** Class declaration for Intel PPS driver and `PerfRecord` container.
- **Important symbols/configuration:** `IntelDriver` overrides PPS `Driver` virtual API; private state for sampling period, timestamp reconstruction, metric buffer, parsed records, selected query, `IntelPerf` handle.
- **Dependencies:** PPS C++ driver interface, forward decl for `intel_perf_query_info`, STL containers/smart pointers.
- **Integration role:** Stable interface layer consumed by PPS datasource runtime; implementation isolated in `.cc`.
- **Risks:** Internal buffering/record queue is mutable state with no explicit thread-safety guarantees.
- **Study notes:** Design intentionally separates “read OA bytes” from “accumulate counter deltas”; easier to audit parsing vs math paths independently.

### `sources/graphics/mesa/src/intel/ds/intel_pps_perf.cc`
- **Purpose:** Thin RAII wrapper around Mesa Intel perf context/config setup and OA stream access.
- **Important symbols/configuration:** `IntelPerf` ctor/dtor, `get_queries`, `open`, `close`, `oa_stream_ready`, `read_oa_stream`, `get_oa_exponent`.
- **Dependencies:** Mesa Intel perf core (`intel_perf_*`), device info query from DRM fd, PPS logging.
- **Integration role:** Low-level perf session manager used by `IntelDriver`; owns `intel_perf_context/config/result`.
- **Risks:** `get_oa_exponent` uses `log2` arithmetic; invalid/too-small sampling periods could underflow exponent expectations if caller validation regresses.
- **Study notes:** Constructor fully initializes metrics (`intel_perf_init_metrics`) before query enumeration.

### `sources/graphics/mesa/src/intel/ds/intel_pps_perf.h`
- **Purpose:** Declaration of `IntelPerf` wrapper and owned Intel perf state.
- **Important symbols/configuration:** Public `cfg`, `ctx`, `result`, `devinfo`, and stream/query methods.
- **Dependencies:** Intel perf headers and device info types.
- **Integration role:** Shared abstraction boundary so higher-level driver logic avoids direct `intel_perf_*` call sprawl.
- **Risks:** Exposes internals (`ctx/cfg/result/devinfo`) publicly; weak encapsulation can invite tight coupling.
- **Study notes:** Object lifetime must outlive any query pointers returned from `get_queries()`.

### `sources/graphics/mesa/src/intel/ds/intel_pps_priv.h`
- **Purpose:** Shared helper for deriving a Perfetto clock ID (`intel_pps_clock_id`) from GPU identity.
- **Important symbols/configuration:** Fast path for `gpu_id < 192` maps to sequence-scoped IDs `64 + (gpu_id & 0x3F)`; fallback hashes namespaced string with pid and sets high bit.
- **Dependencies:** `_mesa_hash_string`, `getpid`, `snprintf`.
- **Integration role:** Ensures DS tracing and PPS metrics use consistent GPU clock domain identifiers for CPU/GPU time correlation.
- **Risks:**  
  - For fallback hashed IDs, collision risk is low but nonzero.  
  - Different producers passing different `gpu_id` conventions can break expected clock alignment.
- **Study notes:** Comments document cross-caller assumptions (ANV/HASVK/iris minors vs PPS device index).

### `sources/graphics/mesa/src/intel/ds/intel_tracepoints.py`
- **Purpose:** Code generator spec for Intel `u_trace` tracepoints and Perfetto helper glue.
- **Important symbols/configuration:** `define_tracepoints`, `begin_end_tp`, `draw_tp`, tracepoint arg/type definitions, default toggle list `intel_default_tps`, `generate_code` (`utrace_generate`, `utrace_generate_perfetto_utils`), `--android` behavior.
- **Dependencies:** Mesa `u_trace` Python generator framework; generated outputs consumed by Meson target and DS C++ runtime.
- **Integration role:** Single source of truth for tracepoint schema, flags (`END_OF_PIPE`, `END_CS`, `REPEAST_LAST`), and print formatting for stall/barrier/debug annotations.
- **Risks:**  
  - `barrier_args(stage_bits, stall_bits)` loops over `stages_bits` global, not `stage_bits` parameter (works today but brittle).  
  - String formatting and struct-copy rules are generator-defined; changes can silently alter ABI of generated trace payload structs.
- **Study notes:** Generator explicitly rewrites args containing `"hash"` to hex formatting, affecting draw/compute shader hash presentation.

### `sources/graphics/mesa/src/intel/ds/meson.build`
- **Purpose:** Build orchestration for Intel DS static library, tracepoint codegen target, and optional Intel PPS datasource library.
- **Important symbols/configuration:** `intel_tracepoint_files` `custom_target`, `libintel_driver_ds`, `idep_intel_driver_ds(_headers)`, conditional `pps_intel_lib/pps_intel_dep` behind `with_perfetto` and datasource selection.
- **Dependencies:** Python generator input `intel_tracepoints.py`, `u_trace_py`; links to `libintel_perf`, `libintel_common`, Perfetto, libdrm, Mesa utility/dev deps.
- **Integration role:** Connects generated tracepoint artifacts to compile/link graph and wires Intel datasource into global `pps_datasources`.
- **Risks:** Build behavior varies significantly by options (`with_perfetto`, `with_platform_android`, `with_datasources`), so feature presence differs across configurations.
- **Study notes:** Android toggles generator defaults via `--android`, affecting which tracepoints are enabled by default at runtime.

