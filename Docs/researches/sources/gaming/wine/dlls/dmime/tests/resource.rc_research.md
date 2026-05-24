# Research: sources/gaming/wine/dlls/dmime/tests/resource.rc

Source group: `group-018758-25196eb711bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dmime/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build for `dmime` tests.
- **Important symbols/configuration:** `TESTDLL = dmime.dll`, `IMPORTS = user32 ole32 dsound`, `SOURCES = dmime.c resource.rc`.
- **Dependencies:** Pulls in Win32 UI/core COM/audio libs via imports; resource file embeds media fixtures.
- **Integration role:** Entry point for compiling/linking the test binary and bundling runtime test assets.
- **Risks:** Missing import or source registration will silently drop coverage areas (e.g., resource-backed MIDI/WAV tests).
- **Study notes:** Useful as quick map of external DLL coupling and which files are test-critical.

## FILE: `sources/gaming/wine/dlls/dmime/tests/bogus.mid`
- **Purpose:** Negative/robustness MIDI fixture (intentionally malformed).
- **Important symbols/configuration:** Standard `MThd`/`MTrk` structure appears valid, but track metadata is inconsistent.
- **Dependencies:** Loaded through `load_resource()` and `IDirectMusicLoader8_LoadObjectFromFile`.
- **Integration role:** Exercises parser tolerance in `test_midi()` for incorrect track length handling.
- **Risks:** If parser behavior changes, test can become platform-sensitive (accept/reject malformed chunk size differently).
- **Study notes:** Compare with `test.mid`; first track length differs (`0x6c` vs `0x6d`), which is the core fault injection.

## FILE: `sources/gaming/wine/dlls/dmime/tests/dmime.c`
- **Purpose:** Comprehensive conformance/behavior test suite for Wine `dmime` (DirectMusic interactive engine) COM objects, parsing, scheduling, and message flow.
- **Important symbols/configuration:**
  - Helpers: `check_interface_`, `scale_music_time`, `music_time_from_reference`, `load_resource`, RIFF chunk writer macros (`CHUNK_*`), `gen_riff_stream`.
  - Test doubles:
    - `struct test_tool` implementing `IDirectMusicTool` to capture/clone `DMUS_PMSG` traffic.
    - `struct test_loader_stream` implementing `IStream` + `IDirectMusicGetLoader`.
    - `struct test_track` implementing `IDirectMusicTrack` for controllable lifecycle/play callbacks.
  - Core validators: `check_dmus_note_pmsg`, `check_dmus_patch_pmsg`, `check_dmus_tempo_pmsg`, dirty/notification checks.
  - Main coverage blocks: COM QI/refcount/aggregation, `IPersistStream`, descriptor parsing, MIDI parsing, graph/tool behavior, PMSG send/clone/free semantics, performance timing conversions, notification queueing, wave/tempo/band/sequence track playback, pchannel mapping edge cases.
- **Dependencies:** Heavy use of COM/DirectMusic interfaces (`dmusici.h`, `dmusicf.h`), DirectSound (`dsound`), clock/audio path behavior, Wine test macros (`ok`, `todo_wine`, `win_skip`).
- **Integration role:** Acts as the authoritative regression suite for `dmime.dll` behavior, including many native/Wine divergence markers.
- **Risks:**
  - Time/audio-device sensitivity (`WAIT_TIMEOUT`, `DSERR_NODRIVER`, endpoint-create failures).
  - Many `todo_wine` expectations indicate known mismatches; behavior can shift with backend updates.
  - Assumes availability of system assets/environment (`gm.dls`, working audio path).
- **Study notes:**
  - Start from `START_TEST(dmime)` to see test execution order and dependency progression.
  - `test_tool_wait_message()` + message validators form the backbone for understanding runtime sequencing.
  - RIFF/MIDI synthetic stream generation sections are key for parser logic and fuzz-adjacent edge coverage.

## FILE: `sources/gaming/wine/dlls/dmime/tests/resource.rc`
- **Purpose:** Embeds binary test fixtures into the test module as `RCDATA`.
- **Important symbols/configuration:** Resource keys `test.wav`, `test.mid`, `bogus.mid`; includes `@makedep` hints.
- **Dependencies:** Consumed by `FindResourceW`/`LoadResource` in `load_resource()` at runtime.
- **Integration role:** Ensures deterministic fixture availability without external runtime file lookup.
- **Risks:** Resource name/type mismatch breaks fixture extraction and cascades into many test failures.
- **Study notes:** Comment documents exact ffmpeg command used to generate `test.wav` (useful for reproducing fixture changes).

## FILE: `sources/gaming/wine/dlls/dmime/tests/test.mid`
- **Purpose:** Valid baseline MIDI fixture for loader/parser/playback tests.
- **Important symbols/configuration:** SMF header (`MThd`), two track chunks (`MTrk`), includes tempo/program/note/control-related events.
- **Dependencies:** Loaded via resource extraction and DirectMusic loader APIs.
- **Integration role:** Used in `test_midi()` to verify track discovery (`Band/Chord/Tempo/Seq`), tempo param extraction, and emitted PMSG timeline semantics.
- **Risks:** Any binary edit changes expected mtTime/duration assertions deeply; fragile against unnoticed fixture drift.
- **Study notes:** Serves as “known-good” counterpart to `bogus.mid` for parser behavior comparison.

## FILE: `sources/gaming/wine/dlls/dmime/tests/test.wav`
- **Purpose:** Short PCM WAV fixture for wave-segment playback/message tests.
- **Important symbols/configuration:** RIFF/WAVE with `fmt ` + `data`, mono 8-bit PCM at 44.1kHz; generated from a sine source.
- **Dependencies:** Loaded as DirectMusic segment (`CLSID_DirectMusicSegment`) through loader.
- **Integration role:** Drives `test_wave_pmsg()` to validate `DMUS_PMSGT_WAVE` emission, repeat behavior, timing fields, and download/unload interaction.
- **Risks:** Audio backend differences can affect scheduling/timing windows and extra internal messages.
- **Study notes:** Fixture is intentionally tiny (segment length observed as 1 music-time unit before repeat logic), making it good for repeat/queue edge tests.

