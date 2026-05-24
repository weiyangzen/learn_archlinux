# Research: sources/desktop/glib/glib/gunicodeprivate.h

Source group: `group-009849-b2be1caffa8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/gunicode.h`
- **Purpose:** Public Unicode API surface for GLib: code point types, Unicode enums, UTF-8/UTF-16/UCS-4 conversion, normalization, collation, classification, and case utilities.
- **Important symbols/config:**
  - Core types: `gunichar` (`guint32`), `gunichar2` (`guint16`).
  - Major enums: `GUnicodeType`, `GUnicodeBreakType`, `GUnicodeScript`, `GNormalizeMode`.
  - API visibility/versioning via `GLIB_AVAILABLE_IN_*`, `GLIB_DEPRECATED_*`, enumerator availability macros.
  - Fast UTF-8 step macro: `g_utf8_next_char(p)` using `g_utf8_skip`.
  - Decomposition bound constant: `G_UNICHAR_MAX_DECOMPOSITION_LENGTH` (18, documented from Unicode 6.1).
- **Dependencies:** `gtypes.h`, `gerror.h`, GLib ABI/version macros, and downstream implementation units (`guniprop.c`, `gunidecomp.c`, `gunicollate.c`).
- **Integration role:** Contract layer consumed by apps and by internal GLib code; defines stable ABI names and semantics while allowing implementation variation per platform.
- **Risks/constraints:**
  - Several APIs assume valid UTF-8 unless validated first.
  - Locale-sensitive behavior (`g_utf8_collate*`, case functions) can vary by runtime locale.
  - Enum growth is expected over Unicode updates; callers must handle unknown/future values.
  - Fixed decomposition max reflects a specific Unicode-era guarantee; future Unicode evolution needs monitoring.
- **Study notes:** This header is the map for the entire Unicode subsystem; implementation lookup should follow function families (`unichar_*`, `utf8_*`, normalization/collation).

### `sources/desktop/glib/glib/gunicodeprivate.h`
- **Purpose:** Internal-only declarations for Unicode internals not exported as stable public API.
- **Important symbols/config:**
  - `_g_utf8_normalize_wc()` returns normalized UCS-4 buffer.
  - `g_utf8_to_utf16_make_valid()` and `_backtrack()` helpers for robust UTF-8→UTF-16 handling.
- **Dependencies:** Internal include path (`gtypes.h`, `gunicode.h`), consumed by collation/property/normalization implementations.
- **Integration role:** Bridges public entry points to shared internal normalization/conversion logic.
- **Risks/constraints:**
  - Private API contract: changes can ripple internally if not synchronized.
  - Correctness depends on strict UTF-8 boundary handling and buffer sizing by callers.
- **Study notes:** Use this header to trace shared helpers reused across `gunicollate.c` and normalization code paths.

### `sources/desktop/glib/glib/gunicollate.c`
- **Purpose:** Locale-aware string collation and collation key generation for UTF-8 text, including filename-special ordering.
- **Important symbols/config:**
  - Platform paths:
    - `HAVE_CARBON`: macOS Carbon collation (`UCCompareTextDefault`, `UCGetCollationKey`).
    - `HAVE_WCHAR_H && GUNICHAR_EQUALS_WCHAR_T`: normalize to UCS-4 and use `wcscoll/wcsxfrm`.
    - Fallback: normalize + `strcoll/strxfrm` with optional charset conversion (`g_convert`).
  - `_MSC_VER` workaround wraps `strxfrm`.
  - Filename collation uses `COLLATION_SENTINEL "\1\1\1"` plus special handling for `.` and digit runs.
- **Dependencies:** `gunicode.h`, `gunicodeprivate.h`, `gconvert.h`, `gcharset.h`, `gstring.h`, libc locale/collation APIs, optional Carbon frameworks.
- **Integration role:** Implements `g_utf8_collate`, `g_utf8_collate_key`, `g_utf8_collate_key_for_filename` declared in `gunicode.h`; used by sorting/UI/file listing layers.
- **Risks/constraints:**
  - Locale and backend dependent; results can differ across OS/libc/configuration.
  - Documentation notes undefined behavior when strings are from different collation sequences/scripts.
  - Fallback key prefixes (`'A'`/`'B'`) encode conversion success path; consumers must treat keys as opaque bytes.
  - Static Carbon collator initialization has global mutable state.
- **Study notes:** Key design intent is “compare keys with `strcmp` equals collation ordering”; filename variant intentionally deviates for human-friendly dot/number ordering.

