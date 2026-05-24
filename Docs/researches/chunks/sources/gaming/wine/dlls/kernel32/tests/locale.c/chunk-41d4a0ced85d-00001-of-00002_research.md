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
