# Research: sources/gaming/wine/dlls/shlwapi/tests/string.c

Source group: `group-019473-1c4e412dcadd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shlwapi/tests/shreg.c`
**Purpose**  
Regression/conformance tests for `shlwapi` registry helpers (`SHGetValue*`, `SHQueryValueEx*`, `SHRegGet*`, `SHCopyKey*`, `SHDeleteKey*`, `SHReg*USKey*`), especially expansion behavior, buffer sizing, and error codes.

**Important symbols/configuration**  
- Test keys: `REG_TEST_KEY`, `REG_CURRENT_VERSION`.
- Environment-driven expansion fixtures: `sTestpath1`, `sTestpath2`, `LONGSYSTEMVAR`, `FOO`.
- Dynamic imports: `pSHCopyKeyA`, `pSHRegGetPathA`, `pSHRegGetValueA`, `pSHRegCreateUSKeyW`, `pSHRegOpenUSKeyW`, `pSHRegCloseUSKey`.
- Compatibility allowances via `broken(...)` for legacy IE/Windows behavior.

**Dependencies**  
- Win32 registry APIs (`Reg*`), `SetEnvironmentVariableA`, `ExpandEnvironmentStringsA`.
- `shlwapi.dll` exports resolved by `GetProcAddress`.
- Wine test harness (`ok`, `win_skip`, `trace`, `broken`).

**Integration role**  
Defines expected SHLWAPI registry semantics used by Wine implementation and prevents regressions in type conversion, expansion, key copy/delete, and user/system key wrappers.

**Risks**  
- Mutates HKCU and process env vars; cleanup depends on reaching end of test.
- Early return on old `shlwapi` version can skip later cleanup path.
- Heavy legacy `broken()` branches may mask subtle regressions on old platforms.

**Study notes**  
- `test_SHQueryValueEx()` is the core edge-case matrix for buffer sizing and expansion growth/shrink behavior.
- `test_SHCopyKey()` validates both subtree and value copy, not just return code.
- `test_SHRegCloseUSKey()` checks limited-rights handles, useful for access-right semantics.

---

## `sources/gaming/wine/dlls/shlwapi/tests/string.c`
**Purpose**  
Large conformance suite for SHLWAPI string utilities: search/compare/copy/format/parse helpers, overflow behavior, ordinal-only exports, and locale-sensitive formatting.

**Important symbols/configuration**  
- Function-pointer imports for many optional APIs (`StrToInt64Ex*`, `StrFormatByteSizeEx`, `StrCatChainW`, `wnsprintf*`, `StrRetTo*`, etc.).
- Canonical expected tables:
  - `StrToInt_results`
  - `StrFormatSize_results`
  - `StrFromTimeInterval_results`
- English gating: `is_lang_english()`, `is_locale_english()` for locale-sensitive output tests.
- Ordinal checks:
  - `345` / `346` ambiguity (`SHAnsiToAnsi`, `SHUnicodeToUnicode`) guarded against mis-mapped exports.

**Dependencies**  
- `shlwapi`, NLS/locale APIs, COM (`CoInitialize`, `CoTaskMemAlloc`, BSTR APIs), and `ntdll` `_snprintf/_snwprintf` as reference for `wnsprintf*`.
- Wine test macros and compatibility helpers (`broken`, `win_skip`).

**Integration role**  
Acts as behavior contract for Wine’s SHLWAPI string layer, including API surface correctness, return values, null-termination guarantees, and cross-version quirks.

**Risks**  
- Locale/UI-language dependence can hide failures on non-English systems.
- Some crash-prone native paths are intentionally disabled (`if (0)`), reducing negative-path coverage.
- Many historical `broken(...)` allowances complicate strict regression detection.

**Study notes**  
- `test_StrXXX_overflows()` is key for memory-safety expectations and termination semantics.
- `test_printf_format()` is a high-value compatibility stress test for nonstandard format-length parsing.
- `test_StrCatChainW()` captures platform-divergent semantics (Win2000/XP special case).

---

## `sources/gaming/wine/dlls/shlwapi/tests/thread.c`
**Purpose**  
Tests SHLWAPI thread-reference APIs: `SHCreateThreadRef`, `SHGetThreadRef`, `SHSetThreadRef`, focusing on reference counting and thread-local object storage behavior.

**Important symbols/configuration**  
- Dynamic imports: `pSHCreateThreadRef`, `pSHGetThreadRef`, `pSHSetThreadRef`.
- Custom mock `IUnknown` (`threadref`) with controlled `AddRef` tracking (`AddRef_called`).
- `init_threadref()` wires custom vtable for deterministic refcount assertions.

**Dependencies**  
- COM/IUnknown ABI (`ole2.h`), interlocked ops, `shlwapi`.
- Wine test harness.

**Integration role**  
Validates COM-like ownership semantics and TLS-style thread ref lookup used by components relying on SHLWAPI thread reference storage.

**Risks**  
- Some invalid-parameter paths are skipped (`if (0)`) due to native crash behavior, so argument validation coverage is partial.
- Test briefly demonstrates potential dangling-pointer scenario if thread ref isn’t cleared before final release.

**Study notes**  
- `SHSetThreadRef()` intentionally should not `AddRef`; `SHGetThreadRef()` should.
- Good reference for expected HRESULTs (`S_OK`, `E_NOINTERFACE`) in empty vs. populated thread-ref states.

---

## `sources/gaming/wine/dlls/shlwapi/tests/url.c`
**Purpose**  
Extensive URL behavior matrix for SHLWAPI URL APIs: scheme application, escaping/unescaping, canonicalization, combining, parsing, attribute checks, and hashing.

**Important symbols/configuration**  
- Large declarative test datasets:
  - `TEST_APPLY`, `TEST_ESCAPE`, `TEST_ESCAPEW`
  - `TEST_COMBINE`, `TEST_URLFROMPATH`
  - `TEST_URL_UNESCAPE`, `TEST_URL_UNESCAPEW`
  - `TEST_PATH_IS_URL`, `TEST_URLIS_ATTRIBS`
  - `parse_url_tests`
- Canonicalization coverage split by behavior families:
  - unknown schemes
  - HTTP-like schemes
  - opaque schemes
  - `file:` special handling
- Flag-heavy logic validation (`URL_FILE_USE_PATHURL`, `URL_WININET_COMPATIBILITY`, `URL_DONT_SIMPLIFY`, `URL_UNESCAPE`, etc.).

**Dependencies**  
- `shlwapi`, `wininet` URL constants/types, `intshcut.h`, `winternl.h`.
- ANSI/Wide conversion helpers (`GetWideString`, `FreeWideString`).
- Wine test harness with `broken()` for OS-version deltas.

**Integration role**  
This is effectively a behavioral spec for Wine URL normalization/parsing compatibility with Windows, especially tricky `file:` and mixed slash/dot/query/hash handling.

**Risks**  
- Very high behavioral complexity; easy to regress in edge cases.
- Cross-version divergences are intentionally tolerated in places, which can obscure newer-regression signals.
- In-place unescape and buffer-size/error-path semantics are subtle and API-specific.

**Study notes**  
- `test_UrlCanonicalizeA/W()` is the core: it documents non-obvious per-scheme rules and flag interactions in detail.
- `test_UrlGetPart()` and `test_UrlCombine()` provide strong contract coverage for parsing and path resolution.
- `test_HashData()` adds contract checks for `HashData` argument validation and buffer-size behavior, beyond URL APIs proper.

