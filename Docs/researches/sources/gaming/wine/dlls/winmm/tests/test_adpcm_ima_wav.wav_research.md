# Research: sources/gaming/wine/dlls/winmm/tests/test_adpcm_ima_wav.wav

Source group: `group-019786-6dc0f0ed6189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winmm/tests/mmio.c`
- **Purpose:** Comprehensive conformance tests for WinMM MMIO APIs (`mmioOpen`, `mmioDescend`, `mmioSeek`, `mmioSetBuffer`, chunk create/ascend, custom I/O procs, EOF/buffer semantics, RIFF write path).
- **Important symbols/config:**  
  - `RIFF_buf` synthetic in-memory AVI/RIFF fixture used across read/seek/descend tests.  
  - `test_mmioDescend`, `test_mmioOpen`, `test_mmioSetBuffer`, `test_mmioOpen_fourcc`, `test_mmioSeek`, `test_riff_write`.  
  - `mmio_test_IOProc` validates `MMIOM_OPEN/SEEK/CLOSE` behavior and side effects (`adwInfo`, `lDiskOffset`).
- **Dependencies:** Win32 MMIO/WinMM APIs, AVI/VfW chunk IDs (`vfw.h`), Wine test harness (`ok`, `todo_wine`, `skip`, `trace`).
- **Integration role:** Defines expected parser behavior for RIFF/LIST traversal, buffer ownership flags (`MMIO_ALLOCBUF`), and legacy edge cases; guards Wine regressions vs Windows behavior differences.
- **Risks/quirks:** Heavy platform variance (`todo_wine`, `broken`, Win9x/XP exceptions), optional external file (`msrle.avi`), tests rely on exact offsets/flags.
- **Study notes:** Good reference for MMIO state-machine behavior (buffer pointers + offsets) and for custom `IOProc` dispatch semantics.

## `sources/gaming/wine/dlls/winmm/tests/rsrc.rc`
- **Purpose:** Embeds multimedia fixture files into test binaries as resources (`RCDATA`/`WAVE`) for `PlaySound`/MCI-style tests.
- **Important symbols/config:** Resource IDs are filenames (`test_s24le.wav`, `test_mp3.wav`, `test.mpg`, etc.); comments document exact ffmpeg generation commands and one manual MP3 header fix.
- **Dependencies:** Resource compiler + generated media files listed by `@makedep`.
- **Integration role:** Makes codec coverage reproducible without external runtime downloads.
- **Risks/quirks:** One malformed comment near `test_mp2.wav` (`/*` not closed in-line) is notable but apparently tolerated in this context; codec support varies by backend/OS.
- **Study notes:** This file is the canonical provenance for test media characteristics.

## `sources/gaming/wine/dlls/winmm/tests/test.avi`
- **Purpose:** Embedded AVI fixture for parser/playback tests.
- **Important symbols/config:** RIFF AVI structure present (`hdrl`, `avih`, `strl`, `strh`, `strf`, `movi`, `idx1`); appears to contain MSVC video stream and short synthetic content.
- **Dependencies:** Used via resource loading or direct file parsing in WinMM/MCI-related tests.
- **Integration role:** Validates AVI container handling and chunk traversal paths.
- **Risks/quirks:** Binary fixture is brittle; accidental re-encoding can silently alter chunk layout and break offset-sensitive tests.
- **Study notes:** Keep byte-exact unless tests are intentionally updated.

## `sources/gaming/wine/dlls/winmm/tests/test.mp3`
- **Purpose:** Embedded MP3 bitstream fixture.
- **Important symbols/config:** Contains ID3 header and LAME metadata; intended as compressed-audio playback sample.
- **Dependencies:** Used by resource-based playback tests (`PlaySound` path).
- **Integration role:** Exercises MP3 decode/dispatch support in WinMM stack.
- **Risks/quirks:** Decoder/backend differences can affect acceptance; metadata/header details matter for fragile parsers.
- **Study notes:** Treat as golden binary; regenerate only with documented command flow.

## `sources/gaming/wine/dlls/winmm/tests/test.mpg`
- **Purpose:** Embedded MPEG program stream fixture for video/audio path testing.
- **Important symbols/config:** Binary shows MPEG packetized stream signatures; generated from ffmpeg per `rsrc.rc`.
- **Dependencies:** Resource consumer tests in winmm suite.
- **Integration role:** Covers non-WAV/AVI multimedia container handling.
- **Risks/quirks:** Codec/container demux behavior may vary across platform backends.
- **Study notes:** Fixture appears intentionally short; duration-sensitive assertions should remain tolerant.

