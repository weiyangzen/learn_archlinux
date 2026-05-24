# Research: sources/graphics/mesa/src/intel/perf/i915/intel_perf.c

Source group: `group-021545-83886f1011f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/perf/i915/intel_perf.c`

**Purpose**
- Implements the i915-specific backend for Intel OA (Observability Architecture) performance streaming in Mesa.
- Bridges Mesa perf config/state to Linux i915 DRM ioctls for opening streams, reading samples, and managing OA metric configurations.

**Important symbols and configuration**
- `i915_perf_get_oa_format(...)`
  - Selects OA report format by `devinfo->verx10` generation bands (`<=75`, `<=120`, else newer).
- `i915_perf_stream_open(...)`
  - Builds `DRM_I915_PERF_PROP_*` property array:
    - optional context filtering (`CTX_HANDLE`)
    - OA sampling enable (`SAMPLE_OA`)
    - metric set, format, exponent
    - optional `HOLD_PREEMPTION`
    - optional `GLOBAL_SSEU` pinning (only if supported and `< 12.5`)
  - Opens via `DRM_IOCTL_I915_PERF_OPEN`, returning fd or `0` on failure.
- `i915_oa_metrics_available(...)`
  - Detects kernel perf revision (`I915_PARAM_PERF_REVISION`) and sets feature flags:
    - `INTEL_PERF_FEATURE_GLOBAL_SSEU` (rev >= 4)
    - `INTEL_PERF_FEATURE_HOLD_PREEMPTION` (rev >= 3)
  - Captures default SSEU via `I915_CONTEXT_PARAM_SSEU`.
  - Checks `/proc/sys/dev/i915/perf_stream_paranoid` policy and root privilege gating.
- Dynamic OA config API:
  - `i915_add_config(...)` -> `DRM_IOCTL_I915_PERF_ADD_CONFIG`
  - `i915_remove_config(...)` -> `DRM_IOCTL_I915_PERF_REMOVE_CONFIG`
  - `i915_has_dynamic_config_support(...)` probes support via expected `ENOENT` behavior.
- Stream control:
  - `i915_perf_stream_set_state(...)` toggles enable/disable ioctl.
  - `i915_perf_stream_set_metrics_id(...)` switches active metric set.
- Sampling:
  - `i915_perf_stream_read_samples(...)` validates buffer >= sample header+payload expectation, reads with `EINTR` retry, returns negative errno-style codes on failure.

**Dependencies**
- Kernel UAPI: `drm-uapi/i915_drm.h` structures/ioctls.
- Mesa Intel/common helpers:
  - `intel_ioctl`, `intel_gem_get_param`, `read_file_uint64`, `rzalloc`
  - device info (`intel_device_info`) and perf private/common headers.
- libc/syscalls: `stat`, `read`, `geteuid`, `errno`.

**Integration role**
- Acts as low-level platform adapter under Intel perf higher layers (`intel_perf_config`).
- Supplies feature detection and stream lifecycle primitives that upper Mesa perf logic can use generically.

**Risks / edge cases**
- Error signaling is mixed (`0` used as failure sentinel for fds/config IDs); callers must distinguish from valid positive IDs/fds.
- SSEU/global SSEU handling is generation-sensitive; wrong gating could reduce EU coverage or fail on unsupported hardware.
- Policy check relies on `/proc/sys/dev/i915/perf_stream_paranoid`; containerized or nonstandard environments may differ.
- Assumes record header layout compatibility between kernel/userspace structs (noted in comment).
- `use_register_snapshots` parameter is currently unused in availability function.

**Study notes**
- Track kernel perf revision semantics and when new features map to `INTEL_PERF_FEATURE_*`.
- Verify call sites handle `0` returns correctly for open/add-config failures.
- Review how `oa_sample_size` is set upstream, since read buffer validation depends on it.

---

## `sources/graphics/mesa/src/intel/perf/i915/intel_perf.h`

**Purpose**
- Public i915 perf backend interface header for the corresponding C implementation.

**Important symbols**
- Stream lifecycle/control:
  - `i915_perf_stream_open`, `i915_perf_stream_read_samples`,
    `i915_perf_stream_set_state`, `i915_perf_stream_set_metrics_id`
- Capability checks:
  - `i915_oa_metrics_available`, `i915_has_dynamic_config_support`
- OA config management:
  - `i915_add_config`, `i915_remove_config`
- Format selection:
  - `i915_perf_get_oa_format`

**Dependencies**
- Forward-declares `intel_perf_config`, `intel_perf_registers`, `drm_i915_perf_oa_config`.
- Uses standard fixed-width types and `bool`/`size_t`.

**Integration role**
- Defines the contract used by other Intel perf modules to interact with i915-specific behavior without exposing implementation details.

**Risks**
- API exposes raw integer/fd return conventions; misuse can occur if callers assume POSIX-style `-1` only.
- Header does not encode ownership/lifetime rules (e.g., buffers/config objects), so correctness depends on external conventions.

**Study notes**
- Cross-check all declarations against implementation for consistency (especially return semantics and parameter use).
- Identify all call sites to confirm uniform error handling and feature-gating logic.

