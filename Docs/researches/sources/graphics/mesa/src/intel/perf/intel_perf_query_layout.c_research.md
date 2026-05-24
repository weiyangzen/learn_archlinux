# Research: sources/graphics/mesa/src/intel/perf/intel_perf_query_layout.c

Source group: `group-021543-31a70386b29f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/perf/gen_perf.py`
- **Purpose:** Python codegen for Intel OA metric sources; parses `oa-*.xml` and emits `intel_perf_metrics.c/.h` (counter metadata, register configs, equation evaluators, per-platform registration functions).
- **Important symbols/config:** `ops`/`exp_ops` (RPN operators), `hw_vars` + `resolve_variable()` (XML variable binding to `intel_perf_config.sys_vars`/devinfo checks), `Counter`/`Set`/`Gen` wrappers, `hashed_funcs` (dedupe identical equations), `output_counter_*` emitters.
- **Dependencies:** `xml.etree.ElementTree`, Mesa perf headers/types expected in generated C (`intel_perf.h`, `intel_perf_setup.h`, hash table helpers, macros like `MAX/MIN`).
- **Integration role:** Build-time bridge from XML metric definitions to runtime-query registration used by `intel_perf_init_metrics()`.
- **Risks:** hardcoded unit map (`units_map`) throws on unknown unit; unsupported RPN tokens/vars fail generation; relies on exact XML schema and counter naming conventions.
- **Study notes:** Trace flow `main()` → `Gen/Set/Counter` parse → string tables → equation functions → query registration functions; this explains runtime function pointers in counters.

## `sources/graphics/mesa/src/intel/perf/intel_perf.c`
- **Purpose:** Core runtime metrics framework: discovers metric sets, loads/registers OA configs, computes sys vars/topology, handles query-layout setup, OA accumulation helpers, pass selection, stream API dispatch to i915/xe backends.
- **Important symbols/config:** `intel_perf_init_metrics()`, `oa_metrics_available()`, `load_oa_metrics()`, `compute_topology_builtins()`, `intel_perf_query_result_accumulate()`, `intel_perf_query_result_accumulate_fields()`, `intel_perf_get_n_passes()`.
- **Dependencies:** sysfs (`/sys/dev/char/.../drm/.../metrics`), i915/xe backend hooks (`i915_*`, `xe_*`), `intel_device_info`, bitset/hash-table utilities, BLAKE3 for generated GUIDs.
- **Integration role:** Central orchestrator between generated metrics (`intel_perf_metrics.*`), kernel interfaces, and higher-level query execution (`intel_perf_query.c`).
- **Risks:** many generation/platform branches (`ver`, `verx10`, `platform`) are easy regression points; sysfs path assumptions; OA format/timestamp handling must match kernel.
- **Study notes:** Verify offset semantics (`gpu_time_offset`, `a/b/c/pec/perfcnt`) against `intel_perf_setup.h` and accumulation code when debugging wrong counter outputs.

## `sources/graphics/mesa/src/intel/perf/intel_perf.h`
- **Purpose:** Public API/types for Intel perf queries, query results, feature flags, counter/query metadata, and stream controls.
- **Important symbols/config:** `intel_perf_config`, `intel_perf_query_info`, `intel_perf_query_counter`, `intel_perf_query_result`, `intel_perf_query_field_layout`, enums for counter type/data/unit, `INTEL_PERF_MAX_METRIC_SETS`.
- **Dependencies:** device info, bitset/hash/ralloc infra, bind timeline type.
- **Integration role:** Contract shared by runtime (`intel_perf.c`), query execution (`intel_perf_query.c`), MDAPI adapter (`intel_perf_mdapi.c`), and generated metric code.
- **Risks:** ABI-ish struct layout assumptions across internal modules; `MAX_OA_REPORT_COUNTERS`/field limits must track new HW formats.
- **Study notes:** Start here for data model; then map each field to where it is filled (`intel_perf.c`) and consumed (`intel_perf_query.c`/MDAPI).

