# Research: sources/gaming/wine/dlls/quartz/tests/videorenderer.c

Source group: `group-019362-66a9f1482564`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/quartz/tests/videorenderer.c`

- **Purpose:** End-to-end unit/integration tests for Quartz `CLSID_VideoRenderer` behavior across COM identity, pin/media negotiation, allocator flow, state transitions, EOS/flushing, event emission, frame timing, window/control APIs (`IVideoWindow`, `IBasicVideo`, `IOverlay`), and unconnected graph semantics.
- **Important symbols/configuration:**
- `create_video_renderer()`, `create_graph()`, `compare_media_types()`, `get_refcount()`: common test scaffolding.
- `test_interfaces()`, `test_aggregation()`: COM surface contract (including aggregation edge cases with fake outer unknown).
- `testfilter` + `strmbase_filter/source` + custom `IMediaSeeking`: synthetic upstream source for deterministic connect/receive timing tests.
- Threaded sample injection: `send_frame_time()`, `frame_thread()`, `join_thread()` to probe blocking behavior in `Receive()`.
- State/event helpers: `check_event_code()`, `check_ec_complete()`, `check_ec_userabort()`.
- Extensive `todo_wine`/`flaky_wine` markers capture known Wine-vs-Windows mismatches.
- **Dependencies:**
- DirectShow/Quartz COM interfaces (`IBaseFilter`, `IPin`, `IMemInputPin`, `IMediaControl`, `IMediaEvent`, `IBasicVideo`, `IVideoWindow`, etc.).
- Wine test harness (`wine/test.h`) and strmbase helpers (`wine/strmbase.h`).
- Win32 window/message APIs (`CreateWindow`, `SendMessage`, `PeekMessage`, style/state queries).
- **Integration role in repo:**
- Acts as regression spec for Wine’s classic Video Renderer implementation.
- Validates interoperability with graph manager and upstream pins, especially timing-sensitive behaviors (pause/run/flush/EOS) that often regress in renderer work.
- Documents expected HRESULT-level compatibility behavior, including intentionally unimplemented/partial areas.
- **Risks / fragile areas highlighted by tests:**
- Timing/thread sensitivity (`WaitForSingleObject` timeouts, sample delivery races) can cause flaky CI outcomes.
- Window activation/top-window assertions are OS/window-manager sensitive (`flaky_wine` hints this).
- Multiple `todo_wine` expectations indicate known contract gaps; changing renderer internals may flip these unexpectedly.
- EOS + flush ordering and pause-intermediate semantics are nuanced and easy to break.
- **Study notes:**
- Good map of legacy DirectShow renderer contract details not obvious from headers.
- `test_sample_time()` comments clarify timestamp semantics and late-frame handling assumptions.
- `test_video_window_*` and `test_basic_video_*` form a practical reference for expected property/state coupling between `IBasicVideo` and `IVideoWindow`.

## `sources/gaming/wine/dlls/quartz/tests/vmr7.c`

- **Purpose:** Comprehensive tests for `CLSID_VideoMixingRenderer` (VMR-7) in windowed/windowless/renderless modes, including mode config, interface exposure matrix, pin topology changes in mixing mode, allocator behavior, video/window APIs, and renderless presenter/surface-allocation contracts.
- **Important symbols/configuration:**
- `create_vmr7(mode)`, `set_mixing_mode()`: renderer mode and stream-count setup.
- Shared contract tests (`test_interfaces`, `test_aggregation`, pin/media/state suites) adapted for VMR naming (`VMR Input0`, optional `Input1` in mixing mode).
- Custom `testfilter` source via `strmbase` for deterministic graph connection and sample injection.
- Renderless path test harness:
- `struct presenter` implementing `IVMRSurfaceAllocator` + `IVMRImagePresenter`.
- `allocator_AllocateSurface()/PrepareSurface()/FreeSurface()` and `presenter_PresentImage()` validate callbacks, surface chains, aspect/native size propagation, and sequencing.
- Default presenter validation via `CLSID_AllocPresenter` (`test_default_presenter_allocate/window`).
- `compare_double()` used for tolerant floating-point frame-time assertions.
- **Dependencies:**
- DirectShow + VMR7 interfaces (`IVMRFilterConfig`, `IVMRWindowlessControl`, `IVMRSurfaceAllocatorNotify`, etc.).
- DirectDraw 7 (`d3d9.h` included but DirectDraw is exercised) for surface creation and caps checks.
- Win32 window/message loop APIs.
- Wine strmbase and test macros.
- **Integration role in repo:**
- Primary behavioral spec for Wine’s VMR-7 implementation across all rendering modes.
- Bridges Quartz graph behavior with lower-level DirectDraw allocator/presenter expectations.
- Guards against regressions in mode-dependent interface availability and allocator lifecycle.
- **Risks / fragile areas highlighted by tests:**
- Heavy platform variance handling (`todo_wine`, explicit Windows 7 quirks, capability-dependent skips) suggests non-uniform host behavior.
- Mixing mode depends on DirectDraw caps (`VFW_E_DDRAW_CAPS_NOT_SUITABLE`) and may be unavailable.
- Renderless tests are callback-order and surface-count sensitive; allocator implementation changes can break many assertions.
- Disconnect/state behavior includes known broken Windows semantics (documented in comments), so “correctness” can be counterintuitive.
- **Study notes:**
- Strong reference for mode-specific interface matrix (windowed vs windowless vs renderless).
- Renderless tests are especially useful for understanding VMR allocator/presenter handshake and expected `VMRALLOCATIONINFO` semantics.
- Compare with `videorenderer.c` to isolate generic renderer expectations vs VMR-specific behavior.

