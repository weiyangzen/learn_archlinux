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
