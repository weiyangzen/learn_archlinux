# Research: sources/gaming/wine/dlls/quartz/tests/test_cinepak.avi

Source group: `group-019361-e4902cd30dab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/quartz/tests/mpegvideo.c`
- **Purpose:** End-to-end unit/regression tests for Quartz MPEG video decoder (`CLSID_CMpegVideoCodec`) covering COM behavior, pin/media negotiation, allocator behavior, sample delivery, and streaming events.
- **Important symbols/configuration:** `MPEG1VIDEOINFO_12`, `mpeg_mt`, `yuy2_mt`, `video_types[]` (native vs Wine support matrix), `testqc` (quality-control probe), `testfilter` (custom strmbase source/sink harness), `dynamic_format` (runtime format change path), and top-level test functions like `test_connect_pin()`, `test_sample_processing()`, `test_streaming_events()`.
- **Dependencies:** DirectShow COM interfaces (`IBaseFilter`, `IPin`, `IMemInputPin`, `IMemAllocator`, `IMediaSample`, `IQualityControl`, `IFilterGraph2`, `IMediaControl`), Wine `strmbase` helper framework, and `wine/test.h` assertions.
- **Integration role:** Acts as high-coverage behavioral contract for Quartz decoder compatibility and Wine/native parity (with explicit `todo_wine` and platform-conditional expectations).
- **Risks:** Very stateful COM/refcount tests can be brittle; timing/allocator/sample-size edge cases differ between native and Wine; hardcoded MPEG byte stream and expected timestamp quirks may break with internal decoder changes.
- **Study notes:** Read in this order for fastest understanding: static media-type definitions -> helper harness (`testfilter`, `testqc`) -> lifecycle/interface tests -> `test_connect_pin()` (main orchestration and most cross-cutting assertions).

## FILE: `sources/gaming/wine/dlls/quartz/tests/passthrough.c`
- **Purpose:** Focused aggregation test for `CLSID_SeekingPassThru` to verify correct inner/outer `IUnknown` routing.
- **Important symbols/configuration:** `test_outer` (`outer_QueryInterface/AddRef/Release`), `test_iid`, `test_aggregation()`.
- **Dependencies:** COM creation via `CoCreateInstance`, DirectShow `ISeekingPassThru`, Wine test macros.
- **Integration role:** Guards COM aggregation semantics for seeking passthrough object independently of graph/pin runtime behavior.
- **Risks:** Narrow coverage (aggregation only); won’t detect seeking logic regressions beyond COM identity/delegation.
- **Study notes:** Compare this pattern with similar aggregation tests in other Quartz components (`systemclock.c`, `mpegvideo.c`) to see shared COM contract expectations.

## FILE: `sources/gaming/wine/dlls/quartz/tests/rsrc.rc`
- **Purpose:** Resource manifest embedding media fixtures used by Quartz tests.
- **Important symbols/configuration:** `RCDATA` entries for `test.avi`, `test.mpg`, `test.mp3`, `test.wav`, `test2.mpg`, `test_cinepak.avi`, `test_32bpp.avi`; inline ffmpeg generation commands; `@makedep` markers.
- **Dependencies:** Windows resource compilation and build-time availability of fixture files.
- **Integration role:** Central fixture registry tying binary samples to test binaries reproducibly.
- **Risks:** Fixture drift if regenerated with different ffmpeg versions/options; codec behavior can change subtly.
- **Study notes:** Treat ffmpeg command comments as canonical fixture spec; they define expected stream properties for corresponding test assertions.

