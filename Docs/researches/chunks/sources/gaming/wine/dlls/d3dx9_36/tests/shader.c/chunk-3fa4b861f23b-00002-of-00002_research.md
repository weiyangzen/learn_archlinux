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
