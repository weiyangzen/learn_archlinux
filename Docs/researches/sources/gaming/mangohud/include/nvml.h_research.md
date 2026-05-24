# Research: sources/gaming/mangohud/include/nvml.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/mangohud/include/nvml.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/mangohud/include/nvml.h/chunk-fd98e227d42c-00001-of-00002_research.md` |
| 2 | 262144-342883 | `Docs/researches/chunks/sources/gaming/mangohud/include/nvml.h/chunk-fd98e227d42c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fd98e227d42c-00001-of-00002`

## `sources/gaming/mangohud/include/nvml.h` (chunk `00001/00002`)

### Purpose
This is a vendored NVML C header defining the management/telemetry API surface for NVIDIA GPUs. It provides types, constants, enums, and function prototypes used to monitor and control GPU state (utilization, clocks, power, thermals, ECC, topology, NVLink, process accounting, events, etc.).

### Important symbols and configuration
- `NVML_API_VERSION` / `NVML_API_VERSION_STR` and symbol remaps like `#define nvmlInit nvmlInit_v2` enforce newer ABI entrypoints.
- `DECLDIR` controls Windows DLL import/export; empty on non-Windows.
- Opaque handles: `nvmlDevice_t`, `nvmlUnit_t`, `nvmlEventSet_t`.
- Core status/error contract: `nvmlReturn_t` (`NVML_SUCCESS`, `NVML_ERROR_*`, including permission, unsupported, GPU lost, version mismatch).
- Init behavior flags: `NVML_INIT_FLAG_NO_GPUS`, `NVML_INIT_FLAG_NO_ATTACH`.
- Stable field IDs (`NVML_FI_DEV_*`) for batched/field-based telemetry via `nvmlFieldValue_t`.
- Key telemetry structs: `nvmlUtilization_t`, `nvmlMemory_t`, `nvmlBAR1Memory_t`, `nvmlSample_t`, `nvmlViolationTime_t`, process/vGPU/encoder/FBC structs.
- Control/state enums include compute mode, ECC modes/types, clocks/P-states, power policy, throttling reasons, virtualization mode, topology, NVLink capabilities/counters.
- Many APIs document fixed buffer sizes (`NVML_DEVICE_UUID_BUFFER_SIZE`, etc.) and “query size then allocate” patterns (`*_Get*Processes`, sessions, retired pages).

### Dependencies
- Requires NVIDIA driver + NVML shared library (`libnvidia-ml` / NVML DLL).
- Some APIs depend on CUDA shared library discovery (`nvmlSystemGetCudaDriverVersion_v2`).
- Platform gates are explicit: many calls are Linux-only or Windows-only; some require specific GPU architecture generations.
- Admin/root is required for most mutating APIs (clock/power/compute/ECC/driver model/restrictions).

### Integration role
In MangoHud context, this header is the contract for NVIDIA backend collection/control code:
- Read-only HUD metrics likely use device query APIs (utilization, clocks, temperature, power, memory, PCIe, processes).
- Event/NVLink/accounting APIs enable richer diagnostics if implemented.
- Versioned remaps help keep source compatible with newer NVML without changing call sites.

### Risks and sharp edges
- ABI/version drift risk: remapped `_v2/_v3` symbols must match runtime NVML capabilities.
- Platform/permission variability: many APIs can return `NVML_ERROR_NOT_SUPPORTED` or `NVML_ERROR_NO_PERMISSION`.
- Runtime instability paths are first-class (`NVML_ERROR_GPU_IS_LOST`, IRQ issues, reset required).
- Deprecated APIs remain present; easy to call legacy interfaces with weaker semantics.
- Event-set operations have a thread-safety caveat even though NVML is generally thread-safe.
- Units differ across APIs (mW, mJ, MHz, microseconds, nanoseconds); easy to mislabel HUD output.
- Some handles may become invalid after state changes (documented for persistence mode on certain devices).

### Study notes
- Treat this as an ABI specification: follow documented init/shutdown and per-call error checks strictly.
- Prefer UUID/PCI bus ID over index for stable device identity.
- Implement robust fallback paths for unsupported features and insufficient-size retry loops.
- This chunk ends mid-event API section (`nvmlEventSetWait` docs/prototype incomplete here); remaining file likely contains additional APIs and closing declarations.

### Chunk 2: `chunk-fd98e227d42c-00002-of-00002`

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
