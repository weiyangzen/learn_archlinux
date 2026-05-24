# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIConfiguration.h

Source group: `group-024551-7300f661ea41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPI.h`
- **Purpose:** Primary macOS DeckLink SDK surface for capture/playback/control/metadata; aggregates all major sub-headers and declares factory entry points.
- **Important symbols/config:** `BLACKMAGIC_DECKLINK_API_MAGIC`, large `IID_*` table, core enums (`BMDDisplayMode` refs, pixel/audio/timecode/flags), and core COM-style interfaces (`IDeckLinkOutput`, `IDeckLinkInput`, `IDeckLinkProfile*`, `IDeckLinkStatus`, `IDeckLinkDiscovery`, etc.).
- **Dependencies:** CoreFoundation (`CFStringRef`, `CFBundle` types via includes), `CFPlugInCOM.h` (`IUnknown`, `REFIID`), C++ virtual interfaces, and companion headers (`Types`, `Modes`, `Discovery`, `Configuration`, `DeckControl`, `Streaming`).
- **Integration role:** Contract boundary used by GStreamer DeckLink backend to query device capabilities, set up I/O modes, receive frame callbacks, and manage profiles/status.
- **Risks:** API breadth is high; misuse of `QueryInterface`/reference counting/callback lifetimes can crash. Many enums are hardware/firmware-dependent; unsupported flags must be probed first. Deprecated ancillary APIs still present.
- **Study notes:** Trace plugin codepaths by interface family: device discovery -> mode negotiation -> stream callbacks -> status/profile handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIConfiguration.h`
- **Purpose:** Device and encoder configuration keyspace plus setter/getter interfaces.
- **Important symbols/config:** `BMDDeckLinkConfigurationID` and `BMDDeckLinkEncoderConfigurationID` (connection routing, conversion modes, audio scaling, HDR/timecode-related knobs, encoder bitrate/profile fields).
- **Dependencies:** COM-style interfaces; CoreFoundation strings for string-valued config keys.
- **Integration role:** Used to persist or mutate card-level behavior beyond per-stream runtime calls (`WriteConfigurationToPreferences`).
- **Risks:** Many IDs are model-specific; writing unsupported keys may fail silently/by HRESULT. Persistent writes can affect future sessions system-wide.
- **Study notes:** Build a compatibility matrix by querying `IDeckLinkProfileAttributes` before applying config keys.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIDeckControl.h`
- **Purpose:** RS-422/VTR tape deck transport control API.
- **Important symbols/config:** `BMDDeckControlMode/Event/Error/StatusFlags`, `IDeckLinkDeckControl`, and `IDeckLinkDeckControlStatusCallback`.
- **Dependencies:** Timecode types from `DeckLinkAPITypes.h`, CoreFoundation strings for timecode string retrieval.
- **Integration role:** Optional path for ingest/edit-to-tape workflows; coordinates deck motion with capture/export windows.
- **Risks:** Real-time/stateful operations are error-prone (missed in/out points, local/remote mode mismatch, deck timeout). Requires robust callback/error handling.
- **Study notes:** Treat deck control as a separate state machine from video I/O; validate transitions and abort paths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIDiscovery.h`
- **Purpose:** Minimal base device identity interface.
- **Important symbols/config:** `IID_IDeckLink`, `IDeckLink::GetModelName/GetDisplayName`.
- **Dependencies:** `IUnknown`, `CFStringRef`.
- **Integration role:** Root object returned by iterator/discovery; other capabilities come via `QueryInterface`.
- **Risks:** Name fields are informational only; do not infer capability from model/display strings.
- **Study notes:** Start any capability path from `IDeckLink` then query `Input/Output/Status/Profile/Configuration`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIDispatch.cpp`
- **Purpose:** Runtime loader/shim that resolves DeckLink and Streaming API factory functions from installed macOS bundles.
- **Important symbols/config:** Hardcoded bundle paths, versioned symbol names (`CreateDeckLinkIteratorInstance_0004`, etc.), `pthread_once` init guards, `IsDeckLinkAPIPresent()`.
- **Dependencies:** CoreFoundation bundle APIs, pthreads, interfaces from `DeckLinkAPI.h`.
- **Integration role:** Decouples build-time headers from runtime framework presence/version; enables graceful `NULL` if SDK runtime missing.
- **Risks:** Hardcoded paths and versioned symbol suffixes are brittle across SDK installs. If symbols change, factories return `NULL` and higher layers must degrade cleanly.
- **Study notes:** Audit all callsites to ensure `NULL` factory returns are handled before dereference.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIModes.h`
- **Purpose:** Enumerates video modes, pixel formats, field dominance, and display-mode interfaces.
- **Important symbols/config:** `BMDDisplayMode` (SD->8K + PC modes), `BMDPixelFormat`, `BMDDisplayModeFlags`, `IDeckLinkDisplayMode*`.
- **Dependencies:** CoreFoundation for human-readable mode names; shared time types for frame-rate numerators/denominators.
- **Integration role:** Central to caps/mode negotiation for capture/output pipelines.
- **Risks:** fourCC-style constants and near-duplicate rates (e.g., 59.94 vs 60.00) can be mis-selected. Not all devices support full enum set.
- **Study notes:** Prefer capability interrogation (`DoesSupportVideoMode` + mode iterator) over static assumptions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIStreaming.h`
- **Purpose:** Streaming-focused API (H.264/AAC/MPEG-TS paths, encoding presets, streaming device callbacks).
- **Important symbols/config:** `IBMDStreamingDeviceInput`, `IBMDStreamingH264InputCallback`, encoding mode/preset interfaces, `BMDStreamingEncodingModePropertyID`.
- **Dependencies:** Base DeckLink types (`IDeckLink`, `BMDDisplayMode`, mode iterator), CoreFoundation strings.
- **Integration role:** Alternative ingest path for hardware encoders (compressed elementary/TS packets instead of raw frames).
- **Risks:** Separate lifecycle from raw `IDeckLinkInput`; callback threading and timing assumptions differ. Deprecated packet index APIs still exposed.
- **Study notes:** Distinguish raw-frame and streaming pipelines early; they use different callback contracts and tuning controls.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPITypes.h`
- **Purpose:** Fundamental scalar/timecode/connection types used across all other headers.
- **Important symbols/config:** `BMDTimeValue`, `BMDTimeScale`, `BMDTimecodeBCD`, `BMDTimecodeFlags`, `BMDVideoConnection`, `BMDAudioConnection`, `IDeckLinkTimecode`.
- **Dependencies:** `IUnknown`, `CFStringRef`.
- **Integration role:** Shared ABI primitives for timestamps, transport metadata, and connector selection.
- **Risks:** Timebase misuse (`TimeValue` vs `TimeScale`) causes AV sync drift; bitflag connections require masking logic.
- **Study notes:** Normalize time arithmetic utilities in caller code to avoid repeated conversion bugs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/osx/DeckLinkAPIVersion.h`
- **Purpose:** SDK version macros for compile-time reference.
- **Important symbols/config:** `BLACKMAGIC_DECKLINK_API_VERSION` = `0x0c020200`, string `"12.2.2"`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Useful for conditional compilation or diagnostics, but runtime dispatch file actually enforces compatibility via magic/symbol lookup.
- **Risks:** Compile-time version may not match installed runtime framework.
- **Study notes:** Cross-check this header version against resolved runtime symbols in `DeckLinkAPIDispatch.cpp` during troubleshooting.

