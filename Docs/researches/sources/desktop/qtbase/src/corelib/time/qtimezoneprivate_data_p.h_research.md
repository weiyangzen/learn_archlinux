# Research: sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_data_p.h

Source group: `group-014258-8db10807408d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_data_p.h`

**Purpose**
- Internal, generated timezone metadata backing `QTimeZone` localization/mapping logic.
- Bridges IANA IDs, legacy aliases, Windows zone IDs, UTC-offset pseudo-zones, and (when enabled) CLDR metazone history.

**Important symbols / configuration**
- Namespace: `QtTimeZoneCldr`.
- Core structs: `AliasData`, `ZoneData`, `WindowsData`, `UtcData`.
- Locale-only (non-ICU) structs behind `#if QT_CONFIG(timezone_locale) && !QT_CONFIG(icu)`: `TerritoryZone`, `MetaZoneData`, `ZoneMetaHistory`.
- Major constexpr tables:
  - `aliasMappingTable` (legacy/alias IANA -> canonical IANA index mapping)
  - `zoneDataTable` (Windows ID key + territory -> IANA list)
  - `windowsDataTable` (Windows ID key -> canonical IANA + base UTC offset)
  - `utcDataTable` (advertised UTC±HH:mm style zones)
  - `territoryZoneMap`, `metaZoneTable`, `zoneHistoryTable` (non-ICU locale path)
- Backing string blobs: `windowsIdData`, `ianaListData`, `ianaIdData`, `metaIdData`.
- Generated section metadata states CLDR v48, generated on **2025-11-13**.

**Dependencies**
- Qt core types (`QByteArrayView`, `QLatin1StringView`, `QLocale::Territory`, `quint16`, `qint32`).
- Build flags: `QT_REQUIRE_CONFIG(timezone)`, `timezone_locale`, `icu`.
- Data-generation pipeline noted in comments: `cldr2qlocalexml.py`, `qlocalexml2cpp.py` under `qtbase/util/locale_database/`.

**Integration role**
- Used by timezone backends and shared base logic to resolve:
  - alias normalization,
  - Windows↔IANA interop,
  - territory and offset filtering fallback,
  - metazone naming/history (when ICU is absent).

**Risks**
- It is explicitly non-public/private and regenerated: manual edits are fragile and should not be done.
- Large index-based tables are correctness-sensitive; any index drift corrupts mappings silently.
- Static CLDR snapshot can age; behavior depends on regeneration cadence.
- Conditional compilation means behavior differs between ICU and non-ICU builds.

**Study notes**
- Follow call-sites in `qtimezoneprivate_*` for how these indices are queried.
- If mapping anomalies appear, verify generator inputs and regeneration scripts rather than patching table rows manually.
- Pay attention to how `ZoneData::id()` returns space-joined IDs and callers tokenize them.

---

## `sources/desktop/qtbase/src/corelib/time/qtimezoneprivate_icu.cpp`

**Purpose**
- ICU-backed implementation of Qt timezone private backend (`QIcuTimeZonePrivate`), including default zone detection, offsets, transitions, names, and availability queries.

**Important symbols / configuration**
- Key helpers:
  - `ucalDefaultTimeZoneId()` (with `Q_OS_OHOS` special path via `OH_TimeService_GetTimeZone`)
  - `ucalOffsetsAtTime()`
  - `ucalTimeZoneTransition()` (`#if U_ICU_VERSION_MAJOR_NUM >= 50`)
  - `uenumToIdList()`, `ucalDaylightOffset()`
- Core class: `QIcuTimeZonePrivate` methods:
  - constructors, `init()`, `clone()`, destructor
  - offset/name APIs (`offsetFromUtc`, `standardTimeOffset`, `daylightTimeOffset`, `displayName`)
  - transition APIs (`data`, `nextTransition`, `previousTransition`, `hasTransitions`)
  - zone discovery APIs (`availableTimeZoneIds` overloads, `isTimeZoneIdAvailable`, `systemTimeZoneId`)
- ICU version gates:
  - Transition APIs enabled for ICU >= 50.
  - Offset-filter enumeration via `ucal_openTimeZoneIDEnumeration` for ICU >= 49 (or 4.8).
- Defensive workaround: handles ICU 67 bug where “next transition” can incorrectly equal query instant at end-of-time.

**Dependencies**
- Qt: `qtimezoneprivate_p.h`, `qtimezonelocale_p.h`, `QLocale`, `QTimeZonePrivate::Data`.
- ICU C API: `ucal_*`, `UEnumeration`, `UErrorCode`.
- Optional OHOS API under `Q_OS_OHOS`.
- STL: `std::sort`, `std::unique`.

**Integration role**
- One backend plugged into `QTimeZonePrivate` abstraction.
- Delegates localized zone naming to `QtTimeZoneLocale::ucalTimeZoneDisplayName`.
- Normalizes ICU-returned IDs by adding CLDR-canonical aliases (`QTimeZonePrivate::aliasToIana`) and deduping/sorting.

**Risks**
- Frequent `ucal_clone()` per query can be expensive in hot paths.
- ICU maps invalid IDs to GMT; constructor explicitly guards this via `isTimeZoneIdAvailable()`.
- `displayName(OffsetName)` uses current standard offset + fixed DST savings heuristic; comments already note it can be inaccurate for historical periods.
- `hasTransitions()` returns true for ICU>=50 regardless of zone specifics; callers should still handle empty transition results.
- Locale consistency caveat: calendar opened with `QLocale()` locale, but `displayName()` can request another locale.

**Study notes**
- For behavior differences across platforms/ICU versions, inspect macro paths (`Q_OS_OHOS`, `U_ICU_VERSION_*`).
- For naming accuracy and metazone behavior, compare with `qtimezonelocale_p.*`.
- If transition correctness is under review, start at `ucalTimeZoneTransition()` and its end-of-time guard.

