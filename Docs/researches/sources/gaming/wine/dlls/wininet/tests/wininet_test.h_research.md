# Research: sources/gaming/wine/dlls/wininet/tests/wininet_test.h

Source group: `group-019781-3bd600207a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wininet/tests/url.c`

**Purpose**
- Comprehensive conformance tests for WinINet URL APIs: `InternetCrackUrlA/W`, `InternetCreateUrlA`, and `InternetCanonicalizeUrlA`.
- Encodes expected Windows behavior, including legacy/IE-version quirks and Wine TODO gaps.

**Important symbols / configuration**
- Test vectors:
  - `crack_url_test_t` + `crack_url_tests[]` drive parser expectations across schemes (`http`, `file`, `res`, `gopher`, unknown), auth parts, ports, path/extra parsing, and decoding behavior.
  - `CREATE_URL1..13` define expected output strings for `InternetCreateUrlA`.
- Helpers:
  - `copy_compsA`, `zero_compsA` set `URL_COMPONENTSA` with controlled length fields and sentinel `SetLastError`.
  - `a2w`, `strcmp_wa` support ANSI/Wide parity checks.
- Test entry points:
  - `test_crack_url`, `test_long_url`, `InternetCrackUrl_test`, `InternetCrackUrlW_test`, `InternetCreateUrlA_test`, `InternetCanonicalizeUrl_test`.
  - `START_TEST(url)` gates on `InternetGetCookieExW` (IE6+ baseline).

**Dependencies**
- Win32/WinINet headers and APIs: `wininet.h`, `InternetCrackUrl*`, `InternetCreateUrlA`, `InternetCanonicalizeUrlA`.
- Wine test framework: `ok`, `todo_wine`, `broken`, `win_skip`, `wine_dbgstr_w`.
- Heap and string APIs (`HeapAlloc/Free`, `MultiByteToWideChar`, `lstrcmpW`, etc.).

**Integration role**
- Acts as behavioral contract for Wine’s `wininet` URL handling, especially edge-case compatibility with native Windows (including historical differences).
- Helps prevent regressions in pointer-return semantics vs buffer-copy semantics for `URL_COMPONENTS`.

**Risks / tricky areas**
- Heavy reliance on historical quirks (`todo_wine`, `broken`, IE-era branching) can mask regressions if not interpreted carefully.
- Pointer-offset assertions assume exact parsing boundaries; fragile if parser normalization changes.
- Large-buffer and null-in-length (`dwUrlLength` as max, embedded NUL behavior) are subtle and easy to break.
- Wide-char implementation may be absent on some targets (`ERROR_CALL_NOT_IMPLEMENTED` paths).

**Study notes**
- Distinguish two `InternetCrackUrl` modes:
  - Length-only/pointer output when `lpsz*` is `NULL`.
  - String copy when buffers are provided.
- `InternetCreateUrlA` prioritization rules are key:
  - `lpszScheme` can override/ignore `nScheme` in practice.
  - Username/password combinations have strict validity outcomes.
- Canonicalization flags are not all honored as docs suggest (`ICU_BROWSER_MODE`, `ICU_ESCAPE` observations).

---

### `sources/gaming/wine/dlls/wininet/tests/urlcache.c`

**Purpose**
- Exhaustive API-level tests for WinINet URL cache lifecycle: create/commit/retrieve/query/enumerate/delete, A/W parity, metadata updates, sticky entries, locking semantics, and config/disk utilities.

**Important symbols / configuration**
- Core fixtures:
  - `test_url`, `test_url1` (`Visited:` history form), hash-collision URLs, and long URL buffers.
  - Global runtime flags: `old_ie`, `ie10_cache` to branch expected behavior by platform generation.
- Dynamic optional APIs loaded via `GetProcAddress`:
  - `pDeleteUrlCacheEntryA`, `pUnlockUrlCacheEntryFileA`.
- Major test units:
  - `test_urlcacheA`, `test_urlcacheW`
  - `test_find_url_cache_entriesA`, `test_GetUrlCacheEntryInfoExA`, `test_RetrieveUrlCacheEntryA`, `test_IsUrlCacheEntryExpiredA`
  - `test_FindCloseUrlCache`, `test_GetDiskInfoA`, `test_trailing_slash`, `test_GetUrlCacheConfigInfo`.
- Utility helpers:
  - `check_cache_entry_infoA`, file existence wrappers, `create_and_write_file`, `cache_entry_exists`, `get_cache_path`.

**Dependencies**
- WinINet + internal header usage (`wininet.h`, `winineti.h`) and shell folder APIs (`shlobj.h`, `SHGetSpecialFolderPathA`).
- File-system and time APIs (`CreateFileA`, `DeleteFileA`, `GetSystemTimeAsFileTime`, `Sleep`).
- Wine test framework macros (`ok`, `broken`, `win_skip`, `trace`).

**Integration role**
- Defines expected cache-manager semantics for Wine wininet implementation:
  - Entry replacement and metadata retention behavior.
  - Pending-delete/lock interactions.
  - Unicode URL normalization (IDN/punycode and encoded lookups).
  - OS-version-specific deviations (IE<7, IE10+ cache model).

**Risks / tricky areas**
- Stateful tests manipulate real cache/files; failures can cascade if cleanup paths break.
- Version-conditional assertions (`old_ie`, `ie10_cache`, `broken`) make maintenance and diagnosis harder.
- Subtle behavior under lock/delete and sticky/exempt-delta rules is regression-prone.
- Unicode tests combine normalization/encoding assumptions; implementation mismatches may appear only on specific locales/platforms.

**Study notes**
- Understand two URL forms in cache: ordinary URL entries and `Visited:` history entries.
- Recommit behavior is nuanced: can overwrite headers/file mapping while preserving certain entry-type bits.
- `IsUrlCacheEntryExpiredA` semantics in this test emphasize:
  - `NULL`/uncached handling,
  - zero expire-time interpretation,
  - returned FILETIME meaning (often last-modified, often zero).
- `GetUrlCacheConfigInfoA` validates computed folder paths with pre-/post-Win8 suffix patterns (`Content.IE5` vs `IE`).

---

### `sources/gaming/wine/dlls/wininet/tests/wininet_test.h`

**Purpose**
- Compatibility shim header for tests: defines missing ANSI/Wide (`A/W`) type aliases for WinINet/Gopher structs on non-Wine Windows headers.

**Important symbols / configuration**
- Guarded by `#ifndef __WINESRC__`.
- Maps many `...A` / `...W` names to single base types, e.g.:
  - `INTERNET_CERTIFICATE_INFOA/W -> INTERNET_CERTIFICATE_INFO`
  - `INTERNET_PROXY_INFOA/W -> INTERNET_PROXY_INFO`
  - Extensive Gopher attribute type and pointer aliases.

**Dependencies**
- Relies on existing base type declarations from platform headers; this file only adds macro aliases.
- Consumed by generated/shared wininet tests expecting A/W symbol names.

**Integration role**
- Prevents build failures in test sources that reference A/W suffixed types not provided by some Windows SDKs.
- Keeps test code portable without duplicating structure definitions.

**Risks / tricky areas**
- Macro aliasing assumes no packing/alignment differences between conceptual A/W variants.
- Broad macro names can conflict if headers later add real A/W typedefs with different expectations.

**Study notes**
- This is test-scaffolding, not runtime logic.
- If upgrading SDK headers/toolchains, re-check whether these aliases are still necessary or become conflicting.

