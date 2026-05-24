# Research: sources/gaming/dxvk-nvapi/inc/nvml/nvml.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/dxvk-nvapi/inc/nvml/nvml.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/dxvk-nvapi/inc/nvml/nvml.h/chunk-4ca5dff11c47-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/dxvk-nvapi/inc/nvml/nvml.h/chunk-4ca5dff11c47-00002-of-00003_research.md` |
| 3 | 524288-775153 | `Docs/researches/chunks/sources/gaming/dxvk-nvapi/inc/nvml/nvml.h/chunk-4ca5dff11c47-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4ca5dff11c47-00001-of-00003`

### `sources/gaming/dxvk-nvapi/inc/nvml/nvml.h` (CHUNK `chunk-4ca5dff11c47-00001-of-00003`)
Partial view of a large vendor header (ends mid-API docs), defining NVML types/constants/enums and many function prototypes.

**Purpose**
- Declares the C ABI for NVIDIA Management Library (NVML): GPU discovery, telemetry, topology, ECC/error reporting, NVLink/C2C/fabric, vGPU/MIG, events, affinity, and control surfaces.
- Serves as the contract layer between client code and NVIDIA’s runtime NVML shared library.

**Important symbols/configuration**
- `NVML_API_VERSION 13`, `NVML_API_VERSION_STR`.
- Auto-remap macros (unless `NVML_NO_UNVERSIONED_FUNC_DEFS`) map legacy names to newest ABI variants, e.g. `nvmlInit -> nvmlInit_v2`.
- `NVML_STRUCT_VERSION(data, ver)` packs `sizeof(struct)` + version into `.version` fields for versioned structs.
- Platform/export macros: `DECLDIR`, `DEPRECATED(ver)`, Windows import/export handling, `NVML_MCDM_SUPPORT`.
- Core opaque handles: `nvmlDevice_t`, `nvmlGpuInstance_t`, `nvmlUnit_t`, `nvmlEventSet_t`, `nvmlSystemEventSet_t`.
- High-volume identifiers and schemas:
  - Error/status enums: `nvmlReturn_t`, `nvmlEnableState_t`.
  - Data structs: PCI/memory/process/utilization/ECC/clock/fan/power/UUID/platform/fabric/confidential-computing/vGPU.
  - Field telemetry IDs: `NVML_FI_*` block up to `NVML_FI_MAX 296`.
  - Event masks: `nvmlEventType*`, system event structs.
- Initialization/system/device entry points are declared early (`nvmlInit_v2`, `nvmlShutdown`, system queries, device handle lookup/query APIs).

**Dependencies**
- Compile-time: C/C++ toolchain, platform preprocessor symbols (`_WIN32`, etc.).
- Runtime: NVIDIA driver + NVML shared library (`libnvidia-ml.so` / `nvml.dll`).
- No direct third-party includes shown in this chunk; this is primarily ABI declaration content.

**Integration role**
- In `dxvk-nvapi`, this header likely provides source-level compatibility with official NVML ABI for dynamic loading and GPU management/telemetry interop.
- Versioned structs + function aliasing help one codebase target multiple NVML driver generations.

**Risks**
- ABI/version mismatch: incorrect `.version` initialization can trigger `NVML_ERROR_ARGUMENT_VERSION_MISMATCH`.
- Deprecated/aliased symbols can hide behavior changes between `_v1/_v2/_v3`.
- Many APIs are OS- or architecture-scoped (Linux-only, Windows model differences, MIG/vGPU capability gating).
- Buffer-size and caller-owned array contracts are strict; misuse leads to truncation or `NVML_ERROR_INSUFFICIENT_SIZE`.
- Field ID space includes deprecated/architecture-specific counters; wrong `fieldId/scopeId` pairing can yield misleading telemetry.

**Study notes**
- Always initialize versioned structs with `nvml<Struct>_vN` macros before calls.
- Check return codes on every API call; for field polling also check `nvmlFieldValue_t.nvmlReturn`.
- Follow two-pass patterns for arrays (`count=0` probe, allocate, refill).
- Respect sentinel values (`NVML_VALUE_NOT_AVAILABLE`, `0xFFFFFFFF` IDs in MIG-related structs).
- This chunk is only part 1/3; later chunks likely continue device APIs and additional subsystems.

