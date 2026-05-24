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
