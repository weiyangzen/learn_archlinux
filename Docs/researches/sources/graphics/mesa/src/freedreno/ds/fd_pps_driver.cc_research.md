# Research: sources/graphics/mesa/src/freedreno/ds/fd_pps_driver.cc

Source group: `group-020925-aefccb2f273d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ds/fd_pps_a6xx.cc`

- **Purpose**: Implements `FreedrenoDriver::setup_a6xx_counters()`, mapping low-level Adreno a6xx perf countables to higher-level PPS counters (utilization, cache miss ratios, shader/geometry throughput, memory bandwidth, LRZ efficiency, preemption).
- **Important symbols/config**: `countable(group,name)` registers raw inputs; `counter(name, units, lambda)` defines derived metrics; uses shared driver fields `time`, `max_freq`, `info->num_sp_cores`; one fixed `CounterGroup` named `"counters"`.
- **Dependencies**: Relies on `fd_pps_driver.h` abstractions (`Countable`, `DerivedCounter`) plus helpers `safe_div()` and `percent()` from header; runtime resolution depends on freedreno perf counter metadata populated in driver init.
- **Integration role**: a6xx-specific counter catalog invoked from `init_perfcnt()` when `fd_dev_gen(dev_id)==6`; feeds generic PPS pipeline (`enable_*`, `dump_perfcnt`, `next`).
- **Risks**: Multiple counters marked `TODO verify` indicate formula uncertainty; missing CMPDECMP/VBIF sources leaves some bandwidth metrics disabled; `%` metrics can silently zero via `percent()` when `a>b`, masking anomalies.
- **Study notes**: Good baseline for “blob parity” intent (comment links to Qualcomm counter naming); compare against a7xx file to see where binning (`BV_*`) and architectural scaling were added.

## `sources/graphics/mesa/src/freedreno/ds/fd_pps_a7xx.cc`

- **Purpose**: Implements `FreedrenoDriver::setup_a7xx_counters()` with expanded and documented formulas for a7xx, including compute-focused, shader-stage, stall, memory, preemption, LRZ, and RTU/ray-tracing-related metrics.
- **Important symbols/config**: `number_of_usptp = info->num_sp_cores * 2`; `number_of_alus_per_usptp = 128`; BR/BV enum for render vs visibility-bin sampling; `cbCountable()` builds paired countables (`GROUP` + `BV_GROUP`); `cbSum()` aggregates them; `disabledCounter()` intentionally drops known-unimplementable counters.
- **Dependencies**: Same base driver APIs as a6xx, but heavier dependency on cross-group countable pairing and availability/capacity constraints in SP/TP/VBIF-like groups.
- **Integration role**: a7xx-specific metric catalog selected by `init_perfcnt()` for gen7; preserves unified PPS interface while adapting formulas/constants to a7xx hardware behavior.
- **Risks**: Several formulas are explicitly provisional (`TODO`, “wasn’t able to verify”); many counters disabled due to counter-slot capacity or missing VBIF exposure; some `%` counters use `safe_div()` instead of `percent()` (returns 0..1 vs 0..100), risking unit inconsistency; dimensional consistency of some formulas (for example utilization denominators) should be revalidated.
- **Study notes**: Best in-tree formula documentation source (each counter includes countables + equation rationale). Use it as canonical mapping guide, then cross-check any suspicious scaling constants (`*4`, `/2`, bin summing rules).

## `sources/graphics/mesa/src/freedreno/ds/fd_pps_driver.cc`

- **Purpose**: Core Freedreno PPS driver runtime: initializes device/pipe/perfcounters, resolves countables, configures hardware muxing, samples counters, tracks timing, exposes derived counter values.
- **Important symbols/config**: `init_perfcnt()` chooses `setup_a6xx_counters()`/`setup_a7xx_counters()` by GPU generation; `configure_counters(reset,wait)` emits ring commands per countable; `collect_countables()` snapshots timestamp + reads regs; `ticks_to_ns()` assumes 19.2MHz always-on clock; `dump_perfcnt()` handles suspend resets and sampling-window math.
- **Dependencies**: Uses freedreno DRM/pipe/ring/fence APIs, perfcntr metadata (`fd_perfcntrs`), dev info (`fd_dev_info_raw`), dt I/O mapping (`fd_dt_find_io`), and Mesa hash helper for custom Perfetto clock ID.
- **Integration role**: Central bridge between hardware counter infrastructure and generic `pps::Driver` API; all derived counters in a6xx/a7xx files execute against state maintained here.
- **Risks**: `configure_counters()` calls `fd_fence_del(fence)` before `fd_pipe_wait(pipe, fence)` when `wait==true` (possible use-after-free / invalid handle usage); no destructor/teardown shown for `dev`/`pipe`/mapped `io`; timestamp conversion assumes fixed always-on frequency; unresolved countables crash via `UNREACHABLE`.
- **Study notes**: Read `Countable::resolve/configure/collect/get_value` as the key lifecycle; understand counter slot assignment policy (“high to low”) for avoiding UMD conflicts.

## `sources/graphics/mesa/src/freedreno/ds/fd_pps_driver.h`

- **Purpose**: Declares `FreedrenoDriver` class and internal helper types for countable sampling + derived counter computation.
- **Important symbols/config**: Driver API overrides (`init_perfcnt`, `dump_perfcnt`, `next`, timestamps); internal state (`max_freq`, `time`, `state`, `assigned_counters`, suspend tracking); nested `Countable` and `DerivedCounter` abstractions; helper math `safe_div()` and `percent()`.
- **Dependencies**: Extends `pps::Driver` (`pps/pps_driver.h`), forward-declares freedreno structs to keep compile boundary lightweight.
- **Integration role**: Shared contract for both architecture-specific setup files; encapsulates raw counter mechanics while exposing a clean derived-counter interface.
- **Risks**: `percent()` clamps `a>b` to zero (can hide wrap/measurement bugs); several members are not visibly initialized in-header (`dev`, `pipe`, `has_suspend_count`, etc.), so constructor behavior in unseen code matters for safety.
- **Study notes**: This header defines the conceptual model: low-level countables are sampled deltas; high-level counters are lambdas over those deltas and elapsed `time`.

## `sources/graphics/mesa/src/freedreno/ds/meson.build`

- **Purpose**: Build wiring for Freedreno PPS datasource as static library + exported dependency.
- **Important symbols/config**: `pps_freedreno_lib` includes `fd_pps_a6xx.cc`, `fd_pps_a7xx.cc`, `fd_pps_driver.cc/.h` plus XML-generated headers; dependency bundle `pps_freedreno_dep` links freedreno common/drm/perfcntrs libs and sets `-DPPS_FREEDRENO`.
- **Dependencies**: Build-time deps include `libdrm`, `perfetto`, `valgrind`, Mesa util internals, and include dirs for tool/src/freedreno/include trees.
- **Integration role**: Appends this backend into global PPS datasource lists (`pps_datasources`, `pps_includes`), enabling Freedreno counter provider in the larger PPS build.
- **Risks**: Static composition means missing any linked freedreno component breaks this datasource; feature availability still depends on runtime GPU generation and perfcounter exposure.
- **Study notes**: Useful quick map for where this backend plugs into the PPS framework and which external libs are mandatory.

