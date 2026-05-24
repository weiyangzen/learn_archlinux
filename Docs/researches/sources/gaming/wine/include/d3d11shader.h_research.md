# Research: sources/gaming/wine/include/d3d11shader.h

Source group: `group-019920-8d524f6068d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/d3d11shader.h`

- **Purpose**: Declares D3D11 shader reflection and shader-linking COM contracts used by `d3dcompiler`/runtime consumers (reflection metadata, module/linker interfaces, function-linking graph).
- **Important symbols/config**:
  - `D3D_COMPILER_VERSION` defaulted to `47`, with ABI-sensitive conditionals:
    - `IID_ID3D11ShaderReflection` changes for compiler versions `<=42`, `43`, `>=44`.
    - `D3D11_SIGNATURE_PARAMETER_DESC` includes `MinPrecision` only when `>=46`.
  - Shader capability flags: `D3D_SHADER_REQUIRES_*` bitmask family.
  - Core descriptors: `D3D11_SHADER_DESC`, `D3D11_SHADER_VARIABLE_DESC`, `D3D11_SHADER_INPUT_BIND_DESC`, `D3D11_PARAMETER_DESC`.
  - COM interfaces: `ID3D11ShaderReflection*`, `ID3D11Module*`, `ID3D11Linker`, `ID3D11FunctionLinkingGraph`.
- **Dependencies**: Pulls foundational enums/types from `d3dcommon.h` and `IUnknown`/GUID/COM macros from the Windows/Wine headers.
- **Integration role**: Serves as the contract boundary for Wine’s D3D compiler/reflection implementation and for apps/tools introspecting shader bytecode or composing HLSL modules at runtime.
- **Risks**:
  - Version-gated fields/IIDs can silently mismatch consumers if `D3D_COMPILER_VERSION` differs across compile units.
  - COM interface binary compatibility is strict; method order/signature drift breaks callers.
  - Several methods expose raw pointers/strings with implicit lifetime rules (`const char *`, `void *DefaultValue`), easy misuse point.
- **Study notes**:
  - Trace reflection flow first: `ID3D11ShaderReflection::GetDesc` → buffer/resource/parameter desc methods.
  - Then map linker flow: `ID3D11Module::CreateInstance` → `ID3D11Linker::Link`/`UseLibrary`.
  - Keep a small matrix of which descriptors/methods are compiler-version dependent.

## FILE: `sources/gaming/wine/include/d3d12.idl`

- **Purpose**: Master IDL for D3D12 API surface in Wine, generating COM interfaces, enums, structs, constants, and exported helper function signatures to match Windows headers/ABI.
- **Important symbols/config**:
  - Massive constant block (`D3D12_*`) encodes hardware/API limits, defaults, alignments, shader and pipeline constraints.
  - Bitflag enums with `DEFINE_ENUM_FLAG_OPERATORS(...)` via `cpp_quote` (C++-side operator support).
  - Core object model:
    - Base: `ID3D12Object` → `ID3D12DeviceChild` → `ID3D12Pageable`.
    - Device progression: `ID3D12Device` through `ID3D12Device10`.
    - Command list progression: `ID3D12GraphicsCommandList` through `...List7`.
  - Resource/pipeline descriptors: heaps/resources/views, root signatures (v1.0/v1.1), PSO structs, feature query structs `D3D12_FEATURE_DATA_*`.
  - Newer subsystems included: raytracing, mesh shaders, VRS, DRED diagnostics, shader cache sessions, enhanced barriers (`D3D12_BARRIER_*`).
  - Exported entrypoints/types: `D3D12CreateDevice`, root signature serializers/deserializers, `D3D12GetInterface`, experimental feature GUIDs.
- **Dependencies**: Imports `oaidl.idl`, `ocidl.idl`, `dxgi.idl`, `d3dcommon.idl`; relies on DXGI formats/sample descs, D3D common enums, COM/IDL attributes.
- **Integration role**:
  - Canonical ABI contract for Wine’s D3D12 implementation and any consumers compiling against Wine headers.
  - Bridges legacy and modern D3D12 models (old `RESOURCE_STATES` barriers plus enhanced barrier model).
  - Enables feature discovery and versioned interface negotiation across evolving hardware/runtime capabilities.
- **Risks**:
  - Extremely high maintenance burden: any SDK drift can introduce subtle ABI/behavior mismatches.
  - Interface version layering (`DeviceN`, `CommandListN`) must preserve exact inheritance and vtable order.
  - Mixed old/new synchronization APIs can cause incorrect usage paths in consumers if not documented clearly.
  - Presence of many optional/experimental features increases conditional behavior complexity.
  - Minor naming inconsistencies/typos in identifiers are low ABI risk but raise implementation/readability risk.
- **Study notes**:
  - Learn by vertical slices, not by full-file linear read:
    1. Device creation + feature queries (`ID3D12Device::CheckFeatureSupport` + `D3D12_FEATURE_DATA_*`).
    2. Resource lifecycle (heap/resource descs, states/layouts, barriers).
    3. Command recording/execution (queue/list interfaces and sync/fence objects).
    4. Pipeline/root signature serialization and PSO creation paths.
    5. Advanced paths: raytracing, DRED, enhanced barriers.
  - Build an inheritance map for `ID3D12Device*` and `ID3D12GraphicsCommandList*` to track when each capability appears.

