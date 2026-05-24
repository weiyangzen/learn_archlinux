# Research: sources/gaming/wine/dlls/qcap/tests/capturegraph.c

Source group: `group-019344-b2f397dd0886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/qcap/tests/Makefile.in`
- **Purpose:** Declares the `qcap.dll` Wine test module and its test source list.
- **Key configuration:** `TESTDLL = qcap.dll`; `SOURCES` includes focused tests for audio record, AVI compressor/mux, capture graph builder, file writer, smart tee, and video capture.
- **Dependencies:** Links test DLL against DirectShow/base COM and media libs via `IMPORTS` (`strmbase`, `strmiids`, `uuid`, `ole32`, `oleaut32`, `advapi32`, `msvfw32`).
- **Integration role:** Central build manifest wiring all qcap filter behavior tests into Wine’s test harness.
- **Risk/study note:** Missing/incorrect import libs here would fail link-time for COM/filter interfaces used heavily in the C tests.

## `sources/gaming/wine/dlls/qcap/tests/audiorecord.c`
- **Purpose:** Exhaustive unit/integration tests for `CLSID_AudioRecord` (audio capture filter) behavior in DirectShow graphs.
- **Important symbols/config:**
  - Helpers: `compare_media_types()`, `init_pcm_mt()`, `check_interface()`, `get_refcount()`.
  - Major test blocks: `test_aggregation`, `test_property_bag`, `test_interfaces`, `test_media_types`, `test_connect_pin`, `test_source_allocator`, `test_stream_config`, `test_filter_state`.
  - Custom in-process sink graph fixture: `struct testfilter` using `wine/strmbase` source/sink plumbing and event signaling.
- **Dependencies:** DirectShow COM interfaces (`IBaseFilter`, `IPin`, `IAMStreamConfig`, `IAMBufferNegotiation`, `IKsPropertySet`, `IMediaControl`, etc.), `mmreg.h` PCM formats, device enumeration (`CLSID_SystemDeviceEnum`, `CLSID_AudioInputDeviceCategory`), and real audio input devices.
- **Integration role:** Defines expected qcap audio capture compatibility contract: interface exposure, pin semantics, media-type acceptance, allocator negotiation precedence, state transitions, and property bag loading.
- **Risks:** Hardware/environment-sensitive (`skip` when no input devices), timing sensitivity (`WaitForSingleObject`), Windows-version variance (`broken(...)` and `todo_wine`), and behavior coupled to real driver capability ordering.
- **Study notes:** Good reference for how Wine models capture pin allocator behavior and how `IAMStreamConfig::SetFormat()` impacts enumeration order and connection negotiation.

## `sources/gaming/wine/dlls/qcap/tests/avico.c`
- **Purpose:** Tests AVI compressor filter (`CLSID_AVICo`) with a synthetic VFW codec installed at runtime.
- **Important symbols/config:**
  - `test_fourcc` and `driver_proc()` emulate a codec (`ICInstall`) and control `ICM_GETINFO`/`ICM_COMPRESS_QUERY` behavior.
  - Core checks: aggregation, interfaces, pin enumeration/find/info, media type acceptance, property bag load (`FccHandler`), and unconnected state transitions.
- **Dependencies:** DirectShow + VFW (`vfw.h`) codec registration APIs (`ICInstall`, `ICRemove`), system device enumerator (`CLSID_VideoCompressorCategory`), monikers/property bags.
- **Integration role:** Validates qcap AVICo registration/binding path from device enum to filter instantiation and expected pin/interface contract.
- **Risks:** Depends on successful temporary codec registration and moniker matching (`@device:cm...\\wtst`); includes `todo_wine` expectations where Wine/native diverge.
- **Study notes:** Useful pattern for test-time virtual codec injection to exercise compressor discovery without external codec dependencies.

## `sources/gaming/wine/dlls/qcap/tests/avimux.c`
- **Purpose:** Validates AVI muxer (`CLSID_AviDest`) filter COM/pin/media/seeking behavior.
- **Important symbols/config:**
  - Factory helper `create_avi_mux()`.
  - Coverage includes interface matrix (`IConfigAviMux`, `IConfigInterleaving`, `IMediaSeeking`, etc.), aggregation rules, pin/media-type enumeration semantics, and seeking capability/format handling.
  - `test_seeking()` probes capability flags, supported time formats, and many `E_NOTIMPL` pathways.
