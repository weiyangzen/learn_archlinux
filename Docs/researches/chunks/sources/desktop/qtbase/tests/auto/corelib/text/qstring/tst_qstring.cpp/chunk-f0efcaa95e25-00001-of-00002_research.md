## `tst_qstring.cpp` (chunk `00001/00002`)  

### Purpose
- Core Qt autotest file for `QString`, focused on API correctness, edge cases, and regressions across construction, mutation, search, conversion, formatting, and Unicode behavior.
- This chunk contains the test harness scaffolding plus a large first block of concrete tests (up to a truncated `capacity()` implementation).

### Important symbols/configuration
- `Arg<T>` template family + `do_apply0` / `do_apply1`: generic adapters to run the same append/prepend/insert/operator tests across many argument types (`QString`, `QStringView`, `QLatin1String`, `QUtf8StringView`, `QByteArray`, `const char*`, char-by-char paths, reversed wrappers for prepend semantics).
- `CharStarContainer`: wrapper to allow C-string-like data in QTest data columns.
- `tst_QString : QObject` with extensive `private slots`: the central test suite class.
- `DataOption` flags:
  - `EmptyIsNoop`
  - `Latin1Encoded`
- `TransientDefaultLocale`: RAII helper for temporary `QLocale::setDefault`.
- `verifyZeroTermination()` + macro override of `QCOMPARE`/`QTEST`: adds an extra invariant that tested `QString` results are null-terminated and terminator mutation does not alter logical content.
- Heavy compile-time feature gates:
  - `QT_CONFIG(regularexpression)`, `QT_CONFIG(icu)`
  - `QT_NO_CAST_FROM_ASCII`, `QT_RESTRICTED_CAST_FROM_ASCII`

### Dependencies
- Qt Core/Test internals and APIs: `QString`, `QStringView`, `QStringMatcher`, `QByteArrayMatcher`, `QRegularExpression`, `QLocale`, streams, variants, internals (`qglobal_p.h`, `qtools_p.h`).
- Shared test helpers: `../shared/test_number_shared.h`, `../../../../shared/localechange.h`.
- STL pieces for iterator/algorithm coverage (`forward_list`, `sstream`, `limits`, etc.).

### Integration role
- Acts as a comprehensive behavioral contract for `QString` inside `qtbase/tests/auto/corelib/text/qstring`.
- Validates API parity across overload families and storage states (shared/detached/null/empty).
- Exercises both public semantics and internal storage behavior (e.g., prepend buffer / free-space behavior), protecting against regressions in low-level string engine changes.

### Risks / fragility points
- Uses private/internal `QString` details (`data_ptr()`, `freeSpaceAtBegin/End`, mutability/share flags), so refactors in internals can break tests even if public behavior is unchanged.
- Platform/locale/config-dependent expectations (C locale, `QLocale`, ICU/regex toggles, ASCII-cast macros) can cause divergent results.
- Some tests are intentionally heavy (`replace_extra` loops, full BMP iteration for case mapping), affecting runtime/perf.
- Known expected-failure paths (`QEXPECT_FAIL`, bug references like `QTBUG-94450`, `QTBUG-117051`) indicate acknowledged unstable/unfinished areas.

### Study notes
- This chunk is strong on:
  - overload unification strategy (`Arg<T>` pattern),
  - null vs empty semantics,
  - Unicode/surrogate handling,
  - case conversion and numeric parsing boundaries.
- Continue in chunk `00002/00002` for remaining methods and end-of-file wiring; this chunk ends mid-`capacity()` and is not the full source.
