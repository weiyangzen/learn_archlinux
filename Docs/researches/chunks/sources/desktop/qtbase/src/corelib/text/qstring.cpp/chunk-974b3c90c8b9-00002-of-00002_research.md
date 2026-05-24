## `sources/desktop/qtbase/src/corelib/text/qstring.cpp` (chunk `262144-330579`)

### Purpose
This chunk implements a large part of QString’s mid/high-level text operations: regex-based split/search/count, Unicode normalization pipeline, `%N` placeholder substitution (`arg`/multi-arg), UTF/Latin1 bridging helpers, stream serialization, HTML escaping, and RTL detection helpers.

### Important symbols and configuration
- `splitString<>()`: shared engine for `QString::split(QRegularExpression, ...)` and `QStringView::split(...)`.
- `QString::repeated(qsizetype times)`: doubling-copy implementation for fast repetition.
- `qt_string_normalize(...)`: normalization pipeline with quick-check, decomposition, canonical ordering, composition; includes version-gated normalization corrections.
- `findArgEscapes`, `replaceArgEscapes`, `QString::arg_impl(...)`: core `%1..%99` replacement path for string/integer/float.
- Multi-arg path:
  - `parseMultiArgFormatString[_impl]`
  - `makeArgIndexToPlaceholderMap`
  - `resolveStringRefsAndReturnTotalSize`
  - `QtPrivate::argToQString(...)`
- Search/count helpers in `QtPrivate` across `QStringView` and `QLatin1StringView`: `count`, `startsWith`, `endsWith`, `findString`, `lastIndexOf`.
- Regex helpers in `QtPrivate`: `indexOf`, `lastIndexOf`, `contains`, `count`.
- Serialization operators: `operator<<(QDataStream&, const QString&)`, `operator>>(QDataStream&, QString&)`.
- Feature/version guards:
  - `#if QT_CONFIG(regularexpression)`
  - `#if QT_VERSION < QT_VERSION_CHECK(...)` (Qt 7 migration behavior)
  - `#if !defined(QT_NO_DATASTREAM)`
  - `QT_DEPRECATED_SINCE(...)`
  - `QT_CHECK_RANGE` warnings for invalid float format chars.

### Dependencies
- Regex: `QRegularExpression`, `QRegularExpressionMatch`, iterators.
- Locale/number formatting: `QLocale`, internal `QLocaleData`.
- Unicode conversion: `QUtf8`, `qt_from_latin1`, `qt_to_latin1_unchecked`, surrogate helpers.
- Matching/search infra: `QStringMatcher`, `QLatin1StringMatcher`, Boyer-Moore path.
- Streaming/endianness: `QDataStream`, `QSysInfo`, `qbswap`.
- Internal Qt containers/utilities: `QVarLengthArray`, `QAnyStringView`, `QStringView`, `QLatin1StringView`.

### Integration role
This is a core integration layer between:
- Public QString APIs and internal `QtPrivate` algorithmic helpers.
- Multiple string view types (`QString`, `QStringView`, Latin1/UTF-8 views) with minimal copying.
- Locale-sensitive formatting and generic placeholder substitution used widely in UI/logging/i18n code.
- Serialization boundaries (`QDataStream`) and escaping (`toHtmlEscaped`) needed by higher-level Qt modules.

### Risks and edge cases to watch
- `QString::repeated`: `times * d.size` is computed directly; overflow behavior should be audited.
- Regex `lastIndexOf` uses forward global iteration then tracks last pre-endpos match; correct but potentially expensive on large strings.
- Deprecated non-ASCII digit handling in `%` escapes (Qt 7 transition path) can produce warnings and behavior changes across versions.
- `QtPrivate::count(QStringView, QLatin1StringView, ...)` returns `-1` when haystack shorter than needle, unlike other `count` overloads returning `0`; verify if intentional or latent inconsistency.
- `QDataStream` read path carefully validates size/odd-byte corruption; callers must still treat untrusted streams as hostile.
- `fromRawData`/`setRawData` docs emphasize non-owning/non-null-terminated semantics; misuse can cause lifetime bugs.

### Study notes
- Multi-arg algorithm is explicitly documented in-code (steps 1–6) and is worth studying as a performance-oriented parser/remapper design.
- Search strategy is adaptive: simple/hash scan for small inputs, Boyer-Moore/matcher for larger ones.
- Regex count avoids zero-length infinite loops by advancing from capture start with surrogate-aware increment.
- `toStdString()` uses C++23 `resize_and_overwrite` when available, otherwise fallback resize+truncate path.
