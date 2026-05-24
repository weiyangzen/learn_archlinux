# Research: sources/gaming/wine/dlls/quartz/tests/waveparser.c

Source group: `group-019363-19e7b344d6be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/quartz/tests/vmr9.c`

**Purpose**
- Comprehensive Wine conformance tests for DirectShow VMR9 (`CLSID_VideoMixingRenderer9`) across windowed, windowless, renderless, and mixer modes.
- Validates COM behavior, pin/media negotiation, filter state transitions, allocator/sample flow, event signaling, video window semantics, and D3D9 surface allocator integration.

**Important symbols/configuration**
- Construction/helpers: `create_vmr9()`, `set_mixing_mode()`, `create_graph()`, `get_refcount()`, `compare_media_types()`, `compare_double()`.
- COM/interface probes: `check_interface_()` + `check_interface` macros, heavy use of `todo_wine`, `broken`, `flaky_wine`.
- Test source filter scaffold: `struct testfilter` using `wine/strmbase` (`strmbase_filter`, `strmbase_source`) to feed frames.
- Frame injection/timing: `send_frame_time()`, `send_frame()`, worker thread + `IMemInputPin_Receive()`.
- Renderless presenter scaffold: `struct presenter` implementing `IVMRSurfaceAllocator9` and `IVMRImagePresenter9`.
- Core tested knobs:
  - Rendering modes: `VMR9Mode_Windowed`, `VMR9Mode_Windowless`, `VMR9Mode_Renderless`.
  - Mixer stream count via `IVMRFilterConfig9_SetNumberOfStreams()`.
  - Allocator props: `ALLOCATOR_PROPERTIES {cBuffers, cbBuffer, cbAlign, cbPrefix}`.
  - D3D surface flags/formats: `VMR9AllocFlag_*`, `D3DFMT_*`.
  - Window/message behaviors via `IVideoWindow`, `IOverlay`, and Win32 message pump.

**Dependencies**
- DirectShow/Quartz COM interfaces (`dshow.h`, `qedit.h`, `vmr9.h`, `videoacc.h`).
- Direct3D9 (`d3d9.h`) and device/surface lifecycle.
- Win32 windowing/messages (`CreateWindow`, `SendMessage`, `PeekMessage`, `EnumWindows`).
- Wine test/runtime infrastructure (`wine/test.h`, `wine/strmbase.h`).

**Integration role**
- Acts as a regression and parity suite for Wine’s VMR9 implementation under realistic graph wiring (source filter + VMR9 + media control/event flow).
- Confirms expected native quirks (e.g., mode change edge cases, allocator behavior, timing semantics) and documents current gaps via `todo_wine`.

**Risks**
- High flake potential from timing/threading (`WaitForSingleObject`, state transitions, receive blocking).
- UI/message-loop dependence can vary by host environment/focus behavior.
- D3D capability dependence (`E_NOINTERFACE`, skipped paths when device/video rendering unavailable).
- Some assertions intentionally tolerate native/Wine divergence (`broken`, `todo_wine`), so strict pass/fail interpretation requires context.

**Study notes**
- Read in layers: config/interfaces → pins/media types → runtime state/flush/EOS → window model → renderless allocator/presenter.
- `START_TEST(vmr9)` order is meaningful; early helpers establish assumptions reused by later integration-heavy tests.
- The file is both behavior spec and bug ledger: `todo_wine` markers indicate known implementation mismatches.

---

## FILE: `sources/gaming/wine/dlls/quartz/tests/waveparser.c`

**Purpose**
- Conformance tests for WAVE parser filter (`CLSID_WAVEParser`) covering COM exposure, pin topology changes after connection, media-type negotiation, and `IMediaSeeking`.

**Important symbols/configuration**
- Setup helpers: `create_wave_parser()`, `load_resource()` (writes `test.wav` from `RT_RCDATA` to temp file), `connect_input()` (AsyncReader → WAVE parser in a graph).
- Interface checks: `check_interface_()` and aggregation test (`test_outer`, custom `IUnknown`).
- Expected output format baseline: `WAVEFORMATEX` PCM mono 44.1kHz 8-bit (`expect_wfx`).
- Seeking validation includes:
  - Capability masks (`AM_SEEKING_*`).
  - Time formats (`TIME_FORMAT_MEDIA_TIME`, `TIME_FORMAT_SAMPLE`).
  - Duration/position/rate conversion and mutation via `SetPositions`.

**Dependencies**
- DirectShow COM (`dshow.h`) and waveform format definitions (`mmreg.h`).
- Embedded test resource (`test.wav`) must exist.
- Wine test macros for result and divergence tracking (`todo_wine`).

**Integration role**
- Verifies parser behavior both pre-connection and connected-to-reader states, including dynamic pin/media behavior.
- Serves as interoperability guard for downstream audio graphs depending on parser media-seeking and output type correctness.

**Risks**
- Temp-file helper uses a static path buffer and fixed resource name; parallel execution could contend on file path.
- Tests depend on resource correctness and file I/O success.
- Multiple `todo_wine` assertions indicate known gaps; behavior may intentionally differ from native at present.

**Study notes**
- Key behavioral pivot is `connect_input()`: many output-pin capabilities appear only after upstream reader connection.
- Pin enumeration/find-pin tests encode expected pin count/order transitions before vs. after connection.
- Seeking section is the most semantic: it defines accepted/rejected formats and expected positional math for this parser.

