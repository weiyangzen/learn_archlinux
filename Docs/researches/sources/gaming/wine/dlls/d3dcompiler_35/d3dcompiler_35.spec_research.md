# Research: sources/gaming/wine/dlls/d3dcompiler_35/d3dcompiler_35.spec

Source group: `group-018623-6cf0b782a6a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_35/Makefile.in`

**Purpose**
Build recipe for Wine’s `d3dcompiler_35.dll`, defining module identity, shared source layout, compile-time flags, and source list.

**Important symbols / configuration**
- `MODULE = d3dcompiler_35.dll`: target DLL name.
- `IMPORTS = wined3d`: links against Wine’s Direct3D support layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=35`: compile-time version macro; likely gates version-specific behavior in shared code.
- `PARENTSRC = ../d3dcompiler_43`: code is reused from the `d3dcompiler_43` tree instead of a standalone 35-only implementation.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: adds include/flags from VKD3D PE build settings.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,19,949,1104`
- `SOURCES`: parser/compiler/reflection pipeline sources (`asmparser.c`, lexer/parser `asmshader.l/.y`, `bytecodewriter.c`, `compiler.c`, `reflection.c`, etc.).

**Dependencies**
- Direct build dependency on `wined3d`.
- Build-time dependency on generated parser sources from `.l` / `.y` files.
- Shared implementation dependency via `PARENTSRC` on `d3dcompiler_43` source hierarchy.
- VKD3D-related compile flags through `VKD3D_PE_CFLAGS`.

**Integration role**
Acts as a versioned façade module (`_35`) over largely shared D3D compiler internals, allowing Wine to expose legacy `d3dcompiler_35` behavior while minimizing code duplication.

**Risks**
- Version skew risk: shared parent source (`_43`) plus `D3D_COMPILER_VERSION=35` may miss subtle 35-specific semantics if macro guards are incomplete.
- Parser toolchain sensitivity (`.l/.y`) can cause nondeterministic build/runtime differences if tool versions vary.
- Coupling to VKD3D flags could introduce build portability issues across environments.

**Study notes**
- To understand actual API behavior differences, inspect how `D3D_COMPILER_VERSION` is consumed in shared sources under `../d3dcompiler_43`.
- Focus on `compiler.c`, `reflection.c`, and export-mapped entrypoints for compatibility behavior.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_35/d3dcompiler_35.spec`

**Purpose**
Wine spec file defining exported symbols and calling conventions for `d3dcompiler_35.dll` API surface.

**Important symbols / configuration**
- Forwarded/implemented stdcall exports:
  - `D3DCompileFromMemory -> D3DCompile`
  - `D3DDisassembleCode -> D3DDisassemble`
  - `D3DGetCodeDebugInfo -> D3DGetDebugInfo`
  - `D3DPreprocessFromMemory -> D3DPreprocess`
  - `D3DReflectCode -> D3DReflect`
  - Signature blob APIs: `D3DGetInputAndOutputSignatureBlob`, `D3DGetInputSignatureBlob`, `D3DGetOutputSignatureBlob`
- Stubbed (not implemented) exports:
  - `D3DDisassembleEffect`
  - `DebugSetMute`

**Dependencies**
- Depends on internal implementations named in right-hand mappings (`D3DCompile`, `D3DDisassemble`, etc.), likely from shared compiler code.
- ABI dependency on stdcall signatures and parameter layouts defined here.

**Integration role**
Defines the binary contract Windows apps expect from `d3dcompiler_35`; maps legacy export names to Wine’s internal implementation names and marks unimplemented endpoints explicitly.

**Risks**
- Stubbed exports can cause runtime feature gaps for applications that call them.
- Any signature mismatch in `.spec` vs implementation would be high-impact ABI breakage.
- Alias mapping means behavior parity relies on shared internal function compatibility with the `_35` contract.

**Study notes**
- Verify whether stubbed functions are commonly used by target games/apps.
- Cross-check mapped implementations for version-conditional behavior tied to `D3D_COMPILER_VERSION=35`.
- If debugging app compatibility, start with these exports to confirm call path and stub hits.

