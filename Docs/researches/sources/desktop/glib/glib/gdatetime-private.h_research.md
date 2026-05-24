# Research: sources/desktop/glib/glib/gdatetime-private.h

Source group: `group-009832-c876db093f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gdate.c`

**Purpose**
- Implements `GDate`: a compact, mutable, day-only Gregorian date type with dual internal representations (DMY and Julian day count).
- Provides parsing, validation, arithmetic, comparison, week computations, and locale-aware formatting.

**Important symbols/configuration**
- Core state conversion: `g_date_update_julian()`, `g_date_update_dmy()`.
- Validation gates: `g_date_valid_*()` family; nearly all operations require valid dates.
- Calendar tables: `days_in_months`, `days_in_year`.
- Parsing globals guarded by `G_LOCK_DEFINE_STATIC (g_date_global)`: locale month-name caches, `dmy_order`, two-digit year policy (`twodigit_start_year=1930`).
- Locale/parser behavior driven by `setlocale(LC_TIME, NULL)` and `g_date_strftime()` sampling (`%x`, `%b`, `%B`, `%Ob`, `%OB`).
- Platform split: Win32 custom `win32_strftime_helper()`; POSIX path via `strftime()` plus encoding conversion.

**Dependencies**
- GLib core utilities (`gmem`, `gstrfuncs`, `gunicode`, `gconvert`, threading/locks, assertions).
- C runtime time/locale APIs (`time.h`, `localtime[_r]`, `strftime`, `setlocale`).
- Win32 APIs for locale date formatting (`GetDateFormatW`, `GetLocaleInfoW`, etc.).

**Integration role**
- Legacy/low-overhead date API in GLib; interoperates with `struct tm`, locale formatting, and user-input date parsing.
- Coexists with newer `GDateTime` for precise timestamps.

**Risks**
- `g_date_valid()` only checks representation flags (`julian || dmy`), so corrupted fields can still pass if callers bypass API.
- Locale-sensitive parse heuristics are intentionally non-strict and can vary across systems/locales.
- Global parser cache keyed by current locale; frequent locale changes can churn state.
- `g_date_set_time()`/`g_date_set_time_val()` use deprecated/Y2038-unsafe types.
- `g_date_set_parse()` rejects non-UTF-8 and very long strings (>200 bytes), which may surprise callers.

**Study notes**
- Understand lazy validity model: DMY and Julian are independently cached and recomputed on demand.
- Compare week APIs: locale-like week start (`g_date_get_week_of_year`) vs ISO-8601 (`g_date_get_iso8601_week_of_year`).
- Formatting path is UTF-8-centric even when platform locale encoding differs.

---

## `sources/desktop/glib/glib/gdate.h`

**Purpose**
- Public API contract for `GDate`, including type layout, constructors, mutators, queries, arithmetic, and formatting.

**Important symbols/configuration**
- `struct _GDate` bitfield layout (32-bit julian days + flags + DMY fields).
- Enums: `GDateDMY`, `GDateWeekday`, `GDateMonth`; invalid sentinels (`G_DATE_BAD_*`).
- Availability/deprecation macros (`GLIB_AVAILABLE_IN_*`, deprecations for legacy names/types).
- Newer locale-flexible week APIs (`g_date_get_week_of_year()`, `g_date_get_weeks_in_year()`, since 2.86).

**Dependencies**
- `time.h`, GLib core types/quark headers, `GTimeVal` via GLib types.

**Integration role**
- Stable ABI/API surface consumed by applications and by `gdate.c` implementation.
- Keeps old compatibility macros (`g_date_weekday`, etc.) while steering to modern names.

**Risks**
- Public struct is exposed: direct field mutation is possible and dangerous despite warnings.
- Deprecated `GTime`/`GTimeVal` APIs still present for compatibility, increasing migration burden.

**Study notes**
- Treat this header as semantic source of truth for range expectations and mutability behavior.
- Cross-check “since” markers to map portability across GLib versions.

---

## `sources/desktop/glib/glib/gdatetime-private.c`

**Purpose**
- Internal parsing/utilities for locale `ERA` metadata (alternate calendar era segments) used by `GDateTime` formatting.

**Important symbols/configuration**
- `GEraDate` ordering helper: `_g_era_date_compare()` supports finite dates and ±infinity sentinels.
- Parser pipeline: `parse_era_date()` and `_g_era_description_parse()` parse `nl_langinfo(ERA)` grammar into `GEraDescriptionSegment`.
- Manual refcount helpers: `_g_era_description_segment_ref/unref()`.

**Dependencies**
- GLib containers/memory/refcount utilities (`GPtrArray`, `g_atomic_ref_count_*`, string helpers).
- Input format assumptions from libc `nl_langinfo(3)` ERA strings.

**Integration role**
- Backend for era-aware `%E*` format handling in `gdatetime.c`.

**Risks**
- Strict parser: any malformed segment invalidates entire description (`NULL` return).
- `year` parsing bounded by `G_MAXINT`; very large era years rejected.
- Assumes delimiters/field ordering precisely; locale/libc quirks can break parsing.

**Study notes**
- Direction handling combines explicit `+/-` and start/end ordering into `direction_multiplier`, which is key to `%Ey` calculations.

---

## `sources/desktop/glib/glib/gdatetime-private.h`

**Purpose**
- Internal declarations for era parsing/representation used only inside GLib datetime formatting code.

**Important symbols/configuration**
- `GEraDate` tagged union-style struct with `SET`, `PLUS_INFINITY`, `MINUS_INFINITY`.
- `GEraDescriptionSegment` fields: offset, inclusive start/end, era name/format, computed `direction_multiplier`, refcount.

**Dependencies**
- GLib core (`glib.h`) for types and containers.

