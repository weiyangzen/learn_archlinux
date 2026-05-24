# Research: sources/gaming/wine/dlls/d3dcompiler_33/d3dcompiler_33.spec

Source group: `group-018621-b233f97effeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/d3dcompiler_33/Makefile.in`

**Purpose**
- Defines how Wine builds `d3dcompiler_33.dll`, including source files, version metadata, and compile-time configuration.

**Important symbols / configuration**
- `MODULE = d3dcompiler_33.dll`: output DLL target.
- `IMPORTS = wined3d`: links against Wine’s D3D runtime layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=33`: sets compiler-version-specific behavior via preprocessor.
- `PARENTSRC = ../d3dcompiler_43`: indicates shared/upstream source reuse from the `d3dcompiler_43` tree.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: injects vkd3d-related include/compiler flags.
- Version fields:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,18,904,15`
- `SOURCES`: parser/compiler/reflection pipeline pieces (`asmparser.c`, lexer/parser files `.l/.y`, `compiler.c`, `reflection.c`, etc.).

**Dependencies**
- Build/runtime dependency on `wined3d`.
- Build flag dependency on `VKD3D_PE_CFLAGS`.
- Source/layout dependency on `../d3dcompiler_43` due to `PARENTSRC`.

**Integration role**
- Acts as a compatibility-layer D3D shader compiler DLL (version 33 surface) while reusing newer/shared implementation structure.

**Risks**
- `PARENTSRC` coupling can cause version-drift issues if `d3dcompiler_43` internals change unexpectedly.
- Parser sources (`.l/.y`) imply generated code/toolchain sensitivity (lex/yacc variants).
- `D3D_COMPILER_VERSION=33` gating may mask behavior differences if not consistently applied across shared sources.

**Study notes**
- Compare this Makefile with `d3dcompiler_43` to identify exactly what is overridden vs inherited.
- Trace where `D3D_COMPILER_VERSION` is consumed to understand version-specific logic boundaries.

---

### FILE: `sources/gaming/wine/dlls/d3dcompiler_33/d3dcompiler_33.spec`

**Purpose**
- Declares exported DLL entry points and calling conventions for `d3dcompiler_33`, mapping some exports to internal Wine implementations.

**Important symbols / configuration**
- Export mappings:
  - `D3DCompileFromMemory -> D3DCompile`
  - `D3DDisassembleCode -> D3DDisassemble`
  - `D3DGetCodeDebugInfo -> D3DGetDebugInfo`
  - `D3DPreprocessFromMemory -> D3DPreprocess`
  - `D3DReflectCode -> D3DReflect`
- Direct exported functions (no alias shown):  
  `D3DGetInputAndOutputSignatureBlob`, `D3DGetInputSignatureBlob`, `D3DGetOutputSignatureBlob`.
- Stubs (declared but not implemented):
  - `D3DDisassembleEffect`
  - `DebugSetMute`
- All non-stub exports use `stdcall` ABI declarations with explicit argument shapes.

**Dependencies**
- Depends on implementation symbols in C sources (likely from shared `d3dcompiler_*` code).
- ABI compatibility depends on exact signature/calling convention correctness.

**Integration role**
- Primary ABI contract for apps loading `d3dcompiler_33.dll`; bridges legacy API names to shared internal routines.

**Risks**
- Stubbed exports can break or degrade applications that require those APIs.
- Alias-based exports can hide semantic mismatches if legacy API behavior differs from mapped internal function behavior.
- Signature mistakes in `.spec` would cause runtime stack/call corruption on Windows ABI boundaries.

**Study notes**
- Verify which apps hit `D3DDisassembleEffect`/`DebugSetMute`; prioritize implementation only if real-world breakage is observed.
- Cross-check this `.spec` against native `d3dcompiler_33` export set for completeness and ordinal/name fidelity.

