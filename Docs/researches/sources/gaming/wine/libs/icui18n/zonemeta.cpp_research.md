# Research: sources/gaming/wine/libs/icui18n/zonemeta.cpp

Source group: `group-020127-695462eab9c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/zonemeta.cpp`
- **Purpose:** Implements ICU `ZoneMeta` internals for CLDR canonical zone IDs, metazone mappings, country/primary-zone lookup, metazone ID enumeration, and custom GMT ID formatting.
- **Important symbols/config:** Global lazy caches guarded by `UMutex`/`UInitOnce` (`gCanonicalIDCache`, `gOlsonToMeta`, `gMetaZoneIDs`, country vectors); resource keys (`metaZones`, `metazoneInfo`, `mapTimezones`, `keyTypeData/typeMap/typeAlias/timezone`, `primaryZones`); compile gate `#if !UCONFIG_NO_FORMATTING`.
- **Dependencies:** ICU timezone/resource infrastructure (`TimeZone`, `OlsonTimeZone`, `SimpleTimeZone`, `UResourceBundle`, `UVector`, `UHashtable`, `Grego`), ICU cleanup registry (`ucln_i18n_registerCleanup`), Unicode/char conversion utilities.
- **Integration role:** Central metadata resolver used by timezone formatting/selection paths needing stable canonical IDs and metazone-to-zone mapping; also provides persistent ID pointers to avoid duplication.
- **Risks:** Manual string rewriting loops (`while (*p++) { if (*p == '/') ... }`) are easy to misread and off-by-one-prone; `parseDate` accepts digit positions but does not validate separators/ranges strictly; cache correctness depends on resource-backed pointer lifetimes and careful lock/init ordering.
- **Study notes:** Trace `getCanonicalCLDRID` fallback sequence (typeMap → alias → Olson dereference); inspect `createMetazoneMappings` date-window handling (`from <= date < to`); verify memory ownership patterns (`UVector` deleters + hash key/value deleters) before refactors.

### `sources/gaming/wine/libs/icui18n/zonemeta.h`
- **Purpose:** Declares internal `ZoneMeta` API and `OlsonToMetaMappingEntry` data carrier.
- **Important symbols/config:** Public static entry points for canonical IDs, canonical country, metazones, short IDs, custom timezone creation; non-instantiable class (`ZoneMeta() = delete`); same formatting compile gate.
- **Dependencies:** ICU core types (`UnicodeString`, `UDate`, `UErrorCode`, `TimeZone`, `UVector`), ICU memory base (`UMemory`).
- **Integration role:** Contract boundary for internal timezone metadata services consumed across ICU i18n timezone code.
- **Risks:** API returns persistent raw `const UChar*`; misuse can occur if callers assume ownership or mutability.
- **Study notes:** Map each declaration to implementation behavior in `zonemeta.cpp`, especially ownership/validity guarantees for returned pointers.

### `sources/gaming/wine/libs/icui18n/zrule.cpp`
- **Purpose:** C-style wrapper layer over ICU C++ timezone rule classes (`TimeZoneRule`, `InitialTimeZoneRule`).
- **Important symbols/config:** `zrule_*` basic rule ops; `izrule_*` constructors/cloning/equality/start-time query APIs; enabled only when formatting is compiled in.
- **Dependencies:** ICU C++ timezone rule classes (`unicode/tzrule.h`), `UnicodeString`, ICU memory helpers (`uprv_malloc`).
- **Integration role:** Exposes rule functionality through stable C-callable symbols while reusing C++ rule engine underneath.
- **Risks:** `zrule_getName`/`izrule_getName` copy lengths appear byte-count incorrect for `UChar` (`memcpy`/`malloc` not scaled by `sizeof(UChar)`) and do not append NUL terminator; `izrule_getName` ownership contract is implicit and leak-prone.
- **Study notes:** Validate ABI expectations of this wrapper set and audit all name-copy functions for buffer sizing, terminators, and documented caller-free requirements.

### `sources/gaming/wine/libs/icui18n/zrule.h`
- **Purpose:** Declares C API facade types/functions for `ZRule`/`IZRule` (and forward `AZRule` type).
- **Important symbols/config:** Opaque struct typedefs; lifecycle (`open/close/clone`), comparison/equivalence, offset getters, transition start queries, class-ID functions.
- **Dependencies:** ICU fundamental types and class ID system (`UDate`, `UClassID`, `U_CAPI`).
- **Integration role:** Header-level ABI surface for timezone rule operations outside direct C++ class usage.
- **Risks:** “C API” declaration uses C++ references (`UChar*&`, `int32_t&`), which is not C-language compatible and can confuse consumers/tooling expecting pure C signatures.
- **Study notes:** Compare declarations with actual exported symbols and intended consumers; if portability is a goal, prioritize pointer-based signatures.

### `sources/gaming/wine/libs/icui18n/ztrans.cpp`
- **Purpose:** C-style wrapper over ICU `TimeZoneTransition` construction, mutation, accessors, cloning, equality, and class IDs.
- **Important symbols/config:** `ztrans_open/openEmpty/close/clone`, `get/setTime`, `get/set/adopt From/To`, class-ID getters.
- **Dependencies:** ICU transition/rule classes (`unicode/tztrans.h`, `TimeZoneRule`), ICU core types.
- **Integration role:** Bridges transition objects into C-callable APIs while delegating all behavior to C++ implementations.
- **Risks:** Raw `void*` rule passing weakens type safety; returned `from/to` pointers are non-owning and tied to transition lifetime; ownership transfer via `adopt*` is easy to misuse.
- **Study notes:** Track ownership semantics carefully (`set*` vs `adopt*`) and ensure caller-side destruction policy matches wrapper behavior.

### `sources/gaming/wine/libs/icui18n/ztrans.h`
- **Purpose:** Declares opaque `ZTrans` and exported transition wrapper API.
- **Important symbols/config:** Constructors, lifecycle, equality, time get/set, before/after rule access and adoption, class ID queries.
- **Dependencies:** ICU base types/macros (`UDate`, `UClassID`, `U_CAPI`).
- **Integration role:** Public interface for transition manipulation without direct dependency on ICU C++ class layout.
- **Risks:** `ztrans_getFrom(ZTrans*& trans)` uses C++ reference in a nominal C API and differs from other pointer-style signatures; ambiguous for C consumers/bindings.
- **Study notes:** Confirm whether this header is only consumed by C++ translation units; if not, signature normalization should be a priority compatibility task.

