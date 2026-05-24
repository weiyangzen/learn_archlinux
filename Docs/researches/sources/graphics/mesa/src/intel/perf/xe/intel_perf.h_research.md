# Research: sources/graphics/mesa/src/intel/perf/xe/intel_perf.h

Source group: `group-021546-2f7be6271b6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/perf/xe/intel_perf.c`

- **Purpose**
  - Xe backend implementation for Intel Mesa perf observation: OA metric stream lifecycle (discover/add/remove/open/read/reconfigure) and EU-stall stream handling (open/read/decode/accumulate).
  - Bridges Mesa perf abstractions to Xe DRM ioctls and Xe device queries.

- **Important symbols/configuration**
  - OA format selection: `xe_perf_get_oa_format()` picks format fields from `DRM_XE_OA_FORMAT_MASK_*` based on `perf->devinfo->verx10` (`>=200` uses PEC, older uses OAG).
  - Availability/policy gating: `xe_oa_metrics_available()` checks `/proc/sys/dev/xe/observation_paranoid`, sets `INTEL_PERF_FEATURE_OA_BLOCKED_BY_POLICY`, `INTEL_PERF_FEATURE_HOLD_PREEMPTION`, and optionally `INTEL_PERF_FEATURE_METRIC_SYNC`.
  - Config management: `xe_add_config()` / `xe_remove_config()` use `DRM_IOCTL_XE_OBSERVATION` with `ADD_CONFIG`/`REMOVE_CONFIG`.
  - Stream control:
    - Open: `xe_perf_stream_open()` builds chained `drm_xe_ext_set_property` entries (metric set, format, period, preemption, syncs).
    - Runtime control: `xe_perf_stream_set_state()` (`ENABLE`/`DISABLE`), `xe_perf_stream_set_metrics_id()` (`...IOCTL_CONFIG`) with optional timeline sync choreography.
    - Read path: `xe_perf_stream_read_samples()` repacks raw OA records into Mesa `intel_perf_record_header` + sample payload tuples.
  - EU stall:
    - Query helpers: `xe_perf_eustall_stream_record_size()`, `xe_perf_eustall_stream_sample_rate()`.
    - Open/read: `xe_perf_eustall_stream_open()`, `xe_perf_eustall_stream_read_samples()`.
    - Decode/accumulate: `xe_decode_data()` chooses Xe2 vs Xe3p bitfield layout (`ver >= 35`), then `xe_perf_eustall_accumulate_results()` hashes by `ip_addr` and sums counters.

- **Dependencies**
  - Internal Mesa perf/common: `intel_perf.h`, `intel_perf_common.h`.
  - Xe/intel common helpers: `intel_ioctl`, `xe_device_query_alloc_fetch`, queue sync helpers, bind timeline helpers, engine query helpers.
  - Kernel UAPI: `drm-uapi/xe_drm.h` types, ioctls, flags, property enums.
  - libc/syscalls: `read`, `fcntl`, `stat`, `close`, `errno`, heap allocation.

- **Integration role**
  - Acts as the Xe-specific adapter layer used by higher-level Mesa Intel perf query code.
  - Normalizes kernel stream/event behavior into Mesa record formats and feature flags.
  - Provides EU-stall aggregation suitable for later symbol/IP attribution workflows outside this file.

- **Risks / edge cases**
  - `use_register_snapshots` parameter is currently unused in `xe_oa_metrics_available()` (potential API drift/confusion).
  - `xe_add_config()` allocates register blob via `malloc(sizeof(uint64_t) * n_regs)` but stores through `uint32_t *`; arithmetic is intentional for address/value pairs but type mismatch is easy to misread/maintain incorrectly.
  - Bitfield decode structs (`PACKED` + wide bitfields) are ABI/compiler-layout sensitive; correctness depends on expected packing/endianness assumptions.
  - `xe_perf_stream_read_error()` maps only specific status bits and `UNREACHABLE("missing")` otherwise.
  - `first_rendering_gt_id()` assumes render engine exists (`assert(gt_id >= 0)` in caller).
  - `xe_perf_eustall_stream_read_samples()` treats `EIO` as overflow signal and retries; callers must consume `overflow` to avoid silent data quality issues.

- **Study notes**
  - Track the property-chain pattern (`base.next_extension`) as the core Xe observation configuration mechanism.
  - Compare OA read repacking here with i915 backend behavior to understand Mesa’s cross-KMD record contract.
  - Validate EU-stall record-size/version coupling: runtime `record_size` query plus static decode selection by `ver` is a key compatibility point.

## FILE: `sources/graphics/mesa/src/intel/perf/xe/intel_perf.h`

- **Purpose**
  - Public Xe perf interface header for this module: declares OA/EU-stall APIs consumed by other Intel perf components.

- **Important symbols/configuration**
  - OA API surface: format query, availability check, config add/remove, stream open/state/config/read.
  - EU-stall API surface: stream open, query record size/sample rate, read samples, accumulate decoded results.
  - Forward declarations keep coupling low (`intel_perf_config`, `intel_perf_registers`, `intel_bind_timeline`, `intel_perf_query_eustall_result`).

- **Dependencies**
  - Standard integer/size/bool headers only; implementation-specific dependencies remain in `.c`.

- **Integration role**
  - Defines the Xe backend contract expected by higher-level Intel perf code paths.
  - Encapsulates Xe-specific kernel interaction behind stable function entry points.

- **Risks / edge cases**
  - Header exposes `use_register_snapshots` in availability API, but implementation currently ignores it.
  - No inline documentation of ownership/lifetime semantics (e.g., buffers, timeline sync expectations), so callers must rely on implementation knowledge.

- **Study notes**
  - Use this header as the map of Xe perf capabilities; then trace each function in `intel_perf.c` to understand stream lifecycle and synchronization behavior end-to-end.

