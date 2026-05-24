# Research: sources/desktop/qtbase/src/corelib/time/qdatetime.cpp

Source group: `group-014253-aa89f7eb3fbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/time/qdatetime.cpp`

**Purpose**
- Core implementation of `QDate`, `QTime`, and `QDateTime` behavior: construction, arithmetic, parsing/formatting, timezone conversion, epoch conversion, comparison, streaming, hashing, and platform current-time hooks.
- Implements DST/transition resolution semantics and range/overflow safety checks.

**Important symbols / configuration**
- Parsing helpers: `readInt()`, `rfcDateImpl()`, `fromIsoTimeString()`, `fromOffsetString()`.
- Transition logic: `toTransitionOptions()`, `refreshZonedDateTime()`, `checkValidDateTime()`, `stateAtMillis()`, `QDateTimePrivate::localStateAtMillis()`.
- Date boundary helpers: `QDate::startOfDay()/endOfDay()` plus `toEarliest()/toLatest()` for gap days.
- Storage helpers: `getMSecs()`, `getStatus()`, short-vs-long data handling (`QDateTime::Data`).
- Build flags heavily gate behavior:
  - `QT_CONFIG(datestring)`, `QT_CONFIG(textdate)`, `QT_CONFIG(datetimeparser)`, `QT_CONFIG(timezone)`
  - platform branches: `Q_OS_WIN`, `Q_OS_UNIX`, Darwin includes.
- Deprecation bridges (6.9): `Qt::TimeSpec`-based APIs mapped to `QTimeZone`.

**Dependencies**
- Public APIs: `qdatetime.h`, `qcalendar.h`, `qlocale.h`, `qdatastream.h`.
- Private/internal: `qdatetime_p.h`, `qgregoriancalendar_p.h`, `qlocaltime_p.h`, `qtimezoneprivate_p.h`, `qdatetimeparser_p.h`, numeric/UTF/string iterator helpers.
- OS APIs: Win32 `GetSystemTime`/`GetLocalTime`; POSIX `clock_gettime`.

**Integration role**
- Runtime backbone for QtCore time/date features used by parsing, serialization, logging, UI/date widgets, and any timezone-aware scheduling logic.
- Bridges legacy APIs to newer `QTimeZone`/`TransitionResolution` model while preserving stream compatibility across Qt versions.

**Risks**
- Marked `Qt-Security score: critical` due to parser surface; many text parsers are permissive and must remain strict about malformed inputs.
- Transition handling is complex (gap/fold/whole-day skips); regressions here can silently shift moments.
- Out-of-range fallbacks (“kludge” year remapping for system `time_t` limits) are correctness-sensitive for historical/far-future values.
- Behavioral compatibility constraints (old stream versions, deprecated APIs) increase maintenance complexity.

**Study notes**
- Start with transition-resolution mapping and `refreshZonedDateTime()` to understand validity semantics.
- Track two notions carefully: “local/zone msecs encoding” vs “UTC epoch msecs”.
- Compare arithmetic paths: calendar-style (`addDays/months/years`) vs elapsed-time (`addMSecs/addSecs`).
- Review parser boundaries (`ISO`, `RFC2822`, `TextDate`) and offset parsing rules for ambiguity handling.

---

## FILE: `sources/desktop/qtbase/src/corelib/time/qdatetime.h`

**Purpose**
- Public API contract for `QDate`, `QTime`, `QDateTime`: value semantics, conversions, formatting/parsing, chrono interop, timezone representation, arithmetic, comparison, hashing, and serialization operators.

**Important symbols / configuration**
- `QDate` stores Julian day (`qint64 jd`), with explicit min/max bounds and epoch constants.
- `QTime` stores milliseconds since start of day (`int mds`, `NullTime = -1`).
- `QDateTime` storage abstraction:
  - `ShortData` bit-packed fast path (`status` + `msecs`).
  - `Data` union wrapping short form or `QDateTimePrivate*`.
- Core enums:
  - `QDateTime::TransitionResolution` (gap/fold behavior policy).
  - `QDateTime::YearRange` (representable year bounds).
- API evolution:
  - 6.9 deprecates `Qt::TimeSpec` entry points in favor of `QTimeZone`.
  - 6.7+ adds base-year overloads for parsing ambiguity control.
- Feature gates:
  - `QT_CONFIG(datestring)`, `QT_CONFIG(timezone)`, chrono guards (`__cpp_lib_chrono`), platform exclusions (`Q_OS_INTEGRITY` notes).

**Dependencies**
- Includes `QCalendar`, `QLocale`, `QTimeZone` (forward declared), compare/shared-data infra, chrono.
- Declares stream/debug/hash interfaces consumed by QtCore facilities.

**Integration role**
- Stable ABI/API boundary consumed across Qt and user code; implementation details delegated mainly to `qdatetime.cpp` and `qdatetime_p.h`.
- Encodes compatibility constraints for parsing/serialization and new C++ chrono interop.

**Risks**
- Overload density and conditional compilation can create subtle API-surface differences across builds.
- Short/long internal representation invariants are performance-critical and correctness-sensitive.
- Mixed legacy/new timezone APIs can lead to misuse if callers ignore deprecation guidance.

**Study notes**
- Map high-level methods to internal behavior in `.cpp` (`setTimeZone`, `toMSecsSinceEpoch`, parse overload families).
- Pay attention to default `TransitionResolution::LegacyBehavior` for behavior compatibility.
- Chrono overload constraints (`clock_cast`, concepts) matter for portability/toolchain differences.

---

## FILE: `sources/desktop/qtbase/src/corelib/time/qdatetime_p.h`

**Purpose**
- Private implementation contract for `QDateTimePrivate`: status flags, transition-resolution internals, timezone state modeling, and shared constants used by implementation code.

**Important symbols / configuration**
- `QDateTimePrivate::StatusFlag` bit layout:
  - validity bits (`ValidDate`, `ValidTime`, `ValidDateTime`),
  - spec encoding (`TimeSpecMask`, `TimeSpecShift`),
  - DST markers (`SetToStandardTime`, `SetToDaylightTime`),
  - `ShortData` marker.
- `TransitionOption` flags (`GapUseBefore/After`, `FoldUseBefore/After`, `FlipForReverseDst`) are low-level resolution primitives.
- `ZoneState` carries resolved local/zone milliseconds, UTC offset, DST status, validity.
- Constants namespace `QtPrivate::DateTimeConstants` centralizes seconds/milliseconds/day and epoch Julian day constants.

**Dependencies**
- Private Qt headers (`qglobal_p.h`), public datetime/timezone types, atomic/shared-data machinery.
- Optional timezone backend inclusion under `QT_CONFIG(timezone)`.

**Integration role**
- Internal ABI between `qdatetime.cpp` logic and `QDateTime` storage model.
- Defines the bit-level protocol that short-form storage and status extraction rely on.

**Risks**
- Bitmask/bitfield coupling with `QDateTime::ShortData` is brittle across architecture/endian/compiler changes.
- Any change to `Spec`/status semantics risks stream/backward-compat behavior indirectly.
- Private header is intentionally unstable; external use would be unsafe.

**Study notes**
- Read alongside `qdatetime.cpp` helpers `mergeSpec/extractSpec`, `mergeDaylightStatus`, `getStatus/getMSecs`.
- Treat `TransitionOption` as internal policy atoms that `TransitionResolution` maps onto.
- Constants here are foundational; many overflow/range checks depend on exact values.