### Chunk 2: `chunk-4ca5dff11c47-00002-of-00003`

## CHUNK Research Notes: `sources/gaming/dxvk-nvapi/inc/nvml/nvml.h` (bytes `262144-524288`)

### Purpose
This chunk is a large mid/late section of NVML’s public C API declarations, mostly `nvmlDevice*`, `nvmlSystem*`, `nvmlUnit*`, and `nvmlEvent*` function prototypes plus related structs/macros/enums. It defines query and control surfaces for GPU telemetry, policy control, process/accounting introspection, NVLink, confidential computing, and event handling.

### Important symbols and configuration
- `DEPRECATED(13.0)` appears frequently, signaling migration pressure (many APIs marked for CUDA 14.0 removal).
- Versioned structs/macros pattern is central:
  - `NVML_STRUCT_VERSION(...)`
  - Examples: `nvmlTemperature_v1_t`, `nvmlNvLinkInfo_v2_t`, `nvmlNvlinkSupportedBwModes_v1_t`.
- Feature/arch/platform gating is explicit in doc comments:
  - Arch gates: Fermi/Kepler/Maxwell/Pascal/Volta/Ampere/Hopper/Blackwell.
  - OS gates: Linux-only or Windows-only paths.
  - Mode gates: MIG/vGPU restrictions, TCC/WDDM/MCDM constraints.
- Control/query group boundaries are visible:
  - `nvmlDeviceQueries`, `nvmlDeviceCommands`, `nvmlAccountingStats`, `NvLink`, `nvmlEvents`, `nvmlZPI Drain states`.
- Notable constants/macros:
  - NVLink BER decode helpers: `NVML_NVLINK_ERROR_COUNTER_BER_GET`.
  - NVLink state/version constants and bandwidth mode structs.
  - `nvmlClockLimitId_t` symbolic clock limits (`TDP`, `UNLIMITED`).

### Dependencies
- Heavy dependency on NVML core types declared elsewhere in the header:
  - Handles (`nvmlDevice_t`, `nvmlUnit_t`, `nvmlEventSet_t`)
  - Enums (`nvmlEnableState_t`, `nvmlClockType_t`, `nvmlPstates_t`, etc.)
  - Structs (`nvmlMemory_t`, `nvmlProcessInfo_t`, `nvmlNvLinkInfo_t`, etc.)
- Runtime dependency is NVIDIA driver/NVML implementation; this header is ABI contract only.
- Many APIs require privileged execution (`root/admin`) and specific driver/runtime state.

### Integration role
- In a `dxvk-nvapi` context, this header chunk provides callable NVML ABI declarations that a compatibility/bridge layer can bind to and expose upstream.
- It is the source-of-truth for:
  - Function signatures
  - Buffer-sizing/query conventions
  - Error code expectations
  - Versioned-struct calling protocol

### Risks and sharp edges
- Deprecation churn risk: apps using deprecated APIs may break with newer CUDA/NVML.
- Versioned-struct mismatch risk: wrong `.version` yields `NVML_ERROR_ARGUMENT_VERSION_MISMATCH`.
- Privilege/state-sensitive side effects:
  - Persistence/compute/ECC/clock/fan/power setters may fail without permissions.
  - Some changes require reboot; others are non-persistent across reboot/driver reload.
- Handle invalidation risk is explicitly documented for certain operations (e.g., persistence/drain/remove paths).
- MIG/vGPU behavior divergence can silently change semantics or return `NOT_SUPPORTED`.
- Two-call buffer protocols (`*_Get...(...count..., ...array...)`) are easy to misuse.
- Telemetry semantics vary by architecture (e.g., power averaging vs instantaneous).

### Study notes
- This chunk is API-dense but highly regular: most functions follow the same NVML return/error contract.
- Practical mental model:
  - Query APIs: PCIe/clocks/temps/fans/power/memory/utilization/processes/NVLink/events.
  - Command APIs: mode toggles, limits, clocks, fan policy/speed, API restrictions, drain/remove.
  - Infra APIs: accounting buffers, event sets, versioned wrappers for forward compatibility.
- Chunk ends mid-doc in drain-state/removal/redetection area, so discovery/re-attach APIs are only partially visible here.

### Chunk 3: `chunk-4ca5dff11c47-00003-of-00003`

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
