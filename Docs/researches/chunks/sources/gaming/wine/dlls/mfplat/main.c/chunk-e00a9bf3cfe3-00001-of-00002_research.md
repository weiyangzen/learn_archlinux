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

