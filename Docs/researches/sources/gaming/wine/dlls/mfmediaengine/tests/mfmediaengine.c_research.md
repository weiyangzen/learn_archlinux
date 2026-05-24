# Research: sources/gaming/wine/dlls/mfmediaengine/tests/mfmediaengine.c

Source group: `group-019014-3db240a34ba6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/mfmediaengine/tests/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mfmediaengine/tests/Makefile.in)
- Purpose: Declares the Wine test DLL build for `mfmediaengine` tests.
- Important configuration: `TESTDLL = mfmediaengine.dll`; `SOURCES` includes `mfmediaengine.c` and `resource.rc`.
- Dependencies: Links against `ole32`, `mf`, `mfplat`, `oleaut32`, `mfuuid`, `uuid`, `dxguid`, matching COM/Media Foundation/DXGI usage in tests.
- Integration role: Entry point for compiling this test module into Wine’s test suite.
- Risks: Import list tightly couples tests to MF and graphics stack presence; missing components can cause skips/failures.
- Study notes: Use this file to confirm link-time prerequisites when adding new test coverage.

## [sources/gaming/wine/dlls/mfmediaengine/tests/i420-64x64.avi](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mfmediaengine/tests/i420-64x64.avi)
- Purpose: Embedded media fixture used for deterministic media-engine playback/seek/frame-transfer tests.
- Important data characteristics visible in dump: RIFF AVI container, `64x64` video stream tagged `I420`, plus audio stream; indexed chunks (`idx1`) present.
- Dependencies: Consumed through Media Foundation byte streams (`SetSourceFromByteStream`) and decoded by MF pipeline under test.
- Integration role: Drives tests for video frame transfer, stream counting, duration/seekability, effects pipeline, and audio session behavior.
- Risks: Binary fixture is opaque in review; codec/container support differences across Windows/Wine backends can trigger `todo_wine` or skips.
- Study notes: Keep fixture stable; any regeneration can invalidate expected frame checksum comparisons and timing assertions.

## [sources/gaming/wine/dlls/mfmediaengine/tests/mfmediaengine.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mfmediaengine/tests/mfmediaengine.c)
- Purpose: Comprehensive Wine conformance tests for `IMFMediaEngine`/`IMFMediaEngineEx` behavior across lifecycle, playback, rendering, effects, extension hooks, and error semantics.
- Important symbols/configuration:
  - Loader/function pointers: `pMFCreateDXGIDeviceManager`, `pD3D11CreateDevice`, `init_functions()`.
  - Core helpers: `create_media_engine()`, `create_d3d11_device()`, ref/interface checks, RGB dump/compare utilities.
  - Notify implementations: `media_engine_notify`, `test_transfer_notify`, `test_seek_notify` (event-driven assertions).
  - Mock components: `test_transform` (`IMFTransform`) for effect pipeline validation; `test_extension` (`IMFMediaEngineExtension`) for resolver integration; `unseekable_stream` wrapper to alter bytestream capabilities.
  - Main test blocks: factory/create/shutdown/playback-rate/mute/error/time-range/byte-stream/audio-config/transfer-frame/effects/duration/seekable/set-current-time.
  - Entry: `START_TEST(mfmediaengine)` does `CoInitialize`, `MFStartup`, runs all tests, then `MFShutdown`.
- Dependencies:
  - COM + MF stack (`mfapi/mfidl/mfmediaengine`), DXGI/D3D11, WIC, MMDevice/audio session APIs.
  - Resource-backed fixtures (`i420-64x64.avi`, `rgb32frame.bmp`) loaded via Win32 resources.
- Integration role: Validates Wine compatibility against Windows-observed behavior, including version-specific `broken(...)` expectations and `todo_wine` markers.
- Risks:
  - Hardware/environment sensitivity: GPU device creation, audio endpoint availability, async timing.
  - Known flakiness explicitly noted (`Sleep`, `flaky_wine`, missing `TIMEUPDATE` in Wine path).
  - Behavior drift across Windows versions handled via conditional expectations; fragile if assertions are over-tightened.
- Study notes:
  - Focus first on `create_media_engine()`, notify callbacks, and transfer-frame tests to understand the async control flow.
  - Track where tests assert exact HRESULTs vs `broken/todo_wine` to identify intended Wine gaps.
  - When extending tests, mirror existing pattern: setup callback/events, assert event ordering, then verify shutdown/refcount cleanup.

## [sources/gaming/wine/dlls/mfmediaengine/tests/resource.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mfmediaengine/tests/resource.rc)
- Purpose: Registers binary test assets as `RCDATA` resources for in-test loading.
- Important configuration:
  - `i420-64x64.avi RCDATA i420-64x64.avi`
  - `rgb32frame.bmp RCDATA rgb32frame.bmp`
  - `@makedep` hints ensure build dependency tracking.
- Dependencies: Used by `FindResourceW`/`LoadResource` in test code.
- Integration role: Makes fixtures self-contained in the test DLL, avoiding external runtime file dependencies.
- Risks: If asset names/types change, resource lookup in tests fails immediately.
- Study notes: Comments document fixture generation pipeline and provenance of expected frame output.

## [sources/gaming/wine/dlls/mfmediaengine/tests/rgb32frame.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mfmediaengine/tests/rgb32frame.bmp)
- Purpose: Golden-reference frame used for pixel-diff validation of `TransferVideoFrame`.
- Important data characteristics visible in header: BMP magic (`BM`), `64x64`, 32bpp layout consistent with test expectations.
- Dependencies: Compared against GPU/WIC-transferred frame buffers via `check_rgb32_data()` and `compare_rgb32()`.
- Integration role: Anchors deterministic image correctness checks after decode/color conversion.
- Risks: Any media pipeline/decoder/color-space change can alter pixels and break strict `res == 0` assertions.
- Study notes: This file must remain aligned with the AVI fixture and Windows-baselined output; regenerate both together when updating fixture source.

