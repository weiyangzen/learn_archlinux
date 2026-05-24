# Research: sources/gaming/wine/dlls/d3dcompiler_47/d3dcompiler_47.spec

Source group: `group-018638-7dc1654c3585`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dcompiler_47/Makefile.in`

- **Purpose**: Build definition for Wine’s `d3dcompiler_47.dll` module, including sources, imports, version metadata, and shared-source linkage.
- **Important symbols/configuration**:
  - `MODULE = d3dcompiler_47.dll`: output DLL identity.
  - `IMPORTLIB = d3dcompiler`: import library name exposed to linkers.
  - `IMPORTS = wined3d`: runtime/build dependency on Wine’s D3D stack.
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=47`: compile-time version switch used by source.
  - `PARENTSRC = ../d3dcompiler_43`: indicates source sharing/inheritance from the older compiler tree.
  - `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: injects vkd3d-related include/flags.
  - Version fields:
    - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
    - `VER_PRODUCTVERSION = 6,3,9600,16984` (Windows-compatible product version stamping).
  - `SOURCES`: parser/compiler/linker/reflection/blob/utility files for shader compilation pipeline.
- **Dependencies**:
  - Direct module import: `wined3d`.
  - Build-time flags from `VKD3D_PE_CFLAGS`.
  - Lex/Yacc-style shader parser inputs (`asmshader.l`, `asmshader.y`) imply generated parser/lexer steps.
  - Shared code expectations from `../d3dcompiler_43`.
- **Integration role**: Central build manifest connecting parser, compiler, linker, bytecode, reflection, and blob APIs into the `d3dcompiler_47` binary that applications load for HLSL/shader bytecode operations.
- **Risks/maintenance concerns**:
  - `PARENTSRC` coupling can hide cross-version behavior drift and make upgrade diffs non-obvious.
  - Version macro (`D3D_COMPILER_VERSION=47`) can gate behavior; accidental mismatch with exports/spec can break API compatibility.
  - Generated parser inputs (`.l/.y`) can introduce toolchain sensitivity.
- **Study notes**:
  - Compare this Makefile with `d3dcompiler_43` to isolate 47-specific behavior vs shared baseline.
  - Trace where `D3D_COMPILER_VERSION` is consumed in `compiler.c`/`utils.c`.
  - Verify how `VKD3D_PE_CFLAGS` affects portability and PE/target-specific behavior.

## `sources/gaming/wine/dlls/d3dcompiler_47/d3dcompiler_47.spec`

- **Purpose**: Wine spec file declaring exported DLL entry points, calling conventions, and stubbed vs implemented API surface for `d3dcompiler_47`.
- **Important symbols/configuration**:
  - Uses `@ stdcall` exports for core D3DCompiler APIs such as:
    - `D3DCompile`, `D3DCompile2`, `D3DCompileFromFile`
    - `D3DDisassemble`, `D3DPreprocess`
    - `D3DCreateBlob`, `D3DReflect`, `D3DStripShader`
    - blob/signature/debug helpers (`D3DGet*Blob*`, `D3DReadFileToBlob`, `D3DWriteBlobToFile`)
  - `-private` on `D3DAssemble` indicates restricted/private export semantics in Wine’s spec system.
  - Multiple `@ stub` entries mark unimplemented APIs (`D3DCompressShaders`, `D3DDecompressShaders`, `D3DReflectLibrary`, etc.).
- **Dependencies**:
  - Exported functions must map to implementations in the module sources (or deliberate stubs).
  - ABI/calling convention alignment with Windows D3DCompiler clients is critical.
- **Integration role**: Defines the external contract consumed by Windows applications/games; loader/link behavior and compatibility hinge on this file matching expected ordinals/signatures/conventions.
- **Risks/maintenance concerns**:
  - Stubbed functions can cause runtime feature gaps or hard failures in titles/tools needing those paths.
  - Signature drift between `.spec` and C implementations can produce subtle ABI breakage.
  - `-private` export behavior may affect apps relying on non-public entry points.
- **Study notes**:
  - Cross-check each `stdcall` entry against implemented functions in `compiler.c`, `linker.c`, `reflection.c`, `blob.c`, `utils.c`.
  - Inventory stubs by real-world usage priority (games, shader toolchains) for implementation planning.
  - Validate Unicode/file-path APIs (`D3DCompileFromFile`, `D3DReadFileToBlob`, `D3DWriteBlobToFile`) for path handling consistency across platforms.

