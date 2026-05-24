## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvEncodeAPI.h` (chunk `00002/00002`)

**Purpose**
- This chunk defines the late-stage NVENC API surface for resource teardown/reconfiguration, motion-estimation-only workflow, error retrieval, and dynamic dispatch wiring.
- It is the ABI contract layer: function prototypes, function-pointer typedefs, and the master function table (`NV_ENCODE_API_FUNCTION_LIST`) used by clients after `NvEncodeAPICreateInstance`.

**Important symbols / configuration**
- Direct API calls declared:
  - `NvEncUnregisterResource`
  - `NvEncReconfigureEncoder`
  - `NvEncCreateMVBuffer` / `NvEncDestroyMVBuffer`
  - `NvEncRunMotionEstimationOnly`
  - `NvEncodeAPIGetMaxSupportedVersion`
  - `NvEncGetLastErrorString`
  - `NvEncodeAPICreateInstance`
- Dynamic dispatch typedefs (`PNVENC...`) mirror nearly the whole encode lifecycle and are embedded into `NV_ENCODE_API_FUNCTION_LIST`.
- `NV_ENCODE_API_FUNCTION_LIST`:
  - Must set `version` to `NV_ENCODE_API_FUNCTION_LIST_VER`.
  - `reserved` must be `0`.
  - `reserved2[277]` must be `NULL`.
- Version macro:
  - `#define NV_ENCODE_API_FUNCTION_LIST_VER NVENCAPI_STRUCT_VERSION(2)`.

**Dependencies**
- Relies on earlier declarations/types in the same header (e.g., `NVENCSTATUS`, `NV_ENC_*` structs, `GUID`, `NVENCAPI` calling convention, version macros).
- Runtime dependency on NVIDIA driver implementation that fills the function table and enforces reported max supported API version.

**Integration role**
- Core bridge used by wrappers (like GStreamer nvcodec integration) to:
  - Create API instance (`NvEncodeAPICreateInstance`),
  - Resolve function pointers,
  - Drive encode session lifecycle and optional ME-only path.
- Enables runtime compatibility checks via `NvEncodeAPIGetMaxSupportedVersion` before using newer struct/function versions.

**Risks / gotchas**
- Strict lifecycle requirements: registered resources and MV buffers must be explicitly destroyed/unregistered before encoder teardown.
- Reconfigure limits are explicit: GOP/sync-async/max dimensions/PTD mode changes are not generally supported; misuse likely yields `NV_ENC_ERR_UNSUPPORTED_PARAM`/generic failures.
- ABI/version fragility: incorrect `version`/reserved fields or mismatched header-vs-driver support can fail at init.
- ME-only path depends on locking output via `NvEncLockBitstream`; missing lock/unlock discipline risks invalid reads or leaks.
- Many APIs return broad error sets; robust caller-side mapping/logging is necessary (`NvEncGetLastErrorString` helps diagnostics).

**Study notes**
- Treat this section as the contract for runtime-loaded NVENC symbols rather than implementation.
- For client code review, focus on:
  - Struct version initialization,
  - Reserved field zeroing/nulling,
  - Resource/memory teardown ordering,
  - Error handling branches for unsupported reconfigure operations,
  - Driver-version guard paths before feature use.
