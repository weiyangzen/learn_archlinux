# Research: sources/gaming/wine/dlls/crypt32/tests/Makefile.in

Source group: `group-018571-684ca0f331a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/crypt32/tests/Makefile.in`
- **Purpose**
  - Declares the `crypt32` Wine test DLL build unit and enumerates test sources for crypt32 API coverage.
- **Important symbols/config**
  - `TESTDLL = crypt32.dll`: binds these tests to crypt32.
  - `IMPORTS = crypt32 advapi32 user32 shlwapi shell32 bcrypt`: runtime link dependencies required by test code.
  - `SOURCES = ...`: includes `base64.c` plus cert/chain/crl/ctl/message/store/etc. test modules.
- **Dependencies**
  - Wine test harness/build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
  - Windows crypto stack via `crypt32` and supporting DLLs.
- **Integration role**
  - Aggregates all crypt32 test translation units into one test binary in Wine’s DLL test suite.
- **Risks**
  - Missing/incorrect import entries can cause load/runtime failures even if compile succeeds.
  - Source list drift (new tests not added) silently reduces coverage.
- **Study notes**
  - Treat this as the module index for crypt32 test surface; use it to map API areas to source files quickly.

### `sources/gaming/wine/dlls/crypt32/tests/base64.c`
- **Purpose**
  - Exhaustive unit tests for `CryptBinaryToString[A/W]` and `CryptStringToBinary[A/W]`, focused on Base64 and HEX/HEXRAW encoding-decoding semantics, buffer sizing, flags, and edge/error behavior.
- **Important symbols/config**
  - Header/trailer constants for PEM-like formats: `CERT_*`, `CERT_REQUEST_*`, `X509_*`, including CRLF and LF-only variants.
  - Test vectors: `struct BinTests`, `tests[]`, `testsNoCR[]`.
  - Core helpers:
    - `encodeAndCompareBase64_A`, `encode_compare_base64_W`
    - `decodeAndCompareBase64_A`
    - `decodeBase64WithLenFmt*` family
    - `binary_to_hex_len`
    - local parser model `string_to_hex` + `digit_from_char` + `is_hex_string_special_char`
  - Main test entrypoints: `test_CryptBinaryToString`, `test_CryptStringToBinary`, wired in `START_TEST(base64)`.
- **Dependencies**
  - Windows crypto APIs (`wincrypt.h`): `CryptBinaryToString*`, `CryptStringToBinary*`.
  - Win32 charset/error APIs: `MultiByteToWideChar`, `GetLastError`, `SetLastError`.
  - Wine test framework: `ok`, `broken`, `win_skip`, `winetest_push_context/pop_context`.
  - C runtime memory/string/wchar helpers.
- **Integration role**
  - Regression/compatibility guard for Wine crypt32 behavior against Windows quirks, including ANSI/Wide parity and legacy-version differences (XP/Vista notes).
- **Risks**
  - Intentionally codifies odd Windows behaviors (e.g., partial writes, lax base64 lengths, format detection quirks); refactors can “fix” behavior and break compatibility.
  - Some checks are version-conditional (`broken(...)`, skipped HEXRAW support), so failures may be platform-specific and non-obvious.
  - Boundary-sensitive tests depend on exact length conventions (includes/excludes NUL); easy to regress.
- **Study notes**
  - Read in this order: test vectors → encode helpers → decode helpers → HEX parser model → main test functions.
  - Use the helper functions as executable documentation of expected buffer/error contracts.
  - The local `string_to_hex` is a reference oracle for many `CRYPT_STRING_HEX` assertions; compare API results to this logic when debugging.

