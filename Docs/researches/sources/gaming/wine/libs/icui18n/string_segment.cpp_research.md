# Research: sources/gaming/wine/libs/icui18n/string_segment.cpp

Source group: `group-020120-afb5cc60dcbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/smpdtfmt.cpp`
- **Purpose:** Core ICU `SimpleDateFormat` implementation for locale-aware date/time formatting and parsing (patterns, symbols, time zones, numbering overrides, lenient parsing).
- **Important symbols/config:** `SimpleDateFormat` methods (`construct`, `initialize`, `format`, `parse`, `subFormat`, `subParse`), static mappings (`fgPatternIndexToCalendarField`, `fgPatternIndexToDateFormatField`, `gFieldRangeBias`), parse behavior flags (`UDAT_PARSE_*`), macro guard `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `DateFormatSymbols`, `Calendar`/`HebrewCalendar`, `TimeZoneFormat`, `NumberFormat`/`DecimalFormat`/`RuleBasedNumberFormat`, `DayPeriodRules`, ICU resource bundles (`ures_*`), `SimpleDateFormatStaticSets` for ignorables.
- **Integration role:** Central glue layer connecting ICU locale data + calendar/time-zone engines + number formatting into a high-level date/time formatter/parser used by upstream APIs.
- **Risks:** Very high complexity; many locale/calendar-specific branches (Hebrew leap month, Japanese `jpanyear`, Chinese calendar, day periods), subtle parse leniency and DST resolution logic, thread-safety relies on global `LOCK` around lazy/shared state.
- **Study notes:** Trace lifecycle in order: constructor → `construct/initialize` → `parsePattern` → `format/parse`; focus on `subFormat/subParse` switches because they encode most behavior and compatibility fallbacks.

### `sources/gaming/wine/libs/icui18n/smpdtfst.cpp`
- **Purpose:** Defines lazily initialized static `UnicodeSet`s used for lenient literal matching in date/time parsing.
- **Important symbols/config:** `SimpleDateFormatStaticSets`, globals `gStaticSets`, `gSimpleDateFormatStaticSetsInitOnce`, cleanup hook registration via `ucln_i18n_registerCleanup`.
- **Dependencies:** `UnicodeSet`, `UDateFormatField`, ICU init/cleanup infrastructure (`umtx_initOnce`, `ucln_in`), macro `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Backend utility called by `SimpleDateFormat::matchLiterals` paths to ignore punctuation/whitespace differently for date vs time fields.
- **Risks:** Global singleton lifecycle and cleanup ordering; if init fails, callers must handle `NULL` ignorables safely.
- **Study notes:** Key behavior is in `getIgnorables(fieldIndex)` switch and three set patterns (`date`, `time`, `other`).

### `sources/gaming/wine/libs/icui18n/smpdtfst.h`
- **Purpose:** Declaration for `SimpleDateFormatStaticSets`.
- **Important symbols/config:** API surface `getIgnorables()`, `cleanup()`, private members `fDateIgnorables/fTimeIgnorables/fOtherIgnorables`; guarded by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `UnicodeSet`, `UDateFormatField`.
- **Integration role:** Public internal header consumed by `smpdtfmt.cpp` for lenient literal parsing support.
- **Risks:** Exposes mutable `UnicodeSet*` return type (though sets are frozen in impl); misuse could assume ownership incorrectly.
- **Study notes:** `initSets(UErrorCode*)` is declared but init flow is effectively handled through `umtx_initOnce` in `.cpp`.

### `sources/gaming/wine/libs/icui18n/sortkey.cpp`
- **Purpose:** Implements `CollationKey` storage/comparison/hash for collation sort keys.
- **Important symbols/config:** `CollationKey` constructors/assignment, `compareTo`, `hashCode`, memory model with inline vs heap bytes using `fFlagAndLength` high bit; constants `kInvalidHashCode`, `kEmptyHashCode`, `kBogusHashCode`; guard `!UCONFIG_NO_COLLATION`.
- **Dependencies:** ICU collation API (`Collator`, `UCollationResult`), low-level memory helpers (`uprv_malloc/memcpy/memcmp`), `ustr_hashCharsN`.
- **Integration role:** Value object used by collation clients to cache/compare locale-sensitive sort ordering efficiently.
- **Risks:** Manual memory/flag packing is easy to break; bogus/empty hash sentinel semantics are subtle; deprecated code path still present under `U_USE_COLLATION_KEY_DEPRECATES`.
- **Study notes:** Understand invariants: length/capacity consistency, `setToBogus()` state, and how `compareTo` handles prefix-equal different-length keys.