### `sources/desktop/glib/glib/gunicomp.h`
- **Purpose:** Data tables and indices for canonical composition lookups used by normalization/composition routines.
- **Important symbols/config:**
  - Index boundaries: `COMPOSE_FIRST_START`, `COMPOSE_SECOND_START`, `COMPOSE_EITHER_START`, etc.
  - Large lookup structures: `compose_data`, `compose_table`, `compose_first_single`, `compose_second_single`, `compose_array`, `compose_either_array`.
  - Uses `G_UNICODE_MAX_TABLE_INDEX` sentinel pattern to distinguish direct value vs table index mapping.
- **Dependencies:** Consumed by `gunidecomp.c` (`combine()`/`g_unichar_compose()` path); depends on Unicode table constants defined elsewhere.
- **Integration role:** Pure data backend for fast composition without runtime parsing of Unicode data files.
- **Risks/constraints:**
  - High maintenance burden if Unicode composition data updates; correctness depends entirely on table integrity.
  - Large static tables impact binary/data size and are hard to audit manually.
  - No logic here; failures manifest indirectly in normalization/case/collation behavior.
- **Study notes:** Treat as generated/curated lookup assets; practical debugging should focus on how `COMPOSE_INDEX` selects into these tables in `gunidecomp.c`.

### `sources/desktop/glib/glib/gunidecomp.c`
- **Purpose:** Core normalization/decomposition/composition implementation, including canonical ordering and Hangul algorithmic rules.
- **Important symbols/config:**
  - Combining class macros: `CC_PART1/CC_PART2/COMBINING_CLASS`.
  - Hangul constants/algorithms (`SBase`, `LBase`, `VBase`, `TBase`, `decompose_hangul`, `combine_hangul`).
  - Table search helpers: `find_decomposition()` over `decomp_table` and expansion string tables.
  - Public APIs implemented: `g_unichar_combining_class`, `g_unicode_canonical_ordering`, `g_unichar_decompose`, `g_unichar_compose`, `g_unichar_fully_decompose`, `g_utf8_normalize`.
  - Internal engine: `_g_utf8_normalize_wc()` (two-pass length + fill, optional compose).
- **Dependencies:** `gunidecomp.h`, `gunicomp.h`, `gunicodeprivate.h`, decomposition/combining tables, UTF-8 helpers from `gunicode.h`, GLib memory/assert utilities.
- **Integration role:** Central Unicode normalization backend used directly by public normalize/decompose/compose APIs and indirectly by collation/casefold behavior.
- **Risks/constraints:**
  - Invalid/truncated UTF-8 returns `NULL` in normalization path; callers must handle nullable results.
  - Canonical ordering uses swap/percolation strategy; potentially expensive on long combining sequences.
  - Correctness sensitive to table completeness and ordering assumptions in binary searches.
- **Study notes:** Normalization flow is: UTF-8 decode → decomposition (incl. Hangul) → canonical reorder per segment → optional recomposition; this is the key execution path to understand first.

### `sources/desktop/glib/glib/guniprop.c`
- **Purpose:** Unicode character property queries, case conversion/casefolding, width checks, mirroring, and script mapping.
- **Important symbols/config:**
  - Property lookup macros over compressed tables: `TYPE`, `ATTTABLE`, `IS*` helpers.
  - Classification APIs (`g_unichar_is*` family), numeric extraction (`digit_value`, `xdigit_value`), type query.
  - Width logic: `g_unichar_iswide`, `g_unichar_iswide_cjk`, with interval bsearch and fallback “default wide blocks” for unassigned CJK ranges.
  - Locale-sensitive case transforms: `g_utf8_strup`, `g_utf8_strdown` using `get_locale_type()` (`NORMAL`, `TURKIC`, `LITHUANIAN`) and special-casing logic.
  - Casefolding via `casefold_table`.
  - Mirroring via `GLIB_GET_MIRRORING`.
  - Script lookup and ISO15924 conversion tables (`iso15924_tags`, `g_unicode_script_to_iso15924`, `...from_iso15924`).
- **Dependencies:** `gunichartables.h`, `gmirroringtable.h`, `gscripttable.h`, `gunicodeprivate.h`, locale APIs (`setlocale` / Win32 locale wrapper), GLib string/memory utilities.
- **Integration role:** Implements most per-character semantics exposed by `gunicode.h`; foundational for tokenization/display/layout/sorting behavior throughout GLib consumers.
- **Risks/constraints:**
  - Behavior can vary with current locale for case mapping, especially Turkic/Lithuanian edge cases.
  - Some algorithms intentionally simplify context rules (not full linguistic tailoring).
  - Width and script behavior depends on static tables and Unicode-version alignment.
  - Script ISO tags must stay synchronized with `GUnicodeScript` enum order.
- **Study notes:** For debugging text anomalies, first determine whether issue is table-driven (`TYPE/ATTTABLE`) or locale-conditional (upper/lower functions); that split explains most surprising outputs.

