# Research: sources/gaming/wine/dlls/d3dcompiler_37/d3dcompiler_37.spec

Source group: `group-018625-67538533fb0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dcompiler_37/Makefile.in`

**Purpose**
Build recipe for Wine’s `d3dcompiler_37.dll`, defining module identity, shared source layout, compile-time flags, and exported implementation sources.

**Important symbols / configuration**
- `MODULE = d3dcompiler_37.dll`: target DLL name.
- `IMPORTS = wined3d`: links/imports Wine’s D3D runtime layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=37`: version-gating macro for code paths/behavior.
- `PARENTSRC = ../d3dcompiler_43`: source inheritance/reuse from the `d3dcompiler_43` tree.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: extra include/compile flags from VKD3D build settings.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,22,949,2248`
- `SOURCES`: lexer/parser + compiler/reflection/utility pipeline (`asmshader.l/.y`, `compiler.c`, `reflection.c`, etc.).

**Dependencies**
- Direct Wine dependency: `wined3d`.
- Build-time flag dependency: `VKD3D_PE_CFLAGS`.
- Structural dependency on sibling/parent implementation (`d3dcompiler_43`).

**Integration role**
Acts as a versioned façade DLL in Wine’s D3D stack, likely reusing a newer compiler codebase while presenting `_37` ABI/version identity.

**Risks**
- `PARENTSRC` coupling can introduce subtle behavior drift from true `_37` expectations.
- Parser/lexer sources (`.l/.y`) can change generated code behavior if toolchain versions vary.
- VKD3D flags may create cross-module compile assumptions.

**Study notes**
- Compare with `d3dcompiler_43/Makefile.in` to identify what is version-specific vs shared.
- Track where `D3D_COMPILER_VERSION` is consumed to map behavior differences.

---

## `sources/gaming/wine/dlls/d3dcompiler_37/d3dcompiler_37.spec`

**Purpose**
Defines DLL export table and calling conventions for `d3dcompiler_37`, including forward mappings and unimplemented stubs.

**Important symbols / configuration**
- Export aliases:
  - `D3DCompileFromMemory -> D3DCompile`
  - `D3DDisassembleCode -> D3DDisassemble`
  - `D3DPreprocessFromMemory -> D3DPreprocess`
  - `D3DReflectCode -> D3DReflect`
  - `D3DGetCodeDebugInfo -> D3DGetDebugInfo`
- Direct exports present: input/output signature blob APIs.
- Stubbed (not implemented here): `D3DDisassembleEffect`, `DebugSetMute`.
- Calling convention mostly `stdcall`, with typed argument signatures for ABI stability.

**Dependencies**
- Depends on corresponding internal implementations (`D3DCompile`, `D3DDisassemble`, etc.) in source/C parent tree.
- ABI contract with Windows applications expecting `d3dcompiler_37` entry points.

**Integration role**
Primary ABI boundary: ensures app-visible symbol names for this DLL version map onto Wine’s internal compiler/disassembler/reflection functions.

**Risks**
- Stub exports may cause runtime feature gaps for apps relying on those APIs.
- Alias mapping can hide semantic mismatches if `_37` callers expect older behavior but implementation is shared with newer code.
- Any signature mismatch in `.spec` would break binary compatibility.

**Study notes**
- Cross-check exported names against native `d3dcompiler_37` docs/import libs for completeness.
- Audit behavior of aliased targets to confirm `_37`-compatible semantics, especially around preprocessing/reflection/debug info.

