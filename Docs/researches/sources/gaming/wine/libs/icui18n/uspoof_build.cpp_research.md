# Research: sources/gaming/wine/libs/icui18n/uspoof_build.cpp

Source group: `group-020125-431f13f1f186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icui18n/upluralrules.cpp`
- **Purpose**: C API wrapper layer for ICU `PluralRules` selection and lifecycle (`open/close/select/...`) for cardinal/ordinal plural categories.
- **Key symbols/config**:
  - Compile guard: `#if !UCONFIG_NO_FORMATTING`.
  - `select(...)` helper chooses `DecimalQuantity` path when `NumberFormat` is `DecimalFormat`, else falls back to `double`.
  - Exported APIs: `uplrules_open*`, `uplrules_select*`, `uplrules_getKeywords`.
- **Dependencies**: ICU plural APIs (`plurrule.h`, `upluralrules.h`), number formatting internals (`number_decimalquantity.h`, formatted number/range validators).
- **Integration role**: Bridge between C consumers and C++ plural engine, including formatted-number-aware plural selection.
- **Risks**:
  - Heavy reliance on casts (`reinterpret_cast`/C casts) and caller-provided pointers.
  - Behavior depends on formatter type (`DecimalFormat` vs other `NumberFormat`), which can change plural outcomes.
- **Study notes**: Focus on `uplrules_selectFormatted` and `uplrules_selectForRange`; these are the modern entry points for precision/range-aware plural logic.

---

### `sources/gaming/wine/libs/icui18n/uregex.cpp`
- **Purpose**: Full C API surface for ICU regex engine: compile, set input, match/find, groups, replacement, split, limits/callbacks.
- **Key symbols/config**:
  - Compile guard: `#if !UCONFIG_NO_REGULAR_EXPRESSIONS`.
  - Internal state carrier: `RegularExpression` (magic tag, shared `RegexPattern`, `RegexMatcher`, text ownership flags).
  - Central validator: `validateRE(...)` checks status, handle validity, optional text state.
  - Core replacement/split logic implemented in `RegexCImpl` helpers.
- **Dependencies**: ICU C++ regex (`RegexPattern`, `RegexMatcher`), `UText`, ICU memory/atomic/mutex utilities.
- **Integration role**: Main adapter that exposes ICU regex functionality to C ABI users while preserving ICU matcher behavior.
- **Risks**:
  - Complex manual buffer/status propagation (`U_BUFFER_OVERFLOW_ERROR` preflighting) is easy to misuse.
  - Mixed text ownership (`fOwnsText`, `fText`) and lazy extraction paths can create subtle lifetime assumptions.
  - Many APIs assume caller passes initialized output pointers (`callback/context` getters, group buffers).
- **Study notes**: Trace `uregex_replaceAll` -> `uregex_appendReplacement` -> `uregex_appendTail`; this is the most error-prone path and explains ICU’s preflight semantics.

---

### `sources/gaming/wine/libs/icui18n/uregexc.cpp`
- **Purpose**: Convenience entry point `uregex_openC` for UTF-8/char* patterns, delegating to UTF-16 regex open.
- **Key symbols/config**:
  - Guarded by `!UCONFIG_NO_CONVERSION && !UCONFIG_NO_REGULAR_EXPRESSIONS`.
  - Converts via `UnicodeString patString(pattern)`.
- **Dependencies**: `UnicodeString`, `uregex_open`.
- **Integration role**: Keeps conversion-dependent API isolated from core regex implementation.
- **Risks**: Minimal; conversion correctness and null input handling are primary concerns.
- **Study notes**: Small shim file; useful when mapping C callers that provide narrow strings.

---

### `sources/gaming/wine/libs/icui18n/uregion.cpp`
- **Purpose**: C API wrappers for ICU `Region` lookup/navigation and metadata retrieval.
- **Key symbols/config**:
  - Guard: `#if !UCONFIG_NO_FORMATTING`.
  - APIs include code/numeric lookup, containment, type/code getters, and region enumerations.
  - `uregion_areEqual` compares pointer identity.
