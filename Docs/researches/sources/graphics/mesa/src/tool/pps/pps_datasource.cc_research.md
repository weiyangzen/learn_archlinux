# Research: sources/graphics/mesa/src/tool/pps/pps_datasource.cc

Source group: `group-021764-fd91d4038b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/tool/pps/.clang-format](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/.clang-format)
- Purpose: Local formatting policy for `pps` C++ sources.
- Important configuration: `BasedOnStyle: WebKit`, `ColumnLimit: 100`, Linux brace style, 3-space indent/tab widths, no bin-packing for args/params, `Standard: c++11`.
- Dependencies: Consumed by `clang-format` tooling only.
- Integration role: Keeps style consistent across this submodule regardless of global Mesa style defaults.
- Risks: Non-default 3-space indentation can cause noisy diffs if contributors use different editor/formatter defaults.
- Study notes: Confirms code is intended to stay C++11-compatible and readability is prioritized over compact argument formatting.

## [sources/graphics/mesa/src/tool/pps/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/meson.build)
- Purpose: Build graph for PPS library and tools (`pps-producer`, optional `gpudataproducer`, optional `pps-config`).
- Important symbols/configuration: `lib_pps` static library from core sources; `dep_pps` exported dependency; Android-gated shared lib; `docopt`-gated CLI tool.
- Dependencies: `libdrm`, `perfetto` (`dep_perfetto`), Mesa util internals (`idep_mesautil`), `pps_datasources`, optional `docopt`.
- Integration role: Connects this toolset into Mesa’s Meson build and controls platform/feature availability.
- Risks: Build feature skew by environment (missing `docopt` disables `pps-config`; Android toggles additional shared object).
- Study notes: `pps_datasource.cc` is not in `pps_sources`, implying it is likely compiled via `pps_datasources` elsewhere.

## [sources/graphics/mesa/src/tool/pps/pps.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps.cc)
- Purpose: Small runtime helpers for syscall error checking and scheduling policy tuning.
- Important symbols/configuration: `check(int, const char*)`; `make_thread_rt()` sets `SCHED_FIFO` at `max-1` priority.
- Dependencies: libc errno/strerror, `sched_setscheduler`, Perfetto logging macros.
- Integration role: Shared utility used by producer/runtime path for robust logging and optional real-time behavior.
- Risks: `make_thread_rt()` ignores return value/errors; requires privileges and may silently fail.
- Study notes: Priority choice intentionally avoids absolute max to reduce system starvation risk.

## [sources/graphics/mesa/src/tool/pps/pps.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps.h)
- Purpose: Common PPS public utilities/types and Perfetto include abstraction.
- Important symbols/configuration: `State { Stop, Start }`, `check`, `make_thread_rt`, `constexpr ratio`, logging macro aliases.
- Dependencies: Perfetto headers vary by `ANDROID_LIBPERFETTO`.
- Integration role: Central header included across datasource/driver/producer code.
- Risks: Macro aliasing can hide logging backend details; conditional include split can drift between Android/non-Android builds.
- Study notes: `ratio` guards divide-by-zero by returning `0.0`.

## [sources/graphics/mesa/src/tool/pps/pps_algorithm.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_algorithm.h)
- Purpose: Convenience macros wrapping common STL algorithms.
- Important symbols/configuration: `FIND_IF`, `FIND`, `CONTAINS`, `CONTAINS_IT`, `APPEND`.
- Dependencies: `<algorithm>` and containers with `begin/end`.
- Integration role: Reduces verbosity in driver-selection and container operations.
- Risks: Macros can evaluate arguments unexpectedly and reduce type-safety/debuggability versus inline templates.
- Study notes: `APPEND(a,b)` assumes compatible container/value types and mutable `a`.

## [sources/graphics/mesa/src/tool/pps/pps_config.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_config.cc)
- Purpose: CLI utility for introspection and ad-hoc sampling (`info`, `groups`, `counters`, `dump`).
- Important symbols/configuration: `Mode` enum; `split`, `to_counter_id`; `docopt` usage grammar and defaults (`--gpu=0`, `--sec=1`).
- Dependencies: `pps_driver.h` API, `docopt`, C++ chrono/thread/charconv.
- Integration role: Operator-facing tool to validate driver/counter exposure outside Perfetto tracing flow.
- Risks: Busy-wait loops (`while (!driver->dump_perfcnt()) ;` and `while (!driver->next()) ;`) can spin CPU; limited parse validation (only `invalid_argument` handled in `from_chars`).
- Study notes: Output format is simple fixed-width tables suitable for scripts but not structured (no JSON).

## [sources/graphics/mesa/src/tool/pps/pps_counter.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_counter.cc)
- Purpose: `Counter` constructor and equality semantics.
- Important symbols/configuration: ctor validates `id/group >= 0` with `assert`; `operator==` compares by `id` only.
- Dependencies: `<cassert>`, `std::string`.
- Integration role: Core value object behavior for enabled/available counter collections.
- Risks: `assert` checks vanish in release builds; equality-by-id assumes global uniqueness.
- Study notes: `name/group` differences are intentionally ignored in equality.

## [sources/graphics/mesa/src/tool/pps/pps_counter.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_counter.h)
- Purpose: Counter/group data model and getter contract between generic logic and concrete drivers.
- Important symbols/configuration: `CounterGroup` tree; `Counter::Units`; `Counter::Value = variant<int64_t,double>`; function-style getter.
- Dependencies: STL containers, `std::variant`, forward declaration of `Driver`.
- Integration role: Shared schema used by driver implementations, CLI dump, and Perfetto descriptor/event emission.
- Risks: `getter` is callable without null-check in `get_value`; misuse can crash if not initialized.
- Study notes: `offset < 0` encodes derived counters; helper `to_u32` centralizes enum/id casting.

## [sources/graphics/mesa/src/tool/pps/pps_datasource.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_datasource.cc)
- Purpose: Perfetto datasource lifecycle and GPU counter packet production.
- Important symbols/configuration: global `Driver* driver`; start synchronization (`started_m/cv/started`); min sampling floor `5000ns`; descriptor + clock snapshot emission; incremental state dedup via `last_counter_vals`.
- Dependencies: Perfetto datasource/proto APIs, `pps_driver`, threading primitives, chrono, `inttypes` formatting.
- Integration role: Runtime bridge from Mesa driver counter APIs to Perfetto trace packets (`GpuCounterDescriptor`, `GpuCounterEvent`, clock correlation).
- Risks: Global single-driver state limits multi-GPU/multi-instance concurrency; some callbacks assume `driver` valid; periodic correlation threshold (`>3`) is heuristic; silent skip of pre-descriptor samples may hide early data.
- Study notes: Supports non-Android naming `gpu.counters.<driver>` vs Android-required `gpu.counters`; flattens nested groups because Perfetto block hierarchy support is limited.

## [sources/graphics/mesa/src/tool/pps/pps_datasource.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_datasource.h)
- Purpose: Declaration of Perfetto datasource class and incremental state.
- Important symbols/configuration: `GpuIncrementalState{was_cleared,last_counter_vals}`; `GpuDataSourceTraits`; lifecycle overrides `OnSetup/OnStart/OnStop`.
- Dependencies: `pps.h`, `pps_driver.h`, Perfetto `DataSource` templates.
- Integration role: Defines trace-loop timing/state fields used by producer callback scheduling.
- Risks: Mutable internal timing/state assumes single-threaded callback discipline from Perfetto runtime.
- Study notes: `wait_started` and static callback APIs indicate producer loop is external and repeatedly triggers trace work.

## [sources/graphics/mesa/src/tool/pps/pps_device.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_device.cc)
- Purpose: DRM device discovery/opening and mapping to PPS `DrmDevice`.
- Important symbols/configuration: `MAX_DRM_DEVICES=64`; `create_all`, `create(gpu_num)`, `device_count`; `DRI_PRIME` vendor/device filtering.
- Dependencies: `libdrm` (`drmGetDevices2`, `drmGetVersion`, `drmGetDevice2`), POSIX `open/close`, Mesa `os_get_option`.
- Integration role: Supplies concrete GPU render-node handles and names for driver selection.
- Risks: `query_drm_name` asserts on `fd` truthiness (`fd==0` would assert though valid); some paths can leak or return partial results on failures; device index ordering may not be stable across boots/hotplug.
- Study notes: Move-only semantics and destructor-managed fd ownership prevent accidental double-close.

## [sources/graphics/mesa/src/tool/pps/pps_device.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_device.h)
- Purpose: `DrmDevice` interface and ownership rules.
- Important symbols/configuration: static factories (`device_count/create_all/create`), move enabled, copy deleted, bool conversion on non-empty `name`.
- Dependencies: STL basic types plus implementation-side libdrm.
- Integration role: Canonical transport object from probe stage into `Driver::get_driver`.
- Risks: `operator bool()` only checks `name`, not `fd`; callers may treat logically valid object with bad fd as usable.
- Study notes: API encourages factory use over default construction, reducing invalid instances.

## [sources/graphics/mesa/src/tool/pps/pps_driver.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_driver.cc)
- Purpose: Driver registry, selection, and binding of DRM device names to concrete PPS drivers.
- Important symbols/configuration: compile-time feature gates (`PPS_FREEDRENO`, `PPS_INTEL`, `PPS_PANFROST`, `PPS_V3D`); static map of `name -> unique_ptr<Driver>`.
- Dependencies: backend-specific driver headers, `pps_device`, logging/macros.
- Integration role: Central dispatch layer used by CLI and producer to pick and initialize proper GPU backend.
- Risks: `get_driver` and `default_driver_name` can fatal-abort on unsupported/missing devices; map stores singleton driver instances reused across calls.
- Study notes: `find_driver_name` validates requested DRM name against present devices, then falls back to default with helpful supported-driver list.

## [sources/graphics/mesa/src/tool/pps/pps_driver.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_driver.h)
- Purpose: Abstract interface each GPU backend must implement.
- Important symbols/configuration: virtuals for counter lifecycle (`init/enable/dump/next/disable`), clock/timestamp APIs, preemptibility hint.
- Dependencies: `pps_counter.h`, `pps_device.h`, STL containers.
- Integration role: Contract enabling datasource/CLI code to stay backend-agnostic.
- Risks: Stateful members (`groups`, `counters`, `enabled_counters`) live in base class and can be stale if backend re-init semantics are inconsistent.
- Study notes: Move-protected base constructor/assignment prevent slicing while allowing subclass moves.

## [sources/graphics/mesa/src/tool/pps/pps_producer.cc](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/tool/pps/pps_producer.cc)
- Purpose: Long-running process that registers datasource and continuously services trace requests.
- Important symbols/configuration: `init(driver_name)` initializes Perfetto system backend; infinite loop `wait_started` + `Trace(trace_callback)`; Android `start()` entrypoint.
- Dependencies: Perfetto runtime, `pps_datasource`, driver registry.
- Integration role: Operational daemon/executable (`pps-producer` and Android shared entry) that exposes GPU counters to tracing service.
- Risks: Infinite loop has no shutdown path in-process; real-time scheduling may require elevated privileges; behavior depends on selected driver preemptibility.
- Study notes: Driver is selected from CLI arg or first supported detected device via `Driver::default_driver_name()`.