## `sources/gaming/wine/dlls/winmm/tests/test_adpcm_ima_wav.wav`
- **Purpose:** WAV fixture for IMA ADPCM decode path.
- **Important symbols/config:** RIFF/WAVE with `fmt` tag for IMA ADPCM (`0x0011`), plus `fact` chunk.
- **Dependencies:** Played via `PlaySoundA(..., SND_RESOURCE)`.
- **Integration role:** Validates compressed WAV decoding in WinMM.
- **Risks/quirks:** ADPCM decoder support differs by driver/backend.
- **Study notes:** Keep header/chunk layout intact; ADPCM tests are format-sensitive.

## `sources/gaming/wine/dlls/winmm/tests/test_adpcm_ms.wav`
- **Purpose:** WAV fixture for Microsoft ADPCM path.
- **Important symbols/config:** RIFF/WAVE with ADPCM format (`0x0002`), coefficient/config data in `fmt`, `fact` chunk present.
- **Dependencies:** Resource playback tests.
- **Integration role:** Covers alternate ADPCM codec implementation from IMA ADPCM.
- **Risks/quirks:** Backend support inconsistencies are common.
- **Study notes:** Useful for validating `fmt`-extension parsing robustness.

## `sources/gaming/wine/dlls/winmm/tests/test_alaw.wav`
- **Purpose:** WAV fixture for G.711 A-law.
- **Important symbols/config:** `fmt` format tag `0x0006`, mono 8-bit style telephony payload, includes `fact`.
- **Dependencies:** Resource playback tests; wave format validation logic in `wave.c`.
- **Integration role:** Exercises legacy non-PCM WAV support.
- **Risks/quirks:** Some drivers only support limited sample-rate subsets for G.711.
- **Study notes:** Complements µ-law coverage for regression triage.

## `sources/gaming/wine/dlls/winmm/tests/test_gsm_ms.wav`
- **Purpose:** WAV fixture for GSM 6.10-in-WAV (`WAVE_FORMAT_GSM610` family).
- **Important symbols/config:** Format tag consistent with GSM MS (`0x0031`), includes `fact`.
- **Dependencies:** Resource playback tests.
- **Integration role:** Tests narrowband compressed speech decode path.
- **Risks/quirks:** Often unsupported on modern stacks; failures may be backend capability rather than parser bug.
- **Study notes:** Keep expectations tolerant when running across drivers.

## `sources/gaming/wine/dlls/winmm/tests/test_mp2.wav`
- **Purpose:** WAV wrapper carrying MP2-encoded audio.
- **Important symbols/config:** `fmt` indicates MPEG audio (`0x0050`), non-PCM compressed payload.
- **Dependencies:** `PlaySound` resource test (with tolerant assertion in `wave.c`).
- **Integration role:** Probes optional MP2 support.
- **Risks/quirks:** Explicitly known to be inconsistent across Windows versions/backends.
- **Study notes:** Expected to be flaky by design; check `broken()` handling before tightening assertions.

## `sources/gaming/wine/dlls/winmm/tests/test_mp3.wav`
- **Purpose:** WAV wrapper for MP3 payload (`WAVE_FORMAT_MPEGLAYER3`).
- **Important symbols/config:** `fmt` tag `0x0055`; comment history indicates manual `nAvgBytesPerSec` correction to avoid decoder crash paths.
- **Dependencies:** Resource playback tests and decoder behavior.
- **Integration role:** Regression guard for MP3-in-WAV parsing and playback.
- **Risks/quirks:** Header fields are intentionally curated; automated regeneration can reintroduce problematic values.
- **Study notes:** Preserve this fixture exactly unless decoder contract changes.

## `sources/gaming/wine/dlls/winmm/tests/test_mulaw.wav`
- **Purpose:** WAV fixture for G.711 µ-law.
- **Important symbols/config:** `fmt` format tag `0x0007`, telephony-style payload, includes `fact`.
- **Dependencies:** Resource playback and format-validation tests.
- **Integration role:** Companion to A-law coverage for non-PCM support matrix.
- **Risks/quirks:** Same backend/sample-rate support caveats as A-law.
- **Study notes:** Important for validating acceptance/rejection differences in direct vs mapped mode.