## `sources/graphics/mesa/src/intel/perf/intel_perf_common.c`
- **Purpose:** tiny shared helper to read uint64 from sysfs/files.
- **Important symbols/config:** `read_file_uint64()`.
- **Dependencies:** POSIX `open/read/close`, `strtoull`.
- **Integration role:** Used by perf config discovery/loading paths (`intel_perf.c`).
- **Risks:** minimal validation of file content format; returns false on I/O errors only.
- **Study notes:** Keep in mind when diagnosing missing metric IDs/freq reads: many callers silently branch on false.

## `sources/graphics/mesa/src/intel/perf/intel_perf_common.h`
- **Purpose:** declaration for `read_file_uint64()`.
- **Important symbols/config:** single prototype.
- **Dependencies:** stdint/stdbool.
- **Integration role:** shared include point for common file parsing helper.
- **Risks:** none beyond function semantics above.
- **Study notes:** confirms this utility is intentionally generic and lightweight.

## `sources/graphics/mesa/src/intel/perf/intel_perf_mdapi.c`
- **Purpose:** converts internal query results to Intel MDAPI binary layout; registers MDAPI-compatible query descriptors.
- **Important symbols/config:** `intel_perf_query_result_write_mdapi()`, `intel_perf_register_mdapi_statistic_query()`, `intel_perf_register_mdapi_oa_query()`, `MDAPI_QUERY_ADD_*` macros.
- **Dependencies:** MDAPI struct definitions (`intel_perf_mdapi.h`), core query append helpers (`intel_perf_private.h`), device generation checks.
- **Integration role:** compatibility layer so external tooling expecting MDAPI payloads can consume Mesa-collected data.
- **Risks:** per-gen struct mapping drift; several TODO fields intentionally unset on newer gens; relies on copying offsets from `perf->queries[0]`.
- **Study notes:** good place to validate output packing when third-party profiler integration reports mismatched fields.

## `sources/graphics/mesa/src/intel/perf/intel_perf_mdapi.h`
- **Purpose:** MDAPI GUID constant and generation-specific output struct layouts.
- **Important symbols/config:** `INTEL_PERF_QUERY_GUID_MDAPI`, `gfx7/gfx8/gfx9/gfx12_5/gfx20_mdapi_metrics`, `mdapi_pipeline_metrics`, marker helper.
- **Dependencies:** `intel_device_info`.
- **Integration role:** shared schema used by `intel_perf_mdapi.c` for serialization and query declaration.
- **Risks:** struct field/order must match external MDAPI expectations exactly.
- **Study notes:** compare these structs with write paths in `intel_perf_mdapi.c` to spot missing/placeholder fields.

## `sources/graphics/mesa/src/intel/perf/intel_perf_private.h`
- **Purpose:** internal helpers for constructing query metadata/counters and appending queries.
- **Important symbols/config:** `intel_perf_query_add_stat_reg()`, `intel_perf_query_add_basic_stat_reg()`, `intel_perf_append_query_info()`.
- **Dependencies:** `intel_perf.h`, ralloc/reralloc behavior.
- **Integration role:** utility layer used by core init and MDAPI registration code.
- **Risks:** query/counter bounds are assert-based; misuse can corrupt in non-assert builds if assumptions break upstream.
- **Study notes:** understand these helpers before changing query creation in `intel_perf.c`/`intel_perf_mdapi.c`.

## `sources/graphics/mesa/src/intel/perf/intel_perf_query.c`
- **Purpose:** runtime query object lifecycle and OA/pipeline data collection pipeline (begin/end/wait/ready/read/accumulate/delete).
- **Important symbols/config:** `intel_perf_begin_query()`, `intel_perf_end_query()`, `intel_perf_get_query_data()`, OA sample buffer refcount model (`oa_sample_buf`, `reap_old_sample_buffers()`), `accumulate_oa_reports()`.
- **Dependencies:** perf stream API wrappers (`intel_perf_stream_*`), BO vtbl callbacks in `intel_perf_config`, OA record format/types, linked-list utilities.
- **Integration role:** execution engine on top of static query definitions; converts GPU snapshots + OA stream samples into final per-counter outputs.
- **Risks:** complex synchronization and context-filter logic; incorrect report ID/timestamp handling can drop/taint results; stream disable timing (`n_oa_users`) is safety-critical.
- **Study notes:** the long comment on sample-buffer refcounting is key; read alongside `discard_all_queries()` and `drop_from_unaccumulated_query_list()` for error paths.

