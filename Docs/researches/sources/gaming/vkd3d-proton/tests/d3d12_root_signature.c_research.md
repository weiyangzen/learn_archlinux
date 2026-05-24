# Research: sources/gaming/vkd3d-proton/tests/d3d12_root_signature.c

Source group: `group-018353-3608a173de46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_root_signature.c`

**Purpose**
- End-to-end conformance/regression tests for D3D12 root signatures in vkd3d-proton: creation rules, size limits, COM behavior, serialization/deserialization, version conversion (1.0/1.1/1.2), embedded shader root-signature interactions, and pipeline compatibility checks.

**Important symbols / configuration**
- Core tests: `test_create_root_signature`, `test_root_signature_limits`, `test_root_signature_byte_code`, `test_root_signature_byte_code2`, `test_root_signature_priority`, `test_missing_bindings_root_signature`, `test_root_signature_empty_blob`, `test_root_signature_embedded`.
- Validation helpers: `check_descriptor_range*`, `check_root_parameter*`, `check_static_sampler*`, `check_root_signature_desc*`, `check_root_signature_deserialization*`, `check_root_signature_serialization*`.
- Uses hardcoded reference DXBC blobs for many root-signature forms and compares serialized output byte-for-byte.
- Covers expected error codes (`E_INVALIDARG`, `E_FAIL`, `E_NOINTERFACE`) and COM refcount lifetimes.
- Uses optional versioned APIs through function pointers like `pfn_D3D12CreateVersionedRootSignatureDeserializer` / `pfn_D3D12SerializeVersionedRootSignature`.

**Dependencies**
- Test harness utilities from `d3d12_crosstest.h` (`create_device`, `create_root_signature`, `check_interface`, context setup, readback helpers, `ok/todo/skip` macros).
- D3D12 COM interfaces and root-signature structs across versions 1.0/1.1/1.2.
- Precompiled shader headers included in `test_root_signature_embedded`.

**Integration role**
- Acts as a compatibility gate for root-signature translation/validation behavior in the D3D12-on-Vulkan stack, especially around version conversion and shader-embedded RS handling that can break pipeline creation.

**Risks**
- High brittleness: byte-exact serialized blob comparisons can fail after legitimate serializer changes.
- Uses strict HRESULT expectations that may differ across native/runtime implementations (some already marked `todo`).
- Large static binary blobs are hard to audit and easy to desync from intended HLSL source comments.

**Study notes**
- Good starting points: `test_create_root_signature` (API rules) and `test_root_signature_byte_code*` (format/version behavior).
- `test_root_signature_embedded` is key for cross-stage RS agreement semantics.
- If extending tests, mirror both semantic checks and bytecode-level checks where stability is required.

---

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_rov.c`

**Purpose**
- Validates Rasterizer Ordered Views (ROV) behavior for graphics pipelines, including single-sample and 4x MSAA paths, per-pixel vs per-sample logic, instancing accumulation, and DXBC vs DXIL shader paths.

**Important symbols / configuration**
- Scenario model: `enum pso_index`, `struct quad`, `struct test`, and predefined quad sequences (`quads_*`) describing coverage + recurrence (`mul/add`, instance count).
- Main helpers:
  - `create_pso(...)`: builds PSOs for 4 shader variants (`single`, `pixel`, `pixel_unrolled`, `sample`) in both DXBC and DXIL.
  - `validate_readback(...)`: software replays raster coverage and recurrence math per pixel/sample and compares exact float results.
  - `test_rasterizer_ordered_views(...)`: sets up UAV output texture, draws all quads, reads back per sample slice, validates.
- Feature gate: checks `D3D12_FEATURE_D3D12_OPTIONS.ROVsSupported`; skips if unavailable.
- Root signature: UAV descriptor table + 8 x 32-bit constants (quad bounds, transform params, inverse resolution).

**Dependencies**
- `d3d12_crosstest.h` for context/resource helpers, descriptor heap creation, barriers, readback, and assertions.
- D3D12 graphics pipeline setup, UAV texture views (`TEXTURE2D` / `TEXTURE2DARRAY`), and MSAA sample handling.
- Embedded precompiled shader blobs (DXBC + DXIL) for VS/PS variants.

**Integration role**
- Regression coverage for ordering guarantees and memory visibility semantics of ROV emulation/translation in vkd3d-proton, and parity between DXBC and DXIL compiler paths.

**Risks**
- Exact float equality (`pixel == reference`) can be sensitive if implementation introduces precision/ordering deviations.
- Coverage model assumes specific 4x sample positions and strict top-left rules; implementation differences may surface as failures.
- Large inline shader blobs reduce maintainability and make intent-to-binary traceability harder.

**Study notes**
- `validate_readback` explains expected math semantics clearly; use it as oracle when debugging failures.
- Compare `PSO_MULTI_SAMPLE_PER_PIXEL` vs `..._UNROLLED` to catch loop/unroll-related compiler/backend differences.
- `quads_mixed` is the highest-signal stress case for ordering + repeated updates.

