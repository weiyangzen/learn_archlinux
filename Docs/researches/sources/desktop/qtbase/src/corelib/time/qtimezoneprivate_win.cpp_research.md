# Research: sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_win.cpp

Source group: `group-014259-00549ef4c599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_mac.mm`
- **Purpose**: Darwin/macOS `QTimeZonePrivate` backend (`QMacTimeZonePrivate`) built on Foundation `NSTimeZone`.
- **Important symbols/config**: `QMacTimeZonePrivate`, `init()`, `displayName()`, `data()`, `nextTransition()`, `previousTransition()`, `availableTimeZoneIds()`. Uses `QMacAutoReleasePool`, Objective‑C retain/release, and Qt `QTimeZonePrivate::Data`.
- **Dependencies**: `NSTimeZone`, `NSDate`, `NSLocale`; Qt core types (`QString`, `QByteArray`, `QLocale`, `QDateTime`).
- **Integration role**: Selected by platform cascade in `qtimezoneprivate_p.h` when `Q_OS_DARWIN` and no `timezone_tzdb` backend. Supplies system ID, lookup, offsets, DST state, and transitions for public `QTimeZone`.
- **Risks/caveats**:
  - `OffsetName` path is approximate (`standard + 3600`) for DST and marked TODO; can be wrong for non‑1h DST deltas.
  - Transition APIs rely on `nextDaylightSavingTimeTransitionAfterDate`, so behavior for zones with no/limited transition metadata is heuristic.
  - `nextTransition()` calls `[nextDate release]` on an object returned by non-owning APIs; this is suspicious under MRC and worth auditing.
  - ID normalization workaround (`Asia/Kolkata` vs `Asia/Calcutta`) indicates real-world alias mismatch edge cases.
- **Study notes**: Read together with base-class fallback naming logic (`QTimeZonePrivate::displayName`) to understand when localized names come from macOS vs Qt locale synthesis.

### `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_p.h`
- **Purpose**: Internal abstraction contract for timezone backends and shared utilities used by `QTimeZone`.
- **Important symbols/config**:
  - Core type: `QTimeZonePrivate` with `Data` (msec-based transition/offset payload).
  - Virtual API: name/abbr, offsets, DST flags, transitions, system zone ID, zone listing/filtering, serialization.
  - Static utilities: ID validation/mapping (`aliasToIana`, Windows/IANA conversions), offset formatting, prefix matching helpers.
  - Backend selection via compile-time cascade: `QChronoTimeZonePrivate` (`QT_CONFIG(timezone_tzdb)`), else platform-specific (`QMacTimeZonePrivate`, `QAndroidTimeZonePrivate`, `QTzTimeZonePrivate`, `QIcuTimeZonePrivate`, `QWinTimeZonePrivate`).
- **Dependencies**: Qt Core internals (`qlocale_p.h`, `qdatetime_p.h`, `QSharedData`), optional ICU/chrono/JNI/Win32/Foundation headers based on macros.
- **Integration role**: Defines stable internal interface so `qtimezone.cpp` can construct a backend and all platform files can plug into one shared behavior surface.
- **Risks/caveats**:
  - Heavy macro-conditioned surface means behavior differences across builds/platforms are significant.
  - Internal header warning applies: no ABI/API stability guarantee; downstream internal users must track Qt version changes.
- **Study notes**: Start here to map which virtuals each backend must implement; then read one backend file to see concrete semantics and edge handling.

### `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_tz.cpp`
- **Purpose**: Unix tzfile (`TZif`) backend implementation (`QTzTimeZonePrivate`), including parser, cache, POSIX rule handling, and system-zone discovery.
- **Important symbols/config**:
  - Parsing pipeline: `parseTzHeader`, `parseTzTransitions`, `parseTzTypes`, `parseTzAbbreviations`, `parseTzPosixRule`.
  - POSIX support: `PosixZone`, `validatePosixRule()`, `calculatePosixTransitions()`.
  - Cache: `QTzTimeZoneCache` (`QCache` + `QMutex`) producing `QTzTimeZoneCacheEntry`.
  - Zone inventory: `loadTzTimeZones()` + global `tzZones`.
  - System ID logic: `ZoneNameReader`, `staticSystemTimeZoneId()` using `$TZ`, `/etc/localtime`, `/etc/TZ`, `/etc/timezone`.
- **Dependencies**: Qt I/O and containers (`QFile`, `QDirListing`, `QDataStream`, `QMap`, `QHash`, `QCache`), POSIX APIs (`stat`, `sysconf`, symlink behavior), CLDR territory mapping.
- **Integration role**: Primary non-ICU Unix backend when tzdb files are available; supplies historical transitions plus post-last-transition extrapolation from embedded POSIX rule.
- **Risks/caveats**:
  - Marked `Qt-Security score:critical reason:data-parser`; untrusted/corrupt tzfiles need strict bounds/status checks (present, but parser complexity is high).
  - `openZoneInfo()` legacy-path fallback appears to set `zoneShare + name` even in `/usr/lib/zoneinfo` branch; likely typo/bug, may miss legacy location.
  - Abbreviation extraction indexes into raw NUL-separated buffer (`input.at(i)`) and assumes valid indices from file; safety depends on earlier integrity guarantees.
  - Timezone source precedence (`TZDIR`, `$TZ`, filesystem files) can cause environment-dependent behavior differences.
- **Study notes**: Track three phases: source discovery (`tzZones`), per-zone cache parsing (`findEntry`), and runtime queries (`data/nextTransition/previousTransition`) including POSIX fallback after last concrete transition.

### `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_win.cpp`
- **Purpose**: Windows backend (`QWinTimeZonePrivate`) reading registry timezone metadata/rules and mapping Windows IDs to IANA IDs.
- **Important symbols/config**:
  - Registry paths: `tzRegPath`, `currTzRegPath`; structures `REG_TZI_FORMAT`, `QWinTransitionRule`.
  - Rule ingestion: `readRegistryRule()`, `getRegistryTzi()`, dynamic DST iteration (`Dynamic DST` keys).
  - Transition modeling helpers: `TransitionTimePair`, `calculateTransitionForYear()`, `ruleIndexForYear()`, fake-DST detection.
  - System-zone mapping: `windowsSystemZoneId()`, `systemTimeZoneId()` with territory-aware Windows→IANA conversion.
- **Dependencies**: Win32 APIs (`Reg*`, `GetTimeZoneInformation`, `GetUserGeoID`, `GetGeoInfo`), Qt registry wrapper (`QWinRegistryKey`), Qt locale/date-time internals.
- **Integration role**: Windows-specific provider for offsets, names, transitions, and available IDs when Unix/ICU/mac backends are not selected.
- **Risks/caveats**:
  - Windows data model can encode “fake DST” transitions for standard-offset changes; code has substantial heuristics to correct this, but edge-case risk remains.
  - Historical fidelity before `FIRST_DST_YEAR` (1900) is intentionally constrained to avoid implausible registry extrapolation.
  - Behavior depends on registry quality/version; older systems may lack dynamic history and degrade to coarse rules.
- **Study notes**: Focus on `TransitionTimePair` and `ruleToData()` to understand how raw Windows bias/rules become Qt’s `standardTimeOffset/daylightTimeOffset` semantics.

