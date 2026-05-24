# Research: sources/gaming/wine/dlls/msvcrt/tests/string.c

Source group: `group-019184-5c941a274d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/tests/string.c`

- **Purpose**: Huge conformance suite for `msvcrt` string/char/multibyte/wide-char/locale conversion behavior, including legacy and “secure CRT” (`*_s`) APIs.
- **Important symbols/config**:
  - Dynamic import table via `GetProcAddress` (`p_*` function pointers), with `SET/SETNOFAIL` for required vs optional exports.
  - Assertion helpers: `expect_eq`, `expect_bin`, `buf_to_string`.
  - Codepage fixtures: RLE tables for `_mbctype` validation (`932/936/949/950`).
  - Heavy use of `setlocale()` and `_setmbcp()`; many tests save/restore previous codepage/locale.
- **Dependencies**:
  - Wine test framework (`wine/test.h`), CRT headers, Win32 APIs (`GetProcAddress`, `GetModuleHandleA`, NLS helpers), locale and multibyte runtime state.
  - Behavior gates by architecture (`_WIN64`), CRT version (optional exports), and installed locales.
- **Integration role**:
  - `START_TEST(string)` loads `msvcrt.dll`/`msvcrtd.dll`, resolves exports, and runs a broad matrix of tests spanning copying/comparison, numeric parsing/formatting, locale-aware casing/collation, and multibyte legality/conversion.
- **Risks / fragility**:
  - Highly environment-sensitive: locale availability, ACP/codepage behavior, Windows-version differences, and old CRT divergences (`broken`, `todo_wine`, `win_skip`).
  - Global runtime state mutation (`setlocale`, `_setmbcp`) can leak if a future test exits early without restore.
  - Some tests intentionally cover UB-adjacent/edge behavior (overlap, invalid multibyte sequences), so failures may reflect implementation quirks rather than strict ISO C rules.
- **Study notes**:
  - This file is effectively a behavioral spec for Wine’s `msvcrt`; secure-function contracts (`EINVAL/ERANGE/STRUNCATE`, buffer zeroing) are especially important.
  - Multibyte tests encode many subtle expectations: lead/trail classification, invalid sequence handling, and locale-vs-mbcp split behavior.
  - Useful anchor areas: `test_mbcp`, `test_mbstowcs`, `test__strtod`, `test_C_locale`, `test_SpecialCasing`.

## `sources/gaming/wine/dlls/msvcrt/tests/time.c`

- **Purpose**: Validation suite for `msvcrt` time APIs (32/64-bit variants, safe variants, formatting/parsing-adjacent behavior, timezone globals).
- **Important symbols/config**:
  - `_MAX__TIME64_T` boundary constant; `SECSPER*` helpers.
  - Dynamic imports in `init()` for optional/newer APIs (`_gmtime64_s`, `_ctime64_s`, `_Strftime`, etc.).
  - Custom `__lc_time_data` used to test `_Strftime` with synthetic locale formatting patterns.
- **Dependencies**:
  - Wine test framework, CRT `time.h`, Win32 timezone APIs (`GetTimeZoneInformation`), process env (`putenv/_putenv`), locale APIs.
  - Some checks are 32-bit-only (`__p__daylight`, `__p__timezone`, `__p__dstbias` pointers).
- **Integration role**:
  - `START_TEST(time)` initializes exports then exercises: `ctime`, `gmtime`, `mktime`, `localtime`, `strftime/wcsftime/_Strftime`, `_tzset`, `_strdate/_strtime` and `_s` variants, plus `asctime`.
- **Risks / fragility**:
  - Environment-sensitive: host timezone rules, DST status, locale installation, and CRT-version differences.
  - Hard expectations around timezone globals and DST bias may vary across runtime versions/platforms.
  - Several tests accept compatibility fallbacks (`broken`, skips), showing known historical divergence.
- **Study notes**:
  - Focus on boundary/error contracts: negative times, max time limits, null args, and `_s` post-error struct initialization to `-1`.
  - `test_strftime` and `_Strftime` sections are key for format-token behavior and locale-specific date/time pattern expansion.
  - `test__tzset` is valuable for understanding CRT timezone global semantics and `TZ` parsing quirks.

