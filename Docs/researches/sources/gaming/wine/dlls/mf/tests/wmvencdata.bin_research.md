# Research: sources/gaming/wine/dlls/mf/tests/wmvencdata.bin

Source group: `group-019008-4274e8960e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mf/tests/topology.c`

- **Purpose:** Large Wine Media Foundation (MF) conformance/regression test suite for topology objects and `IMFTopoLoader` resolution behavior (node management, media type negotiation, decoder/converter insertion, EVR integration, D3D9/D3D11 device-manager propagation).
- **Important symbols/configuration:**  
  - Expectation macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` for call-order assertions.  
  - Core helpers: `create_sample()`, `create_descriptors()`, `init_source_node()`, `init_sink_node()`, D3D window/device creation helpers.  
  - Test doubles: `test_transform` (`IMFTransform`), `test_source` (`IMFMediaSource`), `test_handler` (`IMFMediaTypeHandler`), `test_stream_sink` (`IMFStreamSink` + `IMFGetService`), `test_grabber_callback`.  
  - Topology-loader matrix: `loader_test_flags` + `loader_tests[]` (many audio/video cases; direct/decoder/converter/optional-node paths).  
  - D3D policy knobs: `MF_TOPOLOGY_DXVA_MODE`, `MF_SA_D3D_AWARE`, `MF_SA_D3D11_AWARE`, `MFT_MESSAGE_SET_D3D_MANAGER`.
- **Dependencies:** Win32 + COM + MF APIs, test harness (`wine/test.h`, `mf_test.h`), codec CLSIDs (`CResamplerMediaObject`, `CMP3DecMediaObject`, `CMSH264DecoderMFT`, `CColorConvertDMO`, `VideoProcessorMFT`), EVR, D3D9/DXVA2, D3D11/DXGI manager.
- **Integration role:** Acts as a high-value behavioral spec for Wine MF topology resolution and graph shaping; validates cross-version quirks (`broken(...)`, `todo_wine`) and ensures compatibility with Windows loader decisions.
- **Risks:**  
  - Highly environment-sensitive (GPU/device availability, codec presence, OS-version differences).  
  - Potential flakiness from timing (`WaitForSingleObject(..., 1000)`) and async/event ordering.  
  - Complex refcount/lifetime choreography in many mock COM objects.
- **Study notes:**  
  - Start with `test_topology_loader()` and its `loader_tests[]` table (it encodes most expected resolution policy).  
  - Then review `test_topology_loader_d3d9()`/`_d3d11()` for device-manager propagation rules.  
  - Use helper structs (`test_transform`, `test_handler`, `test_stream_sink`) as the primary observability points.

## FILE: `sources/gaming/wine/dlls/mf/tests/wmadecdata.bin`

- **Purpose:** Binary fixture for MF/WMA decoder-related tests.
- **Important symbols/configuration:** No symbols; opaque byte payload.
- **Dependencies:** Consumed by test code via file/buffer input paths (exact parser/usage not visible in provided snippet).
- **Integration role:** Provides deterministic media sample data for codec-path validation.
- **Risks:** Opaque format; easy to break tests if bytes are altered without regenerating expected behavior.
- **Study notes:** Confirm which test function loads this file and whether it is treated as compressed WMA input, expected PCM/reference output, or both.

## FILE: `sources/gaming/wine/dlls/mf/tests/wmaencdata.bin`

- **Purpose:** Binary fixture for WMA encoder test scenarios.
- **Important symbols/configuration:** No symbols; opaque payload with long zero-padded regions.
- **Dependencies:** Read by encoder tests for golden/reference comparisons (exact callsite not included here).
- **Integration role:** Baseline artifact for validating encoder output stability and compatibility.
- **Risks:** Encoder output can vary by implementation/version; fixture drift can cause frequent false regressions if test tolerances are strict.
- **Study notes:** Identify generating parameters (bitrate/profile/sample format) from the corresponding test code before modifying/replacing this fixture.

## FILE: `sources/gaming/wine/dlls/mf/tests/wmvencdata.bin`

- **Purpose:** Binary fixture for WMV encoder-related tests.
- **Important symbols/configuration:** No symbols; opaque encoded media bytes.
- **Dependencies:** Used by WMV encode/decode validation paths (exact consuming test not shown in snippet).
- **Integration role:** Golden data for regression checks on WMV pipeline behavior.
- **Risks:** Binary fixtures are brittle when codec behavior changes; potential platform/version sensitivity in encoded output.
- **Study notes:** Trace fixture loading points and expected checksum/byte-compare logic before updating; prefer reproducible regeneration workflow.

