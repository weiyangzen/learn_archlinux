## Chunk Notes: `sources/gaming/wine/dlls/oleaut32/tests/vartest.c` (chunk `2fc07f8301e5-00002-of-00002`)

### Purpose
This chunk is the dense conformance matrix for `oleaut32` variant arithmetic/comparison behavior, especially:
- `VarCmp`
- `VarPow`
- `VarDiv`
- `VarIdiv`
- `VarImp`

It validates both HRESULTs and output `VARTYPE`/values across many cross-type combinations, including edge/quirk behavior seen on native Windows.

### Important Symbols and Configuration
- Helper macros to generate cases:
  - `VARCMP`, `VARCMPEX`, `_VARCMP`
  - `VARPOW`, `VARDIV`, `VARIDIV`, `VARIMP`
- Per-API skip filters:
  - `SKIPTESTPOW`, `SKIPTESTDIV`, `SKIPTESTIDIV`, `SKIPTESTIMP`
- Runtime feature/config flags used heavily:
  - `ExtraFlags` permutations (`VT_RESERVED`, `VT_BYREF`, etc.)
  - `has_i8` gates 64-bit variant coverage
- Notable local rules encoded in tests:
  - Extra flags usually force failure for math/logical APIs.
  - `VT_BYREF` combos are often skipped due to native crash behavior.
  - `VT_INT` asymmetry and other native incompatibilities are explicitly documented/tested.

### Dependencies
- OLE Automation APIs/types: `VARIANT`, `VARTYPE`, `BSTR`, `DECIMAL`, `CY`, `LCID`, `VarCmp`, `VarPow`, `VarDiv`, `VarIdiv`, `VarImp`, conversion helpers (`VarCyFromI4`, `VarDecFromR8`, `VarR8FromDec`).
- Wine test infrastructure: `ok`, `ok_`, `CHECKPTR`, `START_TEST`, debug printers (`wine_dbgstr_vt`, `wine_dbgstr_variant`).
- File-local helpers referenced but defined elsewhere in file: `test_var_call2`, `test_cmp`, `test_cmpex`, `setdec`, `setdec64`, `EQ_DOUBLE`, `IsValidVariantClearVT`, `SKIPTESTS`.

### Integration Role
- This is the final behavioral guardrail layer for variant operation compatibility in Wine’s `oleaut32`.
- `START_TEST(vartest)` at the end registers these functions alongside earlier tests, making this chunk part of the full regression suite.
- It encodes native-Windows quirks as expected behavior, preventing “cleanup” changes from breaking compatibility.

### Risks
- Extremely combinatorial and macro-heavy: difficult to maintain and easy to regress silently.
- Some expectations are legacy/quirk-driven (including native crashes), so intent can be misread as bugs.
- Type coercion precedence is nontrivial; small implementation changes can flip either result type or HRESULT.
- Mixed handling of `NULL`, `EMPTY`, `BOOL`, and string coercions is subtle and high-risk for cross-version drift.
- Platform-conditional branches (`has_i8`) can hide gaps if CI coverage is uneven.

### Study Notes
- `VarCmp` section strongly emphasizes `VT_RESERVED` effects and BSTR/numeric/null ordering corner cases.
- `VarPow` largely normalizes valid inputs to `VT_R8` (or `VT_NULL` propagation), with broad cross-type coercion.
- `VarDiv` tests both type selection and numeric exception mapping (`DIVBYZERO`, `OVERFLOW` on `0/0`).
- `VarIdiv` captures integer truncation/coercion semantics and explicit unsupported combos (notably `I8` with `INT`).
- `VarImp` models VB-style three-valued logic and bitwise truth conventions, including the important `VT_CY` scaling nuance (`-1` logical true corresponds to `CY.int64 == -10000`, not `-1`).
