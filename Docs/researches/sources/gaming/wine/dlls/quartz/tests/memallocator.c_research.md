# Research: sources/gaming/wine/dlls/quartz/tests/memallocator.c

Source group: `group-019360-8dd638507120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/quartz/tests/memallocator.c`

- **Purpose**: Unit-tests DirectShow `CLSID_MemoryAllocator` / `IMemAllocator` and `IMediaSample(2)` behavior in Quartz, including allocation properties, commit lifecycle, sample time/media-time semantics, and sample property flag mapping.
- **Important symbols/config**:
  - `create_allocator()` creates `IMemAllocator` via COM.
  - `test_properties()` validates `SetProperties`/`GetProperties` rules, commit/decommit state errors (`VFW_E_SIZENOTSET`, `VFW_E_ALREADY_COMMITTED`, `VFW_E_BUFFERS_OUTSTANDING`).
  - `test_commit()` checks idempotent `Commit`/`Decommit`, and sample validity after decommit.
  - `test_sample_time()` + `test_media_time()` verify separation of sample time vs media time and `AM_SAMPLE2_PROPERTIES.dwSampleFlags`.
  - `test_sample_properties()` covers media type attachment, `lActual`, preroll/discontinuity/sync flags, and persistence across reused samples.
- **Dependencies**: `dshow.h`, Wine test framework (`wine/test.h`), COM init/uninit, Quartz memory allocator implementation.
- **Integration role**: Regression contract for allocator/sample semantics used by filters and graph runtime; failures here can cascade into many Quartz filter tests.
- **Risks / edge cases**:
  - Explicit compatibility handling for old native behavior (`broken(...)`, disabled crashy path for old `quartz.dll`).
  - Sample state persistence across buffer reuse is non-obvious and easy to regress.
  - Distinct handling of “time not set” vs “no stop time” is strict.
- **Study notes**: This file is a baseline reference for expected `IMediaSample2` flag transitions and allocator state machine behavior.

---

## `sources/gaming/wine/dlls/quartz/tests/mpegaudio.c`

- **Purpose**: End-to-end behavior tests for `CLSID_CMpegAudioCodec` (MPEG audio decoder filter): COM surface, pin behavior, media negotiation, allocator negotiation, quality control, streaming/event behavior, and sample timestamp propagation.
- **Important symbols/config**:
  - Static media type fixtures: `mp1_mt`, `mp2_mt`, `mp3_mt0/1`, `pcm16ex_mt`.
  - `test_interfaces()`, `test_aggregation()`, `test_enum_pins()`, `test_find_pin()`, `test_pin_info()`, `test_enum_media_types()`.
  - Custom harness:
    - `struct testqc` to capture `IQualityControl::Notify` routing.
    - `struct testfilter` (`strmbase_filter/source/sink`) as synthetic upstream/downstream peers.
  - `test_connect_pin()` is the main integration scenario (graph creation, connect/disconnect in stop/pause states, wildcard media matching, sink enumeration behavior).
  - `test_sample_processing()` and `test_streaming_events()` validate decode output size/timing and flush/EOS/new-segment behavior.
- **Dependencies**: `dshow.h`, `mmreg.h`, `ks*.h`, `wine/strmbase.h`, COM filter graph (`CLSID_FilterGraph`), allocator (`CLSID_MemoryAllocator`), Wine test macros.
- **Integration role**: Defines expected decoder contract against graph manager, custom pins, and downstream sinks; acts as interoperability spec for connection and runtime streaming.
- **Risks / edge cases**:
  - Multiple `todo_wine` markers indicate known Wine/native mismatches.
  - Strict assumptions about output sizes/timestamps from crafted MPEG headers.
  - Many state-dependent HRESULT expectations (`VFW_E_NOT_STOPPED`, `VFW_E_NOT_CONNECTED`, `VFW_E_NO_ACCEPTABLE_TYPES`) are easy to break during refactors.
