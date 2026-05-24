# Research: sources/desktop/qtbase/src/gui/rhi/LICENSE.MiniEngine.txt

Source group: `group-014391-c154bced5881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/rhi/LICENSE.MiniEngine.txt`
- Purpose: Carries the MIT license text for Microsoft-origin MiniEngine-derived shader/material in this directory.
- Important symbols/configuration: Standard MIT grant, redistribution condition, and warranty disclaimer.
- Dependencies: Legal dependency for any copied/derived source or binaries that include this material.
- Integration role: Governs reuse of related files (notably `mipmap.hlsl` and generated shader blobs).
- Risks: License notice omission in downstream redistribution is the main compliance risk.
- Study notes: Track where MiniEngine-derived code is embedded/generated so license attribution stays complete.

### `sources/desktop/qtbase/src/gui/rhi/REUSE.toml`
- Purpose: REUSE/SPDX metadata for per-file license annotation.
- Important symbols/configuration: Annotates `mipmap.hlsl` with `SPDX-License-Identifier = "MIT"` and Microsoft copyright.
- Dependencies: REUSE tooling and SPDX-aware compliance checks.
- Integration role: Machine-readable license mapping for CI/compliance pipelines.
- Risks: Drift between this metadata and actual file contents/licenses can create false compliance signals.
- Study notes: Verify all generated shader headers that originate from `mipmap.hlsl` are still covered by intended licensing docs.

### `sources/desktop/qtbase/src/gui/rhi/cs_mipmap_3d_p.h`
- Purpose: Private Windows-only embedded compute shader bytecode for 3D mipmap generation.
- Important symbols/configuration: `g_csMipmap3D[]` (`BYTE` DXBC blob), guarded by `#ifdef Q_OS_WIN`; includes disassembly comment block for reference.
- Dependencies: `QtCore/private/qglobal_p.h`, `qt_windows.h`, D3D shader runtime expecting matching bindings (`srcMip`, `dstMip`, `cbuf`).
- Integration role: Lets Qt ship precompiled shader without runtime HLSL compilation; consumed by D3D RHI backend code.
- Risks: Binary blob is hard to audit/modify; source/blob mismatch can happen if `mipmap_3d.hlsl` changes without regeneration.
- Study notes: Correlate bind slots and thread group size (`8x8x8`) with the code that dispatches this shader.

### `sources/desktop/qtbase/src/gui/rhi/cs_mipmap_p.h`
- Purpose: Private Windows-only embedded compute shader bytecode for 2D multi-level mipmap generation.
- Important symbols/configuration: `inline constexpr BYTE g_csMipmap[]`; compiled `cs_5_0` shader using 4 UAV outputs and LDS/shared memory.
- Dependencies: `qglobal_p.h`, `qt_windows.h`, D3D compute pipeline setup matching constants (`SrcMipLevel`, `NumMipLevels`, `TexelSize`) and UAV/SRV layout.
- Integration role: Fast path to generate up to 4 mip levels in one dispatch for D3D backends.
- Risks: Large opaque binary increases maintenance burden; bind-layout mismatch or stale blob leads to subtle rendering bugs.
- Study notes: Compare with `mipmap.hlsl` to validate masks (`0x9`, `0x1B`) and multi-level reduction logic.

### `sources/desktop/qtbase/src/gui/rhi/mipmap.hlsl`
- Purpose: Source HLSL for 2D mipmap generation compute shader (MiniEngine-derived).
- Important symbols/configuration: `CB0` (`SrcMipLevel`, `NumMipLevels`, `TexelSize`), outputs `OutMip1..OutMip4`, `numthreads(8,8,1)`, groupshared channel-separated arrays.
- Dependencies: D3D11/12 compute shader model and resource bindings (`u0-u3`, `t0`, `s0`).
- Integration role: Canonical shader source used to produce the embedded DXBC (`cs_mipmap_p.h`).
- Risks: Precision/quality tradeoff from 4 bilinear samples; correctness depends on dispatch dimensions and output sizes.
- Study notes: The bitmask-based lane selection and LDS barriers are key for understanding performance and race-free reductions.

### `sources/desktop/qtbase/src/gui/rhi/mipmap_3d.hlsl`
- Purpose: Source HLSL for simple 3D mipmap copy/downsample sampling pass.
- Important symbols/configuration: `cbuffer cbuf` with `float3 texelSize` and `uint srcMipLevel`; `numthreads(8,8,8)`; one sampled fetch per destination texel.
- Dependencies: D3D compute resources (`Texture3D`, `RWTexture3D`, sampler).
- Integration role: Source for `cs_mipmap_3d_p.h` embedded shader.
- Risks: No multi-sample filtering beyond one center sample; quality depends on upstream sizing/dispatch assumptions.
- Study notes: Check backend dispatch and texture coordinate convention to ensure full destination coverage without off-by-one artifacts.

### `sources/desktop/qtbase/src/gui/rhi/qdxgihdrinfo.cpp`
- Purpose: Implements HDR capability and HDR luminance metadata query for a `QWindow` via DXGI.
- Important symbols/configuration: `QDxgiHdrInfo` constructors (all adapters, by `LUID`, by adapter ptr), `isHdrCapable`, `queryHdrInfo`, `output6ForWindow`, `sdrWhiteLevelInNits`.
- Dependencies: DXGI (`IDXGIFactory2`, `IDXGIAdapter1`, `IDXGIOutput6`), Windows display config APIs, Qt window/screen geometry and `QRhiSwapChainHdrInfo`.
- Integration role: Bridges Windows HDR output state into QRhi swapchain HDR decisions and white-level behavior.
- Risks: Output mapping by window center can misclassify edge/cross-monitor cases; fallback defaults (1000 nits max, 200 nits SDR white) may not reflect real panel behavior.
- Study notes: Track handling for WARP/no-output adapters and how callers react when only default/fallback HDR info is available.