### `sources/gaming/wine/libs/icui18n/standardplural.cpp`
- **Purpose:** Maps plural keywords to/from `StandardPlural::Form` enum indices.
- **Important symbols/config:** `gKeywords[]`, `indexOrNegativeFromString` overloads (C-string and `UnicodeString`), strict variants `indexFromString` setting `U_ILLEGAL_ARGUMENT_ERROR`; guard `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `UnicodeString`, ICU string utils (`uprv_strcmp`), `UErrorCode`.
- **Integration role:** Shared parsing/normalization helper for plural-aware formatting components.
- **Risks:** Hard-coded keyword table must stay in sync with enum ordering; permissive acceptance of `"0"`/`"1"` plus `"=0"`/`"=1"` can surprise callers expecting CLDR keywords only.
- **Study notes:** Fast-path parsing is length/first-char based; fallback returns negative (or `OTHER` in wrapper helpers).

### `sources/gaming/wine/libs/icui18n/standardplural.h`
- **Purpose:** Declares `StandardPlural` enum and conversion helpers.
- **Important symbols/config:** `Form` enum (`ZERO..OTHER`, plus `EQ_0`, `EQ_1`, `COUNT`), APIs `orOtherFromString`, `fromString`, `index*` variants.
- **Dependencies:** `UnicodeString` forward declaration, `UErrorCode`, macro guard `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Stable interface used by ICU internals requiring canonical plural category indexing.
- **Risks:** Consumers may incorrectly assume only CLDR six categories; this type includes explicit equals categories too.
- **Study notes:** Pick API based on strictness: `orOther*` for tolerant fallback, `fromString/indexFromString` for validation with error signaling.

### `sources/gaming/wine/libs/icui18n/string_segment.cpp`
- **Purpose:** Implements mutable view (`offset` + `length`) over `UnicodeString` for parsing pipelines, with optional case-folded matching.
- **Important symbols/config:** `StringSegment` offset/length mutators, `startsWith` overloads, `getCommonPrefixLength`, `codePointsEqual` using `u_foldCase`; guard `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `UnicodeString`, `UnicodeSet`, UTF-16 macros (`U16_*`), ICU case folding.
- **Integration role:** Low-allocation parsing utility used by number parsing components (`numparse_types.h` context).
- **Risks:** Mutable view semantics can cause parser-state bugs; TODOs note imperfect code-point-aware case-fold prefix logic (currently char-based loop in prefix compare).
- **Study notes:** Distinguish `toUnicodeString()` copy vs `toTempUnicodeString()` aliasing constructor for performance-sensitive call sites.

### `sources/gaming/wine/libs/icui18n/string_segment.h`
- **Purpose:** Declares `StringSegment` parser helper class.
- **Important symbols/config:** Constructor `(UnicodeString, ignoreCase)`, offset/length APIs, `startsWith`, prefix-length methods, private state `fStart/fEnd/fFoldCase`; guard `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `UnicodeString`, `UnicodeSet`, `UMemory`.
- **Integration role:** Reusable parsing abstraction to avoid repeated substring allocations and centralize case-sensitive/case-insensitive prefix logic.
- **Risks:** Header explicitly warns mutable object is unsuitable as cache/map key; misuse can create aliasing/state bugs.
- **Study notes:** API contracts emphasize caller responsibilities (e.g., non-empty argument for prefix methods).

### `sources/gaming/wine/libs/icui18n/strmatch.cpp`
- **Purpose:** Implements transliteration `StringMatcher` as both `UnicodeMatcher` and `UnicodeReplacer` (for captured segments/backreferences).
- **Important symbols/config:** `matches` (forward/reverse/incremental), segment capture (`matchStart/matchLimit`), `toPattern`, `replace`, `resetMatch`, `setData`; guard `!UCONFIG_NO_TRANSLITERATION`.
- **Dependencies:** `TransliterationRuleData` stand-in lookup, `Replaceable`, `UnicodeMatcher/Replacer`, `UnicodeSet`, UTF-16 utilities.
- **Integration role:** Core rule-engine component for matching rule fragments and replaying matched segments during transliteration replacement.
- **Risks:** Stateful matching (`matchStart/matchLimit`) must be reset correctly; reverse matching/index math is easy to regress; behavior differs for incremental parsing.
- **Study notes:** Key concept is stand-in indirection: pattern chars may represent nested matcher objects instead of literal chars.

