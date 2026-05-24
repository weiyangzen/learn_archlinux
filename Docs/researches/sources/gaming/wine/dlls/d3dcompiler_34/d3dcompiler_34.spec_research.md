# Research: sources/gaming/wine/dlls/d3dcompiler_34/d3dcompiler_34.spec

Source group: `group-018622-8fff675a84b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/d3dcompiler_34/Makefile.in`

- **Purpose**: Build recipe for `d3dcompiler_34.dll` as a legacy D3DCompiler DLL variant.
- **Important symbols/config**:
  - `MODULE = d3dcompiler_34.dll`
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=34` (compile-time version switch)
  - `PARENTSRC = ../d3dcompiler_43` (reuses code from the `d3dcompiler_43` source directory)
  - `IMPORTS = wined3d`
  - `EXTRAINCL = $(VKD3D_PE_CFLAGS)`
  - Version metadata: `VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION = 9,19,949,46`
  - `SOURCES` list mirrors shared compiler components (`asmparser`, `asmshader`, `blob`, `bytecodewriter`, `compiler`, `reflection`, `utils`)
- **Dependencies**:
  - Runtime/import dependency on `wined3d`.
  - Build include flags from VKD3D (`VKD3D_PE_CFLAGS`).
  - Source-level dependency on `../d3dcompiler_43` via `PARENTSRC`.
- **Integration role**:
  - Acts as a versioned facade over shared compiler code, producing the `_34` ABI target without duplicating C sources in this folder.
- **Risks**:
  - Tight coupling to `d3dcompiler_43` can cause silent behavior drift in `_34` when shared code changes.
  - Version-conditional behavior (`D3D_COMPILER_VERSION`) must be consistently respected in shared sources.
  - Metadata version may affect app compatibility checks.
- **Study notes**:
  - Inspect conditional branches in `d3dcompiler_43/{compiler.c,reflection.c,utils.c}` keyed by `D3D_COMPILER_VERSION`.
  - Confirm build-system semantics of `PARENTSRC` for generated lexer/parser inputs (`.l/.y`).

### FILE: `sources/gaming/wine/dlls/d3dcompiler_34/d3dcompiler_34.spec`

- **Purpose**: Defines exported API surface/ABI for `d3dcompiler_34.dll`.
- **Important symbols/config**:
  - Export forwarding/aliasing to shared implementations, e.g.:
    - `D3DCompileFromMemory -> D3DCompile`
    - `D3DDisassembleCode -> D3DDisassemble`
    - `D3DGetCodeDebugInfo -> D3DGetDebugInfo`
    - `D3DPreprocessFromMemory -> D3DPreprocess`
    - `D3DReflectCode -> D3DReflect`
  - Signature blob exports:
    - `D3DGetInputSignatureBlob`
    - `D3DGetOutputSignatureBlob`
    - `D3DGetInputAndOutputSignatureBlob`
  - Stubbed/unimplemented exports:
    - `D3DDisassembleEffect`
    - `DebugSetMute`
- **Dependencies**:
  - Depends on concrete implementations of aliased entry points (provided by shared d3dcompiler code path).
  - ABI contract depends on stdcall signatures exactly matching client expectations.
- **Integration role**:
  - Provides legacy function names expected by older applications while internally reusing newer/common implementation names.
- **Risks**:
  - Stubbed APIs can break titles/tools that require those calls.
  - Any mismatch between spec prototypes and implementation calling conventions can cause hard runtime failures.
  - Export set is narrower than `d3dcompiler_43` (by design), which may expose compatibility gaps for apps assuming newer APIs.
- **Study notes**:
  - Compare behavior and return codes of aliased functions against native `d3dcompiler_34`.
  - Validate stub behavior paths in conformance tests under `d3dcompiler_43/tests` (or add `_34`-specific coverage if missing).