## FILE: `sources/gaming/wine/dlls/quartz/tests/systemclock.c`
- **Purpose:** Unit tests for `CLSID_SystemClock` (`IReferenceClock`) including interfaces, aggregation, time monotonicity/granularity, and advise scheduling.
- **Important symbols/configuration:** `create_system_clock()`, `test_interfaces()`, `test_aggregation()`, `test_get_time()`, `test_advise()`; event/semaphore-based checks for `AdviseTime`/`AdvisePeriodic`.
- **Dependencies:** DirectShow `IReferenceClock`, Win32 timing/sync APIs (`timeGetTime`, `Sleep`, `CreateEvent`, `CreateSemaphore`, `WaitForSingleObject`).
- **Integration role:** Validates clock behavior used broadly by filter graphs, synchronization, and scheduling.
- **Risks:** Timing-window assertions may be flaky on slow/loaded environments; coarse clock granularity assumptions are platform-sensitive.
- **Study notes:** Pay attention to expected HRESULT nuances (`S_OK` vs `S_FALSE`) and invalid-argument paths in advise APIs.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test.avi`
- **Purpose:** Binary AVI fixture for video-path tests.
- **Important symbols/configuration:** RIFF/AVI container with `I420` stream metadata visible in header dump; includes multiple `00dc` chunks and `idx1`.
- **Dependencies:** Consumed via resource embedding from `rsrc.rc`.
- **Integration role:** Provides deterministic raw-video sample for parser/demux/decoder-related test cases.
- **Risks:** Binary fixture is opaque in-source; corruption/regeneration changes are hard to review via text diff.
- **Study notes:** Use `rsrc.rc` ffmpeg command as authoritative source for intended properties (32x24, low frame rate test clip).

## FILE: `sources/gaming/wine/dlls/quartz/tests/test.mp3`
- **Purpose:** Binary MP3 audio fixture for audio handling tests.
- **Important symbols/configuration:** Contains ID3 header and encoded MP3 frames (LAME/ffmpeg-origin metadata visible).
- **Dependencies:** Loaded from resources.
- **Integration role:** Exercises MP3 demux/decode paths with a short synthetic tone source.
- **Risks:** Encoder/version-dependent frame/header differences can affect strict parser expectations.
- **Study notes:** Fixture intent (duration/bitrate/frequency/no Xing) is documented in `rsrc.rc`, not in this binary blob.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test.mpg`
- **Purpose:** Binary MPEG program stream fixture (video + audio) for MPEG-related tests.
- **Important symbols/configuration:** MPEG start codes (`0x000001..`) visible; resource comment defines MPEG1 video + MP2 audio at 32x24, 25fps, short duration.
- **Dependencies:** Embedded resource fixture.
- **Integration role:** Used by Quartz tests that need real MPEG PS structure beyond synthetic in-memory buffers.
- **Risks:** Parser behavior may vary with subtle muxing differences if regenerated.
- **Study notes:** Distinguish from `mpegvideo.c`’s inline elementary stream bytes, which target decoder behavior directly.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test.wav`
- **Purpose:** Binary WAV fixture for PCM audio-path tests.
- **Important symbols/configuration:** RIFF/WAVE with `fmt` PCM details visible; `rsrc.rc` specifies mono `pcm_u8`, 44.1 kHz, short tone.
- **Dependencies:** Resource embedding.
- **Integration role:** Baseline uncompressed audio sample for simpler decode/render test paths.
- **Risks:** Low risk relative to compressed fixtures, but binary corruption remains hard to inspect in diffs.
- **Study notes:** Good control sample when comparing compressed vs uncompressed behavior in Quartz tests.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test2.mpg`
- **Purpose:** Second MPEG program stream fixture with different dimensions/duration/audio settings.
- **Important symbols/configuration:** `rsrc.rc` defines 64x48 video, longer duration, MP2 audio at different sample rate/bitrate.
- **Dependencies:** Resource embedding.
- **Integration role:** Expands coverage for MPEG handling beyond the smaller `test.mpg` profile.
- **Risks:** Same mux/encoder drift risk as other compressed fixtures.
- **Study notes:** Use alongside `test.mpg` to study behavior changes with larger frame size and longer stream.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test_32bpp.avi`
- **Purpose:** Binary AVI raw RGB32 fixture for pixel-format/orientation-related test scenarios.
- **Important symbols/configuration:** AVI headers indicate 32-bit video; `rsrc.rc` command includes `vflip` and `-flipped_raw_rgb 1`.
- **Dependencies:** Resource embedding.
- **Integration role:** Validates handling of 32bpp raw frames and flipped orientation cases.
- **Risks:** Orientation assumptions are easy to regress; fixture-driven failures can be non-obvious without visual decode.
- **Study notes:** This is the key fixture when investigating top-down vs bottom-up frame interpretation issues.

## FILE: `sources/gaming/wine/dlls/quartz/tests/test_cinepak.avi`
- **Purpose:** Binary AVI fixture encoded with Cinepak (`cvid`) for legacy codec coverage.
- **Important symbols/configuration:** AVI stream type shows `cvid`; `rsrc.rc` defines 32x24 Cinepak test clip.
- **Dependencies:** Resource embedding and codec support in test environment.
- **Integration role:** Ensures Quartz test suite includes non-raw, legacy compressed AVI codec path.
- **Risks:** Codec availability/behavior may vary across environments; compressed binary diffs are hard to audit.
- **Study notes:** Useful for separating container parsing issues from codec-specific decode behavior in AVI tests.

