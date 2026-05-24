# Research: sources/gaming/wine/dlls/oleaut32/tests/vartest.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/oleaut32/tests/vartest.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/tests/vartest.c/chunk-2fc07f8301e5-00001-of-00002_research.md` |
| 2 | 262144-348835 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/tests/vartest.c/chunk-2fc07f8301e5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2fc07f8301e5-00001-of-00002`

## `sources/gaming/wine/dlls/oleaut32/tests/vartest.c` (CHUNK bytes `0-262144`)

**Purpose**
- Large Wine conformance test suite for `oleaut32` VARIANT behavior, focused on matching native Windows semantics for conversion, arithmetic, bitwise/logical ops, parsing, and date/time transforms.
- Emphasizes edge cases: invalid `VARTYPE`s, overflow boundaries, locale-sensitive parsing/formatting, BYREF/ARRAY flags, COM-dispatch coercion, and historical Windows version differences.

**Important symbols/configuration**
- Global setup: `hOleaut32`, `has_i8`, localized `sz12_true/sz12_false`.
- Dynamic API availability: `CHECKPTR(func)` gates tests on exported entry points.
- Comparison/precision helpers: `EQ_FLOAT`, `EQ_DOUBLE`, `is_expected_variant`.
- Variant flag/type matrices: `ExtraFlags[]`, `IsValidVariantClearVT()`, `IsValidVariantCopyIndVT()`.
- Mock COM objects:
- `DummyDispatch` (`IDispatch`) to validate `Invoke`-based coercion paths.
- `IRecordInfoImpl` to validate `VT_RECORD` clear/copy interactions and refcount/callback behavior.
- Extensive assertion macros (`VARABS`, `VARNOT`, `VARSUB`, `VARMOD`, etc.) generate dense cross-type test cases.

**Dependencies**
- Win32/OLE headers (`oleauto.h`, `wtypes.h`, locale/date APIs, COM interfaces).
- Wine test harness (`wine/test.h`): `ok`, `skip`, `broken`, context push/pop.
- Runtime locale APIs (`GetLocaleInfo*`, `SetLocaleInfo*`) and OLE conversion APIs (`VarParseNumFromStr`, `VarNumFromParseNum`, `Var*` ops).

**Integration role**
- Acts as regression oracle for Wine’s `dlls/oleaut32` implementation.
- Encodes native-compatible quirks (documented in comments) so behavior drift is caught during CI and platform updates.
- Verifies both return codes and semantic side effects (argument immutability, refcount/release calls, type coercion outcomes).

**Risks and fragility points**
- Locale mutation in tests (`SetLocaleInfo*`) can leak state if restoration paths fail.
- Heavy combinatorial loops over `VARTYPE`/flag combinations can be slow and hard to debug.
- Many cases are version-dependent (`broken(...)`, comments about Win8.1/1903/XP/2003 behavior), so false positives are possible on different baselines.
- Floating-point and date tests rely on tolerance/representation assumptions; precision differences can surface across architectures.

**Study notes (for next pass)**
- This chunk covers setup plus major blocks: `VariantClear/Copy/CopyInd`, numeric parse/convert (`VarParseNumFromStr*`, `VarNumFromParseNum`), date conversions, and many `Var*` math/bitwise/string ops (`VarAbs`..`VarAnd`).
- The file is truncated mid-`test_cmp`/`VarCmp` in this chunk; complete behavior matrix and likely test entrypoint are in the next chunk.

### Chunk 2: `chunk-2fc07f8301e5-00002-of-00002`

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
