# Research: sources/gaming/dxvk/src/d3d11/d3d11_view_rtv.cpp

Source group: `group-017801-4c59f4ace064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/d3d11/d3d11_video.cpp`
- **Purpose:** Implements D3D11 video-processing COM objects (`ID3D11VideoProcessorEnumerator`, `ID3D11VideoProcessor`, input/output views, `ID3D11VideoContext`) and the Vulkan-backed video blit path.
- **Key symbols/config:** `D3D11VideoContext::VideoProcessorBlt`, `BlitStream`, `BindOutputView`, `CreateResources`, `ApplyYCbCrMatrix`; uses embedded SPIR-V blobs `d3d11_video_blit_vert/frag`.
- **Dependencies:** D3D11 immediate context locking (`D3D10DeviceLock`), DXVK image/buffer/shader abstractions, format lookup helpers, Vulkan image usage/layout/state transitions.
- **Integration role:** Bridges D3D11 video APIs into DXVK draw calls; updates processor/stream state via Set/Get methods, then consumes that state in `VideoProcessorBlt`.
- **Notable behavior:** Supports planar and non-planar outputs, source/dest rects, YCbCr->RGB matrix conversion, optional shadow-image sync for shared resources lacking required usage flags.
- **Risks/gaps:** Large stub surface (`E_NOTIMPL`) for decoder/crypto/extensions/filters; many features logged but ignored (stereo, rotation, deinterlace fields, output rate details). `GetVideoProcessorCaps` reports high stream counts while runtime stream storage is limited elsewhere.
- **Study notes:** Read `VideoProcessorBlt -> BlitStream` end-to-end first; then track how stream/output state is populated by setter methods.

### `sources/gaming/dxvk/src/d3d11/d3d11_video.h`
- **Purpose:** Declares video processor objects, per-stream/output state structs, and `D3D11VideoContext` API surface.
- **Key symbols/config:** `D3D11_VK_VIDEO_STREAM_COUNT = 8`, `D3D11VideoProcessorStreamState`, `D3D11VideoProcessorState`, `UboData`, `ExportMode`.
- **Dependencies:** D3D11 COM interfaces and DXVK resource types (`DxvkDevice`, `DxvkShader`, `DxvkBuffer`, image views).
- **Integration role:** Defines the contract used by `d3d11_video.cpp` and by device/context code that instantiates/uses video processor objects.
- **Risks/gaps:** Fixed stream count (8) can diverge from caps exposed by enumerator implementation.
- **Study notes:** Use this header as the map for which Set/Get APIs actually mutate state consumed by blit.

