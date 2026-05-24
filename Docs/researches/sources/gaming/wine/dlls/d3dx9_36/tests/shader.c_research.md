# Research: sources/gaming/wine/dlls/d3dx9_36/tests/shader.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3dx9_36/tests/shader.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/shader.c/chunk-3fa4b861f23b-00001-of-00002_research.md` |
| 2 | 262144-395365 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/shader.c/chunk-3fa4b861f23b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3fa4b861f23b-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/d3dx9_36/tests/shader.c` (chunk-3fa4b861f23b-00001-of-00002)

### Purpose
This chunk is a large Wine conformance test suite for D3DX9 shader metadata and constant-table behavior. It verifies parsing and runtime semantics of shader bytecode comments (`CTAB`), constant descriptors, sampler discovery, and many `ID3DXConstantTable::Set*` write paths against Direct3D9 registers.

### Key symbols and configuration
- `FCC_TEXT`, `FCC_CTAB`: FourCC tags used to locate shader comments.
- Many handcrafted shader blobs (`simple_vs`, `ctab_*`, `registerset_blob_*`) and expected descriptors (`*_expected`) define precise test fixtures.
- `struct d3d9_test_context` + helpers (`create_window`, `create_device`, `init_test_context`) create a D3D9 device/backbuffer for runtime register verification.
- `REGISTER_OUTPUT_SIZE` and enums/structs:
  - `enum Type` encodes `SetFloat`, `SetInt`, `SetBool`, `SetMatrix*`, `SetValue`, etc.
  - `struct registerset_test` captures expected register results per API and input size range.
  - `struct registerset_constants` ties variable fullname to expected `D3DXCONSTANT_DESC`.
- `#if D3DX_SDK_VERSION >= 36` gates `D3DXGetShaderConstantTableEx()` coverage.

### Dependencies
- Headers: `wine/test.h`, `d3dx9.h`, plus Windows/D3D9 types and COM APIs.
- Runtime APIs heavily used:
  - D3DX: `D3DXGetShaderSize`, `D3DXGetShaderVersion`, `D3DXFindShaderComment`, `D3DXGetShaderConstantTable(Ex)`, `D3DXGetShaderSamplers`, `D3DXLoadSurfaceFromSurface`.
  - D3D9 device/state/register APIs for readback (`Set*ConstantF`, `Get*ConstantF`, draw calls, surface lock/copy).
- Uses Wine test macros: `ok`, `skip`, `trace`, `broken`.

### Integration role
- This file is a verification anchor for Wine’s `d3dx9_36` implementation compatibility with native D3DX9 behavior.
- It tests both parser correctness (CTAB decoding, descriptor lookup paths) and behavioral correctness (how Set* APIs map/constrain writes into shader registers).

### Risks / fragility points
- Heavy dependence on hardcoded binary offsets and exact blob layout (`ctaboffset`, pointer arithmetic) is brittle to any fixture corruption.
- Cross-version/platform behavior differences are explicitly present (`broken(...)`, commented native crash path).
- Many assertions rely on exact floating-point equality and exact register packing/transposition semantics.
- Runtime tests require valid D3D9 device creation; environment/driver differences can cause skips/failures.
- This chunk ends mid-table (`registerset_constants_row_array_bool_float`), so final coverage and test driver wiring are in the next chunk.

### Study notes
- The file is organized in layers:
  1. Minimal shader/comment parsing tests.
  2. CTAB descriptor extraction tests (including arrays/matrices/default values/samplers).
  3. Runtime constant-setting semantics validated by direct register readback.
  4. Massive matrix of register-set conformance data (`scalar`, `vector`, `column`, `row`, and array variants) to probe type conversion and bounds behavior.
- Naming convention is consistent and useful for navigation:
  - `registerset_blob_*` = compiled shader fixture.
  - `registerset_constants_*` = expected metadata.
  - `registerset_test_*` = expected register writes for each `Set*` API.

