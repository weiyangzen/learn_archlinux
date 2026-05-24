# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/hmft_simple_encode_test.cpp

Source group: `group-021192-7856ba930b3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/hmft_codecapi_test.cpp`

- **Purpose**: GoogleTest smoke test for `CDX12EncHMFT` + `ICodecAPI` behavior. Verifies that core codec parameter APIs are callable after MFT/device-manager wiring.
- **Important symbols/config**
  - `TEST(MediaFoundationEntrypoint, VerifyBasicCodecAPI)`
  - `CDX12EncHMFT::CreateInstance`, `CreateD3D12Manager`
  - Async unlock path via `MF_TRANSFORM_ASYNC` / `MF_TRANSFORM_ASYNC_UNLOCK`
  - `ICodecAPI` methods: `SetValue`, `GetValue`, `GetParameterValues`, `GetParameterRange`
  - Codec API GUID keys: `CODECAPI_AVEncCommonQualityVsSpeed`, `CODECAPI_AVEncVideoLTRBufferControl`, `CODECAPI_AVEncSliceControlMode`
- **Dependencies**: Media Foundation + DXGI/D3D12 helper utilities (`hmft_test_helpers.h`), COM smart pointers, gtest assertions/macros.
- **Integration role**: Low-level API contract test that gates encoder MFT configuration readiness before deeper encode-flow tests.
- **Risks/weak spots**
  - `VARIANT` fields are written/read without `VariantInit`/cleanup.
  - `GetParameterValues` result pointer (`pValues`) is not consumed or freed in this test.
  - Range assertions are narrow and assume specific implementation bounds (`<=2`), which may become brittle across codec behavior changes.
- **Study notes**: This test is primarily “call-path validity,” not semantic quality validation; useful as a bring-up signal for COM + attribute + codec API plumbing.

---

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/hmft_simple_encode_test.cpp`

- **Purpose**: End-to-end asynchronous encode test using software-generated NV12 frames into HMFT encoder output (H264/H265; AV1 marked unsupported in test).
- **Important symbols/config**
  - `TEST(MediaFoundationEntrypoint, VerifySimpleEncodeSoftwareSample)`
  - `MFStartupHelper` lifecycle for COM/MF startup/shutdown
  - `CFrameGenerator` for synthetic frame stream + EOS signaling
  - `CreateVideoMT` for input/output media types
  - Compile-time codec switches: `MFT_CODEC_H264ENC`, `MFT_CODEC_H265ENC`, `MFT_CODEC_AV1ENC`
  - Event-driven MFT loop with `METransformNeedInput`, `METransformHaveOutput`, `METransformDrainComplete`
  - Drain/flush sequence via `MFT_MESSAGE_NOTIFY_END_OF_STREAM`, `MFT_MESSAGE_COMMAND_DRAIN`, `MFT_MESSAGE_COMMAND_FLUSH`
- **Dependencies**: HMFT entrypoints, MF/DXGI manager setup helpers, gtest, codec macro configuration from build.
- **Integration role**: Main functional test of encoder runtime behavior (type negotiation, sample ingress/egress, stream-change handling, EOS drain).
- **Risks/weak spots**
  - AV1 path hard-asserts false (`assert(false)`), so build/runtime behavior for AV1 test target is intentionally broken.
  - `GetParameterValues` again ignores/fails to free returned values.
  - Manual `Release()` on `OutputDataBuf.pSample` mixed with COM smart pointers can be fragile if ownership rules change.
  - `m_guidOutputVideoSubtype` is declared but unused.
  - `bIsMFTAllocator` is constant `true`; allocator path coverage is effectively single-mode.
- **Study notes**: The loop includes backpressure accounting (`uiNeedInputCount`, `uiProcessInputCount`, `uiProcessOutputCount`) to keep async event ordering stable; this is the key logic to understand before modifying test behavior.

---

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/hmft_test_helpers.cpp`

- **Purpose**: Shared test utilities for D3D12 device manager/device-factory creation, media-type construction, and synthetic software frame generation.
- **Important symbols/config**
  - `TryFindD3D12CoreNextToSelf`: locates `D3D12Core.dll` beside test binary.
  - `CreateD3D12DeviceFactory`: loads `d3d12.dll`, resolves `D3D12GetInterface`, creates `ID3D12DeviceFactory` via `ID3D12SDKConfiguration1`.
  - `CreateD3D12Manager`: picks adapter, creates D3D12 device (factory path if `SDKVersion != 0`, else `D3D12CreateDevice`), binds to `IMFDXGIDeviceManager`.
  - `CreateVideoMT`: builds `IMFMediaType` from dimensions/FourCC/framerate/bitrate.
  - `CFrameGenerator::GenerateSoftwareFrame`: emits NV12 frames with moving teal box over yellow background and timestamps.
