# Research: sources/gaming/wine/dlls/d3dcompiler_46/d3dcompiler_46.spec

Source group: `group-018636-82eb8c1b5679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_46/Makefile.in`

**Purpose**
- Build recipe for Wine’s `d3dcompiler_46.dll` module and its import library.
- Declares source set and build-time identity/version metadata.

**Important symbols / configuration**
- `MODULE = d3dcompiler_46.dll`: output DLL name.
- `IMPORTLIB = d3dcompiler_46`: import library name.
- `IMPORTS = wined3d`: links against Wine’s Direct3D core layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=46`: compile-time version macro used by shared code paths.
- `PARENTSRC = ../d3dcompiler_43`: indicates source reuse/inheritance from the `d3dcompiler_43` tree.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: injects vkd3d-related compile flags/includes.
- Version fields:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,30,9200,20789`
- `SOURCES`: parser/compiler pipeline files (`asmshader.l/.y`, `asmparser.c`, `compiler.c`, `bytecodewriter.c`, reflection/blob/utils).

**Dependencies**
- Direct: `wined3d`, lexer/yacc-generated sources (`.l`, `.y`), vkd3d PE CFLAGS.
- Structural: parent-source dependency on `d3dcompiler_43` implementation.

**Integration role**
- Acts as build-time contract for exposing a `d3dcompiler_46`-compatible DLL while reusing older compiler codebase components.
- Bridges shader compilation/disassembly/reflection sources into a Windows-compatible DLL artifact.

**Risks**
- Version skew risk: `D3D_COMPILER_VERSION=46` over `PARENTSRC=...43` can create subtle API/behavior mismatches if conditionals are incomplete.
- Toolchain risk around lexer/parser generation consistency.
- External flag coupling (`VKD3D_PE_CFLAGS`) may affect portability or reproducibility if environment differs.

**Study notes**
- Compare with sibling `d3dcompiler_43/47` Makefiles to identify intentional deltas.
- Trace where `D3D_COMPILER_VERSION` branches behavior in shared sources.
- Verify whether version resource values are expected for app compatibility checks.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_46/d3dcompiler_46.spec`

**Purpose**
- Wine spec file defining exported `d3dcompiler_46.dll` entry points, calling conventions, and implementation status (`stdcall` vs `stub`).

**Important symbols / configuration**
- Implemented exports include core APIs:
  - `D3DCompile`, `D3DCompile2`, `D3DCompileFromFile`
  - `D3DAssemble`, `D3DPreprocess`
  - `D3DCreateBlob`, `D3DReadFileToBlob`, `D3DWriteBlobToFile`
  - reflection/signature/debug helpers (`D3DReflect`, `D3DGet*Blob*`, `D3DGetDebugInfo`, `D3DStripShader`, `D3DDisassemble`)
- `-private` on `D3DAssemble`: exported but marked private in Wine’s spec semantics.
- Stubbed/unimplemented exports include:
  - `D3DCompressShaders`, `D3DDecompressShaders`
  - `D3DDisassemble10Effect`, `D3DDisassemble11Trace`, `D3DDisassembleRegion`
  - `D3DGetTraceInstructionOffsets`, `D3DReturnFailure1`, `D3DSetBlobPart`, `DebugSetMute`

**Dependencies**
- ABI dependency on Windows-compatible stdcall signatures and export names/ordinals handled by Wine build tooling.
- Runtime behavior depends on backing implementations in module C sources (and likely parent-source reuse).

**Integration role**
- Defines the DLL’s external contract to applications expecting `d3dcompiler_46`.
- Distinguishes functional coverage vs unimplemented API surface via stubs, which drives runtime compatibility behavior.

**Risks**
- Stubbed exports may break games/tools that probe or require those functions.
- Signature/annotation mistakes in spec would cause ABI-level failures even if C implementations exist.
- `-private` export usage could differ from native expectations in edge cases.

**Study notes**
- Cross-check each non-stub export against corresponding C implementation and tests.
- Audit callsites in Wine/game reports for stubbed functions to prioritize compatibility work.
- Compare this spec against native `d3dcompiler_46` export sets and other Wine d3dcompiler versions for drift.

