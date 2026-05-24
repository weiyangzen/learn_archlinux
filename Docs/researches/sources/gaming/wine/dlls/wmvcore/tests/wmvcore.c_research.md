# Research: sources/gaming/wine/dlls/wmvcore/tests/wmvcore.c

Source group: `group-019828-3d5e35017d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wmvcore/tests/wmvcore.c`

**Purpose**
- Comprehensive Wine conformance test suite for `wmvcore` reader/writer/profile behavior, focused on API contracts, media type negotiation, streaming semantics, threading/callback behavior, and allocator hooks.
- Uses known embedded WMV resources (`test.wmv`, `test_rawvideo.wmv`) to validate deterministic stream/profile/output expectations.

**Important symbols and configuration**
- `test_wmv_duration = 20460000`: canonical expected duration used across sync/async timing checks.
- `compare_media_types()`: field-wise comparator avoiding `memcmp()` due to padding holes in `WM_MEDIA_TYPE`.
- Media-type builders: `init_audio_type()`, `init_video_type()` for format mutation tests.
- Resource loaders: `load_resource()` (temp file path) and `load_resource_as_stream()` (memory stream).
- Test doubles:
- `struct buffer` + `buffer_vtbl`: custom `INSSBuffer` implementation for allocator-path testing.
- `struct teststream` + `stream_vtbl`: custom `IStream` tracking input thread changes.
- `struct callback` + callback vtables (`IWMReaderCallback`, `IWMReaderCallbackAdvanced`, `IWMReaderAllocatorEx`): async state machine, event synchronization, thread assertions, timing assertions.
- Global lifecycle check: `outstanding_buffers` ensures custom-allocated sample buffers are released.
- Harness tuning: `winetest_mute_threshold = 3` to reduce noisy thread-related TODO logs.

**Dependencies**
- Windows Media SDK/COM interfaces: `IWMReader*`, `IWMSyncReader*`, `IWMWriter*`, `IWMProfile*`, `IWMOutputMediaProps`, allocator/callback interfaces.
- Win32 primitives: files, events, threads, temp paths, resources.
- Wine test framework macros: `ok`, `todo_wine`, `win_skip`, `winetest_push_context`.

**Integration role**
- Acts as regression/spec lock for Wine’s `wmvcore` implementation.
- Encodes native Windows-compatible return codes for many edge cases (`E_INVALIDARG`, `NS_E_INVALID_REQUEST`, `ASF_E_BUFFERTOOSMALL`, etc.).
- Covers both sync and async pipelines, including:
- interface exposure matrix,
- stream/output selection behavior,
- output setting get/set matrices,
- compressed vs decoded sample delivery,
- allocator registration and failure behavior,
- COM apartment behavior around async reader startup.

**Risks and fragility points**
- Heavy `todo_wine` coverage indicates known divergence from native behavior; results may evolve as implementation improves.
- Timing/thread tests can be flaky due to short waits (`100ms`/`1000ms`) and race-sensitive assertions.
- `load_resource()` uses a static temp filename path via `wcscat`; potential collision risk if parallelized.
- Some expectations are OS-version-sensitive and already coded with alternative accepted HRESULTs.
- Assertions around callback thread affinity and DeliverTime synchronization are especially race-prone.

**Study notes**
- Read by test cluster:
- Interface/constructor and utility APIs (`test_wm*interfaces`, URL/protection checks).
- Sync reader behavior (`*_settings`, `*_streaming`, `*_types`, allocator tests).
- Async reader behavior (`run_async_reader()` core flow plus selection/allocation/compressed variants).
- Keep an eye on semantic differences between `OnSample` (decoded) and `OnStreamSample` (compressed) paths.
- `START_TEST(wmvcore)` order matters; `test_async_reader_com_init()` intentionally runs before global `CoInitialize()`.

