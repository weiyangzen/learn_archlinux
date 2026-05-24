# Research: sources/gaming/wine/include/d3d10sdklayers.idl

Source group: `group-019918-6ba0c0d989e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/d3d10.idl`

- **Purpose**: Primary Direct3D 10 ABI contract in Wine: constants, enums, structs, COM interfaces, and creation/runtime method signatures.
- **Important symbols/configuration**:
  - Massive `_D3D10_CONSTANTS` block (limits/defaults/spec metadata), `D3D10_SDK_VERSION = 29`.
  - HRESULT helpers: `MAKE_D3D10_HRESULT`, `MAKE_D3D10_STATUS`.
  - C++ helper inline `D3D10CalcSubresource(level, layer, level_count)`.
  - Core descriptors (`D3D10_*_DESC`) for blend/depth/rasterizer/sampler/resources/views.
  - View unions keyed by `ViewDimension` (`D3D10_*_VIEW_DESC`).
  - Full COM interface graph: `ID3D10DeviceChild` -> resources/views/states/shaders/async objects; central `ID3D10Device`; `ID3D10Multithread`.
- **Dependencies**: `oaidl.idl`, `ocidl.idl`, `dxgi.idl`, `d3dcommon.idl`; includes `d3d10sdklayers.h`, `d3d10misc.h`, `d3d10shader.h`, `d3d10effect.h`.
- **Integration role**: Foundation header for all D3D10-facing codepaths (resource creation, pipeline state binding, draw/dispatch-era operations, query/counter plumbing).
- **Risks**:
  - ABI fragility: enum numeric values, struct/union layout, UUIDs, method order must exactly match Windows.
  - Descriptor unions can be misused if `ViewDimension` and active union member diverge.
  - Several defaults/limits must remain spec-accurate; drift causes subtle app compatibility bugs.
- **Study notes**:
  - `ID3D10Device` has highly symmetric `Set*`/`Get*` state APIs; useful for tracing state transitions.
  - C++ `CD3D10_*_DESC` wrappers are convenience-only; wire ABI is still raw C structs.

## FILE: `sources/gaming/wine/include/d3d10_1.idl`

- **Purpose**: D3D10.1 extension layer over D3D10 (feature levels, improved blend/SRV types, device v2 interface).
- **Important symbols/configuration**:
  - `D3D10_FEATURE_LEVEL1` includes `10_0`, `10_1`, plus `9_1/9_2/9_3`.
  - `D3D10_BLEND_DESC1` + `D3D10_RENDER_TARGET_BLEND_DESC1` add independent RT blend control.
  - `D3D10_SHADER_RESOURCE_VIEW_DESC1` adds `TextureCubeArray`.
  - New interfaces: `ID3D10BlendState1`, `ID3D10ShaderResourceView1`, `ID3D10Device1`.
  - Factory entry points: `D3D10CreateDevice1`, `D3D10CreateDeviceAndSwapChain1`; `D3D10_1_SDK_VERSION = 0x20`.
- **Dependencies**: imports `d3d10.idl`; includes `d3d10_1shader.h`.
- **Integration role**: Compatibility bridge for apps targeting 10.1 semantics while reusing base D3D10 object model.
- **Risks**:
  - Feature-level handling must be precise, especially for 9.x-on-10 runtime behavior.
  - New `Desc1` shapes must stay binary-compatible with expected SDK behavior.
- **Study notes**:
  - `ID3D10Device1` is additive (inherits `ID3D10Device`), so vtable extension correctness is critical.

## FILE: `sources/gaming/wine/include/d3d10_1shader.h`

- **Purpose**: C header defining `ID3D10ShaderReflection1` (D3D10.1 shader reflection extensions).
- **Important symbols/configuration**:
  - `IID_ID3D10ShaderReflection1`.
  - `DECLARE_INTERFACE_` block adds methods like `GetMovInstructionCount`, `GetBitwiseInstructionCount`, `IsLevel9Shader`, `IsSampleFrequencyShader`.
- **Dependencies**: includes `d3d10shader.h`; uses COM macros (`DEFINE_GUID`, `DECLARE_INTERFACE_`, `STDMETHOD`).
- **Integration role**: Reflection/introspection extension used by D3D10.1 shader tooling/runtime checks.
- **Risks**:
  - COM vtable order and GUID must exactly match Windows.
  - C macro-based interface declarations are easy to break with subtle signature edits.
- **Study notes**:
  - This is reflection-only API surface; no resource/pipeline mutation.

## FILE: `sources/gaming/wine/include/d3d10effect.idl`

