# Research: sources/gaming/wine/dlls/qcap/tests/smartteefilter.c

Source group: `group-019345-54dfd2f5820a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/qcap/tests/smartteefilter.c`

- **Purpose**
  - Comprehensive Wine unit tests for DirectShow `CLSID_SmartTee` behavior: COM identity/aggregation, pin model (`Input`/`Capture`/`Preview`), media-type negotiation, graph connection semantics, state transitions, and streaming event propagation.

- **Important symbols / configuration**
  - `create_smart_tee()`: central factory helper (`CoCreateInstance` with `IID_IBaseFilter`).
  - `check_interface_()` + `check_interface` macro: validates expected `QueryInterface` support matrix.
  - `test_aggregation()`: verifies COM aggregation rules with custom outer unknown (`test_outer`, `outer_QueryInterface/AddRef/Release`, `test_iid`).
  - `struct testfilter` + `strmbase_*` ops (`testfilter_ops`, `testsource_ops`, `testsink_ops`): in-test synthetic source/sink filters to drive connection and streaming scenarios.
  - Event-driven assertions: `sample_event`, `segment_event`, `eos_event`; counters `got_begin_flush`, `got_end_flush`.
  - Heavy use of `todo_wine` marks expected divergences from native Windows behavior.

- **Dependencies**
  - DirectShow/COM APIs via `dshow.h` (`IBaseFilter`, `IPin`, `IFilterGraph2`, `IMediaControl`, `IMemInputPin`, `IMemAllocator`, `IMediaSample`).
  - Wine test/infra: `wine/test.h`, `wine/strmbase.h`.
  - Windows sync/memory APIs (`CreateEventW`, `WaitForSingleObject`, `CoTaskMemFree`).

- **Integration role**
  - Acts as executable spec for Wine qcap Smart Tee implementation.
  - Defines expected return codes and state machine behavior for graph managers and downstream filters.
  - Protects regressions in reference counting, allocator negotiation, flush/EOS/new-segment forwarding, and preview-vs-capture timestamp handling.

- **Risks / fragility**
  - Timing-sensitive waits (`1000ms`) can be flaky under slow CI.
  - Some assertions intentionally tolerate current Wine mismatches (`todo_wine`), so true regressions may hide behind expected-fail markers.
  - Custom `compare_media_types()` assumes valid `pbFormat/cbFormat` pairing; malformed media types could cause unsafe memcmp usage in principle.
  - Behavior around shared allocator is called out as FIXME, indicating potential architectural mismatch.

- **Study notes**
  - Best entry points: `test_connect_pin()` (negotiation and wildcard matching) and `test_streaming()` (runtime sample/segment/flush/EOS semantics).
  - `test_unconnected_filter_state()` captures Smart Tee’s specific paused-state result (`VFW_S_CANT_CUE`) when unconnected.
  - Aggregation test clarifies identity split: inner `IUnknown` vs delegating interface QI through outer unknown.

---

## FILE: `sources/gaming/wine/dlls/qcap/tests/videocapture.c`

- **Purpose**
  - Hardware-backed unit tests for WDM video capture filters discovered via `CLSID_VideoInputDeviceCategory`.
  - Validates per-device filter and pin interfaces, stream configuration (`IAMStreamConfig`), media type acceptance/enumeration, frame-rate list reporting (`IAMVideoControl`), runtime graph state, connection lifecycle, and multi-instance behavior.

- **Important symbols / configuration**
  - Device discovery flow in `START_TEST(videocapture)`: `ICreateDevEnum` → `IEnumMoniker` → `IMoniker_BindToObject`.
  - `test_pins()`: iterates output pins and runs `test_pin_interfaces()`, `test_media_types()`, `test_stream_config()`, `test_frame_rate_list()`.
  - `test_stream_config()`: strong coverage of `GetFormat/SetFormat`, capabilities enumeration, subtype/depth/compression expectations, and post-`SetFormat` enumeration behavior.
  - Local sink harness (`struct testfilter`, `testsink_Receive`) uses `strmbase_sink` to verify real sample delivery and control-state transitions (`test_filter_state()`).
  - `test_multiple_objects()`: documents driver-dependent concurrency outcomes when two graphs open same capture device.

- **Dependencies**
  - DirectShow capture stack (`dshow.h`) including `IAMStreamConfig`, `IAMVideoControl`, `IAMFilterMiscFlags`.
  - Wine test + streambase helpers (`wine/test.h`, `wine/strmbase.h`).
  - Requires actual video capture hardware/drivers; test skips cleanly if none found.

- **Integration role**
  - Bridges Wine behavior to real-device Windows expectations, beyond synthetic graph tests.
  - Serves as compatibility contract for capture pin capability exposure and state behavior under real streaming.
  - Provides regression coverage for API interactions likely exercised by camera apps.

- **Risks / fragility**
  - Environment-dependent: outcomes vary by driver/device; includes tolerated alternatives (`broken`, `todo_wine`, dual-acceptable HRESULTs).
  - Potential flakiness from hardware startup timing and sample wait windows.
  - Some documented Windows crash cases are guarded with `if (0)`, leaving pointer-validation edge cases unexecuted.
  - Concurrency semantics in `test_multiple_objects()` are explicitly nondeterministic across drivers.

- **Study notes**
  - Start with `START_TEST` to understand skip/iteration behavior and test scope per device.
  - `test_stream_config()` is the densest contract surface; it encodes many implicit assumptions about accepted format normalization.
  - `test_filter_state()` is key for allocator commit/decommit and pause/run/stop transitions under live capture.
  - `strmbase_dump_media_type()` traces are valuable when diagnosing driver-specific format quirks.

