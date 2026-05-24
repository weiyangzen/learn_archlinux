# Research: sources/gaming/wine/dlls/mfreadwrite/mfreadwrite.spec

Source group: `group-019021-4015346b830a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mfreadwrite/Makefile.in`
- **Purpose:** Build recipe for `mfreadwrite.dll` (Wine Media Foundation read/write layer).
- **Important config:**
  - `MODULE = mfreadwrite.dll`, `IMPORTLIB = mfreadwrite`.
  - `IMPORTS = mfuuid uuid mfplat ole32 kernelbase`; `DELAYIMPORTS = mf`.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` favors native implementation when present.
  - Sources: `mf_classes.idl`, `reader.c`, `writer.c`.
- **Dependencies:** Core MF platform/types (`mfplat`, `mfuuid`), COM (`ole32`), base runtime.
- **Integration role:** Declares exported/read-write DLL composition used by MF client APIs.
- **Risks/study notes:** Delay-loading `mf` implies runtime path differences and late-failure behavior if MF runtime pieces are missing.

---

### `sources/gaming/wine/dlls/mfreadwrite/mf_classes.idl`
- **Purpose:** COM class registration metadata for MF read/write factory class.
- **Important symbols/config:**
  - `coclass MFReadWriteClassFactory`.
  - CLSID: `48e2ed0f-98c2-4a37-bed5-166312ddd83f`.
  - `threading(both)` supports apartment and free-threaded use.
  - `#pragma makedep register` ties build-time registration dependency handling.
- **Dependencies:** `IMFReadWriteClassFactory` interface from MF headers/type libs.
- **Integration role:** Enables `DllGetClassObject()` lookup path for MF read/write factory activation.
- **Risks/study notes:** Correct CLSID/interface mapping is critical; any mismatch breaks COM activation.

---

### `sources/gaming/wine/dlls/mfreadwrite/mf_private.h`
- **Purpose:** Internal shared declarations/utilities for reader/writer units.
- **Important symbols/config:**
  - Internal constructors:
    - `create_sink_writer_from_url(...)`
    - `create_sink_writer_from_sink(...)`
  - Shared media type helper: `update_media_type(...)`.
  - `mf_array_reserve(...)`: geometric growth allocator helper with overflow checks.
- **Dependencies:** `mferror.h`, CRT `realloc`, Wine/Windows `SIZE_T` semantics.
- **Integration role:** Connects `reader.c` and `writer.c` internals and avoids duplicated helper logic.
- **Risks/study notes:** `mf_array_reserve()` is safe against size overflow, but callers must keep `capacity/count` invariants consistent.

---

### `sources/gaming/wine/dlls/mfreadwrite/mfreadwrite.spec`
- **Purpose:** Declares DLL exports and calling conventions.
- **Important exports:**
  - COM entry points: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` (private).
  - Public MF APIs: source reader/sink writer creation functions.
- **Dependencies:** Must match implementation signatures in `reader.c`/`writer.c`.
- **Integration role:** ABI contract for consumers loading `mfreadwrite.dll`.
- **Risks/study notes:** Spec/implementation drift causes runtime symbol resolution or stack/callconv failures.

---

### `sources/gaming/wine/dlls/mfreadwrite/reader.c`
- **Purpose:** Implements `IMFSourceReader`/`IMFSourceReaderEx`, source-reader creation APIs, async event flow, stream selection, seeking, flushing, and transform pipeline handling.
- **Important symbols/configuration:**
  - Core structs: `source_reader`, `media_stream`, `transform_entry`, `stream_response`, async command object.
  - Async callbacks: source events, stream events, async command queue (`MFPutWorkItem` + shared work queue).
  - Media type propagation: `update_media_type()` copies common audio/video attributes.
  - Transform handling: MFT enumeration/selection, stream-change handling, drain/flush notifications, optional DXGI/D3D9 device manager integration.
  - COM factory integration: `IMFReadWriteClassFactory`, `IClassFactory`, `DllGetClassObject()`.
- **Dependencies:** MF interfaces (`IMFMediaSource`, `IMFMediaStream`, `IMFTransform`, `IMFSourceResolver`, etc.), COM, Wine list/debug primitives, D3D manager interfaces.
- **Integration role:** Reader-side half of `mfreadwrite.dll`; also hosts class factory logic that can create both source readers and sink writers.
- **Risks:**
  - `source_reader_async_command_Release()` uses `InterlockedIncrement` instead of decrement before zero-check; likely refcount bug/leak/UAF risk.
  - Several `FIXME` paths (`SetNativeMediaType`, add/remove transforms, flush-on-type-change during streaming) indicate feature gaps.
  - Complex lock/event coordination (`CRITICAL_SECTION` + condition variables) is deadlock/race sensitive.
- **Study notes:** Trace state machines first (`SOURCE_STATE_*`, `STREAM_STATE_*`, request/response counters), then follow async op flow (`READ/SEEK/FLUSH/SAMPLE_READY`) to reason about sync vs async behaviors.

---

### `sources/gaming/wine/dlls/mfreadwrite/writer.c`
- **Purpose:** Implements `IMFSinkWriter`/`IMFSinkWriterEx`, sink writer construction from URL/sink, stream management, marker flow, and basic transform setup.
- **Important symbols/configuration:**
  - Core structs: `sink_writer`, per-stream `stream`, `pending_item`, marker context object.
  - Stream setup: `AddStream`, `SetInputMediaType`, optional converter/encoder creation via `MFTEnumEx`.
  - Runtime flow: `BeginWriting`, `WriteSample`, `Flush`, marker/tick/end-of-segment queueing, async stream-sink event callback.
  - Sink creation: URL/container-to-factory mapping (`.mp4/.mp3/.wav/.avi` -> sink class factory CLSIDs).
- **Dependencies:** MF sink interfaces (`IMFMediaSink`, `IMFStreamSink`, `IMFSinkClassFactory`, transforms), `pathcch` for extension parsing, shared `update_media_type()` + `mf_array_reserve()`.
- **Integration role:** Writer-side half of `mfreadwrite.dll`; invoked directly by exported `MFCreateSinkWriterFrom*` APIs and class factory paths in `reader.c`.
- **Risks:**
  - `sink_writer_Finalize()` is `E_NOTIMPL` (major functional gap).
  - `sink_writer_encode_sample()` has `FIXME` and does not actually run encoder output pipeline.
  - Possible stats double-counting path: `WriteSample()` updates counters, then `sink_writer_write_sample()` updates again.
  - In `NotifyEndOfSegment` all-streams branch, loop calls `sink_writer_notify_end_of_segment(writer, index)` instead of per-iteration `i`; likely logic bug.
- **Study notes:** Current writer is partial; verify against Windows behavior around finalize, encoding, and marker ordering before relying on it for production transcoding behavior.

