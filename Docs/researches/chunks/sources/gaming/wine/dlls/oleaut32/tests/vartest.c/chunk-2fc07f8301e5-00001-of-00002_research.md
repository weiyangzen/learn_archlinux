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
