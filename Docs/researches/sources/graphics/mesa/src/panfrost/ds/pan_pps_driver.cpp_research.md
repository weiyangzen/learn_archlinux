# Research: sources/graphics/mesa/src/panfrost/ds/pan_pps_driver.cpp

Source group: `group-021730-72e00817691e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/ds/meson.build`
- **Purpose**: Defines the Panfrost PPS datasource build unit as a static library and exposes it as a Meson dependency.
- **Important symbols/config**:
  - `pps_panfrost_sources`: `pan_pps_perf.cpp`, `pan_pps_driver.cpp`.
  - `pps_panfrost_lib`: static lib `pps-panfrost`.
  - `compile_args_pps_panfrost = ['-DPPS_PANFROST']`: feature macro for conditional compilation.
  - `pps_panfrost_dep = declare_dependency(...)`.
  - Appends to global `pps_datasources` and `with_datasources` (`'panfrost'`).
- **Dependencies**: `dep_libdrm`, `dep_perfetto`, `libpanfrost_dep`, `dep_panfrost_perf`, plus include dirs (`inc_include`, `inc_src`, `inc_tool`).
- **Integration role**: Registers Panfrost as a selectable PPS datasource in the larger Mesa/Perfetto telemetry build graph.
- **Risks**:
  - Missing kernel/userspace panfrost perf support at runtime is not caught at build time.
  - Build coupling to multiple deps increases portability friction across distros/Android variants.
- **Study notes**: Track where `pps_datasources` is consumed to understand datasource discovery/registration flow end-to-end.

### `sources/graphics/mesa/src/panfrost/ds/pan_pps_driver.cpp`
- **Purpose**: Implements `pps::Driver` for Panfrost GPU counters: init, enumerate counters, enable/dump/disable sampling, timestamp reporting.
- **Important symbols/config**:
  - `get_min_sampling_period_ns() -> 1,000,000` (1 ms floor).
  - `create_available_counters(const PanfrostPerf&)`: maps panfrost `cfg->categories/counters` into PPS `CounterGroup`/`Counter`.
  - Counter getter lambda reads via `pan_perf_counter_read(...)`.
  - `enable_perfcnt(...)`: calls `perf->enable()`; fatal guidance for `unstable_ioctls=1` on `-ENOSYS`.
  - `dump_perfcnt()`: stamps `last_dump_ts` from Perfetto boot-time clock, then `perf->dump()`.
  - `next()`: one-shot timestamp handoff/reset.
  - `gpu_clock_id()`: `BUILTIN_CLOCK_BOOTTIME`; `cpu_gpu_timestamp(...)` unsupported.
- **Dependencies**: `xf86drm`, Perfetto headers, `drm-uapi/panfrost_drm.h`, `perf/pan_perf.h`, PPS core (`pps.h`, `pps_algorithm.h`).
- **Integration role**: Runtime adapter between Mesa panfrost perf ioctls and generic PPS sampling/trace emission.
- **Risks**:
  - `enable_counter` lacks explicit bounds check on `counter_id`.
  - `into()` reinterpret-cast pattern assumes correct dynamic type from caller.
  - Fatal error path may terminate host process on misconfiguration/hardware mismatch.
  - Timestamp source is CPU boot-time; no true GPU timestamp correlation.
- **Study notes**: Follow call sites of `dump_perfcnt()/next()` to confirm sampling loop semantics and loss handling when dumps fail.

### `sources/graphics/mesa/src/panfrost/ds/pan_pps_driver.h`
- **Purpose**: Declares Panfrost-specific PPS driver interface and owned state (`PanfrostDevice`, `PanfrostPerf`, `last_dump_ts`).
- **Important symbols/config**:
  - Class `PanfrostDriver : public Driver`.
  - Static casts: `into(Driver&)` / `into(const Driver&)` via `reinterpret_cast`.
  - Overrides full perfcnt lifecycle (`init`, enable, dump, disable, timestamps).
  - Doc note explicitly requires kernel param: `modprobe panfrost unstable_ioctls=1`.
- **Dependencies**: PPS base driver API (`<pps/pps_driver.h>`), local perf wrapper (`pan_pps_perf.h`), STL smart pointers/vectors via transitive includes.
- **Integration role**: Contract boundary consumed by PPS framework; implementation lives in `pan_pps_driver.cpp`.
- **Risks**:
  - `reinterpret_cast` downcast is unsafe if object is not actually `PanfrostDriver`.
  - Public mutable members (`last_dump_ts`, `dev`, `perf`) can be externally altered unless usage is disciplined.
- **Study notes**: Compare with other GPU datasource headers to validate expected driver invariants and casting conventions.

### `sources/graphics/mesa/src/panfrost/ds/pan_pps_perf.cpp`
- **Purpose**: Thin RAII wrapper over low-level `pan_perf` C API and device fd.
- **Important symbols/config**:
  - `PanfrostDevice`: stores/validates DRM fd; move-enabled, copy-deleted.
  - `PanfrostPerf`:
    - Allocates `pan_perf` using `rzalloc`.
    - Initializes with `pan_perf_init(perf, dev.fd)`.
    - Destructor disables and frees (`pan_perf_disable`, `ralloc_free`).
    - `enable()/disable()/dump()` forward to panfrost perf API.
- **Dependencies**: `lib/kmod/pan_kmod.h`, `perf/pan_perf.h`, `util/ralloc.h`, PPS assertion/logging context.
- **Integration role**: Resource-management layer used by `PanfrostDriver` to isolate raw C allocation/lifecycle handling.
- **Risks**:
  - Heavy reliance on `assert`; behavior differs in non-assert builds.
  - `pan_perf_init` return/health is not explicitly checked here.
  - Double-disable is possible semantically (manual disable + destructor disable), relying on C API idempotence.
- **Study notes**: Inspect `pan_perf_*` API guarantees (init failure signaling, disable idempotency, thread-safety).

### `sources/graphics/mesa/src/panfrost/ds/pan_pps_perf.h`
- **Purpose**: Declares movable, non-copyable wrappers for DRM device fd and panfrost perf context.
- **Important symbols/config**:
  - Forward declaration `struct pan_perf`.
  - `PanfrostDevice` with `int fd = -1`.
  - `PanfrostPerf` with raw pointer `struct pan_perf *perf = nullptr`.
  - Public methods: `enable`, `disable`, `dump`.
- **Dependencies**: Minimal header-level dependency footprint (forward declaration only), implementation-side deps in `.cpp`.
- **Integration role**: Keeps panfrost perf internals opaque to higher-level driver code while exposing required control surface.
- **Risks**:
  - Raw pointer member is public; misuse outside class is possible.
  - No explicit error-state API beyond int return of `enable/dump`.
- **Study notes**: Good candidate for stricter encapsulation (private members + accessors) if this layer evolves beyond thin wrapping.