### `sources/gaming/dxvk/src/d3d11/d3d11_view.h`
- **Purpose:** Shared view metadata model plus overlap checks for hazard/conflict detection.
- **Key symbols/config:** `D3D11_VK_VIEW_INFO` union for buffer/image ranges; `CheckViewOverlap` overloads.
- **Dependencies:** D3D11 resource dimension enums and Vulkan aspect/offset range fields.
- **Integration role:** Common utility used by RTV/DSV/SRV/UAV classes to expose comparable range info.
- **Risks/gaps:** Overlap is geometric only; correctness depends on callers handling access mode (read/write) separately.
- **Study notes:** Important for understanding DXVK’s D3D11 hazard tracking decisions.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_dsv.cpp`
- **Purpose:** Implements DSV creation, descriptor normalization, COM querying, and Vulkan depth/stencil view creation.
- **Key symbols/config:** `GetViewLayout` maps DSV read-only flags to Vulkan layouts; `NormalizeDesc`/`GetDescFromResource`.
- **Dependencies:** `D3D11Texture1D/2D`, format lookup in depth mode, common resource helpers, D3D10 interop wrapper.
- **Integration role:** Provides depth/stencil attachment views consumed by D3D11 pipeline binding logic.
- **Risks/gaps:** Strict dimension validation returns `E_INVALIDARG`; unsupported resource types hard-fail.
- **Study notes:** Pay attention to aspect masking when `READ_ONLY_DEPTH/STENCIL` is set; affects hazard/write behavior.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_dsv.h`
- **Purpose:** DSV class declaration and helper APIs for descriptor generation/normalization.
- **Key symbols/config:** `GetWritableAspectMask`, `GetViewInfo`, `GetImageView`, `GetD3D10Iface`.
- **Dependencies:** D3D11 device-child base, DXVK image view, d3d10 compatibility object.
- **Integration role:** Interface layer consumed by context/state binding and hazard systems.
- **Risks/gaps:** Writable aspect depends on flags; misuse can cause incorrect synchronization assumptions.
- **Study notes:** `GetViewInfo()` is the bridge into `CheckViewOverlap`.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_rtv.cpp`
- **Purpose:** Implements RTV creation for 1D/2D/3D (including array/MSAA), descriptor conversion/normalization, and COM interop.
- **Key symbols/config:** `PromoteDesc`, `NormalizeDesc`, `GetPlaneSlice`; sets color-attachment layout/usage.
- **Dependencies:** color format lookup/swizzle mapping, texture helpers, optional plane-aspect selection for multi-plane formats.
- **Integration role:** Produces Vulkan image views for render-target binding and exposes range metadata for hazard tracking.
- **Risks/gaps:** 3D RTV is represented as 2D array slices; correctness relies on W-slice handling in desc normalization.
- **Study notes:** Compare old `GetDesc` vs `GetDesc1` behavior to understand D3D11.1 plane support.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_rtv.h`
- **Purpose:** RTV class declaration for `ID3D11RenderTargetView1`.
- **Key symbols/config:** `HasBindFlag`, `GetSampleCount`, `PromoteDesc`, `NormalizeDesc`, `GetPlaneSlice`.
- **Dependencies:** DXVK view/resource abstractions plus D3D10 RTV wrapper.
- **Integration role:** Exposes RTV internals to binding/hazard logic and D3D10 compatibility paths.
- **Risks/gaps:** Bind-flag-derived decisions depend on accurate original resource metadata.
- **Study notes:** `m_info` fields are central to overlap/conflict analysis.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_srv.cpp`
- **Purpose:** Implements SRV creation for buffers/textures/cubes, descriptor promotion/normalization, and COM interop.
- **Key symbols/config:** buffer path handles raw/structured/typed; texture path sets swizzle and stencil-in-G remap; `PromoteDesc`, `NormalizeDesc`, `GetPlaneSlice`.
- **Dependencies:** format lookup (resource format mode aware), DXVK buffer/image view creation, device feature check for cube arrays.
- **Integration role:** Supplies shader-readable views and associated range metadata for hazard checks.
- **Risks/gaps:** Cube-array behavior depends on Vulkan feature support; buffer `NumElements==0` is rejected; strict dimension checks.
- **Study notes:** SRV has the most descriptor variants; useful baseline for understanding DXVK’s descriptor normalization strategy.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_srv.h`
- **Purpose:** SRV class declaration and helper APIs.
- **Key symbols/config:** `TestHazards` (checks RT/DS/UAV bind flags), `GetResourceDesc`, getters for buffer/image views.
- **Dependencies:** D3D11 device-child base, DXVK view objects, D3D10 SRV wrapper.
- **Integration role:** Used by shader binding and hazard tracking; provides both D3D11 and D3D10 interface exposure.
- **Risks/gaps:** Hazard test is bind-flag based, so atypical resource creation flags can impact conflict handling.
- **Study notes:** `TestHazards()` indicates when SRV bindings may need stricter synchronization.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_uav.cpp`
- **Purpose:** Implements UAV creation for buffer/image resources, descriptor promotion/normalization, and optional append/counter support.
- **Key symbols/config:** raw/structured/typed buffer mapping, `CreateCounterBufferView`, image UAV creation with `VK_IMAGE_LAYOUT_GENERAL`, `GetPlaneSlice`.
- **Dependencies:** DXVK buffer/image view APIs, Vulkan usage/access/stage flags, D3D11 resource helpers.
- **Integration role:** Provides writable shader views for compute/pixel UAV paths and exposes metadata for hazard logic.
- **Risks/gaps:** Explicit FIXME: 3D UAV should map to 2D array for W-slice semantics but currently uses 3D view directly.
- **Study notes:** Counter buffer is a separate 32-bit storage resource; track where counter reset/increment is done outside this file.

### `sources/gaming/dxvk/src/d3d11/d3d11_view_uav.h`
- **Purpose:** UAV class declaration for `ID3D11UnorderedAccessView1`.
- **Key symbols/config:** `HasCounter`, `GetCounterView`, `PromoteDesc`, `NormalizeDesc`.
- **Dependencies:** DXVK buffer/image views and common D3D11 view metadata.
- **Integration role:** Interface for UAV binding code paths that need resource view + optional counter.
- **Risks/gaps:** Counter existence is descriptor-flag driven; call sites must handle absent counters safely.
- **Study notes:** Pair with UAV cpp to understand descriptor-to-Vulkan mapping and append/counter mechanics.

### `sources/gaming/dxvk/src/d3d11/meson.build`
- **Purpose:** Build definition for `d3d11` shared library, including D3D11, reused D3D10, DXGI format code, and generated shader/resource artifacts.
- **Key symbols/config:** `d3d11_src`, `d3d10_src`, `d3d11_shaders`, platform-specific link args (`d3d11.sym` on non-Windows), DLL naming/publish rules.
- **Dependencies:** `dxvk_dep`, `dxbc_spirv_dep`, DXGI dependency variant (`lib_dxgi` vs `dxgi_dep`), GLSL/WRC generators.
- **Integration role:** Ensures video shader sources (`d3d11_video_blit_*`) are compiled and linked into the runtime.
- **Risks/gaps:** Build correctness depends on shader/resource generators and platform-specific symbol/export configuration.
- **Study notes:** Useful when tracing where embedded shader headers in `d3d11_video.cpp` come from.

### `sources/gaming/dxvk/src/d3d11/version.rc`
- **Purpose:** Windows resource metadata for the D3D11 DLL.
- **Key symbols/config:** fixed version identity `10.0.17763.1`, product/company/original filename fields, translation block.
- **Dependencies:** Windows resource compiler in build pipeline.
- **Integration role:** Affects DLL file metadata seen by Windows/app compatibility checks.
- **Risks/gaps:** Static version string may need coordination with release/versioning policy.
- **Study notes:** No runtime logic; packaging/compliance artifact only.

