# Research: sources/gaming/wine/include/dwrite_2.idl

Source group: `group-019931-494fa1e22a26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/dsound.h`
- **Purpose:** Wine’s DirectSound/DirectSound8 ABI surface: COM interface declarations, GUIDs, flags, structs, effect parameter schemas, and exported creation/enumeration APIs.
- **Important symbols/config:**  
  - Core COM: `IDirectSound*`, `IDirectSoundBuffer*`, capture (`IDirectSoundCapture*`), 3D (`IDirectSound3DListener/3DBuffer`), notifications, full duplex, FX interfaces.  
  - Creation APIs: `DirectSoundCreate`, `DirectSoundCreate8`, `DirectSoundCaptureCreate(8)`, `DirectSoundFullDuplexCreate`, `GetDeviceID`.  
  - Capability/behavior flags: `DSCAPS_*`, `DSBCAPS_*`, `DSSCL_*`, `DSBPLAY_*`, `DSCB*`, speaker config macros, 3D tuning constants, FX ranges/defaults.
  - Error model: `DSERR_*` + `MAKE_DSHRESULT`.
- **Dependencies:** COM base (`objbase.h`), Win32 scalar/types, wave format types (`LPWAVEFORMATEX` expected from broader Windows headers), C/C++ interface macro style support.
- **Integration role:** Contract header used by Wine dsound implementation and by applications expecting Windows DirectSound headers/behavior.
- **Risks/quirks:** Very large ABI surface; duplicate macro blocks (`DSSCL_*` appears twice), legacy aliases, and typo-like names (`dwReadCusor`, `VALID_UOP...`-style patterns in similar headers) can hide subtle compatibility bugs. C++ helper macros for some FX interfaces look inconsistent and should be reviewed before relying on macro wrappers.
- **Study notes:** Trace from `DirectSoundCreate8` → `IDirectSound8::CreateSoundBuffer` → `IDirectSoundBuffer8::SetFX/GetObjectInPath`; separately map capture/full-duplex path and notification path.

### `sources/gaming/wine/include/dsrole.h`
- **Purpose:** Directory Services role query API definitions (machine/domain role and upgrade/operation state).
- **Important symbols/config:** `DSROLE_*` flags, `DSROLE_MACHINE_ROLE`, `DSROLE_SERVER_STATE`, info structs (`DSROLE_PRIMARY_DOMAIN_INFO_BASIC`, `DSROLE_UPGRADE_STATUS_INFO`, `DSROLE_OPERATION_STATE_INFO`), APIs `DsRoleGetPrimaryDomainInformation` + `DsRoleFreeMemory`.
- **Dependencies:** Core Win32 types (`DWORD`, `ULONG`, `LPWSTR`, `GUID`).
- **Integration role:** Allows Wine consumers to query domain/workstation/server role metadata with Windows-compatible structs.
- **Risks/quirks:** Output buffer ownership is explicit (`DsRoleFreeMemory` required); wrong info level ↔ cast pair can corrupt interpretation.
- **Study notes:** Verify per-`InfoLevel` expected struct casting and memory lifetime in callers.

### `sources/gaming/wine/include/dvdif.idl`
- **Purpose:** IDL contract for DirectShow DVD control/info COM interfaces (legacy `IDvdControl/IDvdInfo` and newer `*2` interfaces), command/state objects, and graph builder integration.
- **Important symbols/config:**  
  - Playback/navigation enums (`DVD_DOMAIN`, `DVD_MENU_ID`, `DVD_OPTION_FLAG`, UOP flags).  
  - Metadata structs for video/audio/subpicture/title/menu attributes.  
  - Interfaces: `IDvdControl2`, `IDvdInfo2`, `IDvdCmd`, `IDvdState`, `IDvdGraphBuilder`.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, DirectShow graph concepts (`IGraphBuilder` forward), Win32 geometry/time/codepage types.
- **Integration role:** Drives DVD playback/navigation in quartz/DirectShow-compatible pipelines.
- **Risks/quirks:** Large method surface with many buffer-size/out-param patterns; must handle optional command objects and async command completion (`IDvdCmd`).
- **Study notes:** Map “old vs v2” interfaces and prefer `IDvdControl2`/`IDvdInfo2` for richer typed timecodes and state management.

### `sources/gaming/wine/include/dvdmedia.h`
- **Purpose:** MPEG-2/DVD media format structs and interlace/control flag definitions used in media type negotiation.
- **Important symbols/config:** `VIDEOINFOHEADER2`, `MPEG2VIDEOINFO`, `AMCONTROL_*`, `AMINTERLACE_*` flag set.
- **Dependencies:** Win multimedia/video types (`RECT`, `BITMAPINFOHEADER`, `REFERENCE_TIME`).
- **Integration role:** Shared data contract between demux/decoder/renderer components in DirectShow-like graphs.
- **Risks/quirks:** Struct layout and flag interpretation are ABI-critical; interlace/display mode masks must be interpreted exactly.
- **Study notes:** Validate how downstream filters consume `dwInterlaceFlags` and aspect ratio fields in `VIDEOINFOHEADER2`.

