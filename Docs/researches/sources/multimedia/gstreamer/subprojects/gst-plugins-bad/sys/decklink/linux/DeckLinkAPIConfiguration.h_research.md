# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIConfiguration.h

Source group: `group-024550-acf93fb1aa1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPI.h`
- Purpose: Primary Linux-facing DeckLink SDK umbrella header. It aggregates all sub-headers and defines the bulk of COM-style interfaces, REFIIDs, enums, and factory function declarations used by capture, playback, conversion, discovery, status, profiles, and notifications.
- Important symbols/configuration: `BLACKMAGIC_DECKLINK_API_MAGIC`, many `IID_*` constants, core interfaces like `IDeckLinkOutput`, `IDeckLinkInput`, `IDeckLinkEncoderInput`, `IDeckLinkStatus`, `IDeckLinkProfileManager`, and global factories such as `CreateDeckLinkIteratorInstance()`. Large enum surface controls modes/flags for I/O, metadata, timecode, keying, HDR/colorspace, duplex/profile, etc.
- Dependencies: `LinuxCOM.h` for `IUnknown/HRESULT/REFIID`; pulls `DeckLinkAPITypes.h`, `DeckLinkAPIModes.h`, `DeckLinkAPIDiscovery.h`, `DeckLinkAPIConfiguration.h`, `DeckLinkAPIDeckControl.h`; standard `stdint.h`.
- Integration role: This is the contract layer the GStreamer DeckLink sys plugin codes against; runtime objects come from dynamic factories (implemented via dispatch .cpp) and are queried via `QueryInterface`.
- Risks: API is wide and capability-dependent; many flags/IDs are hardware/profile specific. Wrong enum/value combinations or missing `QueryInterface` checks can fail silently. COM lifetime (`AddRef/Release`) errors are high-risk.
- Study notes: Treat it as ABI contract, not implementation. Map only the interfaces actually used by the plugin codepaths (input/output/status/config) and always pair with attribute/status probing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIConfiguration.h`
- Purpose: Configuration/control schema for device and encoder settings exposed through `IDeckLinkConfiguration` and `IDeckLinkEncoderConfiguration`.
- Important symbols/configuration: `BMDDeckLinkConfigurationID` (device I/O routing, conversion, gains, link config, capture/playback groups, LTC/timecode behavior, user info strings) and `BMDDeckLinkEncoderConfigurationID` (bit depth, frame coding, H.265 bitrate, DNxHR settings, codec description blobs).
- Dependencies: Relies on COM types from `LinuxCOM.h` transitively via umbrella include context; integer IDs map to typed getter/setter methods (`SetFlag`, `SetInt`, `SetFloat`, `SetString`, `GetBytes`).
- Integration role: Used when plugin needs persistent hardware preference changes or runtime encoder parameter tuning before stream start.
- Risks: IDs are type-sensitive but API is dynamically typed by method family; using wrong getter/setter class for an ID can yield failures. `WriteConfigurationToPreferences()` implies persistent side effects beyond process lifetime.
- Study notes: Build a per-ID type table when auditing callsites; separate “safe session config” from “persistent device preference” operations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIDeckControl.h`
- Purpose: VTR/deck transport control interface definitions for tape-style ingest/export workflows over DeckLink deck-control connections.
- Important symbols/configuration: `IDeckLinkDeckControl`, callback `IDeckLinkDeckControlStatusCallback`, enums for modes/events/states/errors (`BMDDeckControlMode`, `BMDDeckControlEvent`, `BMDDeckControlError`), and export op flags (`BMDDeckControlExportModeOpsFlags`).
- Dependencies: COM base patterns (`IUnknown`, HRESULT) and timecode/time types from shared DeckLink types.
- Integration role: Optional advanced integration path (RS-422/control-plane operations) beyond basic SDI/HDMI frame/audio streaming.
- Risks: Highly stateful API with asynchronous callbacks and error codes. Incorrect mode transitions, timing offsets, or callback handling can break capture/export synchronization.
- Study notes: Model operations as a state machine (Open -> mode-specific ops -> callbacks -> Close). Validate error handling at every command boundary.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIDiscovery.h`
- Purpose: Minimal device identity/discovery contract for base `IDeckLink` objects.
- Important symbols/configuration: `IID_IDeckLink`; interface methods `GetModelName()` and `GetDisplayName()`.
- Dependencies: COM base (`IUnknown`, `REFIID`, `HRESULT`).
- Integration role: Entry-level object abstraction returned by iterator/discovery APIs before querying specialized interfaces (`IDeckLinkInput`, `IDeckLinkOutput`, etc.).
- Risks: Name strings are SDK-owned pointers; misuse of lifetime assumptions can cause invalid access if objects are released too early.
- Study notes: Treat `IDeckLink` as root handle and immediately capability-probe via `QueryInterface` + profile/attribute checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIDispatch.cpp`
- Purpose: Linux runtime loader/dispatcher that resolves DeckLink factory entry points from shared libraries via `dlopen`/`dlsym`.
- Important symbols/configuration: library names `libDeckLinkAPI.so` and `libDeckLinkPreviewAPI.so`; versioned symbols like `CreateDeckLinkIteratorInstance_0004`, `CreateDeckLinkDiscoveryInstance_0003`; `pthread_once` guards for one-time initialization.
- Dependencies: POSIX libs `pthread`, `dlfcn`, C stdio, and interfaces from `DeckLinkAPI.h`.
- Integration role: Decouples build-time headers from runtime SDK presence/version. Public factory wrappers in this file are what plugin code calls.
- Risks: Hardcoded symbol suffixes can mismatch installed SDK version, causing null factories. Failure paths mostly return `NULL`; callers must handle absence robustly. Preview helper depends on separate preview library.
- Study notes: This file is the ABI bridge hotspot. For compatibility issues, inspect symbol suffix versions first.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIModes.h`
- Purpose: Enumerates video display modes, field dominance, pixel formats, and display mode interfaces/iteration.
- Important symbols/configuration: large `BMDDisplayMode` enum (SD/HD/2K/4K/8K + PC timings), `BMDPixelFormat` (YUV/RGB/H265/DNxHR), `BMDDisplayModeFlags`; interfaces `IDeckLinkDisplayMode` and iterator.
- Dependencies: COM base and DeckLink time types for framerate (`GetFrameRate`).
- Integration role: Core capability negotiation for input/output setup (`DoesSupportVideoMode`, mode iteration, frame allocation format compatibility).
- Risks: Similar-looking mode identifiers differ by framerate/scanning; wrong selection leads to unsupported-mode failures or timing issues. Some comments indicate exact-rate caveats (e.g., real 60.00).
- Study notes: Always negotiate actual mode via SDK methods rather than assuming enum availability from header presence.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPITypes.h`
- Purpose: Shared primitive DeckLink types and low-level connection/timecode contracts.
- Important symbols/configuration: `BMDTimeValue/BMDTimeScale`, timecode/userbits typedefs; enums for `BMDTimecodeFlags`, `BMDVideoConnection`, `BMDAudioConnection`, `BMDDeckControlConnection`; `IDeckLinkTimecode` interface.
- Dependencies: COM base definitions from Linux COM compatibility.
- Integration role: Foundational type layer consumed across all higher-level headers (modes, API, deck control, configuration).
- Risks: Connection enums are bitmasks; incorrect combination handling can misconfigure routing. Timecode flags (drop-frame/field mark/trigger bits) need careful interpretation for broadcast sync workflows.
- Study notes: Keep a clear distinction between “signal transport connection bits” and “selected active connection config IDs” in higher APIs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/DeckLinkAPIVersion.h`
- Purpose: Compile-time SDK version constants.
- Important symbols/configuration: `BLACKMAGIC_DECKLINK_API_VERSION` (`0x0c020200`) and string `"12.2.2"`.
- Dependencies: None beyond preprocessor.
- Integration role: Useful for conditional compilation/documenting expected SDK contract; does not guarantee runtime library symbol compatibility.
- Risks: Header version can diverge from installed shared library versions that dispatch loader resolves.
- Study notes: Cross-check this header with `DeckLinkAPIDispatch.cpp` symbol suffixes when diagnosing version skew.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/linux/LinuxCOM.h`
- Purpose: Lightweight COM compatibility layer for Linux builds of DeckLink SDK headers.
- Important symbols/configuration: `REFIID` struct layout, `HRESULT`/`ULONG` typedefs, success/failure macros, standard COM error constants, `IUnknown` interface with `QueryInterface/AddRef/Release`.
- Dependencies: None external; acts as portability shim replacing Windows COM headers.
- Integration role: Enables COM-style DeckLink interfaces to compile and run in Linux toolchains without native COM runtime.
- Risks: ABI sensitivity: `REFIID` byte layout and calling conventions must match SDK expectations. Manual refcount management remains error-prone.
- Study notes: Treat this as ABI-critical glue. Any local modification risks breaking all interface resolution and binary compatibility.

