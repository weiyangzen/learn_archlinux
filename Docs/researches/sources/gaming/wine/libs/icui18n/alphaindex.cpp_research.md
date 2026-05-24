# Research: sources/gaming/wine/libs/icui18n/alphaindex.cpp

Source group: `group-020098-86ec9fb2a499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/LICENSE`
- **Purpose:** Defines Unicode/ICU licensing terms and bundled third-party license notices for this library subtree.
- **Important symbols/config:** Legal obligations include preserving copyright/permission notices in copies/docs; software is provided “as is”; includes ICU legacy license and Google `double-conversion` BSD-style terms.
- **Dependencies:** Legal dependency document for redistribution/compliance pipelines.
- **Integration role:** Governs how Wine’s vendored ICU i18n sources can be copied, modified, and distributed.
- **Risks:** Compliance risk if notices are stripped from source/binaries/documentation; endorsement clauses prohibit using author names in promotion.
- **Study notes:** Track this file when updating ICU snapshots, especially if third-party subcomponents change.

### `sources/gaming/wine/libs/icui18n/Makefile.in`
- **Purpose:** Static library build manifest for `libicui18n.a`.
- **Important symbols/config:**  
  - `STATICLIB = libicui18n.a`  
  - `EXTRADEFS = -DU_DISABLE_RENAMING=1 -DU_STATIC_IMPLEMENTATION -DU_I18N_IMPLEMENTATION -DU_ATTRIBUTE_DEPRECATED=`  
  - Large `SOURCES` list (collation, transliteration, calendars, time zones, number/date formatting, regex, spoofing, units, etc.).
- **Dependencies:** Pulls many ICU i18n `.cpp` translation units plus `$(ICUCOMMON_PE_CFLAGS)` includes from ICU common layer.
- **Integration role:** Central compilation contract; determines what i18n capabilities end up in Wine’s bundled static ICU lib.
- **Risks:** Source list drift vs upstream ICU can cause missing features/link errors; macro switches may alter ABI/behavior (`U_DISABLE_RENAMING`, static implementation).
- **Study notes:** Use as feature inventory and to map subsystems to translation units quickly.

### `sources/gaming/wine/libs/icui18n/alphaindex.cpp`
- **Purpose:** Implements ICU `AlphabeticIndex` bucketization of records by locale-sensitive collation boundaries.
- **Important symbols/config:**  
  - `BucketList`, `ImmutableIndex`, `AlphabeticIndex::Bucket/Record` lifecycle and iteration.  
  - `initLabels()`, `createBucketList()`, `initBuckets()` are core pipeline stages.  
  - Chinese-special handling via `BASE = U+FDD0`; script boundaries via `firstStringsInScript()`.  
  - Uses primary-strength collator clone (`collatorPrimaryOnly_`) for bucket assignment.
- **Dependencies:** `RuleBasedCollator`, `Normalizer2`, `UnicodeSet`, `ULocaleData`, `UVector/UVector64`, ICU memory/error APIs.
- **Integration role:** Provides index labels and bucketed entries for UI-style alphabetic grouping across scripts/locales.
- **Risks:** Complex ownership across raw pointers/vectors; subtle correctness in invisible bucket redirects, script inflow/overflow, and contraction handling; `operator==/!=` currently hardcoded `false` (non-semantic comparison behavior).
- **Study notes:** Read `createBucketList()` first; then `initLabels()` and `addChineseIndexCharacters()` to understand label generation and locale/script-specific behavior.

### `sources/gaming/wine/libs/icui18n/anytrans.cpp`
- **Purpose:** Implements `AnyTransliterator` (`Any-T`/`Any-T/V`) that transliterates mixed-script text into one target script.
- **Important symbols/config:**  
  - `ScriptRunIterator` partitions text into overlapping script runs including adjacent `COMMON/INHERITED`.  
  - Per-source-script cache (`UHashtable* cache`) with lazy creation of `source-target` transliterators.  
  - Fallback pivot path `source-Latn;Latn-target` when direct transliterator is unavailable.  
  - `registerIDs()` auto-registers all script targets as `Any-*` transliterators.
- **Dependencies:** `Transliterator`, `uscript_*`, ICU hash/mutex, transliterator registry internals, `TransliteratorIDParser`.
- **Integration role:** Generic bridge transliterator enabling script normalization without caller selecting each source-script pair.
- **Risks:** Runtime transliterator creation cost and cache growth; concurrency races are mitigated but still non-trivial; incomplete mappings fall back to no-op for unsupported scripts.
- **Study notes:** Focus on `handleTransliterate()` + `getTransliterator()` to understand run-by-run application and caching behavior.

