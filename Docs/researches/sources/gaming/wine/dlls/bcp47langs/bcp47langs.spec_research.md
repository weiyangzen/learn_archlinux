# Research: sources/gaming/wine/dlls/bcp47langs/bcp47langs.spec

Source group: `group-018495-3971114f77e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/bcp47langs/Makefile.in`
- **Purpose**: Declares a Wine DLL module build target for `bcp47langs.dll` with import library `bcp47langs`.
- **Important symbols/config**:
  - `MODULE = bcp47langs.dll`
  - `IMPORTLIB = bcp47langs`
  - `SOURCES = main.c` (single translation unit)
- **Dependencies**: Build-system level dependency on Wine’s DLL build machinery; no extra source files listed.
- **Integration role**: Minimal skeleton module wiring; all runtime behavior currently comes from `main.c` and exported ABI from `.spec`.
- **Risks**: Single-source implementation suggests very incomplete functionality vs large API surface in spec.
- **Study notes**: Compare future commits adding more source files to track functional expansion beyond stub stage.

### `sources/gaming/wine/dlls/bcp47langs/bcp47langs.spec`
- **Purpose**: Defines exported DLL ABI for `bcp47langs`, mostly as `stub` exports to satisfy loader/link/runtime expectations.
- **Important symbols/config**:
  - Large export set for BCP47/language-profile APIs (normalization, locale/tag conversion, user language settings, input methods).
  - `1 stub GetUnIsoRegionCode` uses explicit ordinal.
  - Two non-stub exports:
    - `@ stdcall GetFontFallbackLanguageList(wstr long ptr ptr)`
    - `@ stdcall GetUserLanguages(long ptr)`
- **Dependencies**: Tied to Wine’s spec-driven export mechanism and calling conventions (`stdcall` signatures).
- **Integration role**: ABI compatibility layer: exposes Windows-like entry points even when behavior is not implemented.
- **Risks**:
  - Most calls are stubs, so app behavior may degrade silently or fail depending on expectations.
  - ABI is present, semantic compatibility mostly absent.
- **Study notes**: Prioritize which stubbed APIs are most used by modern apps/games; those are best candidates for incremental implementation.

### `sources/gaming/wine/dlls/bcp47langs/main.c`
- **Purpose**: Initial implementation file for this DLL; currently implements only `GetFontFallbackLanguageList` and `GetUserLanguages`.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(bcp47langs)` enables categorized debug logging.
  - `GetFontFallbackLanguageList(...)`:
    - Logs `FIXME` (explicitly marked stub-like).
    - If `lang == NULL`, uses `GetUserDefaultLocaleName`.
    - Returns fallback list as just the original language string.
    - Uses HRESULTs: `E_INVALIDARG`, `E_FAIL`, `E_NOT_SUFFICIENT_BUFFER`, `S_OK`.
  - `GetUserLanguages(WCHAR delim, HSTRING *langs)`:
    - Logs `FIXME`, returns `S_OK` without populating output.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `winnls.h`, `winstring.h`, `wine/debug.h`.
  - CRT/string funcs: `wcslen`, `memcpy`.
- **Integration role**: Provides minimal runtime behavior for two exported functions while the rest of the DLL API remains stubbed in `.spec`.
- **Risks**:
  - `required_buffer_length` is dereferenced without NULL check in `GetFontFallbackLanguageList`.
  - Rejects `buffer == NULL`/`buffer_length == 0`, so no “size query only” pattern support.
  - `GetUserLanguages` returns success with no output initialization, likely causing caller-side misuse/undefined assumptions.
  - Language fallback logic is placeholder (no real fallback chain computation).
- **Study notes**:
  - Verify expected Windows contract for null buffer/size-query semantics.
  - Implement output-contract correctness first (pointer validation + deterministic outputs), then real fallback computation and HSTRING handling.