## `sources/graphics/mesa/src/intel/perf/intel_perf_query.h`
- **Purpose:** API for perf query context/object operations.
- **Important symbols/config:** open/close, begin/end, readiness, wait, data fetch, debug dump functions.
- **Dependencies:** core query/info structs from perf headers.
- **Integration role:** interface used by Intel driver frontends to drive query lifecycle.
- **Risks:** caller must obey lifecycle/order and provide correct batch/ctx handles.
- **Study notes:** use as call-sequence map when tracing frontend integration bugs.

## `sources/graphics/mesa/src/intel/perf/intel_perf_query_layout.c`
- **Purpose:** standalone tool to inspect generated metric query layouts/counter offsets for a chosen platform.
- **Important symbols/config:** CLI options `-p`, `-P`; forces `DEBUG_NO_OACONFIG`; calls `intel_perf_init_metrics()` and prints each counter with type/data/unit/offset.
- **Dependencies:** intel device name→PCI mapping, debug bitset, core perf library.
- **Integration role:** developer diagnostics/verification utility, not core runtime path.
- **Risks:** depends on compiled-in platform support and generated metrics presence.
- **Study notes:** useful for validating generated offsets and symbol names after XML/codegen changes.

## `sources/graphics/mesa/src/intel/perf/intel_perf_regs.h`
- **Purpose:** register constants/macros for OA, RPSTAT, PERF_CNT, pipeline stats, stream-out counters across gens.
- **Important symbols/config:** `GFX7_RPSTAT1`, `GFX9_RPSTAT0`, `PERF_CNT_*`, `GFX8/GFX12 OA_PERF_*`, pipeline stat register defines.
- **Dependencies:** used by core/query/mdapi modules.
- **Integration role:** canonical MMIO/register map backing snapshot layout and frequency decoding logic.
- **Risks:** wrong offsets/masks would silently poison metric values.
- **Study notes:** cross-reference with `intel_perf_init_query_fields()` and accumulation functions.

## `sources/graphics/mesa/src/intel/perf/intel_perf_setup.h`
- **Purpose:** generated-code support header: query allocation helper + shared counter metadata struct.
- **Important symbols/config:** `intel_query_alloc()`, accumulator offset layout rules by `verx10`, `intel_perf_query_counter_data`.
- **Dependencies:** `intel_perf.h`, `intel_perf_get_oa_format()`, ralloc.
- **Integration role:** consumed by generated `intel_perf_metrics.c` to build per-set query structs consistently with runtime accumulator interpretation.
- **Risks:** offset rules must stay in lockstep with `intel_perf_query_result_accumulate()` formats.
- **Study notes:** this file is the contract between codegen output and runtime accumulation indices.

## `sources/graphics/mesa/src/intel/perf/meson.build`
- **Purpose:** build wiring for Intel perf library, OA XML→C codegen, and optional query-layout tool.
- **Important symbols/config:** `intel_hw_metrics` list, `custom_target('intel-perf-sources', ... gen_perf.py ...)`, `intel_perf_sources`, `libintel_perf`, `idep_intel_perf`.
- **Dependencies:** Python interpreter for codegen, XML metric files, intel dev/common deps, optional tool deps.
- **Integration role:** ensures platform metric XMLs are compiled into generated sources and linked into `libintel_perf`.
- **Risks:** missing platform in `intel_hw_metrics` means no generated registration for that SKU; codegen failures break library build.
- **Study notes:** first place to update when adding new platform XML metrics or changing generator inputs/outputs.

