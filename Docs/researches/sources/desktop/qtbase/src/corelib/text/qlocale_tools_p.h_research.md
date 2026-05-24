# Research: sources/desktop/qtbase/src/corelib/text/qlocale_tools_p.h

Source group: `group-014244-d3b2bfb01332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/text/qlocale.h`

- **Purpose:** Public API surface for `QLocale`: locale identity, number/date/time/currency formatting/parsing, localized names, and system/default locale controls.
- **Important symbols/configuration:** Massive generated enums `Language`, `Script`, `Country` (`Territory` alias); option enums like `NumberOption`, `LanguageCodeType`, `DataSizeFormat`; `DefaultTwoDigitBaseYear = 1900`; deprecation path from `Country` to `Territory`; `Q_GADGET`/`Q_ENUM` exposure for metaobject use.
- **Dependencies:** Core Qt types (`QString`, `QStringView`, `QDate`, `QTime`, `QDateTime`, `QCalendar`, `QVariant`), private storage via `QSharedDataPointer<QLocalePrivate>`.
- **Integration role:** Central contract used by private engine (`QLocalePrivate`/`QLocaleData`) and platform backends (`QSystemLocale` implementations in Unix/macOS/Windows/WASM).
- **Risks:** API/ABI sensitivity due to huge enums and compatibility aliases; subtle behavior changes via deprecations and default `baseYear`; locale parsing/formatting correctness relies on private backend data and platform fallbacks.
- **Study notes:** Read this first to map public behavior, then trace implementation in `qlocale_p.h` + platform files; verify any apparent signature oddities against upstream source before acting.

## `sources/desktop/qtbase/src/corelib/text/qlocale.qdoc`

- **Purpose:** Canonical behavioral documentation for `QLocale` and internal `QSystemLocale` query contract.
- **Important symbols/configuration:** Explains default-locale semantics (`setDefault()`), CLDR basis (v48.2), matching/fallback of language-script-territory, enum lifecycle (`since`, obsolete aliases), and `NumberOption` semantics.
- **Dependencies:** Mirrors public header API and documents internal `QSystemLocale::QueryType` expectations.
- **Integration role:** Defines intended behavior that platform backends and private parsers should converge on; key for validating regressions.
- **Risks:** Documentation drift vs implementation (especially around deprecations and platform-specific fallbacks); typo-level doc issues can confuse tests/spec interpretation.
- **Study notes:** Use this as behavior oracle when platform code appears odd; cross-check query types against `qlocale_p.h` enum and backend switch statements.

## `sources/desktop/qtbase/src/corelib/text/qlocale_icu.cpp`

- **Purpose:** ICU-backed locale-sensitive case conversion for `QLocalePrivate::toUpper()/toLower()`.
- **Important symbols/configuration:** `QtIcuPrivate::qt_u_strToCase`; `IcuCaseConversion`; two-pass buffer sizing with `U_BUFFER_OVERFLOW_ERROR`; locale ID from `bcp47Name('_')`.
- **Dependencies:** ICU `u_strToUpper/u_strToLower`, Qt `QString`, `QLocalePrivate`.
- **Integration role:** Preferred case-mapping backend when ICU is enabled; complements platform-specific non-ICU fallbacks in mac/win files.
- **Risks:** Data-parser/security-critical path with locale-dependent Unicode expansion; failure propagation via `ok` flag must be handled by callers.
- **Study notes:** Good example of robust ICU wrapper pattern (pre-size, retry, strict status checks).

## `sources/desktop/qtbase/src/corelib/text/qlocale_mac.mm`

- **Purpose:** macOS/iOS `QSystemLocale` backend and non-ICU case conversion fallback on Darwin.
- **Important symbols/configuration:** `QSystemLocale::query()` switch over `QueryType`; CoreFoundation-backed month/day/date/time/currency/quote retrieval; `macToQtFormat()` converts Unicode TR35 patterns to Qt patterns; special handling for pre-1583 years (`yearSharingWeekDays`, fix-up replacement).
- **Dependencies:** CoreFoundation, Foundation/Objective-C runtime, Qt Core date/time/locale internals, `QMacNotificationObserver`.
- **Integration role:** Supplies system-locale overrides atop CLDR fallback; logs startup localization state for diagnostics.
- **Risks:** High complexity in format-token conversion and historical date handling; cached zero-digit invalidation on locale change; partial unsupported pattern handling may lose fidelity.
- **Study notes:** Focus on `macToQtFormat()` and `query()` coverage matrix; verify unsupported token behavior against qdoc promises.

## `sources/desktop/qtbase/src/corelib/text/qlocale_p.h`

- **Purpose:** Internal locale engine definitions: parsing/formatting infrastructure, locale IDs/data tables, and `QSystemLocale` abstraction.
- **Important symbols/configuration:** `QSystemLocale::QueryType`; `QLocaleId` + likely-subtag helpers; `QLocaleData` (numeric/date strings, grouping, conversion APIs); `NumericData` digit logic including non-ASCII digit systems; utility parsers (`qt_splitLocaleName`, `qt_readEscapedFormatString`, `qt_repeatCount`).
- **Dependencies:** Public `qlocale.h`, `QCalendar`, Qt private numeric utilities, platform-specific hooks (`Q_OS_WASM` include).
- **Integration role:** Core substrate shared by all backends and public `QLocale`; encapsulates generated locale table access and parser behavior.
- **Risks:** Private header churn; bitfield-packed data and table offsets are brittle; parser correctness/security-critical for untrusted locale-formatted input.
- **Study notes:** Treat `QLocaleData` as the main execution core; backend files mostly feed this via `QSystemLocale` queries and fallbacks.

