# Research: sources/gaming/wine/dlls/wmp/tests/Makefile.in

Source group: `group-019823-023bf44700b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wmp/tests/Makefile.in`
- **Purpose:** Defines the Wine test DLL build unit for WMP tests.
- **Important symbols/configuration:** `TESTDLL = wmp.dll`; `IMPORTS = ole32 oleaut32 user32 gdi32`; `SOURCES = media.c oleobj.c rsrc.rc`.
- **Dependencies:** COM/OLE and GUI libs are explicit via `IMPORTS`; test code depends on WMP COM interfaces from headers used in sources.
- **Integration role:** Wires behavioral tests (`media.c`, `oleobj.c`) and embedded media resources (`rsrc.rc`) into one test module.
- **Risks:** If imports or source list drift from code usage, tests may fail at link/runtime.
- **Study notes:** This file is the entry point for understanding test composition and external runtime requirements.

### FILE: `sources/gaming/wine/dlls/wmp/tests/media.c`
- **Purpose:** End-to-end behavioral tests for Windows Media Player COM playback/media APIs and event sequencing.
- **Important symbols/configuration:**  
  `DEFINE_EXPECT/SET_EXPECT/CHECK_*` bitmask macros for event-state assertions; global events `playing_event`, `completed_event`; `pump_messages()` message loop using `MsgWaitForMultipleObjectsEx`; resource extraction helper `load_resource()`.
- **Dependencies:** WMP COM (`IWMPPlayer4`, `IWMPControls`, `IWMPSettings`, `IWMPMedia`, `IWMPNetwork`), OLE connection points, Win32 message loop/events/filesystem APIs, Wine test framework (`ok`, `todo_wine`, `broken`, `win_skip`).
- **Integration role:** Validates runtime semantics (URL/media loading, play/stop transitions, media naming, playlist behavior, current position/duration, network progress) and expected event dispatch on the main thread.
- **Risks:**  
  OS/version variability is high (explicit Vista/XP conditionals, `broken()` paths); async timing sensitivity (`pump_messages` timeouts); tests rely on local temp-file resource extraction and correct COM registration.
- **Study notes:**  
  Focus on `test_wmp()` + `test_completion_event()` for state machines; `test_media_item()` for URL-to-name normalization behavior; `todo_wine` markers identify known Wine divergences vs native.

### FILE: `sources/gaming/wine/dlls/wmp/tests/oleobj.c`
- **Purpose:** COM/OLE container-hosting tests for WMP ActiveX object lifecycle, interface surface, in-place activation, and connection points.
- **Important symbols/configuration:**  
  Stubbed host implementations (`IOleClientSite`, `IOleInPlaceSiteWindowless`, `IOleControlSite`, `IServiceProvider`, `IDispatch`) with expectation macros; `cs_qi()` central QI router; `test_wmp()` orchestrates activation/verbs/close path; `test_wmp_ifaces()` probes WMP interfaces/settings/media interactions.
- **Dependencies:** Core OLE/ActiveX hosting contracts (`IOleObject`, `IOleInPlaceObject`, `IPersistStreamInit`, `IProvideClassInfo2`, connection points), Win32 windowing (`CreateWindowW`, style/rect checks), WMP COM interfaces.
- **Integration role:** Emulates a host container to assert how WMP control negotiates client site services, creates child window, exposes interfaces, and handles verbs (`INPLACEACTIVATE`, `HIDE`, `SHOW`, `CLOSE`).
- **Risks:**  
  High brittleness to implementation differences (many `todo_wine` and `broken()` allowances); locale/version differences (playlist name, event availability IWMPEvents3/4); strict call-order expectations may fail on legitimate implementation changes.
- **Study notes:**  
  `test_ConnectionPoint`, `test_IConnectionPointContainer`, and expectation checks around `SetClientSite`/`DoVerb` are key for host-interop behavior; `test_extent()` captures size/DPI assumptions.

### FILE: `sources/gaming/wine/dlls/wmp/tests/rsrc.rc`
- **Purpose:** Embeds test audio fixtures as `RCDATA` resources.
- **Important symbols/configuration:**  
  Resource entries: `test.mp3 RCDATA "test.mp3"` and `test1s.mp3 RCDATA "test1s.mp3"`; `@makedep` directives tie build dependency tracking to external binary files.
- **Dependencies:** Windows resource compiler flow and the two MP3 files.
- **Integration role:** Enables deterministic fixture extraction at runtime (`load_resource()` in tests) without external network/file dependencies.
- **Risks:** If fixture binaries are replaced with different durations/encodings, playback-state assertions and duration checks can regress.
- **Study notes:** Comments document original ffmpeg generation commands, useful for regenerating fixtures consistently.

### FILE: `sources/gaming/wine/dlls/wmp/tests/test.mp3`
- **Purpose:** Embedded playback fixture used by tests expecting ~3-second media behavior.
- **Important symbols/configuration:** Binary MP3 with ID3/LAME markers visible in dump (`Lavf57.83.100`, `LAME3.100`).
- **Dependencies:** Consumed through `RCDATA` and written to temp path by test helper.
- **Integration role:** Drives `test_wmp()` checks like play transitions, seek behavior, and `IWMPMedia_get_duration` expectation (`floor(duration + 0.5) == 3`).
- **Risks:** Binary corruption or re-encoding changes can alter duration/timing and break async/event assertions.
- **Study notes:** Treat as golden fixture; modify only with coordinated updates to timing-sensitive assertions.

### FILE: `sources/gaming/wine/dlls/wmp/tests/test1s.mp3`
- **Purpose:** Short playback fixture used for completion-event timing tests.
- **Important symbols/configuration:** Binary MP3 with ID3/LAME metadata signatures; intended short duration (resource comments indicate 1-second generation target).
- **Dependencies:** Loaded via `RCDATA`, extracted by `load_resource()`, observed via playback completion event.
- **Integration role:** Used by `test_completion_event()` to trigger `wmppsMediaEnded` quickly and verify open/play state event sequence.
- **Risks:** Duration drift can cause timeout flakiness (`pump_messages(3000, ...)`) or reorder observed states.
- **Study notes:** This file underpins completion-path determinism; any fixture regeneration should preserve short length and stable decode behavior.

