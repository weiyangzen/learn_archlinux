## `sources/gaming/dxvk-nvapi/inc/nvml/nvml.h` (chunk `00003-of-00003`)

### Purpose
Declares the later NVML API surface for advanced GPU management domains: field-value batch queries, vGPU lifecycle/capabilities/migration/utilization, PRM register/counter access, MIG (Multi-Instance GPU) management, GPM metrics streaming, workload power profiles, power smoothing, ECC SRAM unique error reporting, and API-versioned symbol mapping.

### Important symbols / configuration
- vGPU core APIs:
  - Device/instance capability and mode calls: `nvmlDeviceGet/SetVirtualizationMode`, `nvmlDeviceGet/SetVgpuHeterogeneousMode`, `nvmlDeviceGetSupportedVgpus`, `nvmlDeviceGetCreatableVgpus`.
  - Instance inspection/control: `nvmlVgpuInstanceGet*` (UUID, VM ID, driver version, FB usage, encoder/FBC stats, accounting, license).
  - Scheduler APIs: deprecated old scheduler calls plus `_v2` replacements for device and GPU-instance scope.
- vGPU migration metadata:
  - Structs `nvmlVgpuMetadata_t`, `nvmlVgpuPgpuMetadata_t`, compatibility enums/structs, and `nvmlGetVgpuCompatibility`.
  - Version range controls: `nvmlGetVgpuVersion`, `nvmlSetVgpuVersion`.
- MIG management:
  - Mode toggles/macros: `NVML_DEVICE_MIG_ENABLE/DISABLE`.
  - Profile enums/macros and versioned structs: `nvmlGpuInstanceProfileInfo_v2/v3`, `nvmlComputeInstanceProfileInfo_v2/v3`.
  - GI/CI lifecycle APIs: create/destroy/list/info for GPU instances and compute instances, placement queries, MIG handle mapping helpers.
- PRM:
  - TLV interface `nvmlPRMTLV_v1_t`, counter structs `nvmlPRMCounter*_v1_t`, APIs `nvmlDeviceReadWritePRM_v1`, `nvmlDeviceReadPRMCounters_v1`.
- GPM:
  - Very large `nvmlGpmMetricId_t` enum (utilization/bandwidth/counter metrics), sampling handles, `nvmlGpmSampleAlloc/Get/Free`, `nvmlGpmMetricsGet`, streaming enable/query APIs.
- Power/workload:
  - 255-bit mask helpers (`NVML_255_MASK_*`, `nvmlMask255_t`).
  - Workload profile structs and update operations (`CLEAR/SET/SET_AND_OVERWRITE`), plus deprecated set/clear APIs.
  - Power smoothing structs/macros and mutation APIs.
- Versioning/compat guards:
  - `NVML_NO_UNVERSIONED_FUNC_DEFS`, `__NVML_API_VERSION_INTERNAL`, `#undef` remapping for symbol version strategy.

### Dependencies
- Heavy reliance on earlier-defined NVML base types/macros (`nvmlDevice_t`, `nvmlReturn_t`, `NVML_STRUCT_VERSION`, `nvmlValue_t`, buffer size constants, feature/state enums).
- Platform gates in docs: many APIs are Linux-only, some Windows TCC, many architecture-gated (Kepler/Maxwell/Pascal/Ampere/Hopper/Blackwell/Ada).

### Integration role
This chunk is the high-end management/telemetry contract layer that consumers (like NVML wrappers in dxvk-nvapi or tooling) use for virtualization, partitioning (MIG), deep telemetry (GPM/PRM), and datacenter power policy control. It also carries backward-compat declarations and deprecation migration paths.

### Risks / pitfalls
- Frequent two-pass buffer-size protocols (`*_INSUFFICIENT_SIZE` first, then allocate/retry); easy to misuse.
- Widespread versioned-struct requirements (`.version` must be set correctly) with `NVML_ERROR_ARGUMENT_VERSION_MISMATCH`.
- Deprecated vs `_v2` API coexistence can cause wrong-symbol usage.
- Handle lifetime invalidation after reset/unbind/destroy is common for MIG/vGPU.
- Strong permission/state preconditions (`NO_PERMISSION`, `IN_USE`, MIG/vGPU mode requirements) can make calls fail in production unless sequencing is correct.
- Some docs show minor typo/wording inconsistencies; implementers should trust return codes/contracts over prose nuance.

### Study notes
- Treat APIs by domain and lifecycle: mode -> profile query -> capacity/placement -> create -> inspect/utilize -> destroy.
- Build reusable helper patterns for:
  - version initialization,
  - resize/retry loops,
  - feature/mode capability gating before mutation calls.
- Prefer `_v2`/newer scheduler and profile interfaces in new code paths.

