# Research: sources/gaming/wine/dlls/mfplat/main.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mfplat/main.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mfplat/main.c/chunk-e00a9bf3cfe3-00001-of-00002_research.md` |
| 2 | 262144-293474 | `Docs/researches/chunks/sources/gaming/wine/dlls/mfplat/main.c/chunk-e00a9bf3cfe3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e00a9bf3cfe3-00001-of-00002`

## `sources/gaming/wine/dlls/mfplat/main.c` (CHUNK 1/2)  

### Purpose
Implements a large core of Wine’s `mfplat` DLL: Media Foundation object model plumbing, transform registration/enumeration, attribute storage/serialization, byte stream abstractions, source resolution, media events/event queues, collections, heap helpers, and system clock/time source primitives.

### Important symbols and configuration
- Global registries and locks:
  - `local_scheme_handlers`, `local_bytestream_handlers`, `local_handlers_section`
  - `local_mfts`, `local_mfts_section`
- MFT registry paths:
  - `transform_keyW = "MediaFoundation\\Transforms"`
  - `categories_keyW = "MediaFoundation\\Transforms\\Categories"`
- Transform activation:
  - `struct transform_activate`, `MFCreateTransformActivate()`
  - Lazy activation in `transform_activate_ActivateObject()` from `IClassFactory` or `MFT_TRANSFORM_CLSID_Attribute`
- MFT APIs:
  - `MFTRegister`, `MFTUnregister`, `MFTEnum`, `MFTEnumEx`, `MFTEnum2`, `MFTGetInfo`
  - Local-only APIs: `MFTRegisterLocal`, `MFTRegisterLocalByCLSID`, `MFTUnregisterLocal`, `MFTUnregisterLocalByCLSID`
- Attributes engine:
  - `struct attributes` + full `IMFAttributes` vtbl-backed implementation
  - Blob serialization format: `ATTRIBUTES_STORE_MAGIC` (`'IMFA'`)
  - `MFGetAttributesAsBlobSize`, `MFGetAttributesAsBlob`, `MFInitAttributesFromBlob`
- Byte stream stack:
  - `MFCreateMFByteStreamOnStream`, `MFCreateFile`, `MFCreateTempFile`, `MFCreateMFByteStreamWrapper`
  - `struct bytestream` with sync + RTWQ async read/write (`BeginRead/EndRead`, `BeginWrite/EndWrite`)
  - File stream adds `MF_BYTESTREAM_ORIGIN_NAME`, optional `MF_BYTESTREAM_LAST_MODIFIED_TIME`
- Source resolver:
  - `MFCreateSourceResolver`
  - URL/stream handler lookup from local handler lists + registry + GStreamer fallback CLSID
  - Scheme parsing/normalization (`resolver_find_scheme`, `resolver_normalise_url`)
- Event system:
  - `MFCreateMediaEvent`, `MFCreateEventQueue`
  - `IMFMediaEventQueue` with condition-variable blocking and async subscriber model
- Clock/time:
  - `MFGetSystemTime`, `MFCreateSystemTimeSource`, internal `system_clock`
  - Clock state transitions in `system_time_source_change_state()`
- Startup/shutdown:
  - `MFStartup`, `MFShutdown` call `RtwqStartup/RtwqShutdown`

### Dependencies
- COM and Media Foundation interfaces (`IMF*`, `IClassFactory`, `IPropertyStore`, `IMFSchemeHandler`, etc.)
- Win32 APIs:
  - Registry (`Reg*`) for MFT and handler discovery
  - File I/O (`CreateFileW`, `ReadFile`, `WriteFile`, `SetFilePointerEx`, `GetFileTime`)
  - Timing (`QueryPerformanceCounter/Frequency`)
  - Sync primitives (`CRITICAL_SECTION`, `CONDITION_VARIABLE`)
- RT Work Queue (`rtworkq.h`) for async callback dispatch/results
- Crypto/path helpers (`BCryptGenRandom`, `PathCchAppend`)
- Wine internals (`wine/list.h`, debug channels, helper macros)
- Optional GStreamer byte-stream handler via fixed CLSID fallback

### Integration role
- Serves as foundational compatibility layer for MF consumers in Wine.
- Bridges registry/local plugin models into runtime activation objects.
- Provides reusable container primitives (`IMFAttributes`, `IMFCollection`, event queue) used broadly across MF components.
- Wraps raw `IStream`/files into MF byte-stream semantics expected by source readers and handlers.
- Implements source resolution path that routes URL/stream inputs to scheme or bytestream handlers.

### Risks and limitations visible in this chunk
- Several `FIXME`/`E_NOTIMPL` paths:
  - `MFTEnum2` ignores `attributes`
  - `MFPluginControl` methods mostly unimplemented
  - file bytestream `SetLength`/`Flush`/`Close` not implemented
  - `IMFGetService::GetService` for file bytestream not implemented
  - `MFCreateMFByteStreamOnStreamEx` stub
