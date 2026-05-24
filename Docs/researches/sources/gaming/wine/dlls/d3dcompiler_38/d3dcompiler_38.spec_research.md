# Research: sources/gaming/wine/dlls/d3dcompiler_38/d3dcompiler_38.spec

Source group: `group-018626-015ef60bc5af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_38/Makefile.in`

- **Purpose**: Build recipe for Wine’s `d3dcompiler_38.dll`, reusing shared implementation from the `d3dcompiler_43` parent source tree.
- **Important symbols/configuration**:
  - `MODULE = d3dcompiler_38.dll`: output DLL identity.
  - `IMPORTS = wined3d`: links/imports Wine’s D3D runtime support layer.
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=38`: compile-time API/version behavior switch.
  - `PARENTSRC = ../d3dcompiler_43`: this module inherits/compiles sources from the newer compiler tree.
  - `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: injects vkd3d-related include/flags into this build.
  - Version metadata:
    - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
    - `VER_PRODUCTVERSION = 9,23,949,2378`
  - Sources include parser/lexer (`asmshader.l`, `asmshader.y`), compile/disassembly support (`compiler.c`, `bytecodewriter.c`, `reflection.c`), and utility/blob logic.
- **Dependencies**:
  - Direct: `wined3d`.
  - Build/tooling implied by sources: lexer/parser generation for `.l`/`.y` files.
  - Flags dependency: `VKD3D_PE_CFLAGS` must be defined by upper build system/config.
- **Integration role**: Provides D3DCompiler v38-facing binary while sharing most implementation with v43-era code, likely via version-gated behavior (`D3D_COMPILER_VERSION`).
- **Risks**:
  - Cross-version reuse (`PARENTSRC` from v43) can drift from true v38 quirks.
  - Parser generator/toolchain mismatches can break asm shader parsing path.
  - `VKD3D_PE_CFLAGS` coupling may introduce environment-specific build fragility.
- **Study notes**:
  - Compare with sibling `d3dcompiler_4x` Makefiles to map what is version-specific vs shared.
  - Trace how `D3D_COMPILER_VERSION` is consumed in `compiler.c`/`reflection.c` for behavior differences.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_38/d3dcompiler_38.spec`

- **Purpose**: Wine spec file defining exported DLL entry points and calling conventions for `d3dcompiler_38`.
- **Important symbols/configuration**:
  - Export forwarding/mapping examples:
    - `D3DCompileFromMemory` -> `D3DCompile`
    - `D3DDisassembleCode` -> `D3DDisassemble`
    - `D3DGetCodeDebugInfo` -> `D3DGetDebugInfo`
    - `D3DPreprocessFromMemory` -> `D3DPreprocess`
    - `D3DReflectCode` -> `D3DReflect`
  - Implemented as `@ stdcall ...` for ABI compatibility.
  - Explicit unimplemented exports marked `@ stub`: `D3DDisassembleEffect`, `D3DReturnFailure1`, `DebugSetMute`.
- **Dependencies**:
  - Relies on internal implementations of mapped symbols (`D3DCompile`, `D3DDisassemble`, etc.) from module sources/shared parent code.
  - ABI contract depends on exact signature layout in spec.
- **Integration role**: Defines the external Windows-compatible API surface and symbol names consumers load from `d3dcompiler_38.dll`.
- **Risks**:
  - Stubbed exports may cause runtime feature gaps for apps expecting full native behavior.
  - Signature/calling-convention mismatches in spec would cause hard-to-debug interop failures.
  - Alias mapping hides internal naming differences; regressions can appear when shared implementation changes.
- **Study notes**:
  - Cross-check spec against native `d3dcompiler_38` export set for coverage gaps.
  - Validate where each mapped function is implemented and whether version-38-specific behavior is preserved despite shared code.

