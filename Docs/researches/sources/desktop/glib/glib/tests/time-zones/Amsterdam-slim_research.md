# Research: sources/desktop/glib/glib/tests/time-zones/Amsterdam-slim

Source group: `group-009895-8e8fbc201837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/time-zones/Amsterdam-fat`
- **Purpose:** Binary TZif fixture for `Europe/Amsterdam` in “fat” layout, used to test GLib timezone parsing against a fully populated tzfile (legacy + extended sections).
- **Important symbols/config:** `TZif2` header appears twice (v1 compatibility block + v2 block), zone abbreviations include `LMT`, `NST`, `AMT`, `+0020`, `+0120`, `CET`, `CEST`, and trailing POSIX rule string `CET-1CEST,M3.5.0,M10.5.0/3`.
- **Dependencies:** Consumed by tzfile readers in GLib test code; format depends on IANA tzfile spec and `zic` output behavior for fat files.
- **Integration role:** Validates handling of large transition tables, historical offsets, multiple local-time type records, and POSIX tail fallback in one artifact.
- **Risks:** Binary fixture is opaque in review/diff; if tzdata semantics evolve, test expectations may silently diverge; fat/specific record counts can create brittle assertions.
- **Study notes:** Good reference sample for verifying parser behavior across pre-standard-time history and modern DST rules in one file.

### `sources/desktop/glib/glib/tests/time-zones/Amsterdam-slim`
- **Purpose:** Binary TZif fixture for `Europe/Amsterdam` in “slim” layout, likely paired with `Amsterdam-fat` to ensure GLib behaves correctly with compact tzfiles.
- **Important symbols/config:** `TZif2` header, reduced table sizes vs fat variant, abbreviations still include historical and modern labels, same POSIX tail `CET-1CEST,M3.5.0,M10.5.0/3`.
- **Dependencies:** Same parser path as fat file, but relies on support for slim encoding choices from modern `zic` builds.
- **Integration role:** Exercises compact-transition interpretation and reliance on POSIX future-rule expansion rather than exhaustive future transitions.
- **Risks:** Tests may assume transition-count parity with fat files (incorrect for slim); slim handling bugs can hide if only modern timestamps are tested.
- **Study notes:** Compare this file directly with `Amsterdam-fat` when debugging discrepancies in transition enumeration or boundary-time lookups.

### `sources/desktop/glib/glib/tests/time-zones/Zurich`
- **Purpose:** Binary TZif fixture for `Europe/Zurich`, covering historical Swiss offsets and modern CET/CEST DST behavior.
- **Important symbols/config:** `TZif2` structure with multiple transition/type records; abbreviations include `LMT`, `BMT`, `CEST`, `CET`; POSIX tail is `CET-1CEST,M3.5.0,M10.5.0/3`.
- **Dependencies:** GLib tzfile reader + IANA tzfile conventions; historical entries reflect tzdb historical data choices.
- **Integration role:** Adds non-Amsterdam European historical path coverage (notably `BMT`/older offsets), improving confidence that parsing isn’t overfit to one zone history.
- **Risks:** Historical abbreviation interpretation can differ across tooling; binary fixture updates can break golden tests due to record-order/count changes rather than real logic regressions.
- **Study notes:** Useful for validating that parser handles both historical-local-mean-time records and modern DST transitions in a single zone file.

