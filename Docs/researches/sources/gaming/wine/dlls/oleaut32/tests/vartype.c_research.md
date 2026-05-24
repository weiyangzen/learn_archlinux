# Research: sources/gaming/wine/dlls/oleaut32/tests/vartype.c

Source group: `group-019306-479c4ac51b74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/oleaut32/tests/vartype.c`

**Purpose**
- Comprehensive conformance test suite for `oleaut32` VARIANT/type-conversion behavior in Wine.
- Validates numeric, date, currency (`CY`), decimal, boolean, BSTR, COM interface, and record-info semantics against native Windows behavior (including legacy quirks).

**Important symbols and configuration**
- Global capability probes:
- `has_i8`: enables/guards `VT_I8`/`VT_UI8` coverage.
- `has_locales`: enables locale-sensitive boolean/date/string expectations.
- `HAS_UINT64_TO_FLOAT`: compiler/arch guard for uint64-to-float conversion tests.
- `EQ_DOUBLE`: tolerant floating-point comparison helper.
- Core macro harness:
- Conversion/expectation macros (`CONVERT`, `CONVERTRANGE`, `OVERFLOWRANGE`, `EXPECT_*`) standardize assertions and HRESULT checks.
- `COPYTEST`, `INITIAL_TYPETEST`, `COMMON_TYPETEST` drive broad `VariantCopy`/`VariantChangeTypeEx` matrices.
- Dummy COM objects:
- `DummyDispatch` + `IDispatchVtbl` simulate `IDispatch`/`IUnknown` behavior, including controlled `Invoke` failure paths.
- Event expectation helpers (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`) verify call sequencing.
- BSTR internals:
- `INTERNAL_BSTR` and `Get()` helpers inspect length-prefix internals and allocator behavior.
- Type library/record tests:
- `write_typelib`, `create_test_typelib`, `test_recinfo` validate `IRecordInfo` with test resources (`test_tlb.h`, TYPELIB resources).

**Dependencies**
- Wine test framework: `wine/test.h` (`ok`, `broken`, `win_skip`, `trace`).
- OLE Automation API: `oleauto.h` (`Var*`, `Variant*`, `Sys*String`, `IRecordInfo`, `VarDec*`, `VarCy*`, etc.).
- Win32 APIs: locale/time (`GetSystemTime`, `SystemTimeToVariantTime`), resource/file APIs (`FindResource`, `LoadResource`, `CreateFile`, `WriteFile`), heap/memory.
- COM/type libraries: `IDispatch`, `ITypeLib`, `ITypeInfo`, `LoadTypeLibEx`.

**Integration role**
- Acts as a regression barrier for Wine’s `oleaut32` implementation fidelity.
- Encodes edge-case/compatibility contracts used by higher-level consumers (VB/VBA-like automation, scripting, COM interop, locale formatting/parsing).
- `START_TEST(vartype)` is a central orchestration entrypoint invoking hundreds of focused tests.

**Risks and fragile areas**
- Locale/time-sensitive expectations can drift across Windows versions and locale backends.
- Several assertions intentionally accept native inconsistencies via `broken(...)` or comments; changing behavior can break compatibility baselines.
- Architecture/compiler conditionals (`__i386__`, old MSVC quirks) make behavior path-dependent.
- Some tests rely on implementation details (BSTR cache behavior, binary BSTR semantics, internal length layout).
- Large exhaustive loops increase runtime and may hide flaky timing/environment issues.

**Study notes**
- The file is structured by VARTYPE blocks (`VT_I1`, `VT_UI1`, …, `VT_DECIMAL`, `VT_BOOL`, BSTR, COM object types).
- Repeated pattern: test each source type conversion, then copy semantics, then `VariantChangeTypeEx` matrix.
- Date parsing (`VarDateFromStr`) section is especially rich: ambiguous formats, Y2K cutoff behavior, locale-specific parsing, invalid-string corpus.
- Decimal/Currency arithmetic tests (`VarDec*`, `VarCy*`) document rounding, scale propagation, overflow, and sign edge cases in detail.
- COM-focused tests (`VT_UNKNOWN`, `VT_DISPATCH`) verify refcount correctness and conversion boundaries, not just data values.