- Resolver sync APIs block on `WaitForSingleObject(INFINITE)`; potential indefinite wait if callback path misbehaves.
- Plugin sort/filter behavior is incomplete because plugin-control preferred/disabled queries are stubs.
- Async bytestream callback code should be audited carefully:
  - `bytestream_write_callback_Invoke()` uses `impl_from_read_callback_IRtwqAsyncCallback()` (looks suspicious and easy to break if callback field offsets differ).
- Heavy reliance on registry shape and handler registration correctness; malformed entries degrade behavior.
- Chunk ends mid-function (`async_create_file_callback_Release`), so async file creation flow is incomplete in this partial view.

### Study notes for next chunk
- Continue from `async_create_file_*` to confirm async file creation lifecycle and result map cleanup.
- Verify whether suspicious callback/container conversions are corrected later.
- Check for teardown paths for local handler/MFT globals and any DLL process attach/detach initialization.

### Chunk 2: `chunk-e00a9bf3cfe3-00002-of-00002`

### `sources/gaming/wine/dlls/mfplat/main.c` (chunk `00002/00002`)

**Purpose**
Implements a mixed set of Media Foundation platform helpers in Wine: async file creation completion path, local handler registration, an in-memory `IPropertyStore`, DXGI device manager (`IMFDXGIDeviceManager`), 128-bit math for `MFllMulDiv`, URL-to-path conversion, and a few stubs.

**Important symbols / configuration**
- Async file flow:
  - `MFBeginCreateFile`, `MFEndCreateFile`, `MFCancelCreateFile`
  - `async_create_file_callback_Invoke()`, `async_create_file_pull_result()`
  - Uses a global result list protected by `async_create_file_cs`.
- Local handler registration:
  - `MFRegisterLocalSchemeHandler()`
  - `MFRegisterLocalByteStreamHandler()`
  - Stores handler entries in process-local lists guarded by `local_handlers_section`.
- Property store:
  - `struct property_store`, `CreatePropertyStore()`
  - COM vtbl: `QueryInterface/AddRef/Release/GetCount/GetAt/GetValue/SetValue/Commit`
  - Dynamic key/value array via `mf_array_reserve`.
- DXGI manager:
  - `struct dxgi_device_manager`, `MFCreateDXGIDeviceManager()`
  - Global shared manager APIs: `MFLockDXGIDeviceManager()`, `MFUnlockDXGIDeviceManager()`
  - Handle state flags: `DXGI_DEVICE_HANDLE_FLAG_OPEN/INVALID/LOCKED`
  - Locking via `CRITICAL_SECTION` + `CONDITION_VARIABLE`, thread ownership via `locking_tid`.
- Math / utility:
  - `llmult128()`, `lldiv128()`, `MFllMulDiv()`
  - `MFCreatePathFromURL()` wraps `PathCreateFromUrlW`.
- Stubs:
  - `MFSerializeAttributesToStream()`, `MFDeserializeAttributesFromStream()` return `E_NOTIMPL`.

**Dependencies**
- COM-style interfaces and MF/RTWQ types (`IRtwqAsyncResult`, `IMFByteStream`, `IMFDXGIDeviceManager`, `IPropertyStore`).
- Win32 synchronization (`CriticalSection`, `ConditionVariable`, `Interlocked*`).
- Direct3D interface probing (`ID3D11Device`/`ID3D12Device`).
- Shell path conversion (`PathCreateFromUrlW`), memory allocators (`malloc/free`, `CoTaskMemAlloc`), `PropVariantCopy`.

**Integration role**
- Bridges app-facing MF APIs to Wine-internal async/callback machinery and global registries.
- Provides device-sharing and lock semantics needed by MF components using DXGI-backed decode/render paths.
- Supplies utility behavior (`MFllMulDiv`, URL path conversion) used broadly by higher MF layers.

**Risks / edge cases observed**
- `dxgi_device_manager_OpenDeviceHandle()` appears to append a new handle even after reusing a free one (possible logic bug / handle growth).
- `property_store_SetValue()` overwrites existing `PROPVARIANT` via `PropVariantCopy` without an explicit clear of old value (possible leak semantics).
- `property_store_GetAt()` does not validate `key` pointer before write.
- Async create-file result tracking is list-based; if producer/consumer mismatch occurs, pull returns `MF_E_UNEXPECTED`.
- `MFllMulDiv()` has subtle signed/unsigned overflow paths; worth boundary testing around negative `denom`, `I64_MAX`, `I64_MIN`.

**Study notes**
- This chunk is concurrency-heavy; follow lock boundaries and wake-up points (`WakeAllConditionVariable`) first.
- COM lifetime ownership is critical: many paths transfer/store refs explicitly; verify AddRef/Release symmetry when tracing bugs.
- Because this is chunked mid-file, related struct/list initializers and cleanup routines likely live in chunk `00001/00002`.