### Chunk 2: `chunk-3fa4b861f23b-00002-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/d3dx9_36/tests/shader.c` (chunk 2/2)

### Purpose
This chunk is the heavy conformance matrix for D3DX9 shader constant-table behavior.  
It verifies that `ID3DXConstantTable` metadata and all `Set*` APIs map correctly to D3D9 register files (`FLOAT4`, `INT4`, `BOOL`) across many HLSL shapes: scalars, vectors, matrices, arrays, structs, nested structs, and mixed-type layouts.

### Important symbols / configuration
- `registerset_blob_*`: precompiled shader bytecode fixtures (mostly `vs_3_0`) with embedded constant table data.
- `registerset_constants_*`: expected `D3DXCONSTANT_DESC` entries per symbol (name, class/type, register index/count, rows/cols, default-value offset).
- `registerset_test_*`: expected register writes for each setter path:
  - scalar/array setters (`SetInt`, `SetFloatArray`, `SetValue`, etc.)
  - vector/matrix setters (`SetVectorArray`, `SetMatrix*`, pointer-array variants).
- `registerset_data[]`: master test manifest wiring one logical case to blob + expected metadata + expected write behavior.
- `registerset_defaults_data[]`: expected values after `ID3DXConstantTable_SetDefaults()`, including known native quirks for `D3DXRS_INT4`.
- Key helpers:
  - `registerset_clear()`: fills all shader constant spaces with `0xDE` sentinel.
  - `registerset_compare()` / `registerset_compare_all()`: reads back constants via D3D9 APIs and checks exact DWORD patterns.
  - `registerset_apply()`: dispatches to specific `ID3DXConstantTable_Set*` call based on enum `Type`; pointer-array intentionally uses overlapping matrices to distinguish behaviors.
- Test entry points in this chunk:
  - `test_registerset()`
  - `test_registerset_defaults()`
  - `test_shader_semantics()`
  - `test_fragment_linker()` / `test_fragment_linker_ex()` (SDK-version gated)
  - `test_hlsl_double()`
  - `test_implicit_truncation_warning()`
  - hooked by `START_TEST(shader)`.

### Dependencies
- Direct3D9 / D3DX9 COM APIs:
  - device creation, shader constant get/set APIs, shader creation/compilation, fragment linker creation.
- Wine test framework (`ok`, `skip`, `ARRAY_SIZE`, etc.).
- Local test utilities (`init_test_context`, `draw_quad`, readback helpers) for runtime shader-output validation.

### Integration role
This is the backend-compatibility contract for Wine’s `d3dx9_36` shader subsystem:
- validates constant-table reflection (`GetConstantByName`, `GetConstantDesc`)
- validates write semantics of every constant setter variant
- validates default-value application (`SetDefaults`)
- validates shader semantic extraction (`D3DXGetShaderInputSemantics` / `OutputSemantics`)
- validates version-dependent API behavior (`D3DX_SDK_VERSION` gates, compiler warning behavior changes).

### Risks / fragility
- Highly brittle by design: hardcoded DWORD blobs and exact register patterns can break with tiny compiler/layout changes.
- Assumes specific native quirks (notably `INT4` default handling); divergence between SDK/runtime variants may cause expected failures.
- Fixed register-space sizes (e.g., VS float 256, PS float 224) and sentinel assumptions can hide edge cases outside tested bounds.
- Some tests are capability-gated (VS/PS >= 3.0), so coverage depends on runtime caps.
- Pointer-array matrix tests rely on overlapping input memory; accidental refactors can invalidate intent.

### Study notes
- Use `registerset_data[]` as the central index to understand each scenario quickly.
- Compare paired cases (`struct` vs `struct array` vs `struct struct`) to learn D3DX packing/register progression.
- Pay attention to matrix row/column and transpose variants; many subtle expectations come from layout transforms.
- `test_shader_semantics()` gives a compact cross-version map of semantic parsing expectations from shader bytecode.
- `test_hlsl_double()` and truncation-warning checks capture compiler/front-end behavior, not just runtime register writes.
