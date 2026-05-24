# Research: sources/gaming/wine/libs/icui18n/utf16collationiterator.cpp

Source group: `group-020126-15e8ed7bf59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/uspoof_impl.h`
- **Purpose:** Internal ICU spoof-detection implementation types behind C APIs (`USpoofChecker`, `USpoofCheckResult`), including confusable-data storage/layout.
- **Important symbols/config:** `USPOOF_MAGIC`, `USPOOF_CHECK_MAGIC`, `USPOOF_MAX_SKELETON_EXPANSION`, `SpoofImpl`, `CheckResult`, `SpoofData`, `SpoofDataHeader`, `ConfusableDataUtils`, `USPOOF_CONFUSABLE_DATA_FORMAT_VERSION`.
- **Dependencies:** ICU core (`UnicodeSet`, `UnicodeString`, scripts, trie/data APIs, mutex/atomic helpers), enabled only when normalization is available.
- **Integration role:** Bridges C handles to C++ classes, owns/refcounts shared spoof data blobs, exposes confusable lookup and restriction checks used by higher-level spoof APIs.
- **Risks:** Heavy reliance on binary data format/version correctness; pointer/offset misuse or bad serialized data can break lookups; refcount lifecycle errors would be high-impact.
- **Study notes:** Track how `SpoofDataHeader` offsets are materialized by `initPtrs()`, and how `keyToLength()/codePointAndLengthToKey()` encode confusable map entries.

### `sources/gaming/wine/libs/icui18n/usrchimp.h`
- **Purpose:** Internal collation-based string-search structures/helpers (processed collation elements, forward/backward exact/canonical matching).
- **Important symbols/config:** CE mask macros (`UCOL_PRIMARYORDERMASK`, etc.), `PCEI`, `PCEBuffer`, `UCollationPCE`, `USearch`, `UPattern`, `UStringSearch`, `usearch_handle*` functions.
- **Dependencies:** ICU collation, break iterators, normalizer2.
- **Integration role:** Provides core state and CE-processing primitives used by ICU string search implementation.
- **Risks:** Stateful forward/backward iteration is subtle; buffer exhaustion path (`U_BUFFER_OVERFLOW_ERROR`) and CE normalization behavior are easy regression points.
- **Study notes:** Understand `nextProcessed()/previousProcessed()` semantics before touching match logic; they drive boundary/index correctness.

### `sources/gaming/wine/libs/icui18n/utf16collationiterator.cpp`
- **Purpose:** UTF-16 collation iterator runtime logic, including FCD-aware incremental normalization in subclass.
- **Important symbols/config:** `UTF16CollationIterator` cursor methods; `FCDUTF16CollationIterator` with `checkDir`, `nextSegment()`, `previousSegment()`, `normalize()`.
- **Dependencies:** `CollationIterator`, `CollationFCD`, `Normalizer2Impl`, trie CE lookup macros.
- **Integration role:** Low-level text traversal feeding collation CE generation for comparison/sort/search.
- **Risks:** Direction switching and segment-boundary handling are complex; off-by-one/surrogate handling errors can silently corrupt collation results.
- **Study notes:** Trace `checkDir` state transitions (`>0`, `<0`, `0`) and how raw vs normalized buffers map to offsets.

### `sources/gaming/wine/libs/icui18n/utf16collationiterator.h`
- **Purpose:** Declarations/contracts for UTF-16 collation iterators and FCD subclass state model.
- **Important symbols/config:** `start/pos/limit`, raw/segment pointer fields, override surface (`handleNextCE32`, `foundNULTerminator`, code-point stepping).
- **Dependencies:** ICU collation data/iterator and normalizer internals.
- **Integration role:** Defines ABI/behavior expectations consumed by collation engine code.
- **Risks:** Misunderstanding pointer invariants or `limit==NULL` NUL-terminated mode leads to unsafe edits in `.cpp`.
- **Study notes:** Header comments around segment invariants are the key mental model for maintenance.

### `sources/gaming/wine/libs/icui18n/utf8collationiterator.cpp`
- **Purpose:** UTF-8 analog of collation iterators with fast CE-path decoding plus FCD incremental normalization.
- **Important symbols/config:** `UTF8CollationIterator::handleNextCE32()`, `forbidSurrogateCodePoints()`, `FCDUTF8CollationIterator` state enum flow, `nextHasLccc()/previousHasTccc()`.
- **Dependencies:** ICU UTF-8 macros (`U8_*`), collation trie/data, `Normalizer2Impl`, `CollationFCD`.
- **Integration role:** Primary UTF-8 traversal/normalization layer for collation pipelines.
- **Risks:** Invalid UTF-8/error-path handling + state-machine transitions are high complexity; position rollback math (`pos -= U8_LENGTH(c)`) is fragile.
- **Study notes:** Compare fast-path branches (ASCII/2-byte/3-byte) vs fallback to understand performance-sensitive behavior.