- **Study notes**: Good map of how decoder pins should negotiate PCM output and how quality notifications are routed depending on upstream sink/source wiring.

---

## `sources/gaming/wine/dlls/quartz/tests/mpeglayer3.c`

- **Purpose**: Parallel test suite to `mpegaudio.c`, but targeting the MPEG Layer-3 decoder (`CLSID_mpeg_layer3_decoder`) and its distinct acceptance/format/output behavior.
- **Important symbols/config**:
  - Defines private CLSID with `DEFINE_GUID(CLSID_mpeg_layer3_decoder, ...)`.
  - Reuses similar harness patterns (`testqc`, `testfilter`, `strmbase_*` peers) and test structure.
  - Input acceptance differs: MP3-focused (`mp3_mt1` accepted; MPEG1 layer1/2 inputs rejected in `test_media_types()`).
  - Output expectations in `test_sample_processing()` allow variant native/Wine output frame sizing (`2304/9216`, `2304/4608`) and corresponding stop times.
  - Allocator expectations in `test_source_allocator()` also allow version-dependent behaviors (8x4 or 16x1 style buffer policies).
- **Dependencies**: Same DirectShow/KS/strmbase test stack as `mpegaudio.c`, plus locally defined decoder CLSID.
- **Integration role**: Captures MP3 decoder-specific compatibility envelope while retaining same graph/pin/quality-control contract checks.
- **Risks / edge cases**:
  - Explicit dual-acceptance assertions for older/newer behavior suggest unstable implementation variance.
  - Relaxed `S_OK || S_FALSE` assertions around flush/event paths indicate platform differences.
  - High duplication with `mpegaudio.c` can hide divergence bugs if one file updates and the other doesn’t.
- **Study notes**: Compare directly with `mpegaudio.c` to isolate intended behavioral deltas between generic MPEG audio and dedicated layer-3 decoder.

---

## `sources/gaming/wine/dlls/quartz/tests/mpegsplit.c`

- **Purpose**: Comprehensive tests for `CLSID_MPEG1Splitter`: interface support, dynamic pin exposure, media type enumeration/acceptance, stream selection, seeking, runtime streaming, large-file duration handling, and parser read-position behavior.
- **Important symbols/config**:
  - `load_resource()` writes embedded test assets (`test.mp3`, `test.mpg`, `test2.mpg`, `test.wav`) to temp files.
  - `connect_input()` wires `AsyncReader` output to splitter input in a graph.
  - Splitter harness `struct testfilter` includes both source/sink plus `IAsyncReader` proxy and EOS event tracking.
  - `test_media_types()` deeply validates input/output media type tuples and format blocks (`MPEG1WAVEFORMAT`, `MPEGLAYER3WAVEFORMAT`).
  - `test_seeking()` validates `IMediaSeeking` capabilities, formats, position APIs, and rate behavior.
  - `test_streaming()`, `test_video_file()`, `test_large_file()`, `test_video_read_position()` verify actual packet flow, EOS/new-segment delivery, dual audio/video output, large-duration math, and reader consumption semantics.
  - `test_streamselect()` validates `IAMStreamSelect` count/info mapping to audio/video pins.
- **Dependencies**: `dshow.h`, `mmreg.h`, `wine/strmbase.h`, resource-based media fixtures, temp-file Win32 APIs, `AsyncReader`, filter graph.
- **Integration role**: Serves as a high-value integration spec for splitter behavior inside real graph topologies (reader -> splitter -> custom sinks), including parser, demux, and control-plane APIs.
- **Risks / edge cases**:
  - Heavy reliance on embedded media samples and exact byte counts/timestamps can be brittle across parser changes.
  - Many `todo_wine` checks mark known deviations vs native.
  - Manual temp-file/resource lifecycle adds failure modes (I/O, cleanup, missing resources).
  - Dynamic pin count before/after connect is stateful and easy to regress.
- **Study notes**: This is the strongest behavioral reference for splitter correctness; especially useful for debugging regressions in seeking, stream selection, and demux output typing.