### `sources/gaming/wine/libs/icui18n/strmatch.h`
- **Purpose:** Declaration of `StringMatcher`.
- **Important symbols/config:** Dual inheritance (`UnicodeFunctor`, `UnicodeMatcher`, `UnicodeReplacer`), segment-aware constructor args, APIs `matches`, `replace`, `toPattern`, `toReplacerPattern`, `resetMatch`.
- **Dependencies:** Transliteration interfaces and `UnicodeString`.
- **Integration role:** Contract definition enabling parser/compiler and runtime transliteration engine to treat one object as both matcher and replacer.
- **Risks:** Class can be used as replacer only meaningfully for segment matchers; misuse of non-segment instances as replacers is documented hazard.
- **Study notes:** Header comments provide matching-direction semantics and boundary expectations for `offset/limit`.

### `sources/gaming/wine/libs/icui18n/strrepl.cpp`
- **Purpose:** Implements transliteration `StringReplacer`, including nested replacer expansion and cursor-position semantics.
- **Important symbols/config:** `replace` fast path (`!isComplex`) vs complex nested path, cursor handling (`cursorPos`, `hasCursor`), pattern serialization `toReplacerPattern`, dynamic `isComplex` downgrade optimization.
- **Dependencies:** `TransliterationRuleData` lookup, `Replaceable` operations (`copy`, `handleReplaceBetween`), UTF-16 helpers, rule utility formatting.
- **Integration role:** Replacement half of transliteration rules; builds final output text (possibly recursively) from parsed rule RHS.
- **Risks:** Complex path mutates text via temp buffer/index arithmetic; cursor math includes out-of-range code-point-based positions and is error-prone.
- **Study notes:** Performance hinges on first-run detection of nested stand-ins; once no nested replacers are seen, future calls use cheaper direct replacement.

### `sources/gaming/wine/libs/icui18n/strrepl.h`
- **Purpose:** Declaration of `StringReplacer`.
- **Important symbols/config:** State fields (`output`, `cursorPos`, `hasCursor`, `isComplex`, `data`), constructors with/without cursor, APIs for replace/pattern/replacement-set.
- **Dependencies:** `UnicodeFunctor`, `UnicodeReplacer`, `UnicodeString`.
- **Integration role:** Defines replacer abstraction consumed by transliteration runtime and parser-compiled rule trees.
- **Risks:** `isComplex` is mutable optimization state; if invariants around stand-ins change, stale assumptions could affect correctness/perf.
- **Study notes:** Read with `.cpp` to understand why complex-mode temp-buffer strategy preserves out-of-band style metadata.

### `sources/gaming/wine/libs/icui18n/stsearch.cpp`
- **Purpose:** C++ `StringSearch` wrapper over ICU C `usearch_*` APIs for locale/collator-aware substring search with optional boundary iteration.
- **Important symbols/config:** constructors for `UnicodeString`/`CharacterIterator` and `Locale`/`RuleBasedCollator`, `handleNext/handlePrev`, `setPattern/setText/setCollator`, macro guard `!UCONFIG_NO_COLLATION && !UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** `SearchIterator` base, C search engine (`usearch_open*`, `usearch_handleNext*`), collation iterator (`ucol_setOffset`), optional `BreakIterator`.
- **Integration role:** Object-oriented adapter exposing search iterator behavior while delegating heavy lifting to ICU’s internal UStringSearch engine.
- **Risks:** Tight coupling between base `m_search_` and `m_strsrch_->search` pointers; ownership and reassignment need care; canonical vs exact paths and boundary behavior can diverge subtly.
- **Study notes:** The wrapper intentionally bypasses some boundary loops (legacy `#if 0` blocks); current behavior relies on underlying `usearch_handle*` enforcing break rules.