### `sources/gaming/wine/libs/icui18n/utf8collationiterator.h`
- **Purpose:** Declarations for UTF-8 collation iterator classes and FCD state machine.
- **Important symbols/config:** `length<0` NUL-terminated mode, `State { CHECK_FWD, CHECK_BWD, IN_FCD_SEGMENT, IN_NORMALIZED }`, normalization helpers.
- **Dependencies:** Same collation/normalization internals as `.cpp`.
- **Integration role:** Defines iterator API used by collation engine for UTF-8 sources.
- **Risks:** Offset semantics differ when in normalized buffer; callers must respect `getOffset()` contract.
- **Study notes:** Keep the `handleGetTrailSurrogate()` caveat in mind for normalized-segment surrogate behavior.

### `sources/gaming/wine/libs/icui18n/utmscale.cpp`
- **Purpose:** Time-scale conversion utilities between ICU universal time and external epoch/unit systems.
- **Important symbols/config:** `timeScaleTable[UDTS_MAX_SCALE][UTSV_MAX_SCALE_VALUE]`, `utmscale_getTimeScaleValue`, `utmscale_fromInt64`, `utmscale_toInt64`.
- **Dependencies:** ICU date-time-scale enums/constants from `utmscale.h`.
- **Integration role:** Shared conversion backend for components needing Windows/Java/Unix/.NET-like time representations.
- **Risks:** Overflow/range boundary mistakes are critical; rounding branches for negative values are easy to misread.
- **Study notes:** Validate any changes against `UTSV_*` bounds checks and sign-aware rounding logic.

### `sources/gaming/wine/libs/icui18n/utrans.cpp`
- **Purpose:** C API wrapper over ICU C++ transliteration, plus `UReplaceable` callback glue.
- **Important symbols/config:** `ReplaceableGlue`, `utrans_open*`, `utrans_trans*`, `utrans_setFilter`, enumeration adapter (`utrans_openIDs`).
- **Dependencies:** `Transliterator`, `UnicodeSet`, `UEnumeration`, replaceable callback ABI.
- **Integration role:** Compatibility layer exposing transliteration to C callers while delegating to C++ engine.
- **Risks:** Ownership transfers (`adoptFilter`, register/unregister) and callback correctness are sensitive; null/status guards must remain strict.
- **Study notes:** Follow `utrans_ENTRY` usage and parse/clone/open paths to understand API error conventions.

### `sources/gaming/wine/libs/icui18n/vtzone.cpp`
- **Purpose:** Full RFC2445/VTIMEZONE parse/write engine and conversion to/from ICU `BasicTimeZone`/`RuleBasedTimeZone`.
- **Important symbols/config:** iCalendar token constants, parser states (`INI/VTZ/TZI`), RRULE/RDATE parsers, `createRuleByRRULE/RDATE`, `VTimeZone::load/parse/write*`.
- **Dependencies:** ICU timezone rule classes, `Grego`, resource bundles (`zoneinfo64` TZVersion), `UVector`, Unicode string handling.
- **Integration role:** Core implementation behind VTIMEZONE interoperability (import/export, simplified exports, partial exports).
- **Risks:** Large manual parser with many unsupported/strict RRULE forms; memory ownership through `UVector`/raw pointers is complex; subtle calendar-rule equivalence conversions.
- **Study notes:** Start with lifecycle (`createVTimeZone*` -> `load` -> `parse` -> `writeZone`) and map where status changes to `U_INVALID_FORMAT_ERROR`/`U_INVALID_STATE_ERROR`.

### `sources/gaming/wine/libs/icui18n/vzone.cpp`
- **Purpose:** C wrapper (`VZone`) around C++ `VTimeZone`.
- **Important symbols/config:** `vzone_openID/openData/close/clone`, TZURL/LAST-MODIFIED accessors, write/export and offset/transition wrappers.
- **Dependencies:** `VTimeZone`, ICU C API types (`UChar`, `UDate`, `UErrorCode`).
- **Integration role:** Exposes VTIMEZONE functionality to C consumers.
- **Risks:** Output buffer ownership is caller-managed and allocations use `uprv_malloc`; APIs copy raw UTF-16 buffers without terminator guarantees.
- **Study notes:** Audit every function returning `UChar*&` for allocation size/termination expectations at call sites.

### `sources/gaming/wine/libs/icui18n/vzone.h`
- **Purpose:** Public C API declarations/docs for `VZone`.
- **Important symbols/config:** `VZone` opaque type and full `vzone_*` function surface.
- **Dependencies:** `ztrans.h`, ICU base types; gated by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Contract layer for C clients relying on VTIMEZONE support.
- **Risks:** API uses C++ references in exported signatures (non-C-idiomatic), which constrains true C ABI usage expectations.
- **Study notes:** Treat docs here as intended ownership/semantics source when reconciling wrapper behavior in `vzone.cpp`.

