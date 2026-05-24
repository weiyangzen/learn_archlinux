# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvEncodeAPI.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvEncodeAPI.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvEncodeAPI.h/chunk-287f57e71ad2-00001-of-00002_research.md` |
| 2 | 262144-282466 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvEncodeAPI.h/chunk-287f57e71ad2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-287f57e71ad2-00001-of-00002`

## Chunk Notes: `nvEncodeAPI.h` (bytes 0–262144, partial)

### Purpose
This header defines the core NVIDIA NVENC C API surface: codec/profile/preset GUIDs, capability enums, status/error codes, configuration structs, per-frame parameter structs, resource mapping/locking structs, and function prototypes for session lifecycle and encoding operations.  
It is an ABI contract file, not implementation logic.

### Important symbols and configuration
- Versioning macros are central and mandatory:
  - `NVENCAPI_MAJOR_VERSION`, `NVENCAPI_MINOR_VERSION`, `NVENCAPI_VERSION`
  - `NVENCAPI_STRUCT_VERSION(ver)`
  - Per-struct `*_VER` macros (for example `NV_ENC_INITIALIZE_PARAMS_VER`, `NV_ENC_PIC_PARAMS_VER`).
- Codec/profile/preset IDs are `GUID` constants:
  - Codecs: H.264/HEVC/AV1 (`NV_ENC_CODEC_*_GUID`)
  - Profiles: `NV_ENC_H264_PROFILE_*`, `NV_ENC_HEVC_PROFILE_*`, `NV_ENC_AV1_PROFILE_MAIN_GUID`
  - Presets include deprecated legacy presets plus current `P1..P7`.
- Cross-cutting config structures:
  - Session/init: `NV_ENC_OPEN_ENCODE_SESSION_EX_PARAMS`, `NV_ENC_INITIALIZE_PARAMS`, `NV_ENC_CONFIG`, `NV_ENC_RECONFIGURE_PARAMS`
  - Rate control: `NV_ENC_RC_PARAMS` with lookahead/AQ/temporal AQ/QP map/multi-pass flags
  - Per-codec config: `NV_ENC_CONFIG_H264`, `NV_ENC_CONFIG_HEVC`, `NV_ENC_CONFIG_AV1`
  - Per-picture params: `NV_ENC_PIC_PARAMS` + codec-specific unions
- Capability negotiation:
  - `NV_ENC_CAPS`, `NV_ENC_CAPS_PARAM`, `NvEncGetEncodeCaps`
- Resource + I/O flow:
  - Register/map/unmap (`NV_ENC_REGISTER_RESOURCE`, `NV_ENC_MAP_INPUT_RESOURCE`)
  - Submit/lock/unlock (`NvEncEncodePicture`, `NvEncLockBitstream`, `NvEncUnlockBitstream`)
- Error handling:
  - `NVENCSTATUS` includes recoverable states like `NV_ENC_ERR_NEED_MORE_INPUT`, `NV_ENC_ERR_LOCK_BUSY`.

### Dependencies
- Standard types: `<stdlib.h>`, `<stdint.h>` (or MSVC typedef fallback).
- Platform conditionals:
  - Windows: `windows.h`, `RECT`, `__stdcall`
  - Non-Windows: custom `GUID` and `NVENC_RECT` definitions.
- GPU/API ecosystem references in types/comments:
  - CUDA (`NV_ENC_CUSTREAM_PTR`, CUDA resource types)
  - DirectX/D3D12 fence/resource structs
  - OpenGL texture resource registration.

### Integration role
Given path `gst-plugins-bad/sys/nvcodec/`, this header serves as the vendor API contract for the GStreamer NVENC backend’s type compatibility and call signatures.  
It governs capability discovery, encoder initialization policy, per-frame submission semantics, and memory/resource interoperability.

### Risks and sharp edges
- Struct-version mismatch is fatal (`NV_ENC_ERR_INVALID_VERSION`); every struct must be zero-initialized and `version` set correctly.
- Many reserved fields/bitfields must be zero/NULL; violating this can cause undefined failures.
- API contains many deprecated modes/presets; mixing old enums with new tuning/preset model can cause regressions.
- Async/sync ordering constraints are strict; mishandling `NEED_MORE_INPUT` or lock order can deadlock/pipeline-stall.
- Feature incompatibilities are explicit but easy to misconfigure (for example weighted prediction vs certain B-frame/preset combinations).
- Platform behavior differences matter (for example async not supported on Linux per comments, D3D12 synchronization exceptions).

### Study notes
- Treat this as an ABI spec: first read versioning + lifecycle (`OpenSessionEx` → `Initialize` → buffer/resource setup → encode/lock → teardown).
- Then map capability gates (`NV_ENC_CAPS_*`) to each advanced feature before enabling it.
- Track codec-specific divergence in `NV_ENC_CONFIG_*` and `NV_ENC_PIC_PARAMS_*`; AV1 paths differ notably (tiles, film grain, OBU payloads).
- This chunk is partial and ends mid-prototype (`NvEncRegisterResource` declaration is truncated), so remaining functions/typedefs may appear in the next chunk.

### Chunk 2: `chunk-287f57e71ad2-00002-of-00002`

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