- **Dependencies**: ICU `Region`, `StringEnumeration`/`UEnumeration`.
- **Integration role**: Exposes region model to C ABI without copying region objects.
- **Risks**:
  - Pointer-identity equality may surprise users expecting semantic equality.
  - Minimal explicit null/status checks in wrapper methods; correctness relies on upstream ICU behavior/caller discipline.
- **Study notes**: Region objects are effectively shared/managed by ICU; wrappers mostly forward calls.

---

### `sources/gaming/wine/libs/icui18n/usearch.cpp`
- **Purpose**: ICU string-search engine implementation (collation-aware substring search, forward/backward, canonical/exact, overlap, boundary handling).
- **Key symbols/config**:
  - Guard: `#if !UCONFIG_NO_COLLATION && !UCONFIG_NO_BREAK_ITERATION`.
  - Global normalization helper: `g_nfcImpl` initialized via `initializeFCD`.
  - Pattern preprocessing: `initializePatternCETable`, `initializePatternPCETable`.
  - Matching core: `usearch_search`, `usearch_searchBackwards`, CE comparison `compareCE64s`.
  - CE ring buffer helper: `CEIBuffer`.
- **Dependencies**: Collation elements (`UCollationElements`), processed CE iterator (`UCollationPCE`), break iterators, normalization (`Normalizer2`), low-level UTF-16 helpers.
- **Integration role**: Core algorithmic engine behind C `usearch_*` API used for locale-sensitive searching.
- **Risks**:
  - Highly stateful object (`USearch` flags, offsets, direction switches); wrong call order can produce confusing outcomes.
  - Many boundary/normalization edge cases (combining marks, expansions, grapheme boundaries).
  - Manual buffer growth helpers (`addTouint32_tArray`/`addTouint64_tArray`) and iterator reuse increase maintenance complexity.
- **Study notes**: Start from `usearch_next`/`usearch_previous`, then dive into `usearch_search`; understanding CE-space vs text-index-space mapping is critical.

---

### `sources/gaming/wine/libs/icui18n/uspoof.cpp`
- **Purpose**: Public C API for spoof detection/confusables checks, skeleton generation, allowed sets/locales, and check-result objects.
- **Key symbols/config**:
  - Guard: `#if !UCONFIG_NO_NORMALIZATION`.
  - One-time globals: `gInclusionSet`, `gRecommendedSet`, `gNfdNormalizer` via `umtx_initOnce`.
  - Entry points: `uspoof_open*`, `uspoof_check*`, `uspoof_areConfusable*`, `uspoof_getSkeleton*`.
  - Internal check pipeline: `checkImpl(...)`.
- **Dependencies**: `SpoofImpl`/`SpoofData`, Unicode normalization, UnicodeSets, script logic.
- **Integration role**: Stable C-facing security API for identifier spoof/confusable analysis built atop internal C++ engine.
- **Risks**:
  - Global static initialization/cleanup ordering matters.
  - Check behavior depends heavily on enabled bitmask (`fChecks`) and restriction-level/char-limit configuration.
  - UTF-8 wrappers rely on conversion and may hide invalid input edge behavior behind ICU status.
- **Study notes**: `checkImpl` is the operational core for restriction, mixed-numerics, hidden overlay, char limit, and invisible-mark checks.

---

### `sources/gaming/wine/libs/icui18n/uspoof_build.cpp`
- **Purpose**: Builder-only API to compile textual confusables data into runtime spoof structures.
- **Key symbols/config**:
  - Guard: `#if !UCONFIG_NO_NORMALIZATION` and runtime check for `UCONFIG_NO_REGULAR_EXPRESSIONS`.
  - Main entry: `uspoof_openFromSource(...)`.
  - Delegates build to `ConfusabledataBuilder::buildConfusableData`.
