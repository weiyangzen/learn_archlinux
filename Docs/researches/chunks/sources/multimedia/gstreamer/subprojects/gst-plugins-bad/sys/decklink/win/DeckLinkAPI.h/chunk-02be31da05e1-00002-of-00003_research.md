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