### `sources/gaming/wine/libs/icui18n/windtfmt.cpp`
- **Purpose:** Windows-API-backed `DateFormat` implementation (`Win32DateFormat`) for platforms using Win32-only APIs.
- **Important symbols/config:** `GetEquivalentWindowsLocaleName`, `formatDate/formatTime`, `setTimeZoneInfo`, `getTimeDateFormat`; compile guards `U_PLATFORM_USES_ONLY_WIN32_API` and `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** Windows APIs (`GetDateFormatEx`, `GetTimeFormatEx`, `ResolveLocaleName`, timezone APIs), ICU calendar/locale/time conversion (`utmscale`).
- **Integration role:** Locale-aware formatting bridge using native Windows formatting behavior.
- **Risks:** Manual heap members in assignment operator appear to overwrite pointers without freeing prior allocations (leak risk); fallback-to-user-default locale behavior may hide locale mapping failures.
- **Study notes:** Compare with `winnmfmt.cpp` for shared locale-name conversion duplication and potential refactor target.

### `sources/gaming/wine/libs/icui18n/windtfmt.h`
- **Purpose:** Class declaration for `Win32DateFormat`.
- **Important symbols/config:** overrides for calendar/timezone adoption, format/parse, member fields (`fDateTimeMsg`, `fTZI`, `fWindowsLocaleName`).
- **Dependencies:** ICU `DateFormat` hierarchy + forward-declared Win32 structs.
- **Integration role:** Interface boundary for Win32 date formatting backend.
- **Risks:** Raw-pointer ownership model requires careful rule-of-three correctness.
- **Study notes:** Verify implementation keeps header’s ownership promises (especially calendar/timezone adoption semantics).

### `sources/gaming/wine/libs/icui18n/winnmfmt.cpp`
- **Purpose:** Windows-API-backed `NumberFormat`/currency formatting (`Win32NumberFormat`).
- **Important symbols/config:** `FormatInfo` union, `getNumberFormat/getCurrencyFormat`, `format(...)` varargs helper, locale resolution helper.
- **Dependencies:** Windows locale/format APIs (`GetNumberFormatEx`, `GetCurrencyFormatEx`, `GetLocaleInfoEx`, `ResolveLocaleName`), ICU number formatting base.
- **Integration role:** Native Windows number/currency formatting path for Win32-only builds.
- **Risks:** Assignment operator also appears to leak existing `fWindowsLocaleName`; formatting relies on decimal separator normalization hack before Windows API call.
- **Study notes:** Grouping conversion (`"3;2;0"` -> integer pattern) and `fFractionDigitsSet` override behavior are key for correctness.

### `sources/gaming/wine/libs/icui18n/winnmfmt.h`
- **Purpose:** Declaration of `Win32NumberFormat`.
- **Important symbols/config:** format overrides for `double/int32/int64`, parse override, fraction-digit setters, private varargs `format`.
- **Dependencies:** ICU `NumberFormat` and locale/string types; Win32 build guard.
- **Integration role:** Public class contract for Windows-native number formatting.
- **Risks:** Raw member pointers (`FormatInfo*`, `UnicodeString*`) require strict copy/assignment/destructor discipline.
- **Study notes:** Header indicates expected polymorphic behavior; check RTTI IDs and clone semantics when integrating with formatter factories.

### `sources/gaming/wine/libs/icui18n/wintzimpl.cpp`
- **Purpose:** Build `TIME_ZONE_INFORMATION` from ICU timezone rules, replacing static mapping tables with runtime rule extraction.
- **Important symbols/config:** `getSystemTimeInformation`, `getWindowsTimeZoneInfo`, exported `uprv_getWindowsTimeZoneInfo`.
- **Dependencies:** ICU `TimeZone/BasicTimeZone/AnnualTimeZoneRule`, Windows `TIME_ZONE_INFORMATION`.
- **Integration role:** Utility used by Win32 formatters to apply ICU timezone data through Windows conversion APIs.
- **Risks:** Assumes DOW-style annual rules (`U_ASSERT`), which may fail for unusual rule shapes; fallback behavior depends on rule extraction success.
- **Study notes:** Understand conversion from ICU offsets/savings to Windows bias fields (`minutes`, sign inversion).

### `sources/gaming/wine/libs/icui18n/wintzimpl.h`
- **Purpose:** Declaration for exported timezone conversion helper.
- **Important symbols/config:** `uprv_getWindowsTimeZoneInfo(TIME_ZONE_INFORMATION*, const UChar*, int32_t)`.
- **Dependencies:** Win32-type forward declaration and ICU base types.
- **Integration role:** Shared internal API consumed by Win32 formatter modules.
- **Risks:** Platform guard means callers must be correctly conditioned; invalid ID inputs rely on implementation fallback behavior.
- **Study notes:** Keep this as a narrow bridge API; any signature change cascades into multiple Win32-specific format components.