- **Dependencies**: `SpoofImpl`, `SpoofData`, regex parsing (through builder), spoof conf builder module.
- **Integration role**: Optional tooling path; separable from runtime-only spoof checking.
- **Risks**:
  - Disabled/unsupported when regex unavailable.
  - Error reporting is coarse (`errorType`, `UParseError` line).
- **Study notes**: This file is orchestration glue; heavy parsing/build logic is in `uspoof_conf.cpp`.

---

### `sources/gaming/wine/libs/icui18n/uspoof_conf.cpp`
- **Purpose**: Implements compilation of `confusables.txt`-style source data into compact runtime confusable tables.
- **Key symbols/config**:
  - Guards: regex + normalization must be enabled.
  - Build helpers: `SPUString`, `SPUStringPool`, `ConfusabledataBuilder`.
  - Regex-driven parser (`fParseLine`, `fParseHexNum`) for line and hex-token parsing.
  - Final emitter: `outputData(...)` populates `SpoofDataHeader` sections.
- **Dependencies**: ICU regex C API, UnicodeString/UnicodeSet, hash/vector containers, `SpoofImpl` internals.
- **Integration role**: Data-generation backend feeding `SpoofData` used at runtime by spoof checks.
- **Risks**:
  - Builder complexity + manual memory management + regex parsing increases failure surface.
  - Assumptions like mapping length limits and sorted-key invariants are enforced via asserts/status.
- **Study notes**: Key pipeline is parse -> intern strings -> build key/value vectors -> flatten into `SpoofData` binary layout.

---

### `sources/gaming/wine/libs/icui18n/uspoof_conf.h`
- **Purpose**: Internal declarations for spoof confusable-data builder classes and interfaces.
- **Key symbols/config**:
  - Guards mirror build requirements: normalization + regex.
  - Declares `SPUString`, `SPUStringPool`, `ConfusabledataBuilder`.
  - Builder API: `ConfusabledataBuilder::buildConfusableData(...)`.
- **Dependencies**: `uregex.h`, `uhash.h`, `uspoof_impl.h`, ICU container types.
- **Integration role**: Internal contract between builder entrypoint (`uspoof_build.cpp`) and implementation (`uspoof_conf.cpp`).
- **Risks**:
  - Header still declares some legacy/private methods not central to current flattened-table approach; can confuse maintenance.
- **Study notes**: Good map of builder-owned intermediate structures and lifecycle.

---

### `sources/gaming/wine/libs/icui18n/uspoof_impl.cpp`
- **Purpose**: Core spoof engine internals: checker object model, restriction/script logic, confusable data storage/loading/refcounting, and data swapping.
- **Key symbols/config**:
  - Guard: `#if !UCONFIG_NO_NORMALIZATION`.
  - Core classes: `SpoofImpl`, `CheckResult`, `SpoofData`.
  - Default data loading via `udata_openChoice` (`confusables` data) with one-time init and cleanup.
  - Data lookup path: `SpoofData::confusableLookup` binary search over compiled key/value/string tables.
  - Binary portability API: `uspoof_swap`.
- **Dependencies**: Unicode props/scripts/sets, data loading (`udata`), atomic refcounts, spoof header format (`SpoofDataHeader`).
- **Integration role**: Central runtime implementation behind all public `uspoof_*` APIs.
- **Risks**:
  - Correctness depends on data format/version validation and binary layout offsets.
  - Manual refcounted shared data (`SpoofData`) and ownership flags (`fDataOwned`) must stay consistent.
  - `reserveSpace` realloc-based builder path can invalidate pointers if not immediately reinitialized (handled via `initPtrs`, but easy to break in future edits).
- **Study notes**: Most important internals for behavior are `getRestrictionLevel`, `getResolvedScriptSet*`, `findHiddenOverlay`, and `SpoofData::confusableLookup`.

