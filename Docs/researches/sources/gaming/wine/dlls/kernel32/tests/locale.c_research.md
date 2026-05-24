# Research: sources/gaming/wine/dlls/kernel32/tests/locale.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/kernel32/tests/locale.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernel32/tests/locale.c/chunk-41d4a0ced85d-00001-of-00002_research.md` |
| 2 | 262144-395694 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernel32/tests/locale.c/chunk-41d4a0ced85d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-41d4a0ced85d-00001-of-00002`

## CHUNK: `sources/gaming/wine/dlls/kernel32/tests/locale.c` (bytes `0-262144`)

File: [locale.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/kernel32/tests/locale.c)

- **Purpose**
  - Wine conformance/unit tests for Win32 locale/NLS behavior in `kernel32` (and related `ntdll`/`kernelbase` surfaces).
  - Validates return values, `GetLastError()`, buffer semantics, flag validity, locale-name/LCID mapping, collation/sort keys, case mapping, date/time/number/currency formatting, IDN processing, and Unicode classification.

- **Important symbols/configuration**
  - Dynamic API binding via `InitFunctionPointers()` and many `p*` pointers (feature-gated by OS availability).
  - Test helpers/macros: `expect_str`, `expect_wstr`, `expect_err`, `expect_werr`, `eq`, plus `NUO` (`LOCALE_NOUSEROVERRIDE`) policy.
  - Core fixtures/tables:
    - Locale/name mapping tables (`neutralsublang_names*`), compare datasets (`comparestringa_data`, `comparestringex_tests`), invalid flag tables (`lcmap_invalid_flags`), large Unicode sorting corpus (`unicode_sorting_tests`), FoldString digit/ligature ranges.
  - Compatibility handling via `broken(...)`, `win_skip(...)`, `todo_wine`.

- **Dependencies**
  - Win32 headers/APIs: `winnls.h`, `winbase.h`, `winternl.h`, `winreg.h`, `ntstatus.h`.
  - Wine test framework: `wine/test.h` (`ok`, `trace`, `skip`, context helpers).
  - Runtime environment details matter: installed locales, ACP/UTF-8 mode, OS version, language packs.

- **Integration role**
  - Acts as regression/spec lock for Wine’s locale stack across ANSI/Wide/Ex APIs and underlying NLS internals.
  - Cross-checks high-level API behavior with lower-level `Rtl*`/`Nt*` behavior to catch mapping and normalization divergences.

- **Risks and fragility**
  - Highly environment-sensitive tests (system/user locale, installed data, codepage, Windows version differences).
  - Some tests mutate user locale settings (`SetLocaleInfo*`) and then restore; failures during restore would leak state.
  - Uses undocumented/internal APIs (`NtGetNlsSectionPtr`, `Rtl*`) with version-dependent behavior.
  - Truncated chunk ends inside `test_GetLocaleInfoEx`; coverage of later file sections is not visible here.

- **Study notes**
  - Good reference for exact Win32 edge semantics:
    - buffer-too-small partial writes,
    - `src==dst` behavior for `LCMapString*`,
    - neutral locale resolution,
    - `SORT_STRINGSORT` and symbol ordering,
    - Turkish casing and linguistic flags,
    - IDN/nameprep corner cases,
    - Unicode fold/mapping behavior across scripts.
  - If extending/reviewing Wine NLS, prioritize these areas first: `LCMapString*`, `CompareString*`, `LocaleNameToLCID/LCIDToLocaleName`, `Get*Format*`, and IDN functions.

### Chunk 2: `chunk-41d4a0ced85d-00002-of-00002`

## `sources/gaming/wine/dlls/kernel32/tests/locale.c` (chunk 2/2)

### Purpose
This chunk is the back half of Wine’s `kernel32` locale/NLS conformance tests. It validates Windows-compatible behavior for locale naming, geo APIs, Unicode normalization/casing, UI language APIs, calendar/date enumeration, and NLS versioning.

### Important symbols and configuration
- `test_IsValidLocaleName`, `test_ResolveLocaleName`: locale tag validation/canonicalization, including legacy/version-specific behavior (`broken(...)`).
- `test_CompareStringOrdinal`, `test_FindNLSStringEx`, `test_FindStringOrdinal`: strict ordinal and substring-search semantics, error paths, and flag handling.
- `test_GetGeoInfo`, `test_EnumSystemGeoID`, `test_geo_name`: geo metadata, enumeration, and user geo name persistence.
- `invariant_list` + `test_invariant`: canonical expected values for `LOCALE_INVARIANT`.
- `test_GetSystemPreferredUILanguages`, `test_GetThreadPreferredUILanguages`, `test_GetUserPreferredUILanguages`: MUI buffer sizing rules and flag validation; cross-checks with `Rtl*` variants.
- `test_NormalizeString`, helper `read_str`: NFC/NFD/NFKC/NFKD behavior, invalid Unicode handling, optional full Unicode test-file replay.
- `test_SpecialCasing`: locale-sensitive case mappings (Greek, Turkish/Azeri dotted-I, ligatures, etc.) via `LCMapStringEx`.
- `test_NLSVersion`, `test_locale_nls`: NLS version/GUID checks and low-level locale file mapping (`NtInitializeNlsFiles`, `RtlGetLocaleFileMappingAddress`).
- `dump_sortkeys`: utility mode (`argv[2] == "sortkeys"`) to emit collation sort keys from input code points.
- `START_TEST(locale)`: integration entrypoint; runs all locale tests in a deliberate order (notably `test_EnumDateFormatsExEx()` last).

### Dependencies
- Heavy Win32 API surface: locale, geo, calendar, MUI, registry, heap, file I/O.
- NTDLL internals: `Rtl*` and `Nt*` NLS functions for parity checks.
- Wine test framework macros: `ok`, `win_skip`, `skip`, `broken`, `todo_wine`.
- External optional data file: `NormalizationTest.txt`.

### Integration role
This file is a compatibility contract for Wine’s locale/NLS implementation. It encodes expected return values, `GetLastError`/`NTSTATUS`, buffer-length conventions, and OS-version quirks; regressions here usually signal kernel32/ntdll behavior drift.

### Risks and sharp edges
- Environment-dependent behavior (installed locales, OS version, default language, optional locale packs).
- Tests mutate HKCU geo registry keys; restoration is implemented but failures can leak state.
- Many assertions allow version divergence (`broken`, `todo_wine`), so strict pass/fail interpretation needs context.
- `test_NormalizeString` can be expensive, especially with full Unicode corpus replay.

### Study notes
- Treat this chunk as a reference for Windows API “edge contracts”: invalid flags, null/size combinations, partial buffers, and normalization failure modes.
- The `Rtl*` vs `kernel32` pairings are useful to understand implementation layering and expected equivalence/differences.
- The invariant-locale table is a compact checklist for `LOCALE_INVARIANT` correctness.
