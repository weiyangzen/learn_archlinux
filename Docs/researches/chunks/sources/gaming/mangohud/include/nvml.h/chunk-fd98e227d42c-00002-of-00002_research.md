## `sources/gaming/mangohud/include/nvml.h` (chunk `fd98e227d42c-00002-of-00002`)

### Purpose
This chunk is the latter half of the NVML C header: API declarations and structs for advanced GPU management, especially enterprise/virtualization workflows (GRID/vGPU), plus blacklist and API-versioning glue. It is interface-only (no implementation).

### Important symbols and configuration
- Event/drain management:
  - `nvmlEventSetWait`, `nvmlEventSetFree`
  - `nvmlDeviceModifyDrainState`, `nvmlDeviceQueryDrainState`, `nvmlDeviceRemoveGpu`, `nvmlDeviceDiscoverGpus`
- Field batching:
  - `nvmlDeviceGetFieldValues` (multi-field query API)
- Virtualization mode/license/utilization:
  - `nvmlDeviceGetVirtualizationMode`, `nvmlDeviceSetVirtualizationMode`, `nvmlDeviceGetHostVgpuMode`
  - `nvmlDeviceGetGridLicensableFeatures`, `nvmlDeviceGetProcessUtilization`
- vGPU type/instance APIs:
  - Type discovery and metadata (`nvmlDeviceGetSupportedVgpus`, `nvmlVgpuTypeGetName`, `...GetFramebufferSize`, etc.)
  - Instance state and telemetry (`nvmlVgpuInstanceGetVmID`, `...GetUUID`, `...GetFbUsage`, encoder/FBC/accounting calls)
- Migration/compatibility structs and enums:
  - `nvmlVgpuVersion_t`, `nvmlVgpuMetadata_t`, `nvmlVgpuPgpuMetadata_t`
  - `nvmlVgpuVmCompatibility_t`, `nvmlVgpuPgpuCompatibilityLimitCode_t`, `nvmlVgpuPgpuCompatibility_t`
  - `nvmlGetVgpuVersion`, `nvmlSetVgpuVersion`, `nvmlGetVgpuCompatibility`
- Blacklist:
  - `nvmlBlacklistDeviceInfo_t`, `nvmlGetBlacklistDeviceCount`, `nvmlGetBlacklistDeviceInfoByIndex`
- ABI/versioning guards:
  - `DECLDIR` on all declarations
  - `#if defined(__NVML_API_VERSION_INTERNAL)` block `#undef`s selected symbols
  - C++ interop closeout via `extern "C"` guards

### Dependencies
- Relies on many NVML core typedefs/constants defined earlier in header (not in this chunk): `nvmlReturn_t`, `nvmlDevice_t`, `nvmlPciInfo_t`, `nvmlEnableState_t`, buffer-size macros, etc.
- Runtime dependency is NVIDIA driver + NVML shared library.
- Many APIs are platform/feature-gated in comments (Linux-only, Kepler/Maxwell/Pascal+).

### Integration role
- Acts as the contract layer that MangoHud (or any NVML consumer) compiles against for GPU queries/control.
- This portion is mainly for virtualization/enterprise paths; typical desktop telemetry uses only a subset, but the header exposes full surface for compatibility.

### Risks
- High misuse risk from two-step buffer APIs (`*_Count` + `NVML_ERROR_INSUFFICIENT_SIZE` retry).
- Handle/index invalidation after drain/remove/discover operations can break long-running processes if not re-enumerated.
- Privilege and mode requirements (admin, persistence off, no running VMs) can cause frequent `NO_PERMISSION`/`IN_USE`/`NOT_SUPPORTED`.
- API surface is large and hardware/driver dependent; robust per-call error handling is mandatory.
- Doc/comment inconsistencies and typos exist; behavior should be validated against runtime return codes, not prose alone.

### Study notes
- Treat this file as a vendor ABI header; do not “fix” declarations without matching upstream NVML.
- For consumers, prioritize:
  - strict return-code checks per call and per-element (e.g., field-value arrays),
  - defensive buffer sizing loops,
  - re-fetching device handles after topology-changing calls,
  - feature probing before virtualization/accounting paths.
