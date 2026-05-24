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
