# Research: sources/gaming/wine/dlls/d3dcompiler_39/d3dcompiler_39.spec

Source group: `group-018627-e413291d11fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dcompiler_39/Makefile.in`

**Purpose**
Build definition for Wine’s `d3dcompiler_39.dll`, reusing much of the newer `d3dcompiler_43` source tree while setting version-39 compatibility knobs.

**Important symbols / configuration**
- `MODULE = d3dcompiler_39.dll`: output DLL identity.
- `IMPORTLIB = d3dcompiler_39`: import library name.
- `IMPORTS = wined3d`: links against Wine’s D3D core support layer.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=39`: compile-time version gate; likely affects behavior/exports to emulate 39-era compiler API semantics.
- `PARENTSRC = ../d3dcompiler_43`: key reuse mechanism; implementation is largely shared with `d3dcompiler_43`.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: adds vkD3D-related include/flags (PE build context).
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wine D3DCompiler"`
  - `VER_PRODUCTVERSION = 9,24,949,2307`
- `SOURCES` includes parser/lexer/compiler/reflection pipeline:
  - `asmshader.l`, `asmshader.y`, `asmparser.c` (assembly shader parsing front-end)
  - `compiler.c`, `bytecodewriter.c`, `blob.c`, `reflection.c`, `utils.c`

**Dependencies**
- Direct: `wined3d`, shared parent source under `dlls/d3dcompiler_43`, vkD3D PE flags.
- Tooling implied: lexer/parser generation for `.l`/`.y` sources (flex/bison in Wine build flow).

**Integration role**
Acts as a versioned compatibility wrapper/variant of Wine’s HLSL/bytecode tooling so apps requesting `d3dcompiler_39` can load expected module name and ABI while using shared compiler internals.

**Risks**
- Behavioral drift vs real Microsoft `d3dcompiler_39` if shared `d3dcompiler_43` logic changes.
- Version macro misuse can silently alter code paths across shared files.
- Parser/bytecode handling bugs can break game shader compilation in subtle ways.

**Study notes**
- Compare preprocessor branches keyed by `D3D_COMPILER_VERSION` in shared parent sources.
- Track how lexer/parser outputs are consumed by `compiler.c` and `bytecodewriter.c`.
- Verify whether vkD3D flags influence only build portability or runtime behavior.

---

### `sources/gaming/wine/dlls/d3dcompiler_39/d3dcompiler_39.spec`

**Purpose**
Wine spec file declaring exported `d3dcompiler_39` entry points, calling conventions, and which are implemented vs stubs.

**Important symbols / configuration**
- Implemented (mapped to common internals):
  - `D3DCompileFromMemory(...) -> D3DCompile`
  - `D3DDisassembleCode(...) -> D3DDisassemble`
  - `D3DGetCodeDebugInfo(...) -> D3DGetDebugInfo`
  - `D3DPreprocessFromMemory(...) -> D3DPreprocess`
  - `D3DReflectCode(...) -> D3DReflect`
- Implemented direct exports:
  - `D3DGetInputAndOutputSignatureBlob`
  - `D3DGetInputSignatureBlob`
  - `D3DGetOutputSignatureBlob`
- Stubbed/unimplemented:
  - `D3DDisassembleEffect`
  - `D3DReturnFailure1`
  - `DebugSetMute`
- `@ stdcall` indicates 32-bit stdcall ABI declarations expected by Windows consumers.

**Dependencies**
- Depends on corresponding C implementations in this module/parent-shared sources for mapped symbols.
- ABI compatibility depends on exact prototype/ordering in this spec.

**Integration role**
Defines the DLL’s external contract to applications. Even with shared implementation, this file is authoritative for what symbols loader/users see in `d3dcompiler_39`.

**Risks**
- Stubbed functions may break titles/tools that require those paths.
- Signature mismatch in spec vs implementation can cause stack/parameter corruption on 32-bit callers.
- Export set drift from native DLL can produce runtime import failures.

**Study notes**
- Cross-check each spec signature against implementation prototypes and native docs.
- Audit runtime behavior for stubs (error codes, logging) to assess app compatibility impact.
- Compare with other Wine `d3dcompiler_*` spec files to understand version-to-version export deltas.

