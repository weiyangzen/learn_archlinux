# Research: sources/desktop/qtbase/tests/auto/corelib/text/qlocaledata/tst_qlocaledata.cpp

Source group: `group-015980-33f31408d0e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocaledata/CMakeLists.txt`

**Purpose**
- Registers internal autotest `tst_qlocaledata` for Qt Core locale-data behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_qlocaledata ...)` marks it as Qt internal test target.
- `SOURCES`: `tst_qlocaledata.cpp`.
- `LIBRARIES`: `Qt::CorePrivate`, `Qt::TestPrivate` (explicitly uses private Qt internals).

**Dependencies**
- Qt build system macros (`qt_internal_add_test`).
- Private test/core libs, so not intended for public API-only builds.

**Integration role**
- Hooks this locale-data regression/behavior suite into Qt’s internal CI and developer test runs.

**Risks**
- Private-library linkage means compatibility tightly coupled to qtbase internals; refactors in private APIs can break test build.

**Study notes**
- Small but important indicator that this test is intentionally internal and validates private locale machinery, not only public `QLocale` surface.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocaledata/tst_qlocaledata.cpp`

**Purpose**
- Comprehensive internal regression suite for `QLocale`/`QLocaleData` parsing, formatting, numeric metadata, digit handling, and system-locale fallback/normalization behavior.

**Important symbols/configuration**
- Guard: `#ifndef QT_BUILD_INTERNAL` hard-fails outside developer/internal builds.
- Test class: `tst_QLocaleData` with data-driven `QTest` slots.
- Macro helper: `LOCALE_DATA_PTR(...)` for quick lookup of specific locale records via `QLocaleData::findLocaleIndex`.
- Core tested internal type: `QLocaleData::NumericData` (fields: decimal/group/sign/exponent/grouping/zero digit/cyrillic exponent flag).
- Mock backend: `MySystemLocale : QSystemLocale`, overrides:
  - `query(QueryType, QVariant&&)` for `UILanguages`, `LanguageId`, `TerritoryId`, `ScriptId`, `Grouping`, `GroupSeparator`, `DecimalPoint`.
  - `fallbackLocale()` to bind behavior to a chosen locale tag.
- Conditional compilation: system-locale tests excluded under `QT_NO_SYSTEMLOCALE`.

**Dependencies**
- Public Qt: `QTest`, `QLocale`, `QDebug`, `QStringView`, numeric conversions.
- Private Qt headers:
  - `QtTest/private/qcomparisontesthelper_p.h`
  - `private/qlocale_p.h`
  - `private/qlocale_tools_p.h`
- Numeric helpers: `qstrtod`, `qInf`, `qQNaN`.

**Integration role**
- Verifies CLDR-derived locale table correctness and runtime interpretation paths:
  - Locale name round-trips and suffix tolerance (`@foo`, `.foo`).
  - Non-null sign characters (protects `QTextStream` behavior).
  - Number formatting metadata across many scripts/locales (Arabic, Cyrillic, Indic, non-BMP digits, etc.).
  - `digitValue()` correctness, including synthetic Suzhou-digit scenario not present in CLDR locales.
  - `qstrtod` parsing semantics (success/failure boundaries, overflow/underflow, partial parse length, NaN handling, unsupported hexfloat behavior).
  - System-locale UI language expansion/fallback ordering and number grouping overrides, including bug-regression cases (`QTBUG-*` references).

**Risks**
- High brittleness to CLDR or locale-algorithm changes: expected strings/orderings are exact and wide-ranging.
- Uses many Unicode edge cases (directionality marks, NBSP/narrow NBSP, surrogate pairs); small normalization changes can cause failures.
- Mocked `QSystemLocale` behavior may diverge from real platform backends; good for deterministic logic checks but partial for end-to-end OS integration.
- Data-driven tests are large; maintaining expected outcomes across locale-data updates is nontrivial.

**Study notes**
- This file is a key specification artifact for Qt locale behavior, especially fallback heuristics and ambiguous separator parsing.
- `mySystemLocale_data/systemGrouping_data` encode subtle policy decisions (ordering/truncation/grouping conflict resolution); treat them as authoritative behavior contracts when modifying locale internals.
- `strtod` tests clearly separate low-level parser behavior from higher-level conversions (`QString::toDouble`, `QByteArray::toDouble`, `QLocale::c().toDouble`).