## `sources/desktop/qtbase/src/corelib/text/qlocale_tools.cpp`

- **Purpose:** Low-level numeric conversion primitives used by locale formatting/parsing.
- **Important symbols/configuration:** `qt_doubleToAscii`, `qt_asciiToDouble`, `qstrntoll/qstrntoull`, `qdtoBasicLatin/qdtoAscii`, `qdtoa`; supports double-conversion library path and `snprintf` fallback path; handles NaN/Inf/underflow/overflow and shortest-roundtrip mode.
- **Dependencies:** `qlocale_tools_p.h`, `qdoublescanprint_p.h`, `qlocale_p.h`, STL `<charconv>`, C locale helpers.
- **Integration role:** Shared conversion backend for `QLocaleData` numeric APIs and other Qt numeric-string call sites.
- **Risks:** Parser edge cases (stray chars, prefixes, sign handling, range limits) are security-sensitive; behavior differs slightly between double-conversion and fallback code paths.
- **Study notes:** Build tests around boundary values, scientific notation, locale-independent prefixes (`0x`, `0b`), and negative zero presentation.

## `sources/desktop/qtbase/src/corelib/text/qlocale_tools_p.h`

- **Purpose:** Internal declarations for numeric conversion helpers and digit utilities.
- **Important symbols/configuration:** `StrayCharacterMode`; declarations for ascii/double/integer converters; optional internal 128-bit support (`QT_SUPPORTS_INT128` or MSVC shim); `unicodeForDigit()` continuity assumption with Suzhou-digit exception.
- **Dependencies:** `qlocale_p.h`, `QString`; conditional compiler/platform feature detection.
- **Integration role:** Interface boundary used by `qlocale_tools.cpp` and locale internals.
- **Risks:** Compile-time feature branches can alter behavior/availability; digit mapping assumptions must stay consistent with `NumericData::digitValue()`.
- **Study notes:** Keep this synced with implementation and numeric digit semantics in `QLocaleData`.

## `sources/desktop/qtbase/src/corelib/text/qlocale_unix.cpp`

- **Purpose:** Unix/POSIX `QSystemLocale` backend driven by environment variables.
- **Important symbols/configuration:** `QSystemLocaleData` caches `LC_*` category locales under lock; precedence logic for `LC_ALL`, category vars, `LANG`, and `LANGUAGE`; `query()` routes categories (`numeric`, `time`, `monetary`, `messages`) to `QLocale`.
- **Dependencies:** Qt env access, `QReadWriteLock`, `QLocaleId::fromName`, `qt_splitLocaleName`.
- **Integration role:** Bridges process environment locale categories into Qt system locale queries and UI language list generation.
- **Risks:** Runtime env mutation and cache invalidation (`LocaleChanged`) can cause surprising behavior; conflicting/partial locale strings require fallback heuristics.
- **Study notes:** Verify category-specific behavior (e.g., numeric vs messages) and `LANGUAGE` first-entry handling in multilingual setups.

## `sources/desktop/qtbase/src/corelib/text/qlocale_wasm.cpp`

- **Purpose:** WASM `QSystemLocale` backend using browser `navigator.languages`.
- **Important symbols/configuration:** `navigatorLanguages()` via `emscripten::val`; `query()` currently implements only `UILanguages`; `fallbackLocale()` uses first browser language or `"en-US"`.
- **Dependencies:** Emscripten JS bridge, STL string/vector, Qt `QStringList`.
- **Integration role:** Minimal platform adapter for web builds where OS locale APIs are unavailable.
- **Risks:** Very limited query coverage means heavy fallback to CLDR/default behavior; depends on browser-provided language list quality.
- **Study notes:** Good candidate for extension if richer WASM locale integration is needed.

## `sources/desktop/qtbase/src/corelib/text/qlocale_win.cpp`

- **Purpose:** Windows `QSystemLocale` backend, LCID/name mapping helpers, and non-ICU case conversion fallback.
- **Important symbols/configuration:** `QSystemLocalePrivate` with cached locale data and digit-substitution policy (`LOCALE_IDIGITSUBSTITUTION`); Win-format to Qt-format converter `winToQtFormat()`; pre-1601 date fix-up path; `query()` mapping for all major locale fields; `windows_to_iso_list` and `getWinLocaleName()` mapping logic.
- **Dependencies:** Win32 locale APIs (`GetLocaleInfo`, `GetDateFormat`, `GetCurrencyFormat`, etc.), optional WinRT language preferences, Qt Gregorian helper for weekday-preserving year substitution.
- **Integration role:** Full-featured system-locale provider on Windows and fallback casing backend when ICU is off.
- **Risks:** Legacy LCID/name interop and Windows API inconsistencies; localized digit substitution complexity; historical date workaround correctness; partial feature gaps (e.g., standalone day names, narrow month names) intentionally fall back.
- **Study notes:** Trace `QSystemLocale::query()` end-to-end with `QSystemLocale::QueryType` to see what is native vs CLDR fallback, especially for formatting tokens and currency behavior.

