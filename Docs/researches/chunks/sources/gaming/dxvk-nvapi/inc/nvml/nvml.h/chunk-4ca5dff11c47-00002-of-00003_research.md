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
