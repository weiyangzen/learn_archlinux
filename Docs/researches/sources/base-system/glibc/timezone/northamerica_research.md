# Research: sources/base-system/glibc/timezone/northamerica

Source group: `group-003275-95f391ea6f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/timezone/europe`

- **Purpose**: Canonical tz source for Europe-region zones (plus related aliases), including historical legal transitions and DST rules.
- **Important symbols/config**:
  - `Rule`, `Zone`, `Link` records in `zic` source format.
  - Shared rule sets: `GB-Eire`, `EU`, `W-Eur`, `C-Eur`, `E-Eur`, `Russia`, plus country-specific sets (`France`, `Italy`, `Turkey`, etc.).
  - Time suffix semantics in `AT` fields (`s`, `u`, wall/default) and `SAVE` values (`0`, `1:00`, `2:00`).
  - Compatibility zones: `WET`, `CET`, `MET`, `EET`.
- **Dependencies**:
  - Parsed by `zic`; references rule names defined in-file.
  - Cross-file dependencies via comments/links (e.g., `Asia/*` handled in `asia` file).
- **Integration role**:
  - Produces zoneinfo binaries for Europe and many aliases (`Europe/London`, `Europe/Paris`, etc.).
  - Encodes both current behavior and pre-1970 historical transitions.
- **Risks**:
  - Heavy reliance on historical secondary sources and contributor notes; some entries are explicitly “guesses”.
  - Very high maintenance complexity; subtle errors in `AT` suffixes or transition dates can silently break conversions.
  - Snapshot is old (contains 2009-era context), so modern legal changes are likely missing.
- **Study notes**:
  - Read as layered policy: shared regional rules (`EU` etc.) + country overrides + per-zone overrides.
  - Focus first on `Rule` grammar and reuse patterns, then inspect high-churn zones (UK/Ireland, Russia, Turkey, Baltics).

## `sources/base-system/glibc/timezone/factory`

- **Purpose**: Fallback placeholder zone for systems without configured local timezone.
- **Important symbols/config**:
  - Single `Zone Factory 0 - "Local time zone must be set--see zic manual page"`.
- **Dependencies**:
  - `zic` support for literal quoted format strings in zone abbreviation slot.
- **Integration role**:
  - Builds a sentinel zone entry rather than a real civil timezone.
- **Risks**:
  - If accidentally deployed as system default, users get diagnostic text instead of meaningful timezone name.
- **Study notes**:
  - Useful for install-time validation and debugging timezone misconfiguration.

## `sources/base-system/glibc/timezone/iso3166.tab`

- **Purpose**: Mapping table of ISO 3166-1 alpha-2 country codes to English country names for timezone metadata workflows.
- **Important symbols/config**:
  - Tab-separated two-column format: `CC<TAB>Country Name`.
  - Comments define sort and source expectations.
- **Dependencies**:
  - Typically consumed alongside zone-country mapping files (e.g., `zone.tab`) by tooling/UI.
- **Integration role**:
  - Provides canonical country labels for timezone selectors and data validation.
- **Risks**:
  - Political/standard churn (country names/codes) can stale quickly.
  - Includes now-obsolete entries in this snapshot (e.g., `AN`).
- **Study notes**:
  - Treat as metadata reference, not timezone-rule data.

## `sources/base-system/glibc/timezone/leapseconds`

- **Purpose**: Leap-second table used to build leap-aware timezone data.
- **Important symbols/config**:
  - `Leap YEAR MON DAY HH:MM:SS +/- R|S`.
  - All listed entries are positive leap seconds, stationary (`S`).
  - Includes embedded IERS Bulletin C narrative (through 2009-01 statement).
- **Dependencies**:
  - Consumed by `zic` when generating right/ leap-second-aware zone files.
- **Integration role**:
  - Enables UTC-vs-TAI precise handling where leap seconds are required.
- **Risks**:
  - Highly time-sensitive dataset; this file ends at 2008-12 and is outdated for later bulletins.
  - If stale, leap-aware outputs drift from official UTC/TAI relation.
- **Study notes**:
  - Distinguish from normal “posix” zones (which ignore leap seconds in many deployments).

## `sources/base-system/glibc/timezone/northamerica`

- **Purpose**: tz source for North America, Central America, and Caribbean (US/Canada/Mexico + territories), with extensive historical/legal commentary.
- **Important symbols/config**:
  - Core reusable rules: `US`, `Canada`, plus many local rule sets (`NYC`, `Chicago`, `Toronto`, `Cuba`, `Mexico`, etc.).
  - Extensive per-region `Zone` histories and `Link` aliases.
  - Encodes many local exceptions (Indiana counties, Nunavut changes, Sonora no-DST periods, etc.).
- **Dependencies**:
  - Parsed by `zic`; cross-reference to `europe` for Greenland.
  - Uses shared rule-name reuse heavily across many zones.
- **Integration role**:
  - Primary source for Americas zoneinfo binaries used by libc time conversion APIs.
- **Risks**:
  - Extremely high complexity and locality-specific divergence; regression risk is high when editing.
  - Contains assumptions and “for now” guesses where official data was incomplete.
  - Snapshot predates many modern policy changes.
- **Study notes**:
  - Start with `US`/`Canada`/`Mexico` top-level rules, then drill into outlier zones.
  - County-level Indiana and Arctic/Nunavut sections are major edge-case hotspots.

## `sources/base-system/glibc/timezone/pacificnew`

- **Purpose**: Dormant experimental file for hypothetical “Pacific Presidential Election Time.”
- **Important symbols/config**:
  - Proposed `Twilite` rules are commented out.
  - Active content is only: `Link America/Los_Angeles US/Pacific-New`.
- **Dependencies**:
  - Depends on `America/Los_Angeles` existing in compiled dataset.
- **Integration role**:
  - Provides backward/alternate name alias (`US/Pacific-New`) without enabling experimental rules.
- **Risks**:
  - Mostly historical curiosity; risk is confusion if interpreted as active policy logic.
- **Study notes**:
  - Treat as alias-compatibility artifact, not a live rule definition file.