### `sources/desktop/qtbase/src/gui/rhi/qdxgihdrinfo_p.h`
- Purpose: Private declaration for DXGI HDR helper class.
- Important symbols/configuration: `QDxgiHdrInfo` API (`isHdrCapable`, `queryHdrInfo`) and static helpers; owns optional `IDXGIFactory2`/`IDXGIAdapter1`.
- Dependencies: `QWindow`, `QRhiSwapChainHdrInfo`, `dxgi1_6.h`.
- Integration role: Internal utility used by Windows D3D paths to determine HDR output capabilities.
- Risks: Private API with no compatibility guarantees; consumers must not treat it as stable public surface.
- Study notes: Constructor choice is important for cost behavior (cheap with adapter ptr, expensive with full enumeration).

### `sources/desktop/qtbase/src/gui/rhi/qdxgivsyncservice.cpp`
- Purpose: Implements Windows DXGI-based vblank watcher service with per-monitor worker threads and callback fanout.
- Important symbols/configuration: `QDxgiVSyncThread`, singleton `QDxgiVSyncService`, env toggle `QT_D3D_NO_VBLANK_THREAD`, adapter refcounting by `LUID`, window registration, callback registry.
- Dependencies: Qt threading/synchronization (`QThread`, `QMutex`, `QWaitCondition`), DXGI outputs/adapters/factory, `QWindow`/`QScreen`.
- Integration role: Supplies vsync-timed notifications for D3D windows, enabling update pacing beyond timer-only approaches.
- Risks: Thread lifecycle and shutdown ordering are delicate; callbacks run on watcher threads (not GUI thread), so misuse can cause races/deadlocks.
- Study notes: The `beginFrame()` factory-staleness rebuild path and `HMONITOR`-based dedup are central to robustness.

### `sources/desktop/qtbase/src/gui/rhi/qdxgivsyncservice_p.h`
- Purpose: Private interface for DXGI vsync service used by D3D backends/platform window code.
- Important symbols/configuration: `refAdapter/derefAdapter`, `registerWindow/unregisterWindow`, `supportsWindow`, callback API with returned numeric id.
- Dependencies: `QWindow`, `QHash`, `QMutex`, `dxgi1_6.h`.
- Integration role: Shared coordination point between QRhi backends and window update scheduling.
- Risks: Contract note forbids calling public functions from inside callback; violating this can deadlock/reenter internal locks.
- Study notes: `supportsWindow()` is explicitly a capability probe for fallback-to-timer decision logic.

### `sources/desktop/qtbase/src/gui/rhi/qrhi.h`
- Purpose: Main public (but limited-stability) RHI API for backend-agnostic rendering resources, pipelines, command recording, and swapchains.
- Important symbols/configuration: Core classes (`QRhi`, `QRhiResource*`, `QRhiBuffer`, `QRhiTexture`, `QRhiSwapChain`, `QRhiCommandBuffer`, etc.), enums for formats/features/limits, `QRhiSwapChainHdrInfo`.
- Dependencies: QtCore/QtGui types, shader abstraction (`QShader`), backend-specific handles via `qrhi_platform.h`.
- Integration role: Stable façade for Qt Quick and other rendering users over Vulkan/Metal/D3D/OpenGL backends.
- Risks: Marked as limited compatibility; API/ABI can change between Qt versions, and misuse of resource lifetime/order can break across backends.
- Study notes: For this work item, HDR/vsync files tie back to `QRhiSwapChain::Format` and `QRhiSwapChainHdrInfo` definitions here.

### `sources/desktop/qtbase/src/gui/rhi/qrhi_p.h`
- Purpose: Internal backend interface and shared infrastructure behind public `QRhi`.
- Important symbols/configuration: `QRhiImplementation` virtual backend contract, resource registration/lifetime helpers, update-batch internals, pass resource tracking, utility templates.
- Dependencies: Public `qrhi.h` plus Qt private containers/logging utilities.
- Integration role: Backend implementers (D3D11/12, Vulkan, Metal, GLES) fulfill this interface; common logic centralizes validation, tracking, and cleanup.
- Risks: High complexity and statefulness (`inFrame`, pools, pending deletes) make race/lifetime bugs impactful; private header can change freely.
- Study notes: `QRhiResourceUpdateBatchPrivate` and `QRhiPassResourceTracker` are key to understanding synchronization and upload behavior.

### `sources/desktop/qtbase/src/gui/rhi/qrhi_platform.h`
- Purpose: Platform/backend-specific init/native-handle structs exposed to users of `QRhi`.
- Important symbols/configuration: `QRhi*InitParams` and `QRhi*NativeHandles` for Null, GLES2, Vulkan, D3D11/12, Metal; conditional compilation by platform/features.
- Dependencies: Backend platform headers (`QVulkanInstance`, OpenGL surface/context types, Objective-C forward declarations, Windows void* D3D handles).
- Integration role: Entry point for importing existing native devices/queues/contexts into QRhi and querying backend-native handles.
- Risks: Wrong or partial native handle setup can produce subtle backend init/device mismatch failures.
- Study notes: D3D structs intentionally avoid direct D3D includes (void pointers) to reduce header pollution/COM macro issues.

