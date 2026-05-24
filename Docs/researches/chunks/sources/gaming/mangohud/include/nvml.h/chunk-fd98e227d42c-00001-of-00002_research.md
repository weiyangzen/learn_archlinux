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
