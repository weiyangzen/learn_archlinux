# Research: sources/gaming/wine/dlls/d3dcompiler_36/d3dcompiler_36.spec

Source group: `group-018624-a5e8f8c46516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_36/Makefile.in`

- **Purpose**: Build definition for Wine’s `d3dcompiler_36.dll`, including module identity, version metadata, source list, and compile-time wiring.
- **Important symbols/configuration**:
  - `MODULE = d3dcompiler_36.dll`
  - `IMPORTS = wined3d` (runtime/import dependency)
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=36` (version-select behavior in shared code)
  - `PARENTSRC = ../d3dcompiler_43` (reuses parent implementation tree)
  - `EXTRAINCL = $(VKD3D_PE_CFLAGS)` (additional include/flags from VKD3D-related build config)
  - Version strings:
    - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
    - `VER_PRODUCTVERSION = 9,19,949,2111`
  - `SOURCES` includes parser/compiler/reflection pipeline files (`asmparser.c`, `asmshader.l/.y`, `compiler.c`, `reflection.c`, etc.).
- **Dependencies**:
  - Wine build system conventions for `Makefile.in`.
  - `wined3d` import library/module.
  - Parent source directory `../d3dcompiler_43`.
  - Lexer/parser toolchain implied by `.l`/`.y` sources.
- **Integration role**: Acts as the module-level glue so this DLL can be built as a versioned D3D compiler variant while sharing code with `d3dcompiler_43`.
- **Risks**:
  - Drift between `D3D_COMPILER_VERSION=36` expectations and reused `d3dcompiler_43` code.
  - Parser generator/tooling mismatch for `.l`/`.y` files.
  - Version/resource metadata not matching expected app checks.
- **Study notes**:
  - Compare with sibling `d3dcompiler_*` Makefiles to confirm intentional deltas.
  - Trace where `D3D_COMPILER_VERSION` gates behavior in shared sources.
  - Verify how `VKD3D_PE_CFLAGS` is defined and whether it is required for this module.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_36/d3dcompiler_36.spec`

- **Purpose**: Export table specification for `d3dcompiler_36.dll` ABI surface (stdcall signatures, implemented mappings, and stubs).
- **Important symbols/configuration**:
  - Implemented exports mapped to internal handlers:
    - `D3DCompileFromMemory(...) -> D3DCompile`
    - `D3DDisassembleCode(...) -> D3DDisassemble`
    - `D3DGetCodeDebugInfo(...) -> D3DGetDebugInfo`
    - `D3DPreprocessFromMemory(...) -> D3DPreprocess`
    - `D3DReflectCode(...) -> D3DReflect`
  - Direct exports listed:
    - `D3DGetInputAndOutputSignatureBlob`
    - `D3DGetInputSignatureBlob`
    - `D3DGetOutputSignatureBlob`
  - Stubbed/unimplemented:
    - `D3DDisassembleEffect`
    - `DebugSetMute`
- **Dependencies**:
  - Matching function implementations in module sources (likely via shared parent code).
  - Wine spec/loader infrastructure for generating PE exports.
- **Integration role**: Defines Windows-facing DLL entrypoints and compatibility contract for apps expecting `d3dcompiler_36` APIs.
- **Risks**:
  - Stubbed exports can cause runtime feature gaps/failures in apps that require them.
  - Signature or calling convention mismatch would be high-impact ABI breakage.
  - Alias mappings may hide semantic differences if underlying handlers are newer-behavior implementations.
- **Study notes**:
  - Confirm each non-stub export resolves to concrete implementation and expected HRESULT behavior.
  - Check tests (if present) for stubbed APIs to understand current compatibility limits.
  - Compare against native `d3dcompiler_36` export set for completeness and naming parity.

