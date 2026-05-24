# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h/chunk-02be31da05e1-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h/chunk-02be31da05e1-00002-of-00003_research.md` |
| 3 | 524288-762566 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h/chunk-02be31da05e1-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-02be31da05e1-00001-of-00003`

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h` (CHUNK `chunk-02be31da05e1-00001-of-00003`)

### Purpose
Auto-generated Windows COM header from Blackmagic DeckLink IDL (SDK 12.2.2) used by GStreamer’s DeckLink backend to bind against DeckLink driver APIs. This chunk defines core media enums/IDs plus many COM interfaces for device discovery, capture/playback, deck control, and streaming encode paths.

### Important symbols and configuration
- **Generated/ABI context**
  - MIDL-generated (`Oicf`, Win64), includes `rpc.h`, `rpcndr.h`, `unknwn.h`.
  - Uses COM `IUnknown` inheritance and vtable/C++ dual forms.
  - `DECLSPEC_XFGVIRT` macro guards CFG-XFG virtual dispatch annotations.
- **Core scalar types**
  - `BMDTimeValue`, `BMDTimeScale`, `BMDTimecodeBCD`, flag typedefs (`unsigned int` bitmasks).
- **Major enum families**
  - Video/audio connectivity: `BMDVideoConnection`, `BMDAudioConnection`.
  - Format/mode taxonomy: `BMDDisplayMode`, `BMDFieldDominance`, `BMDPixelFormat`, `BMDDisplayModeFlags`.
  - Runtime/capture/playback flags: `BMDFrameFlags`, `BMDVideoInputFlags`, `BMDDetectedVideoInputFormatFlags`, `BMDVideoOutputFlags`, `BMDSupportedVideoModeFlags`.
  - Device config and capabilities: `BMDDeckLinkConfigurationID`, `BMDDeckLinkEncoderConfigurationID`, `BMDDeckLinkAttributeID`, `BMDDeckLinkStatusID`.
  - Deck control: `BMDDeckControlMode/Event/Error/...`.
  - Streaming encode metadata: `BMDStreamingEncodingModePropertyID`, H.264 profile/level enums.
  - Back-compat versioned enums/interfaces (`*_v10_11`, `*_v11_5`, etc.).
- **Key COM interfaces visible in this chunk**
  - Discovery/info: `IDeckLinkIterator`, `IDeckLink`, `IDeckLinkAPIInformation`, `IBMDStreamingDiscovery`.
  - Video modes/timecode: `IDeckLinkDisplayMode`, `IDeckLinkDisplayModeIterator`, `IDeckLinkTimecode`.
  - I/O core: `IDeckLinkInput`, `IDeckLinkOutput`, `IDeckLinkMemoryAllocator`.
  - Config: `IDeckLinkConfiguration`, `IDeckLinkEncoderConfiguration`, `IDeckLinkHDMIInputEDID`.
  - Callbacks: `IDeckLinkInputCallback`, `IDeckLinkVideoOutputCallback`, `IDeckLinkAudioOutputCallback`, encoder/streaming callbacks.
  - Deck/VTR control: `IDeckLinkDeckControl`, `IDeckLinkDeckControlStatusCallback`.
  - Streaming packets/parsing: `IBMDStreamingH264NALPacket`, `IBMDStreamingAudioPacket`, `IBMDStreamingMPEG2TSPacket`, `IBMDStreamingH264NALParser`.
  - CLSIDs exposed for COM class creation (e.g., `CBMDStreamingDiscovery`, `CBMDStreamingH264NALParser`).

### Dependencies
- Windows COM/RPC toolchain and headers (`IUnknown`, `BSTR`, `HRESULT`, `REFIID`).
- Blackmagic Desktop Video runtime implementing these interfaces.
- Callers must use COM lifetime semantics (`AddRef/Release`) and HRESULT error handling.

### Integration role (in GStreamer DeckLink plugin)
- Provides the ABI contract used by Windows-specific DeckLink source/sink code.
- Enables device enumeration, mode negotiation, stream start/stop, frame/audio buffer handoff, scheduling, and optional hardware encode streaming.
- Supplies the enum IDs used for capability queries and runtime configuration writes.

### Risks and sharp edges
- **Generated vendor header drift:** SDK updates can add/remove IDs or alter behavior; plugin code must match runtime SDK expectations.
- **Versioned interface overlap:** many legacy `*_vX_Y` symbols increase risk of querying wrong IID or mis-branching compatibility logic.
- **Bitmask/int ID fragility:** numerous FourCC-like constants; wrong enum/ID usage can silently fail with generic HRESULTs.
- **COM memory/lifetime hazards:** leaked references, invalid `BSTR` handling, allocator mismatch.
- **Real-time callback pressure:** input/output callbacks require low-latency handling to avoid dropped/late frames.
- **Chunk limitation:** file is truncated mid-`IDeckLinkVideoFrame`; remaining interfaces/methods are not visible here.