- **Purpose**: D3D10 Effects framework API (FX system): typed effect variables, techniques/passes, state blocks, compile/create helpers.
- **Important symbols/configuration**:
  - Flags: `D3D10_EFFECT_VARIABLE_*`, effect compile flags.
  - `D3D10_DEVICE_STATE_TYPES` and `D3D10_STATE_BLOCK_MASK` for capture/apply granularity.
  - Rich interface family: `ID3D10EffectVariable` + typed `As*` variants, `ID3D10EffectTechnique`, `ID3D10EffectPass`, `ID3D10StateBlock`, `ID3D10EffectPool`.
  - Functions: `D3D10CompileEffectFromMemory`, `D3D10CreateEffect*`, state-block mask algebra helpers.
- **Dependencies**: imports `d3d10.idl` and `d3d10shader.idl`; uses many D3D10 constants for mask sizing.
- **Integration role**: Higher-level material/state orchestration abstraction on top of low-level `ID3D10Device` state APIs.
- **Risks**:
  - Effects framework is legacy in many stacks; compatibility expectations are strict for older games/tools.
  - Many raw pointer/string APIs require careful lifetime and bounds handling.
  - State-block mask math is sensitive to slot-count constants; mismatches can corrupt capture/apply behavior.
- **Study notes**:
  - `ComputeStateBlockMask` appears at both technique/pass levels, useful for precomputing state deltas.

## FILE: `sources/gaming/wine/include/d3d10misc.h`

- **Purpose**: Small C-facing utility header for device/swapchain/blob creation entry points.
- **Important symbols/configuration**:
  - `D3D10_DRIVER_TYPE` (`HARDWARE`, `REFERENCE`, `NULL`, `SOFTWARE`, `WARP`).
  - `D3D10CreateDevice`, `D3D10CreateDeviceAndSwapChain`, `D3D10CreateBlob`.
- **Dependencies**: includes `d3d10.h`; uses DXGI types via that include chain.
- **Integration role**: Typical application bootstrap surface before using `ID3D10Device`.
- **Risks**:
  - `sdk_version` must match expected constants.
  - Software/WARP paths depend on module/driver selection and can fail differently than hardware paths.
- **Study notes**:
  - Header is intentionally minimal; most behavior contracts are defined in `d3d10.idl`.

## FILE: `sources/gaming/wine/include/d3d10sdklayers.idl`

- **Purpose**: Debug-layer and diagnostics API surface for D3D10.
- **Important symbols/configuration**:
  - Debug feature flags (`FLUSH_PER_RENDER_OP`, etc.).
  - Large `D3D10_MESSAGE_ID` taxonomy (core + D3D10L9 ranges).
  - Filtering structs: `D3D10_INFO_QUEUE_FILTER_DESC`, `D3D10_INFO_QUEUE_FILTER`.
  - Interfaces: `ID3D10Debug`, `ID3D10SwitchToRef`, `ID3D10InfoQueue`.
- **Dependencies**: imports `oaidl.idl`, `ocidl.idl`, `dxgi.idl`; included conditionally from `d3d10.idl`.
- **Integration role**: Validation, message collection/filtering, and runtime diagnostics around core D3D10 usage.
- **Risks**:
  - Message ID value drift breaks tooling/filters and app diagnostics expectations.
  - InfoQueue APIs use caller-managed buffers/sizes; easy source of sizing bugs.
- **Study notes**:
  - `D3D10_IGNORE_SDK_LAYERS` gate in core header controls whether this layer is part of the compile surface.

## FILE: `sources/gaming/wine/include/d3d10shader.idl`

- **Purpose**: Shader compilation/disassembly/reflection contract for D3D10.
- **Important symbols/configuration**:
  - Shader compile flags (`D3D10_SHADER_*`) and optimization levels (`LEVEL0..3`).
  - Typedef aliases to shared D3D common shader types.
  - Reflection descriptors (`D3D10_SHADER_DESC`, `_INPUT_BIND_DESC`, `_SIGNATURE_PARAMETER_DESC`, etc.).
  - Reflection interfaces: `ID3D10ShaderReflectionType`, `...Variable`, `...ConstantBuffer`, `ID3D10ShaderReflection`.
  - Entry points: `D3D10CompileShader`, `D3D10DisassembleShader`, profile getters, `D3D10ReflectShader`, signature/debug blob extractors.
- **Dependencies**: imports `d3d10.idl`; transitively relies on d3dcommon type system.
- **Integration role**: Connects HLSL/toolchain output with runtime pipeline setup and introspection (e.g., input layout/resource bindings).
- **Risks**:
  - Flag combinations are bitmask-sensitive; wrong combinations alter optimization/validation semantics.
  - Reflection data must align with runtime object creation expectations (input signatures, resource bindings).
- **Study notes**:
  - This file is the bridge between compile-time shader metadata and runtime binding correctness.

