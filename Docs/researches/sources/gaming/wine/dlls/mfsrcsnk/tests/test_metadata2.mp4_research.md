# Research: sources/gaming/wine/dlls/mfsrcsnk/tests/test_metadata2.mp4

Source group: `group-019024-b696b79151ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/Makefile.in`
- **Purpose:** Builds the `mfsrcsnk` Wine test DLL for Media Foundation source/sink behavior coverage.
- **Important configuration:** `TESTDLL = mfsrcsnk.dll`; links against `ole32`, `mfsrcsnk`, `mfplat`, `mf`, `uuid`, `mfuuid`; compiles `mfsrcsnk.c` and `resource.rc`.
- **Dependencies:** Wine test harness + Media Foundation/COM import libs.
- **Integration role:** Entry point wiring so fixture resources (`.avi`, `.mp4`) and test code are packaged together.
- **Risks:** Missing/incorrect imports would fail linking of MF COM/service calls used heavily in tests.
- **Study notes:** Small but critical for test-runtime linkage surface; treat as authoritative dependency manifest for this test suite.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/mfsrcsnk.c`
- **Purpose:** Conformance/regression tests for Media Foundation source/sink paths in Wine (`WAVE` sink, byte-stream handlers, event flow, rate/thinning, metadata parsing, lifetime rules).
- **Important symbols/configuration:**
  - Utility helpers: `debugstr_time`, `check_interface_`, `get_refcount`.
  - Sink coverage: `test_wave_sink()` validates creation, fixed stream behavior, interfaces (`IMFMediaEventGenerator`, `IMFFinalizableMediaSink`, `IMFClockStateSink`), and shutdown error contracts.
  - Async source creation infra: `source_create_callback` + `create_source()` wraps `IMFByteStreamHandler_BeginCreateObject/EndCreateObject`.
  - Event callback infra: `test_callback`, `next_media_event_()`, `wait_media_event_()` for async event assertions.
  - Rate/thinning validation: `test_sample_times_at_rate()` + `test_thinning()` use `IMFRateControl` and expected sample timestamp/duration sequences.
  - Metadata precedence check: `test_mp4_extra_metadata()` verifies `MF_MT_PIXEL_ASPECT_RATIO` behavior for avcC vs `pasp`.
  - End-of-presentation lifecycle: `test_end_of_presentation()`.
  - Refcount/lifetime check: `test_release()`.
  - Suite bootstrap: `START_TEST(mfsrcsnk)` with `MFStartup/MFShutdown`.
- **Dependencies:** COM (`CoCreateInstance`), MF core interfaces/services, Wine test macros (`ok`, `todo_wine`, `win_skip`, platform branching), embedded RCDATA fixtures.
- **Integration role:** Defines expected Windows behavior and known Wine gaps for `mfsrcsnk` and MF byte-stream plugins; acts as executable spec for compatibility.
- **Risks:**
  - Timing-sensitive waits (`WaitForSingleObject` with short timeouts) may be flaky under load.
  - `todo_wine`/platform-conditional assertions can hide regressions if not revisited.
  - Hardcoded sample timings assume fixture determinism and specific decoding/rate semantics.
  - Manual async callback management is correct but fragile to refcount mistakes in future edits.
- **Study notes:** Key file for understanding MF event ordering contracts and how Wine tracks Windows behavior deltas over time.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/resource.rc`
- **Purpose:** Embeds media fixtures as RCDATA for deterministic, self-contained tests.
- **Important symbols/configuration:**
  - `test_thinning.avi`, `test_metadata.mp4`, `test_metadata2.mp4` declared as RCDATA.
  - `@makedep` annotations make fixture files build dependencies.
  - Comments document exact generation/edit process (GStreamer/ffmpeg/manual atom edit).
- **Dependencies:** Windows resource system (`FindResourceW`/`LoadResource`) and fixture files on disk at build time.
- **Integration role:** Supplies byte streams used by `create_resource_byte_stream()` in `mfsrcsnk.c`.
- **Risks:** Manual binary editing steps (especially `pasp` manipulation) are hard to reproduce and can drift.
- **Study notes:** The comments are part of test provenance; preserve them when updating fixtures.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/test_metadata.mp4`
- **Purpose:** Fixture for MP4 metadata parsing when `pasp` is absent.
- **Important symbols/configuration (observable):**
  - MP4 brands include `mp42`, `iso2`, `avc1`, `mp41`.
  - Video sample entry `avc1` with `avcC` present; visible track dimensions appear `64x64`.
  - No visible `pasp` atom in provided dump, matching test intent.
- **Dependencies:** Consumed via MPEG4 byte-stream handler plugin path in tests.
- **Integration role:** Baseline case where pixel aspect ratio should come from H.264 SPS metadata (via `avcC`) per test expectations.
- **Risks:** Binary fixture corruption or silent regeneration with different encoder flags can invalidate expected metadata.
- **Study notes:** Treat as immutable golden sample; any re-encode likely changes atom layout and test meaning.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/test_metadata2.mp4`
- **Purpose:** Fixture for MP4 metadata precedence when both `avcC` and `pasp` aspect-ratio sources exist.
- **Important symbols/configuration (observable):**
  - Similar MP4/H.264 structure to `test_metadata.mp4`.
  - Contains explicit `pasp` atom with values consistent with `15:16` (`0x0000000f`, `0x00000010`) as referenced by test assertions.
- **Dependencies:** Parsed by MPEG4 byte-stream handler in `test_mp4_extra_metadata()`.
- **Integration role:** Verifies precedence rule: `pasp` should override aspect ratio implied by SPS.
- **Risks:** If atom editing is redone incorrectly, precedence test may fail for wrong reason (bad fixture, not parser logic).
- **Study notes:** Pair with `test_metadata.mp4`; together they define a two-case metadata precedence matrix.

### FILE: `sources/gaming/wine/dlls/mfsrcsnk/tests/test_thinning.avi`
- **Purpose:** Fixture driving rate/thinning/event-order tests on AVI media source path.
- **Important symbols/configuration (observable):**
  - RIFF/AVI container with H.264 (`vids`/`H264`) video stream.
  - Header fields indicate `64x64` frame size and indexed sample chunks (`idx1`).
  - Embedded encoder string shows x264 settings with frequent keyframes (`keyint=5`), useful for thinning behavior checks.
- **Dependencies:** Loaded through `CLSID_AVIByteStreamPlugin` in `test_thinning()`, `test_end_of_presentation()`, and `test_release()`.
- **Integration role:** Deterministic source for validating sample timestamps, thin-mode transitions, EOS/presentation events, and refcount/lifetime paths.
- **Risks:** Extremely sensitive to frame structure/keyframe cadence; replacing file with “equivalent” encode may break timestamp/thinning assertions.
- **Study notes:** This is the core behavioral fixture for source-rate tests; preserve byte-identical content unless tests are explicitly rebaselined.