### `sources/gaming/wine/libs/icui18n/anytrans.h`
- **Purpose:** Declares `AnyTransliterator` public/internal interface and behavior contract.
- **Important symbols/config:** `cache`, `target`, `targetScript`, private constructor enforcing valid target script, `registerIDs()` friend access from `Transliterator`.
- **Dependencies:** `unicode/translit.h`, `unicode/uscript.h`, `uhash.h`.
- **Integration role:** Header-level API used by transliterator registration/clone/dispatch logic.
- **Risks:** Contract depends on caller not deleting cached transliterators returned by `getTransliterator()`.
- **Study notes:** Pair with `.cpp` for lifecycle/thread-safety details not visible in declarations.

### `sources/gaming/wine/libs/icui18n/astro.cpp`
- **Purpose:** Implements `CalendarAstronomer` computations for sun/moon positions, phases, rise/set, and related time/angle conversions.
- **Important symbols/config:**  
  - Astronomical constants (`SYNODIC_MONTH`, `TROPICAL_YEAR`, `JULIAN_EPOCH_MS`, etc.).  
  - Core methods: `getSunLongitude()`, `getMoonPosition()`, `timeOfAngle()`, `riseOrSet()`, coordinate conversions.  
  - Cache invalidation via `clearCache()` using NaN sentinels.  
  - `CalendarCache` helper with global mutex `ccLock`.
- **Dependencies:** ICU calendar/time utilities, `uhash`, `umutex`, math functions.
- **Integration role:** Backend utility supporting calendar systems needing astronomical events (notably lunar/solar calendar computations).
- **Risks:** Approximation-based algorithms (documented), recursive fallback in `timeOfAngle()` divergence handling, global lock usage for cache access, deprecated/legacy code paths.
- **Study notes:** Start with `setTime()/clearCache()` then trace one full flow (`getMoonTime` -> `timeOfAngle`) for convergence behavior.

### `sources/gaming/wine/libs/icui18n/astro.h`
- **Purpose:** Declares `CalendarAstronomer` API, coordinate structs (`Ecliptic`, `Equatorial`, `Horizon`), and `CalendarCache`.
- **Important symbols/config:** Exposes methods for Julian/sidereal time, sun/moon phase and rise/set, interpolation helpers (`AngleFunc`, `CoordFunc`), cached internal state fields.
- **Dependencies:** `gregoimp.h` (`ClockMath`), `unicode/unistr.h`, ICU core types.
- **Integration role:** Internal contract used by i18n calendar implementations requiring astronomical calculations.
- **Risks:** API explicitly marked internal/early; consumers must respect object lifetime for returned references (e.g., `getMoonPosition()`).
- **Study notes:** Keep this as map of mutable state and public/private separation before diving into `.cpp`.

### `sources/gaming/wine/libs/icui18n/basictz.cpp`
- **Purpose:** Implements advanced `BasicTimeZone` transition/rule comparison and extraction utilities.
- **Important symbols/config:**  
  - `hasEquivalentTransitions(...)` compares transition streams over `[start,end]`, with optional `ignoreDstAmount`.  
  - `getSimpleRulesNear(...)` heuristically derives initial/std/dst annual rules near a date.  
  - `getTimeZoneRulesAfter(...)` filters/clones transition rules effective after a start instant.  
  - Default `getOffsetFromLocal(...)` returns `U_UNSUPPORTED_ERROR`.
- **Dependencies:** `TimeZoneTransition`, `InitialTimeZoneRule`, `AnnualTimeZoneRule`, `TimeArrayTimeZoneRule`, `Grego`, ICU containers/memory helpers.
- **Integration role:** Provides rule-level tooling for timezone compatibility checks and reduced-rule extraction.
- **Risks:** Heuristic simplification can lose fidelity (raw-offset changes, complex rule sets); many clone/allocation branches and type-based logic increase maintenance risk.
- **Study notes:** Validate behavior around DST transitions and boundary instants when modifying; inspect ignore-DST-only transition skipping carefully.

### `sources/gaming/wine/libs/icui18n/bocsu.cpp`
- **Purpose:** Implements BOCSU differential byte encoding for collation identical-level sort key runs.
- **Important symbols/config:**  
  - `u_writeDiff()` encodes signed code point deltas into 1–4 bytes preserving lexical order.  
  - `u_writeIdenticalLevelRun()` processes UTF-16 input, optimizes `prev` pivot for script blocks/Unihan, emits to `ByteSink`.  
  - Special handling for `U+FFFE` -> byte `2` merge separator.
