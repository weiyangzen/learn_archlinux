# Research: sources/gaming/wine/libs/icui18n/unicode/utmscale.h

Source group: `group-020138-94f3861a832e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/unicode/usearch.h`
- **Purpose:** C API for locale-aware Unicode string search (`UStringSearch`) using ICU collation behavior, not plain byte/code-unit matching.
- **Important symbols/config:** `USEARCH_DONE`; opaque `UStringSearch`; `USearchAttribute` (`USEARCH_OVERLAP`, `USEARCH_ELEMENT_COMPARISON`, deprecated `USEARCH_CANONICAL_MATCH`); `USearchAttributeValue` wildcard/asymmetric-comparison modes.
- **Dependencies:** `ucol.h`/`ucoleitr.h` (collation), `ubrk.h` (boundary filtering), optional C++ local pointer wrapper; compiled only when collation and break iteration are enabled.
- **Integration role:** Iterator-style search lifecycle (`open`/`openFromCollator` → set text/pattern/collator/attributes → `first/next/previous/...` → `close`) plus optional break-iterator-constrained matching.
- **Risks:** Search object keeps raw pointers to caller-owned `pattern`/`text`; invalid start offsets can produce incorrect results around normalization/swap/contracting sequences; collator attribute changes require reset/recompute behavior awareness; CODAN (`UCOL_NUMERIC_COLLATION`) collators are unsupported for construction.
- **Study notes:** Deprecated canonical-match toggle is effectively replaced by collator normalization settings; internal `usearch_search*` APIs intentionally ignore overlap/canonical/break-iterator options.

### `sources/gaming/wine/libs/icui18n/unicode/uspoof.h`
- **Purpose:** C/C++ API for Unicode spoofing/security checks per UTR36/UTS39: confusable detection and single-string risk checks.
- **Important symbols/config:** Opaque `USpoofChecker`, `USpoofCheckResult`; `USpoofChecks` bitmask (confusable classes, restriction level, invisible, char limit, mixed numbers, hidden overlay, aux info); `URestrictionLevel` bit-coded levels from ASCII to unrestricted.
- **Dependencies:** `uset.h`, `parseerr.h`, ICU normalization data (`!UCONFIG_NO_NORMALIZATION`), optional C++ `UnicodeString`/`UnicodeSet` helpers.
- **Integration role:** Configure checker (`setChecks`, allowed chars/locales, restriction level), run `check/check2` or `areConfusable`, optionally use skeletons for large-scale dictionary matching, and serialize/deserialize spoof data.
- **Risks:** Default enabled-check behavior can evolve; helper setters auto-enable related checks (e.g., char-limit/restriction-level paths), which can surprise integrators; confusable skeletons are not stable across ICU versions; several legacy flags/APIs are deprecated/no-op.
- **Study notes:** `check2*` + `USpoofCheckResult` is the modern path for diagnostics; const-parameter checking APIs are thread-safe per ICU rules.

### `sources/gaming/wine/libs/icui18n/unicode/utmscale.h`
- **Purpose:** Universal time-scale conversion API (`utmscale_*`) using a high-resolution int64 pivot (100ns tick-style) across platform epoch/unit conventions.
- **Important symbols/config:** `UDateTimeScale` (Java/Unix/ICU4C/Windows/.NET/Mac/Excel/DB2/Unix-microseconds); `UTimeScaleValue` metadata selectors (units, epoch offset, min/max conversion bounds; some internal-only constants).
- **Dependencies:** Core ICU types only; enabled when formatting is available (`!UCONFIG_NO_FORMATTING`).
- **Integration role:** Safe bridging for heterogeneous timestamp systems via `utmscale_fromInt64`, `utmscale_toInt64`, and scale metadata lookup (`utmscale_getTimeScaleValue`).
- **Risks:** Out-of-range conversions surface as `U_ILLEGAL_ARGUMENT_ERROR`; enum “count/max” sentinels are deprecated/unstable; scales documented as unknown host datatype (Excel/DB2) still map through fixed int64 conversion semantics.
- **Study notes:** Header rationale emphasizes overflow/precision pitfalls in native epoch math and positions universal scale as the interop pivot.

### `sources/gaming/wine/libs/icui18n/unicode/utrans.h`
- **Purpose:** C API façade over ICU transliteration engine (subset of C++ transliterator functionality).
- **Important symbols/config:** Opaque `UTransliterator`; `UTransDirection`; `UTransPosition` for incremental transliteration state; modern Unicode-ID APIs (`utrans_openU`, `utrans_getUnicodeID`) and deprecated `char*` ID APIs.
- **Dependencies:** `urep.h` (replaceable callbacks), `parseerr.h`, `uenum.h`, `uset.h`; compiled only when transliteration is enabled.
- **Integration role:** Open/clone/invert/register transliterators, apply transliteration on `UReplaceable` or in-place `UChar*` buffers, enumerate available IDs, export rules, inspect source character set.
- **Risks:** `utrans_register` transfers ownership to ICU; incremental API requires strict index invariants and code-point boundaries (surrogate splits are unspecified); fixed-capacity `UChar*` operations may truncate while reporting larger resulting length.
- **Study notes:** Prefer Unicode-string ID APIs because transliterator IDs/rules may contain non-invariant characters (filters/rulesets).

### `sources/gaming/wine/libs/icui18n/unicode/vtzone.h`
- **Purpose:** C++ `VTimeZone` class (subclass of `BasicTimeZone`) for RFC2445 VTIMEZONE import/export and timezone rule computation.
- **Important symbols/config:** Factory methods (`createVTimeZoneByID`, `createVTimeZoneFromBasicTimeZone`, `createVTimeZone` from data), metadata accessors (`TZURL`, `LAST-MODIFIED`), exporters (`write`, `write(start)`, `writeSimple`), transition/rule overrides from `BasicTimeZone`.
- **Dependencies:** C++ ICU timezone stack (`basictz.h`), internal helpers (`VTZWriter`, `VTZReader`, `UVector`), gated by `U_SHOW_CPLUSPLUS_API` and `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Bridge between ICU timezone objects and iCalendar VTIMEZONE text, including simplified export mode for limited calendar consumers.
- **Risks:** Non-ASCII MIME encoding/decoding is explicitly out of scope for this class; `writeSimple` is intentionally approximation-oriented (valid around a target date, not full-fidelity for all eras); some returned rule pointers are owned by the zone object and become invalid after destruction.
- **Study notes:** Class exposes full timezone behavior (offset queries, transitions, rules) so it can be used both as serialization layer and as a runtime timezone implementation backed by VTIMEZONE data.

