# Research: sources/gaming/wine/dlls/d3dcompiler_42/d3dcompiler_42.spec

Source group: `group-018630-4029ca40eb66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_42/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `d3dcompiler_42.dll` module (Direct3D shader compiler compatibility layer).

**Important symbols / configuration**
- `MODULE = d3dcompiler_42.dll`: target DLL name.
- `IMPORTLIB = d3dcompiler_42`: import library name.
- `IMPORTS = wined3d`: links against Wine’s D3D runtime layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=42`: compile-time version switch for API/behavior branching.
- `PARENTSRC = ../d3dcompiler_43`: source inheritance/reuse from the v43 implementation tree.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: extra include/flags from VKD3D PE toolchain settings.
- Version resources:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,27,952,3022`
- `SOURCES`: parser/compiler/reflection pipeline files (`asmparser.c`, `asmshader.l/.y`, `compiler.c`, `reflection.c`, etc.).

**Dependencies**
- Direct dependency on `wined3d`.
- Build-time dependency on lex/yacc-generated sources implied by `.l` and `.y`.
- Uses shared code layout via `PARENTSRC` from `d3dcompiler_43`.
- VKD3D-related flags injected via `VKD3D_PE_CFLAGS`.

**Integration role**
- Acts as the versioned D3DCompiler-42 façade while reusing much of newer compiler code.
- Provides shader assembly/compilation/reflection/blob handling expected by apps targeting this DLL version.

**Risks**
- Version skew risk: shared parent source (`d3dcompiler_43`) may diverge from strict 42-era behavior.
- Build fragility if parser generator tooling or VKD3D flags are inconsistent across environments.
- ABI/behavior expectations depend on `D3D_COMPILER_VERSION` guards being complete.

**Study notes**
- Compare with `dlls/d3dcompiler_43/Makefile.in` to see exactly what is overridden for v42.
- Trace how `D3D_COMPILER_VERSION` is consumed in shared sources to identify compatibility shims.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_42/d3dcompiler_42.spec`

**Purpose**
- Declares exported DLL entry points and calling conventions for Wine’s `d3dcompiler_42` implementation.

**Important symbols / configuration**
- Exported `stdcall` functions include:
  - `D3DAssemble` (`-private`)
  - `D3DCompile`
  - `D3DDisassemble`
  - `D3DGetDebugInfo`
  - `D3DGetInputAndOutputSignatureBlob`
  - `D3DGetInputSignatureBlob`
  - `D3DGetOutputSignatureBlob`
  - `D3DPreprocess`
  - `D3DReflect`
  - `D3DStripShader`
- Stubbed/unimplemented exports:
  - `DebugSetMute`
  - `D3DDisassemble10Effect`
  - `D3DReturnFailure1`
- `-private` on `D3DAssemble` indicates non-public export semantics in Wine’s spec system.

**Dependencies**
- Spec ties ABI surface to underlying C implementations in this module/parent sources.
- Consumers are Windows apps expecting `d3dcompiler_42` export signatures and ordinals/ABI compatibility.

**Integration role**
- This file is the ABI contract layer between game/application binaries and Wine’s compiler implementation.
- Ensures loader-visible function set matches expected D3DCompiler 42 interface (with some stubs).

**Risks**
- Stubbed APIs can cause runtime feature gaps or app failures when those functions are invoked.
- Any signature/calling-convention mismatch is high-impact (crashes/corruption at call boundaries).
- Private/public export differences may affect edge-case app compatibility.

**Study notes**
- Cross-check each non-stub export against implementation files (`compiler.c`, `reflection.c`, `blob.c`, etc.).
- Audit stub usage frequency in real app traces to prioritize implementation work.