### Study notes
- Build a quick map: `IDeckLink -> QueryInterface(IDeckLinkInput/Output/Configuration/...)`.
- Treat enum groups as subsystems: mode negotiation, config/attributes, status polling, callbacks.
- Track required IID/CLSID usage separately from capability IDs; they are easy to conflate.
- When reviewing plugin code, verify every `Set*`/`Get*` config call uses the correct `BMDDeckLinkConfigurationID` family and expected value type.

### Chunk 2: `chunk-02be31da05e1-00002-of-00003`

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/win/DeckLinkAPI.h` (chunk 2/3)

**Purpose**
- This chunk defines a large middle section of the Blackmagic DeckLink Windows COM API surface: frame objects, ancillary/metadata access, encoder packets, preview helpers, device notifications, profile/status/configuration interfaces, and many version-pinned legacy interfaces.
- It is an ABI contract header (interface declarations only), not implementation.

**Important symbols and configuration**
- Core frame interfaces:
  - `IDeckLinkMutableVideoFrame` extends `IDeckLinkVideoFrame` with mutators (`SetFlags`, `SetTimecode*`, `SetAncillaryData`).
  - `IDeckLinkVideoInputFrame` adds timing (`GetStreamTime`, `GetHardwareReferenceTimestamp`).
  - `IDeckLinkVideoFrame3DExtensions`, `IDeckLinkVideoFrameMetadataExtensions`, `IDeckLinkVideoFrameAncillary`.
- Ancillary packet model:
  - `IDeckLinkAncillaryPacket`, `IDeckLinkAncillaryPacketIterator`, `IDeckLinkVideoFrameAncillaryPackets`.
- Encoder/input packet model:
  - `IDeckLinkEncoderPacket` base + `IDeckLinkEncoderVideoPacket`, `IDeckLinkEncoderAudioPacket`, `IDeckLinkH265NALPacket`, `IDeckLinkAudioInputPacket`.
- Preview/render helpers:
  - `IDeckLinkScreenPreviewCallback`, `IDeckLinkGLScreenPreviewHelper`, `IDeckLinkDX9ScreenPreviewHelper`.
- Device/profile/status/control:
  - `IDeckLinkNotification*`, `IDeckLinkProfile*`, `IDeckLinkStatus`, `IDeckLinkKeyer`, `IDeckLinkVideoConversion`, `IDeckLinkDiscovery`.
- Versioned compatibility interfaces:
  - Families like `IDeckLinkInput_v11_5_1`, `IDeckLinkOutput_v10_11`, `IDeckLinkConfiguration_v10_9`, `..._v10_4`, `..._v10_2`, `..._v11_4`, `..._v9_9`.
- COM construction hooks:
  - `CLSID_CDeckLinkIterator`, `CLSID_CDeckLinkDiscovery`, `CLSID_CDeckLinkVideoConversion`, plus versioned CLSIDs.
- C/C++ dual bindings:
  - `MIDL_INTERFACE` C++ declarations and C vtable structs with `COBJMACROS` method-call macros.

**Dependencies**
- Heavy reliance on COM (`IUnknown`, `REFIID`, `HRESULT`, `BSTR`, `CLSID`, ref-count lifecycle).
- Uses many SDK enums/types defined elsewhere in the same header set: `BMDDisplayMode`, `BMDPixelFormat`, `BMDTimeValue`, `BMDDeckLink*ID`, `BMDAudio*`, `BMDNotifications`, etc.
- Windows-specific types/macros (`BOOL`, `RECT`, `EXTERN_C`, `DECLSPEC_UUID`).

**Integration role**
- Serves as the low-level binary interface layer that GStreamer DeckLink integration must compile against on Windows.
- Enables capture/playback, timing sync, metadata/ANC handling, preview rendering, and hardware discovery/profile management through COM `QueryInterface` to the right interface version.

**Risks**
- ABI/version drift risk: many `*_vX_Y` interfaces with similar names but different signatures; wrong `QueryInterface` target can break functionality silently.
- Ownership/lifetime hazards: `GetBytes`/packet buffer pointers and COM `AddRef`/`Release` misuse can cause leaks or use-after-free.
- Callback/threading complexity: input/output/profile/notification callbacks may arrive asynchronously; race conditions likely if not serialized.
- Legacy interface fallback complexity increases maintenance and test matrix size.
- Chunk is partial and ends mid-definition (`IDeckLinkOutput_v9_9`), so full behavior/contracts are not fully visible here.

**Study notes**
- Build a map by capability: `Frame`, `Input`, `Output`, `Encoder`, `Preview`, `Profile`, `Config`, `Notification`.
- Track per-version signature differences before implementing wrappers.
- Explicitly document for each method whether caller owns returned interface/pointer and required release path.
- Validate which interface versions the plugin actually queries at runtime to reduce accidental ABI mismatches.

### Chunk 3: `chunk-02be31da05e1-00003-of-00003`

## `DeckLinkAPI.h` (chunk `02be31da05e1-00003-of-00003`)

### Purpose
This chunk is the compatibility-heavy tail of the DeckLink COM header: it defines many **versioned interface contracts** for video/audio I/O, deck control, configuration, frame/timecode objects, callbacks, and iterator factories. It supports both C++ pure virtual declarations and C-style vtable/macros.

### Important symbols and configuration surface
- Interface families and versions:
  - `IDeckLinkInput_v9_2`, `IDeckLinkOutput_v7_6/v7_3/v7_1`
  - `IDeckLinkDeckControl_v8_1` and `IDeckLinkDeckControl_v7_9`
  - `IDeckLinkDisplayMode*`, `IDeckLinkVideoFrame*`, `IDeckLinkVideoInputFrame*`, `IDeckLinkMutableVideoFrame_v7_6`
  - `IDeckLinkInputCallback_*`, `IDeckLinkVideoOutputCallback_*`, `IDeckLinkDeckControlStatusCallback_v8_1`
  - `IDeckLinkConfiguration_v7_6`, `IDeckLinkVideoConversion_v7_6`, `IDeckLinkGLScreenPreviewHelper_v7_6`
- C API usability layer:
  - `COBJMACROS` wrappers for every method (`This->lpVtbl->Method(...)`) to call COM interfaces from C.
- COM identity/factory points:
  - `IID_*` and `CLSID_*` declarations.
  - Factory function: `IDeckLinkIterator* CreateDeckLinkIteratorInstance(void);`
- Capability/control knobs exposed through methods:
  - Mode probing (`DoesSupportVideoMode`)
  - Stream lifecycle (`Enable*`, `Disable*`, `StartStreams`, `StopStreams`, `PauseStreams`, `FlushStreams`)
  - Scheduling and clocks (`ScheduleVideoFrame`, `ScheduleAudioSamples`, `GetHardwareReferenceClock`)
  - Device configuration (`SetVideoOutputFormat`, conversion modes, analog flags, audio input format)
  - VTR/deck transport operations (play/stop/jog/shuttle/timecode/export/capture).

### Dependencies
- Strong dependency on Windows COM ABI: `IUnknown`, `HRESULT`, `REFIID`, `BSTR`, `BOOL`, ref-count semantics.
- Strong dependency on DeckLink SDK type system: many `BMD*` enums/flags/time types and cross-referenced interfaces.
- Uses callback interfaces that imply asynchronous invocation from driver/hardware threads.

### Integration role
- Acts as the ABI contract boundary between client code (e.g., capture/output plugin code) and DeckLink driver runtime on Windows.
- Enables runtime negotiation across old/new SDK generations by exposing multiple interface versions in one header.
- Provides the primitives for real-time ingest/playout, clock sync, and external deck control needed by multimedia pipelines.

### Risks and pitfalls
- ABI/version mismatch risk: selecting wrong interface version can silently drop capabilities or fail `QueryInterface`.
- Lifetime risk: manual `AddRef/Release` and callback ownership errors can leak or UAF.
- Real-time/threading risk: callback methods (`VideoInputFrameArrived`, scheduled completion callbacks) need low-latency, thread-safe handlers.
- Timebase correctness risk: multiple clock/timecode APIs with version differences can cause A/V drift if mixed incorrectly.
- Legacy surface complexity: duplicated methods across `v7_1/v7_3/v7_6/v7_9/v8_1/v9_2` increases maintenance and test matrix size.

### Study notes
- Treat this chunk as an **evolution map** of DeckLink API versions; compare signatures across versions before implementing wrappers.
- Focus first on “core pipeline” interfaces (`Input/Output`, frame types, callbacks), then deck control/configuration.
- Build a version-compat table (interface -> missing/added methods) to avoid accidental down-level assumptions.
