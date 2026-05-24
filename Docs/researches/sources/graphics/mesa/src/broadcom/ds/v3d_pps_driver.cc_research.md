# Research: sources/graphics/mesa/src/broadcom/ds/v3d_pps_driver.cc

Source group: `group-020821-654702b2ece2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/ds/meson.build`
- **Purpose:** Builds and wires a Broadcom V3D-specific PPS datasource static library (`broadcom-dds`) into the larger PPS datasource set.
- **Important symbols/config:**
  - `pps_broadcom_lib`: static lib from `v3d_pps_driver.cc/.h`.
  - `pps_broadcom_dep`: dependency bundle linking `pps_broadcom_lib` + `libbroadcom_v3d`.
  - Compile arg `-DPPS_V3D` marks V3D-specific code path.
  - Appends to `pps_datasources` and `pps_includes` for global integration.
- **Dependencies:** `dep_libdrm`, `dep_perfetto`, `idep_broadcom_perfcntrs`, plus include dirs `inc_tool`, `inc_broadcom`, `inc_include`.
- **Integration role:** This is the build-time registration point that makes the V3D PPS driver available to the PPS framework.
- **Risks:** Tight coupling to Broadcom/V3D and perf counter internals; build can break if any shared include/dependency variables are refactored upstream.
- **Study notes:** Track where `pps_datasources` is consumed to understand runtime driver discovery/registration behavior.

---

### `sources/graphics/mesa/src/broadcom/ds/v3d_pps_driver.cc`
- **Purpose:** Implements `pps::V3DDriver`, a DRM V3D perfmon-backed PPS driver that samples selected V3D hardware counters and timestamps samples on boot-time clock.
- **Important symbols/config:**
  - `get_min_sampling_period_ns()` returns `100000` ns.
  - `init_perfcnt()` is gated by env var `V3D_DS_COUNTER` (comma-separated counter names).
  - Uses `v3d_get_device_info`, `v3d_perfcntrs_init`, and `v3d_perfcntrs_get_by_name` to resolve named counters.
  - Creates kernel perfmon via `DRM_IOCTL_V3D_PERFMON_CREATE`, stores `perfmon_id`.
  - `enable_perfcnt()`/`disable_perfcnt()` toggle global perfmon via `DRM_IOCTL_V3D_PERFMON_SET_GLOBAL`; disable also destroys via `...DESTROY`.
  - `dump_perfcnt()` reads values via `DRM_IOCTL_V3D_PERFMON_GET_VALUES` into `values[]`, updates `last_dump_ts`.
  - Timestamps/clock id use Perfetto boot-time APIs.
- **Dependencies:** Perfetto logging/time, libdrm `drmIoctl`, V3D DRM UAPI structs/constants, V3D perf counter descriptors.
- **Integration role:** Runtime bridge between PPS abstract driver interface and kernel V3D perfmon ioctls, exposing counters selected at startup by environment configuration.
- **Risks:**
  - `sampling_period_ns` parameter is ignored in `enable_perfcnt()`.
  - `enable_counter(counter_id)` has no visible bounds check.
  - Heavy use of `PERFETTO_FATAL` means many runtime failures abort process.
  - Uses global perfmon mode; potential system-wide side effects/conflicts.
  - Env parsing with `strtok`/`strdup` is simple and mutable; no `strdup` null-check.
  - Log typo `"Unkown"` may complicate log searches.
- **Study notes:** Confirm lifecycle contract from base `Driver` (when `disable_perfcnt()` is guaranteed), and check whether multiple drivers/processes can contend for global V3D perfmon.

---

### `sources/graphics/mesa/src/broadcom/ds/v3d_pps_driver.h`
- **Purpose:** Declares `V3DDriver` as a concrete `pps::Driver` implementation for Broadcom V3D perf counters.
- **Important symbols/config:**
  - Overrides full driver lifecycle: init/enable/dump/next/timestamp methods.
  - Private state: `v3d_device_info devinfo`, `v3d_perfcntrs* perfcntrs`, `perfmon_id`, `values[DRM_V3D_MAX_PERF_COUNTERS]`, `last_dump_ts`.
- **Dependencies:** `common/v3d_device_info.h`, `drm-uapi/v3d_drm.h`, `perfcntrs/v3d_perfcntrs.h`, and base interface `pps/pps_driver.h`.
- **Integration role:** Defines the ABI boundary for this datasource module and the state needed by its ioctl-driven implementation.
- **Risks:** Raw pointer member (`perfcntrs`) and explicit lifecycle management rely on correct init/teardown ordering; header alone shows no RAII safeguards.
- **Study notes:** Cross-check `pps::Driver` expectations for thread-safety and ownership to assess whether current mutable state (`values`, `last_dump_ts`, `enabled_counters` in base) is concurrency-safe.