## `sources/gaming/wine/dlls/winmm/tests/test_s24_32le.wav`
- **Purpose:** WAV fixture for 24 valid bits in 32-bit container.
- **Important symbols/config:** Extended format with 32-bit samples and 24 valid bits (per `rsrc.rc` note), specifically crafted header.
- **Dependencies:** Resource playback tests (`todo_wine` tolerated in some backends).
- **Integration role:** Guards unusual but valid PCM layout handling.
- **Risks/quirks:** Frequently unsupported by some drivers; false negatives possible.
- **Study notes:** Critical edge case for `wBitsPerSample` vs `wValidBitsPerSample`.

## `sources/gaming/wine/dlls/winmm/tests/test_s24le.wav`
- **Purpose:** WAV fixture for packed 24-bit PCM.
- **Important symbols/config:** 24-bit sample depth with standard PCM/extensible framing.
- **Dependencies:** Resource playback tests.
- **Integration role:** Verifies baseline 24-bit PCM support path.
- **Risks/quirks:** Backend may reject 24-bit direct mode even if query succeeds.
- **Study notes:** Compare behavior with `test_s24_32le.wav` to isolate packing vs valid-bits issues.

## `sources/gaming/wine/dlls/winmm/tests/timer.c`
- **Purpose:** Tests WinMM multimedia timer APIs (`timeGetDevCaps`, `timeSetEvent`, periodic jitter characteristics, callback priority, timer ID lifecycle).
- **Important symbols/config:**  
  - `NUM_SAMPLES=100`, `times[]`, `testTimeProc` for interval stats.  
  - `test_priority` expects callback thread at `THREAD_PRIORITY_TIME_CRITICAL`.  
  - `test_timer_lifetime` probes timer pool size (~16), ID reuse, kill-in-callback, `TIME_KILL_SYNCHRONOUS`.
- **Dependencies:** WinMM timer APIs, Win32 threading/events, math (`sqrt`) for jitter reporting.
- **Integration role:** Regression coverage for scheduling behavior and legacy timer semantics.
- **Risks/quirks:** Timing tests are environment-sensitive (load/jitter); expected outcomes include multiple allowed error codes.
- **Study notes:** Useful when debugging timer backend emulation and callback threading policy.

## `sources/gaming/wine/dlls/winmm/tests/wave.c`
- **Purpose:** Large end-to-end test suite for wave output, playback callbacks, format validation, `PlaySound`/`sndPlaySound`, and compatibility across many audio formats and flags.
- **Important symbols/config:**  
  - Generators: `wave_generate_la` (440Hz tone), `wave_generate_silence`.  
  - Core exerciser: `wave_out_test_deviceOut()` covering callback modes (`EVENT/FUNCTION/THREAD`), queueing, position checks, pause/restart, header flag transitions.  
  - Format model: `validate_fmt`, `fill_wave_formats`, `test_formats` produce broad matrix of extensible/non-extensible corner cases.  
  - Resource playback: `test_PlaySound` hits embedded fixtures (`test_s24le.wav`, `test_mp3.wav`, etc.).
- **Dependencies:** WinMM (`waveOut*`, `PlaySound`, `sndPlaySound`, MMIO), KS audio GUIDs (`ksmedia.h`), Wine harness (`todo_wine`, `broken`, contexts).
- **Integration role:** Primary compatibility contract for Wine’s waveOut and PlaySound behavior versus Windows, including many ambiguous historical behaviors.
- **Risks/quirks:** High flakiness potential from hardware/backend diversity, interactive-mode branches, and intentionally permissive assertions for inconsistent native behavior.
- **Study notes:** Start debugging from helper functions (`mmsys_error`, `wave_out_error`, `wave_open_flags`) and `test_formats` expected-result logic.

## `sources/gaming/wine/dlls/winmm/tests/winmm_test.h`
- **Purpose:** Shared test utilities/constants for winmm test modules.
- **Important symbols/config:**  
  - Defines missing format flags (`WAVE_FORMAT_48*`, `WAVE_FORMAT_96*`) and driver message IDs (`DRV_QUERYDEVICEINTERFACE*`) when absent in headers.  
  - `win_formats[][4]` matrix (format flag, sample rate, bits, channels) used heavily by `wave.c`.  
  - Common function prototypes (`mmsys_error`, `wave_out_error`, converters).
- **Dependencies:** Included by `wave.c` and `timer.c` (and potentially sibling tests).
- **Integration role:** Centralizes compatibility shims and test format inventory.
- **Risks/quirks:** If matrix/constants drift from Windows expectations, many downstream assertions misreport.
- **Study notes:** Any new format-coverage expansion should begin here, then update call sites in `wave.c`.