**Integration role**
- Shared private contract between `gdatetime-private.c` (parser) and `gdatetime.c` (formatter/lookup).

**Risks**
- Internal-only ABI: changes can ripple within GLib internals; not for external consumers.

**Study notes**
- Review alongside `%E` handling in formatter to understand how era names and year offsets are rendered.

---

## `sources/desktop/glib/glib/gdatetime.c`

**Purpose**
- Full implementation of immutable, timezone-aware `GDateTime` with microsecond precision, parsing, arithmetic, comparison, and formatting.

**Important symbols/configuration**
- Core representation: `days` (1..`MIN_DAYS`/`MAX_DAYS` mapped to years 0001..9999), `usec` in day, `GTimeZone *tz`, zone `interval`.
- Conversion macros/constants: Unix epoch transforms, microsecond/day constants, Gregorian cycle constants.
- Constructors from “now”, unix seconds/usecs, deprecated `GTimeVal`, ISO-8601 parser.
- Arithmetic split:
  - Instant-based (`g_date_time_add()`, hours/min/sec) for absolute elapsed time.
  - Calendar-based (`add_days/months/years/full`) with DST/date adjustment via `g_time_zone_adjust_time()`.
- Formatting engine:
  - UTF-8 output always.
  - Locale-dependent names/formats via `nl_langinfo()` when available, fallbacks otherwise.
  - Supports GNU/Python-like extensions (`%f`, `%:z`, `%::z`, `%:::z`, case/pad modifiers).
  - Era-aware `%E*` (since 2.80) via cached parsed ERA description.

**Dependencies**
- Heavy dependence on `GTimeZone` APIs, GLib conversion/locale helpers, thread primitives, string utilities.
- Optional libc features via `HAVE_LANGINFO_*` compile-time flags.

**Integration role**
- Primary modern date-time API in GLib; supersedes `GDate`/`GTimeVal` for precise and Y2038-safe time handling.

**Risks**
- DST ambiguity/nonexistent local times are auto-adjusted; callers may get normalized values different from inputs.
- Calendar arithmetic and duration arithmetic intentionally differ (e.g., +1 day vs +24 hours).
- Locale and era behavior is libc/platform dependent; includes workaround paths for glibc ERA quirks.
- Range limits (year 1..9999) can yield `NULL` for conversions near boundaries.
- ISO8601 parser is selective (requires date-time separator, restricted timezone/date forms).

**Study notes**
- Track three conceptual layers: calendar day math, instant math, timezone interval resolution.
- Pay attention to encoding flow in formatting (`locale` encoding ↔ UTF-8).
- Era support path: `date_time_lookup_era()` cache invalidated when `LC_TIME` changes.

---

## `sources/desktop/glib/glib/gdatetime.h`

**Purpose**
- Public API for immutable `GDateTime` and `GTimeSpan`.

**Important symbols/configuration**
- Time span constants (`G_TIME_SPAN_*`) in microseconds.
- Constructor families: now/local/utc, unix seconds/usecs, ISO8601.
- Rich arithmetic (`add_*`, `add_full`), comparisons/hashing/equality, field accessors, timezone conversion, formatting.
- Deprecation path from `GTimeVal` conversion APIs to unix-based APIs.
- Availability annotations indicate API evolution (e.g., usec APIs and ISO formatting additions).

**Dependencies**
- `gtimezone.h` and GLib core annotations/types.

**Integration role**
- Stable interface used by applications; implemented by `gdatetime.c`.

**Risks**
- API returns nullable for many operations; misuse without `NULL` checks can crash.
- Users may misinterpret calendar vs elapsed-time add operations.

**Study notes**
- For correctness-sensitive code, choose API by intent: civil calendar transformations vs exact duration shifts.

---

## `sources/desktop/glib/glib/gdir.c`

**Purpose**
- Cross-platform directory iteration wrapper over POSIX `DIR*` / Windows `_WDIR`.

**Important symbols/configuration**
- `GDir` now has atomic refcount (since newer GLib), plus platform directory handle.
- Entry points: `g_dir_open_with_errno()` (private, errno-preserving), `g_dir_open()` (GError wrapper), `g_dir_read_name()`, `g_dir_rewind()`, `g_dir_close()`, `g_dir_ref/unref()`.
- Skips `"."` and `".."` entries consistently.
- Windows path/name conversion UTF-8 ⇄ UTF-16.

**Dependencies**
- POSIX dirent APIs or bundled/MSVC dirent compatibility.
- GLib filename conversion/error mapping utilities.

**Integration role**
- Low-level filesystem traversal primitive used across GLib-dependent components needing portable directory reads.

**Risks**
- `g_dir_read_name()` returns internal storage; pointer invalid after subsequent reads/close.
- On Unix, `NULL` from `readdir()` can mean EOF or error; caller must inspect `errno` for disambiguation.
- After `g_dir_close()`, only ref/unref is valid; other method calls are misuse.

**Study notes**
- Distinguish lifecycle semantics: close handle immediately vs object memory freed when refcount hits zero.

---

## `sources/desktop/glib/glib/gdir.h`

**Purpose**
- Public declarations for `GDir` directory iteration API.

**Important symbols/configuration**
- Opaque `GDir` type.
- Public methods: open/read/rewind/close plus ref/unref (since 2.80).
- Inclusion guards enforce inclusion via `<glib.h>`.

**Dependencies**
- `gerror.h`; `dirent.h` under `G_OS_UNIX`.

**Integration role**
- Minimal ABI surface for portable directory reads, with implementation in `gdir.c`.

**Risks**
- API intentionally omits sorting/filtering and does not expose error state on read directly; users must handle platform-specific EOF/error distinctions.

**Study notes**
- Pair with `gdir.c` docs for transfer ownership semantics and post-close behavior.

