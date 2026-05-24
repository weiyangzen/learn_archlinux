# Research: sources/gaming/wine/dlls/d3d10/d3d10_private.h

Source group: `group-018601-60a6dc5c42eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d10/Makefile.in`
- **Purpose**: Build definition for Wine’s `d3d10.dll` module and its import library.
- **Important symbols/config**:
  - `MODULE = d3d10.dll`, `IMPORTLIB = d3d10`.
  - `IMPORTS = uuid d3d10core d3dcompiler_39 dxgi wined3d` defines runtime link surface.
  - `PARENTSRC = ../d3dcompiler_43` indicates shared/parent source relationship with compiler code.
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=0` fixes compile-time compiler-version behavior.
  - `SOURCES` includes `d3d10_main.c`, `shader.c`, `stateblock.c`, `effect.c`, etc.
- **Dependencies**: DXGI, d3d10core, d3dcompiler_39, wined3d, UUID; plus Vulkan-related include flags via `$(VKD3D_PE_CFLAGS)`.
- **Integration role**: Declares composition of the DLL and ties d3d10 frontend calls to Wine’s lower D3D stack.
- **Risks**: Cross-module behavior is sensitive to `D3D_COMPILER_VERSION` and imported compiler DLL variants; subtle ABI/export mismatches can surface at runtime.
- **Study notes**: This file is the fastest map of which source units implement the D3D10 surface.

## `sources/gaming/wine/dlls/d3d10/d3d10.spec`
- **Purpose**: Export table for `d3d10.dll` entry points (stdcall signatures, stubs, forwarded exports).
- **Important symbols/config**:
  - Core creation APIs exported: `D3D10CreateDevice`, `D3D10CreateDeviceAndSwapChain`.
  - Shader/effect/stateblock APIs exported.
  - Several exports forwarded to `d3dcompiler_43` (`D3D10CreateBlob`, signature blob/debug helpers).
  - Multiple `stub` exports (`D3D10DisassembleEffect`, `D3D10GetVersion`, `D3D10PreprocessShader`, `D3D10RegisterLayers`, etc.).
- **Dependencies**: Export-level coupling to `d3dcompiler_43` and local implementations in this module.
- **Integration role**: Defines the binary contract visible to Windows apps; controls which functions are native, forwarded, or unimplemented.
- **Risks**: Stubbed exports can break middleware expecting full D3D10 behavior; forwarding to a specific compiler DLL family can affect compatibility.
- **Study notes**: Compare this file against implemented functions to identify API coverage gaps quickly.

## `sources/gaming/wine/dlls/d3d10/d3d10_main.c`
- **Purpose**: Main device/swapchain creation path plus selected shader/effect helper APIs.
- **Important symbols/config**:
  - `d3d10_create_device(...)` validates `sdk_version == D3D10_SDK_VERSION`, resolves adapter/factory, handles `D3D10_DRIVER_TYPE_*`, then calls `D3D10CoreCreateDevice(..., D3D_FEATURE_LEVEL_10_0, ...)`.
  - `D3D10CreateDeviceAndSwapChain(...)` intentionally avoids calling exported `D3D10CreateDevice` (hooking compatibility comment) and creates swapchain through DXGI factory from created device.
  - `D3D10CompileEffectFromMemory(...)` wraps `D3DCompileFromMemory(..., "fx_4_0", ...)`.
  - Shader profile getters return fixed strings (`vs_4_0`, `gs_4_0`, `ps_4_0`) and log `FIXME`.
- **Dependencies**: DXGI factory/adapter/device interfaces, `D3D10CoreCreateDevice`, `D3DCompileFromMemory`, Win32 `LoadLibraryA` for `d3d10ref.dll`.
- **Integration role**: Central bridge from public D3D10 creation APIs into Wine’s core D3D10/DXGI implementation.
- **Risks**:
  - WARP/NULL paths are fallback `FIXME` behavior, not true implementations.
  - Reference driver requires `d3d10ref.dll`; missing module returns failure.
  - Hardcoded feature level/profile responses may diverge from native edge cases.
- **Study notes**: If debugging app startup failures, this file is primary for adapter selection, SDK-version rejection, and swapchain creation errors.

## `sources/gaming/wine/dlls/d3d10/d3d10_private.h`
- **Purpose**: Internal header for d3d10 module: private types, effect-system data model, and cross-unit prototypes.
- **Important symbols/config**:
  - Defines `D3DERR_INVALIDCALL` locally (compat workaround note references D3DX10core).
  - Large internal structures for effect framework: `d3d10_effect`, `d3d10_effect_variable`, `d3d10_effect_type`, passes/techniques, shader/resource/state object representations.
  - Declares parser and backend interfaces: `d3d10_effect_parse`, `D3D10CoreCreateDevice`, `D3DCompileFromMemory`, `D3DDisassembleCode`.
- **Dependencies**: Public D3D10/D3DCompiler headers, Wine debug/rbtree infra, Win32 COM/base headers.
- **Integration role**: Shared contract between source files (`effect.c`, `stateblock.c`, `shader.c`, `d3d10_main.c`) and imported compiler/core layers.
- **Risks**:
  - Complex nested ownership/reference relationships (COM objects, shared pools, arrays) increase lifetime/leak risk.
  - Internal ABI changes here ripple through nearly all d3d10 compilation units.
- **Study notes**: Treat as the schema for effect-runtime state; pair with `effect.c` for lifecycle and parser semantics.

## `sources/gaming/wine/dlls/d3d10/shader.c`
- **Purpose**: Thin wrappers for shader compile/disassemble entry points.
- **Important symbols/config**:
  - `D3D10CompileShader(...)` forwards to `D3DCompileFromMemory(...)` with `eflags=0`.
  - `D3D10DisassembleShader(...)` forwards to `D3DDisassembleCode(...)`, mapping `color_code` to `D3D_DISASM_ENABLE_COLOR_CODE`.
- **Dependencies**: `d3d10_private.h` prototypes and linked d3dcompiler backend.
- **Integration role**: Maintains D3D10-era API facade while delegating implementation to compiler/disassembler layer.
- **Risks**: Mostly pass-through; behavior differences will come from underlying compiler DLL, not this wrapper.
- **Study notes**: Good low-risk area; useful for tracing parameter translation only.

## `sources/gaming/wine/dlls/d3d10/stateblock.c`
- **Purpose**: Implements `ID3D10StateBlock` capture/apply object plus `D3D10StateBlockMask*` utility APIs.
- **Important symbols/config**:
  - `struct d3d10_stateblock` stores full pipeline snapshot slots (VS/GS/PS, IA/OM/RS/SO/predication) plus mask.
  - COM methods: `QueryInterface`, `AddRef`, `Release`, `Capture`, `Apply`; `ReleaseAllDeviceObjects` and `GetDevice` are `E_NOTIMPL`.
  - `stateblock_cleanup(...)` releases all captured COM refs safely.
  - Bitmask helpers: `stateblock_mask_set_bits`, `stateblock_mask_clear_bits`, `stateblock_mask_get_bit`.
  - Public mask ops implemented: `Difference`, `DisableAll`, `DisableCapture`, `EnableAll`, `EnableCapture`, `GetSetting`, `Intersect`, `Union`.
- **Dependencies**: Extensive `ID3D10Device_*Get*/*Set*` calls, D3D10 constants for slot counts/state categories, COM lifetime management.
- **Integration role**: Supports middleware/debug tooling and engines that snapshot/restore pipeline state.
- **Risks**:
  - `GetDevice`/`ReleaseAllDeviceObjects` unimplemented can break consumers expecting full interface behavior.
  - Correctness depends on mask bit math; off-by-one or field-size mistakes would silently miscapture state.
  - Capture clears previous refs first; misuse around threading/reentrancy could be fragile (no explicit synchronization visible here).
- **Study notes**: For state bugs, inspect mask configuration first; capture/apply logic is straightforward but wide, so category-by-category verification is effective.