- **Dependencies**: Win32 (`LoadLibraryW`, `GetProcAddress`, file APIs), DXGI/D3D12, Media Foundation sample/buffer APIs, helper error macro `CHECKHR_GOTO`.
- **Integration role**: Foundational utility layer used by both tests; encapsulates environment setup and deterministic input generation.
- **Risks/weak spots**
  - Multiple early-return branches in `CreateD3D12DeviceFactory` can leak module handle/resource management expectations (module never explicitly freed).
  - Adapter selection loop effectively ends with the last enumerated adapter, not a scored/filtered choice.
  - `interlaced` parameter in `CreateVideoMT` is unused (always sets progressive).
  - Buffer `Lock`/`Unlock` calls in frame generation do not check `Lock` HRESULT before write path.
- **Study notes**: The helper intentionally prefers explicit D3D12Core side-by-side loading when SDK versioning is requested, which is important for test isolation against system runtime variation.

---

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/hmft_test_helpers.h`

- **Purpose**: Public declarations for test helper functions and lightweight RAII/setup types.
- **Important symbols/config**
  - Function declarations: `TryFindD3D12CoreNextToSelf`, `CreateD3D12DeviceFactory`, `CreateD3D12Manager`, `CreateVideoMT`
  - `MFStartupHelper`: RAII wrapper around `CoInitializeEx`/`MFStartup` and `MFShutdown`/`CoUninitialize`
  - `CFrameGenerator`: fixed test stream parameters (`320x240`, `30fps`, `m_maxFrameCount=88`, bitrate default `150`)
- **Dependencies**: `hmft_entrypoints.h` for COM/MF/D3D types and encoder entrypoint types.
- **Integration role**: Shared interface consumed by all mediafoundation test translation units.
- **Risks/weak spots**
  - Declaration typo risk: `CreateVideoMT(... frDenon ...)` vs implementation naming (`frDenom`); types match so compile is fine, but naming inconsistency is error-prone.
  - `MFStartupHelper` destructor always calls shutdown/uninit routines regardless of constructor failure state.
- **Study notes**: Header hardcodes generator defaults that directly shape encode test runtime and expected frame counts; tuning these alters throughput/timing behavior in `hmft_simple_encode_test.cpp`.

---

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/meson.build`

- **Purpose**: Builds per-codec static test libraries for Media Foundation frontend tests.
- **Important symbols/config**
  - Iteration over `mft_codecs`
  - `static_library('mediafoundation_test_st_' + codec, ...)`
  - Sources: helpers, codec API test, simple encode test, `stub.cpp`
  - Codec-specific compile args: `mf_codecs_cpp_args[codec]`
  - `cpp_std=c++20`
  - Dependencies: `idep_gtest`, `idep_mesautil`, `dep_dxheaders`
- **Dependencies**: Meson variables defined upstream (`mft_codecs`, include dirs, dependency objects).
- **Integration role**: Build-time matrix expansion that produces codec-specialized test objects from one shared codebase.
- **Risks/weak spots**
  - If codec macro sets include AV1, the current test source contains a forced assertion path.
  - Static-library-only definition here implies final test executable linkage/registration happens elsewhere; missing linkage upstream would silently hide tests.
- **Study notes**: `stub.cpp` inclusion is critical because it injects codec-specific globals/GUIDs consumed by shared HMFT entrypoint code.

---

## FILE: `sources/graphics/mesa/src/gallium/frontends/mediafoundation/test/stub.cpp`

- **Purpose**: Provides codec-specific global identity symbols and a minimal swrast stub required for linking in this test context.
- **Important symbols/config**
  - `g_pMFTFriendlyName` per codec
  - `CLSID_CDX12EncoderHMFT` per codec via `DEFINE_GUID`
  - Compile-time switches: `MFT_CODEC_H264ENC`, `MFT_CODEC_H265ENC`, `MFT_CODEC_AV1ENC`
  - `sw_screen_create_vk(...)` stub returns `nullptr`
- **Dependencies**: Macro definitions from build flags; GUID definitions via `<guiddef.h>`; expected external symbol contracts from linked Mesa components.
- **Integration role**: Decouples tests from runtime registration/discovery by hardwiring the MFT CLSID/friendly-name per codec target; also satisfies optional software-Vulkan screen symbol at link time.
- **Risks/weak spots**
  - Incorrect macro configuration yields compile-time `#error`.
  - `sw_screen_create_vk` is intentionally non-functional; any accidental runtime use would fail.
- **Study notes**: This file is a test-link shim, not production logic; changes here mostly affect symbol resolution and codec selection identity.

