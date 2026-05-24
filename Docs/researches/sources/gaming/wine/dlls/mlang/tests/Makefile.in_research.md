# Research: sources/gaming/wine/dlls/mlang/tests/Makefile.in

Source group: `group-019028-6f9a6acef8ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mlang/tests/Makefile.in`
- **Purpose**: Build definition for the `mlang` Wine test DLL.
- **Important symbols/configuration**:
  - `TESTDLL = mlang.dll`: test module target.
  - `IMPORTS = mlang oleaut32 ole32 user32 gdi32`: links against MLang COM/API plus OLE and GDI/User dependencies.
  - `SOURCES = mlang.c`: single test source file.
- **Dependencies**: Wine test build system conventions for `Makefile.in`; runtime depends on listed imported DLLs.
- **Integration role**: Registers this test with Wine’s conformance suite so `mlang.c` executes as `mlang.dll` tests.
- **Risks**:
  - Missing import libs or API availability differences can cause test load/runtime skips/failures.
  - Single-source test file means all coverage is tightly coupled to `mlang.c`.
- **Study notes**:
  - Start here to confirm link/runtime surface before debugging individual failures in `mlang.c`.

## `sources/gaming/wine/dlls/mlang/tests/mlang.c`
- **Purpose**: Large conformance suite for Windows MLang behavior across COM interfaces and helper exports (`IMultiLanguage*`, `IMLangFontLink*`, `ConvertINet*`, RFC1766/LCID mapping, code page/script enumeration, font mapping, stream-based outbound codepage detection).
- **Important symbols/configuration**:
  - Dynamic function pointers: `pConvertINetMultiByteToUnicode`, `pConvertINetUnicodeToMultiByte`, `pRfc1766ToLcidA`, `pLcidToRfc1766A`, `pGetCPInfoExA`.
  - Data-driven expectation tables:
    - `lcid_table[]` for RFC1766↔LCID mapping and legacy-broken behaviors.
    - `info_table[]` for locale-name expectations in multiple UI languages.
    - `iml2_cpinfo_data[]` for `MIMECPINFO` ground-truth comparisons plus per-field `todo_` tolerances.
  - Key helpers/tests: `test_EnumCodePages`, `test_EnumScripts`, `test_GetCodePageInfo`, `test_GetLcidFromRfc1766`, `test_GetRfc1766Info`, `test_IMultiLanguage2_ConvertStringFromUnicode`, `test_ConvertINetUnicodeToMultiByte`, `test_JapaneseConversion`, `IMLangFontLink_Test`, `test_MapFont`, `test_DetectOutboundCodePageInIStream`.
  - Custom `IStream` stub (`test_stream`) to validate `IMultiLanguage3_DetectOutboundCodePageInIStream`.
- **Dependencies**:
  - Win32/COM headers and APIs (`mlang.h`, `ole32`, `oleaut32`, `user32`, `gdi32`, kernel32 exports).
  - Wine test macros (`ok`, `todo_wine`, `broken`, `skip`, `trace`).
  - System locale/codepage/font availability affects observable behavior.
- **Integration role**:
  - Acts as regression/spec lock for Wine’s `mlang` implementation and Windows-compatibility edge cases.
  - Encodes cross-version Windows quirks (`broken(...)`, `todo_wine`) to distinguish true regressions from known divergences.
  - Exercises both direct exports and COM class instantiation via `CLSID_CMultiLanguage`.
- **Risks**:
  - Environment-sensitive assertions (installed code pages, fonts, UI language) can be flaky across CI hosts.
  - Legacy-behavior conditionals may hide real regressions if overused.
  - Very large monolithic test file increases maintenance cost and cognitive load.
  - API constness/size semantics are non-intuitive and easy to break (`-1` lengths, partial conversion, non-null-termination expectations).
- **Study notes**:
  - Read `START_TEST(mlang)` first to see execution order and interface coverage.
  - Treat tables (`lcid_table`, `info_table`, `iml2_cpinfo_data`) as authoritative expected behavior snapshots.
  - Pay attention to `todo_wine` and `broken` markers; they document compatibility gaps and historical platform variance.
  - Japanese conversion vectors (JIS/SJIS/EUC/autodetect) are high-value for validating multibyte edge behavior.