### `sources/gaming/wine/include/dvoice.h`
- **Purpose:** DirectPlay Voice COM API declarations for voice sessions, codec selection, device config, and runtime notification messages.
- **Important symbols/config:**  
  - COM classes/interfaces: `IDirectPlayVoiceClient`, `IDirectPlayVoiceServer`, `IDirectPlayVoiceTest`.  
  - Session/config structs: `DVSESSIONDESC`, `DVCLIENTCONFIG`, `DVSOUNDDEVICECONFIG`, `DVCOMPRESSIONINFO`.  
  - Notification IDs + message payload structs (`DVMSG_*`).  
  - Result/error codes (`DVERR_*`, `MAKE_DVHRESULT`).
- **Dependencies:** OLE/COM, multimedia ACM/wave headers, and `dsound.h` for playback/capture objects.
- **Integration role:** Bridges networking voice logic with audio capture/playback and callback-driven session events.
- **Risks/quirks:** Callback-heavy async model with user contexts; high chance of lifetime/threading errors and incorrect target/player ID handling.
- **Study notes:** Follow init/connect/start-talk/disconnect sequence and verify notify mask/event dispatch semantics.

### `sources/gaming/wine/include/dwmapi.h`
- **Purpose:** Desktop Window Manager API surface (composition, blur, thumbnails, timing, window attributes).
- **Important symbols/config:** `DWMWINDOWATTRIBUTE`, `DWM_BLURBEHIND`, `DWM_THUMBNAIL_PROPERTIES`, `DWM_TIMING_INFO`, `DwmSet/GetWindowAttribute`, thumbnail register/update APIs.
- **Dependencies:** `wtypes.h`, `uxtheme.h`, Win32 window/GDI handles.
- **Integration role:** Provides compositor-facing controls used by modern Windows UI behavior emulation.
- **Risks/quirks:** `#pragma pack(push,1)` makes layout sensitivity high; some attributes are OS-version-specific and may be partially implemented.
- **Study notes:** Track which `DWMWA_*` values Wine actually supports and whether calls degrade gracefully when unsupported.

### `sources/gaming/wine/include/dwrite.idl`
- **Purpose:** Core DirectWrite v1 IDL: font loading, font collections/faces, text format/layout, shaping/analyzers, rendering params, and factory creation.
- **Important symbols/config:**  
  - Type system: font weight/stretch/style, rendering modes, feature tags, script analysis, text metrics structs.  
  - Core interfaces: `IDWriteFactory`, `IDWriteFontFace`, `IDWriteTextFormat`, `IDWriteTextLayout`, `IDWriteTextAnalyzer`, `IDWriteTextRenderer`, `IDWriteGdiInterop`.  
  - Entry point: `DWriteCreateFactory(...)`.
- **Dependencies:** `unknwn.idl`, `dcommon.idl`, D2D geometry sink compatibility, GDI interop types.
- **Integration role:** Foundational text stack contract for Wine’s `dwrite` implementation and higher layers (D2D, UI toolkits, browsers/games).
- **Risks/quirks:** COM lifetime and buffer sizing are pervasive; shaping APIs are complex and easy to misuse (cluster maps, feature ranges, bidi/script data).
- **Study notes:** Start from factory methods and map object graph: collection → family → font → face; then layout/analyzer/render paths.

### `sources/gaming/wine/include/dwrite_1.idl`
- **Purpose:** DirectWrite extension layer (v1.1-era) adding richer font metadata, advanced analyzer operations, and text layout extras.
- **Important symbols/config:**  
  - Extensive PANOSE and classification enums; `DWRITE_FONT_METRICS1`, `DWRITE_PANOSE`, script/justification structs.  
  - Extended interfaces: `IDWriteFactory1`, `IDWriteFontFace1`, `IDWriteFont1`, `IDWriteTextAnalyzer1`, `IDWriteTextLayout1`, `IDWriteBitmapRenderTarget1`.
- **Dependencies:** Imports `dwrite.idl`; builds directly on base interfaces.
- **Integration role:** Adds typographic fidelity features (kerning/spacing, grayscale contrast, vertical orientation analysis support).
- **Risks/quirks:** Heavy use of bitfields/unions and script-sensitive logic; compatibility depends on precise numeric/packing behavior.
- **Study notes:** Compare overrides/additions against base interfaces to understand version negotiation via `QueryInterface`.

### `sources/gaming/wine/include/dwrite_2.idl`
- **Purpose:** Next DirectWrite extension tier (v2-style) for fallback building, color glyphs, grid-fit controls, and orientation-aware rendering.
- **Important symbols/config:** `IDWriteFactory2`, `IDWriteFontFallback/Builder`, `IDWriteColorGlyphRunEnumerator`, `IDWriteFontFace2`, `DWRITE_COLOR_GLYPH_RUN`, `DWRITE_GRID_FIT_MODE`, `DWRITE_TEXT_METRICS1`.
- **Dependencies:** Imports `dwrite_1.idl`; continues interface inheritance chain.
- **Integration role:** Enables modern font fallback and color-font rendering pipeline integration.
- **Risks/quirks:** Fallback mapping and color layer enumeration can be performance-sensitive; incorrect palette/index handling causes rendering mismatches.
- **Study notes:** Focus on `TranslateColorGlyphRun` + fallback builder workflow, then verify compatibility with older render paths (`IDWriteTextRenderer` vs `IDWriteTextRenderer1`).

