# Research: sources/gaming/wine/dlls/d3d10/tests/Makefile.in

Source group: `group-018602-5cbee3605767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3d10/tests/Makefile.in`

**Purpose**
Build definition for Wine’s `d3d10` test DLL target and its test source set.

**Important symbols / configuration**
- `TESTDLL = d3d10.dll`: test module name.
- `IMPORTS = d3d10 d3dcompiler`: links test binary against D3D10 and shader compiler-related DLLs.
- `EXTRADEFS = -DD3D_COMPILER_VERSION=0`: forces a compile-time macro used by shared test code paths.
- `PARENTSRC = ../../d3dcompiler_43/tests`: reuses parent-source infrastructure from d3dcompiler test tree.
- `SOURCES = device.c effect.c reflection.c`: test units included in this test DLL.

**Dependencies**
- Wine test harness build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- Runtime availability of `d3d10` and `d3dcompiler` imports.

**Integration role**
Acts as the wiring layer that pulls multiple D3D10 test units into one runnable Wine test artifact, with shared compiler-version behavior.

**Risks**
- `D3D_COMPILER_VERSION=0` can hide version-specific behavior differences if future tests assume another compiler version.
- Parent-source coupling (`PARENTSRC`) can create implicit dependency on external test helpers/config.

**Study notes**
- To understand cross-file test behavior, inspect `effect.c` / `reflection.c` and any shared code inherited via `PARENTSRC`.
- Track where `D3D_COMPILER_VERSION` is consumed to interpret expected outputs correctly.

---

### `sources/gaming/wine/dlls/d3d10/tests/device.c`

**Purpose**
Conformance tests for core D3D10 device creation and `D3D10_STATE_BLOCK_MASK` helper APIs in Wine.

**Important symbols / behaviors**
- `test_create_device()`
  - Validates successful hardware device creation with `D3D10_SDK_VERSION`.
  - Iterates SDK versions `0..99` (excluding current) and expects `E_INVALIDARG`.
- `test_stateblock_mask()`
  - Exercises mask ops: `Difference`, `Intersect`, `Union`.
  - Validates full-mask helpers: `DisableAll`, `EnableAll`.
  - Validates selective bit operations:
    - `DisableCapture`, `EnableCapture` for `D3D10_DST_VS` and `D3D10_DST_VS_SHADER_RESOURCES`.
    - Boundary/error handling via `E_INVALIDARG`.
  - `capture_test[]` encodes expected bit patterns across byte boundaries for resource-slot ranges.
  - Validates query semantics with `D3D10StateBlockMaskGetSetting()`.
- `START_TEST(device)` runs both test groups.

**Dependencies**
- Headers: `d3d10.h`, `wine/test.h`.
- COM-style usage via `COBJMACROS`.
- D3D10 runtime entry points:
  - `D3D10CreateDevice`
  - `D3D10StateBlockMask*` family.

**Integration role**
Provides regression coverage for Wine’s D3D10 implementation correctness at API-contract level (success/failure HRESULTs, bitmask math, slot indexing semantics).

**Risks**
- Hardware-only creation path (`D3D10_DRIVER_TYPE_HARDWARE`) may skip under environments without HAL support, reducing effective coverage.
- Bitmask expectations are tightly byte/bit-order specific; internal representation changes can cause fragile failures.
- Some return checks for `GetSetting` expect non-boolean bit values (`8`), so callers/tests must treat return as truthy mask bit, not strict `TRUE/FALSE`.

**Study notes**
- The `capture_test[]` matrix is the core for understanding slot-to-byte mapping and cross-byte capture ranges.
- Error-path checks (`NULL` args, invalid counts/indices) define expected API guardrails and are useful when auditing argument validation logic.
- Compare with implementation of `D3D10_STATE_BLOCK_MASK` operations to confirm endian/bit-position assumptions.

