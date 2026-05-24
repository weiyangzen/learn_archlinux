# Research: sources/gaming/dxvk/src/d3d9/d3d9_vertex_declaration.cpp

Source group: `group-017807-2ad714d6f546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_util.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_util.cpp)
- Purpose: D3D9-to-Vulkan utility implementation layer (format/state/primitive/rect conversions plus shader disassembly bridge).
- Important symbols/config: `g_pfnDisassembleShader` lazy-loads `D3DXDisassembleShader` from `d3dx9.dll` or `d3dx9_43.dll`; many `Decode*` mappers translate D3D enums to Vulkan enums.
- Dependencies: Win32 loader APIs (`LoadLibraryA`, `GetProcAddress`), D3D9 enums/types, Vulkan types/enums, declarations in `d3d9_util.h`.
- Integration role: Shared by device/state/vertex/texture code for canonical conversion logic and validation (`DecodeMultiSampleType`, `GetPackedDepthStencilFormat`, declaration sizing/count helpers).
- Risks: Lazy function-pointer init is unsynchronized (possible benign race); many decode functions default/fallback silently on unknown input; `DecodeMultiSampleType` treats `NONMASKABLE` via `1 << quality` and hard-limits to 16, so unusual app values fail.
- Study notes: This file is a central “policy surface”; behavior changes here can affect rendering compatibility broadly.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_util.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_util.h)
- Purpose: Utility declarations and high-use inline helpers for sampler remapping, state decoding, matrix/transform helpers, format compatibility checks, and small generic helpers.
- Important symbols/config: `FixupBlendState`, sampler remap family (`RemapSamplerState`, `RemapStateSamplerShader`, `IsVSSampler`/`IsPSSampler`), `GetTransformIndex`, `DecodeAddressMode` LUT bit-pack trick, `GetDepthBufferRValue` vendor-specific depth normalization behavior.
- Dependencies: `d3d9_caps.h`, `d3d9_format.h`, DXSO/DXVK headers, Vulkan types, utility math/misc helpers, `d3dcommon.h`.
- Integration role: Header-only fast path used across D3D9 runtime; defines conventions for internal sampler indexing and texture-stage state indexing (`D3D9TextureStageStateTypes`).
- Risks: `CastRefPrivate` relies on reinterpret-cast ABI assumptions; remap/index helpers assume valid enum ranges; address-mode LUT intentionally maps unsupported values to repeat, which can hide caller bugs.
- Study notes: Read together with call sites in state and shader setup to understand internal sampler/stage indexing invariants.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_vertex_declaration.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_vertex_declaration.cpp)
- Purpose: Implements `IDirect3DVertexDeclaration9` wrapper, including FVF-to-elements expansion, elements-to-FVF reconstruction, and declaration classification metadata.
- Important symbols/config: `SetFVF`, `MapD3DDeclToFvf`, `MapD3DDeclUsageTexCoordToFvfTexCoordSize`, `MapD3D9VertexElementsToFvf`, `Classify`; `GetDeclaration` appends `D3DDECL_END`.
- Dependencies: `d3d9_util.h` for `GetDecltypeSize/Count`; D3D9 declaration/FVF constants; base COM/device-child infrastructure.
- Integration role: Produces canonical vertex element representation plus derived masks (`m_sizes`, texcoord mask, stream mask, flags) consumed by pipeline/input-layout logic.
- Risks: Declaration→FVF mapping is intentionally partial and returns `0` on unsupported patterns; ordering/duplication assumptions in mapping can reject legal-but-unusual declarations; FVF path builds offsets sequentially for stream 0 only.
- Study notes: Key compatibility area for legacy fixed-function/FVF apps; failures here often surface as missing attributes or incorrect stride/layout.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_vertex_declaration.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_vertex_declaration.h)
- Purpose: Class/interface definition for D3D9 vertex declaration objects and their cached metadata.
- Important symbols/config: `D3D9VertexDeclFlag` enum, `D3D9VertexDecl` API (`GetFVF`, `GetElements`, `GetSize`, `GetTexcoordMask`, `GetStreamMask`) and private mapping/classification helpers.
- Dependencies: `d3d9_device_child.h`, `d3d9_util.h`, `caps::MaxStreams`, `Flags<>` utility, vector/array containers.
- Integration role: Public contract for consumers that need declaration data and precomputed traits without reparsing elements.
- Risks: `GetSize(Stream)` trusts caller-provided stream index bounds.
- Study notes: Header shows the exact cached fields that downstream code can rely on instead of recomputing layout traits.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_volume.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_volume.cpp)
- Purpose: Implements `IDirect3DVolume9` resource wrapper for 3D texture subresources and standalone volume allocations.
- Important symbols/config: Two constructors (owned texture vs container subresource), overridden `AddRefPrivate`/`ReleasePrivate` forwarding to container `D3D9Texture3D`, `LockBox` validation and delegation to parent lock path.
- Dependencies: `d3d9_device.h`, `d3d9_texture.h`, `D3D9Subresource` base behavior, common texture descriptor/object.
- Integration role: Bridges COM-facing volume operations to shared texture storage/locking infrastructure.
- Risks: `LockBox` only validates box bounds/positive extents; correctness of memory mapping and sync relies on parent `LockImage`/`UnlockImage`; container-type assumption is hard-coded (`D3D9Texture3D` cast).
- Study notes: Good entry point for understanding how D3D9 volume locking is centralized via parent device/subresource logic.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_volume.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_volume.h)
- Purpose: Declares `D3D9Volume` COM class and its D3D9 volume API surface.
- Important symbols/config: `D3D9VolumeBase` alias, constructors, private refcount hooks, and overrides for `GetDesc`/`LockBox`/`UnlockBox`.
- Dependencies: `d3d9_subresource.h`, `d3d9_common_texture.h`.
- Integration role: Type boundary used by device/texture/container code when exposing volume subresources.
- Risks: No extra guardrails in header-level API; invariants (container ownership, face/mip validity) are enforced in implementation/base classes.
- Study notes: Pair with `d3d9_subresource` to understand lifetime and parent-child relationships.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_window.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_window.cpp)
- Purpose: Win32 window-proc hook layer for D3D9 swapchain/device focus/activation behavior; no-op stubs on non-Windows.
- Important symbols/config: `D3D9WindowData`, global map `HWND -> D3D9WindowData`, `D3D9WindowProc`, `HookWindowProc`, `ResetWindowProc`, `D3D9WindowMessageFilter` RAII filter, `SetActivateProcessed`.
- Dependencies: Win32 messaging APIs, `d3d9_swapchain.h`, device creation flags (`D3DCREATE_NOWINDOWCHANGES`), mutex/map utilities.
- Integration role: Intercepts `WM_ACTIVATEAPP`, `WM_SIZE`, `WM_DESTROY` to coordinate window state and notify device (`NotifyWindowActivated`), including game-specific workaround behavior.
- Risks: RAII filter constructor assumes map entry exists; message handling uses copied window state outside lock (potential stale-view logic); hook/unhook correctness is critical to avoid WNDPROC leaks or recursion issues.
- Study notes: This is a compatibility-heavy subsystem; behavior changes can fix one title and regress another.

### FILE: [sources/gaming/dxvk/src/d3d9/d3d9_window.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/d3d9_window.h)
- Purpose: Public declarations for window hook/filter helpers.
- Important symbols/config: `D3D9WindowMessageFilter` RAII class, `CallCharsetFunction` template to dispatch Unicode/ANSI API variants, hook/reset/activation helper declarations.
- Dependencies: `windows.h`, forward declaration of `D3D9SwapChainEx`.
- Integration role: Lightweight interface used by swapchain/device code to control per-window procedure hooks.
- Risks: Template dispatch assumes matching callable signatures for A/W variants; misuse can route wrong charset function.
- Study notes: Small but central abstraction for dual ANSI/Unicode handling consistency.

### FILE: [sources/gaming/dxvk/src/d3d9/meson.build](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/meson.build)
- Purpose: Build manifest for the D3D9 DXVK shared library, shaders, resource script, and exported dependency.
- Important symbols/config: `d3d9_shaders`, `d3d9_src`, conditional non-Windows linker script (`d3d9.sym`), `shared_library(...)` args (`vs_module_defs`, `kwargs: dxvk_so_version`), `d3d9_dep`.
- Dependencies: Meson generators (`wrc_generator`, `glsl_generator`), internal deps (`dxso_dep`, `dxvk_dep`, `dxbc_spirv_dep`), platform selector.
- Integration role: Defines exact compilation/link composition and package generation for non-Windows.
- Risks: Source/shader list drift can silently omit new files; platform-conditional symbol/version behavior differs between Windows and non-Windows builds.
- Study notes: First place to check when a D3D9 source file exists but is not being built.

### FILE: [sources/gaming/dxvk/src/d3d9/version.rc](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/d3d9/version.rc)
- Purpose: Windows VERSIONINFO resource metadata for the produced `D3D9.dll`.
- Important symbols/config: Fixed file/product version `10.0.17763.1`, string table entries (`FileDescription`, `OriginalFilename`, `LegalCopyright`), translation `0x0809,1200`.
- Dependencies: Windows resource compiler (`wrc_generator` path in Meson).
- Integration role: Controls DLL version identity presented to OS/tools/apps; can affect compatibility checks that inspect version resources.
- Risks: Statically pinned version strings may mismatch actual DXVK release semantics and confuse diagnostics.
- Study notes: Metadata appears intentionally aligned with Windows D3D9-style versioning rather than project semantic versioning.

