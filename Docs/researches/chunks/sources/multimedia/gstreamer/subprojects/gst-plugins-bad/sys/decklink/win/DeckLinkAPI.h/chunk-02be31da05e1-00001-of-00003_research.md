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