- **Dependencies:** DirectShow and VFW headers; COM filter graph primitives but mostly isolated filter-level testing.
- **Integration role:** Defines expected AviDest behavior baseline, including intentionally partial seeking implementation surface.
- **Risks:** Many `todo_wine` markers indicate known mismatch/unfinished behavior; test expectations intentionally allow non-native parity in places.
- **Study notes:** Good map of which `IMediaSeeking` calls are expected implemented vs stubbed for this mux in Wine.

## `sources/gaming/wine/dlls/qcap/tests/capturegraph.c`
- **Purpose:** Deep behavioral tests for `ICaptureGraphBuilder2` (`FindInterface`, `FindPin`, `RenderStream`) using synthetic filters.
- **Important symbols/config:**
  - Custom graph fixtures (`testfilter`, `testsource`, `testsink`) built on `wine/strmbase`.
  - Special GUIDs: `testiid`, `testtype`; category filtering via `IKsPropertySet` and `AMPROPERTY_PIN_CATEGORY`.
  - Directional search constraints: `LOOK_UPSTREAM_ONLY`, `LOOK_DOWNSTREAM_ONLY`.
  - Smart Tee validation helpers (`check_smart_tee_pin`) for CAPTURE/PREVIEW routing.
- **Dependencies:** DirectShow capture graph builder + `wine/strmbase` test filter framework; no hardware dependency.
- **Integration role:** Specifies graph-builder traversal/selection order, category/media-type filtering semantics, and auto-insert behavior (Smart Tee, intermediate filters).
- **Risks:** Highly order-sensitive assertions; several `todo_wine` and native bug comments signal fragile cross-impl parity zones.
- **Study notes:** Primary reference for expected `RenderStream()` pathfinding logic and category-specific special cases in Wine qcap.

## `sources/gaming/wine/dlls/qcap/tests/filewriter.c`
- **Purpose:** Tests `CLSID_FileWriter` filter interfaces, connection behavior, allocator interaction, sample writing, EOS signaling, and renderer flags.
- **Important symbols/config:**
  - `set_filename()` configures temporary output via `IFileSinkFilter::SetFileName`.
  - Custom strmbase source fixture for controlled pin connection and allocator negotiation.
  - Key blocks: interface/aggregation/pin/media tests, `test_allocator`, `test_sample_processing`, `test_eos`, `test_misc_flags`.
- **Dependencies:** DirectShow graph/control/event interfaces, `wine/strmbase`, temp filesystem APIs, memory allocator COM object.
- **Integration role:** Validates end-to-end sink behavior: requires stream media type after filename set, writes received sample bytes to file, emits `EC_COMPLETE` on EOS in run state.
- **Risks:** File I/O side effects and cleanup dependency; some expected statuses are `todo_wine`/variant (`VFW_E_NO_ALLOCATOR` path).
- **Study notes:** Strong practical example of testing a renderer-like sink with real data flow and event verification.

## `sources/gaming/wine/dlls/qcap/tests/qcap.c`
- **Purpose:** Legacy/low-level qcap test harness centered on AviMux behavior with extensive mocked COM interfaces and explicit call-order verification.
- **Important symbols/config:**
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`) plus `check_calls_list()` for strict/optional/broken call sequences.
  - Full mock stack: `IGraphBuilder`, `IBaseFilter`, `IPin`, `IKsPropertySet`, `IMemInputPin`, `IMediaSeeking`, `IEnumMediaTypes`, `IMemAllocator`, `IMediaSample`.
  - `test_AviMux()` drives connection, allocator negotiation, interleaving mode changes, run/stop transitions, sample ingestion, and optional stream save (`arg == "save"`).
- **Dependencies:** DirectShow COM contracts, `wine/test` harness, in-memory stream (`CreateStreamOnHGlobal`) for AVI byte output.
- **Integration role:** Serves as behavioral contract test for AviMux internals and callback choreography, not just surface API results.
- **Risks:** Very brittle to internal call-order changes; many stubs intentionally return `E_NOTIMPL`; contains `todo_wine` allowances and optional/broken sequencing rules.
- **Study notes:** Best file for understanding expected AviMux interaction protocol with upstream/downstream pins and allocator/sample method call patterns.