- **Dependencies:** `ByteSink`, UTF-16 iteration macros, constants/macros from `bocsu.h`.
- **Integration role:** Low-level collation encoding component ensuring bytewise order aligns with code point order for identical level.
- **Risks:** Tight arithmetic/macro-heavy encoding paths are error-prone; correctness depends on boundary constants and no buffer overrun in append-buffer loops.
- **Study notes:** Treat as algorithmic core; any edits need exhaustive encoding-order regression tests.

### `sources/gaming/wine/libs/icui18n/bocsu.h`
- **Purpose:** Defines BOCSU constants/macros and declares identical-level run encoder.
- **Important symbols/config:**  
  - Byte-range policy avoids bytes `0,1,2`.  
  - `SLOPE_*` constants define reach and lead-byte layout for 1/2/3/4-byte delta encodings.  
  - `NEGDIVMOD` macro normalizes negative division/modulo behavior.
- **Dependencies:** ICU core types, forward `ByteSink`.
- **Integration role:** Shared encoding spec surface for `bocsu.cpp` and callers in collation path.
- **Risks:** Constant changes can break sort key binary ordering guarantees.
- **Study notes:** Read top comment as mini-spec; it explains ordering constraints better than code alone.

### `sources/gaming/wine/libs/icui18n/brktrans.cpp`
- **Purpose:** Implements `BreakTransliterator`, inserting a configured string at word-break boundaries.
- **Important symbols/config:**  
  - Default ID `Any-BreakInternal`, default insertion `SPACE`.  
  - Uses cached `BreakIterator` + `UVector32` with mutex-protected reuse.  
  - Boundary acceptance requires letter/mark category on both sides.
- **Dependencies:** Break iteration API, Unicode character properties (`u_charType`, GC masks), transliterator base.
- **Integration role:** Internal transliteration utility for break-based insertion behavior (temporary/internal feature).
- **Risks:** Copies entire `Replaceable` to `UnicodeString` for iteration; break rules locale fixed to English in constructor path; incremental mode offset math must stay consistent.
- **Study notes:** Check `handleTransliterate()` end-to-start insertion logic and offset updates when debugging cursor/context issues.

### `sources/gaming/wine/libs/icui18n/brktrans.h`
- **Purpose:** Declares `BreakTransliterator` interface and cached members.
- **Important symbols/config:** `getInsertion()/setInsertion()`, override of `handleTransliterate`, cached `BreakIterator` and boundary vector, disabled assignment operator.
- **Dependencies:** `unicode/translit.h`, `localpointer.h`.
- **Integration role:** Internal header exposing a break-aware transliterator type to ICU transliteration subsystem.
- **Risks:** Mutable caches in otherwise const transliteration path require synchronization discipline.
- **Study notes:** API is small; most behavior and caveats live in `.cpp`.

### `sources/gaming/wine/libs/icui18n/buddhcal.cpp`
- **Purpose:** Implements Buddhist calendar as Gregorian-compatible calendar with year/era remapping.
- **Important symbols/config:**  
  - Era offset constant `kBuddhistEraStart = -543` (Gregorian 1 AD == Buddhist 544 BE).  
  - `handleGetExtendedYear()` converts between `UCAL_YEAR` and Gregorian extended year.  
  - `handleComputeFields()` sets `UCAL_ERA=BE` and adjusted year.  
  - Default century initialized lazily with `UInitOnce`, set to “now - 80 years”.
- **Dependencies:** `GregorianCalendar`, `umutex`/`UInitOnce`, locale/calendar APIs.
- **Integration role:** Calendar implementation used where Buddhist era semantics are required while reusing Gregorian month/day rules.
- **Risks:** Century-window behavior can affect 2-digit year parsing; era limits are single-valued and strict mode may reject pre-BE dates.
- **Study notes:** Key logic is tiny; verify all year conversions around BCE/CE boundaries.

### `sources/gaming/wine/libs/icui18n/buddhcal.h`
- **Purpose:** Declares `BuddhistCalendar` class, overrides, and era semantics.
- **Important symbols/config:** `enum EEras { BE }`, overrides for `handleGetExtendedYear`, field computation/limits, default-century hooks, type string `"buddhist"`.
- **Dependencies:** `unicode/calendar.h`, `unicode/gregocal.h`.
- **Integration role:** Public/internal class contract for Buddhist calendar behavior in ICU formatting/parsing.
- **Risks:** Misuse of `UCAL_EXTENDED_YEAR` vs `UCAL_YEAR` can yield off-by-543 errors if callers bypass normal calendar API flow.
- **Study notes:** Use together with `.cpp` to trace parsing/computation lifecycle end-to-end.

