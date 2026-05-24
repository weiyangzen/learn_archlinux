# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/language.go

Source group: `group-037664-317534010d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/common.go`
- **Purpose:** Shared enum definitions used by generated tables and runtime language normalization code.
- **Important symbols/config:** `AliasType` with `Deprecated`, `Macro`, `Legacy`, and sentinel `AliasTypeUnknown = -1`.
- **Dependencies:** None beyond package scope.
- **Integration role:** `lookup.go`/table-driven canonicalization uses these alias categories to describe why a mapping happened.
- **Risks:** Enum values are positional (`iota`); generator/runtime must stay aligned.
- **Study notes:** Treat as schema contract between generated data (`AliasTypes`) and normalization logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact.go`
- **Purpose:** Compact reversible encoding of `(language, script, region)` into a `uint32`.
- **Important symbols/config:** `CompactCoreInfo`, `GetCompactCore`, `Tag()`. Bit layout is language in high bits, script middle, region low bits.
- **Dependencies:** `Tag`, `Language`, `Script`, `Region`, and `langNoIndexOffset`.
- **Integration role:** Fast keying/indexing for core-tag identity without extensions/variants.
- **Risks:** Hardcoded bit widths; invalid if ID ranges outgrow assumptions.
- **Study notes:** `GetCompactCore` fails when `LangID > langNoIndexOffset`, so not every internal language ID is encodable.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compose.go`
- **Purpose:** Mutable builder for constructing normalized `Tag` values from parts.
- **Important symbols/config:** `Builder`, `Make`, `SetTag`, `AddExt`, `SetExt`, `AddVariant`, `Clear*`, `sortVariants`.
- **Dependencies:** `Tag` internals (`pVariant`, `pExt`, `genCoreBytes`), parser (`parse`), `variantIndex`, `sort`, `strings`.
- **Integration role:** Backend helper for higher-level compose APIs; enforces extension/variant ordering.
- **Risks:** Assumes valid extension strings (`e[0]` access); malformed input can panic if caller violates contract.
- **Study notes:** `Make` reparses assembled bytes to ensure canonical internal structure.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/coverage.go`
- **Purpose:** Enumerates all supported base languages from internal tables.
- **Important symbols/config:** `BaseLanguages()`, `NumLanguages`, `langNoIndexOffset`, `langNoIndex`, `nonCanonicalUnd`.
- **Dependencies:** Generated tables in `tables.go`.
- **Integration role:** Coverage/introspection utility over internal language inventory.
- **Risks:** Tight coupling to table encoding format (bitset traversal).
- **Study notes:** Explicitly avoids duplicate `"und"` via `nonCanonicalUnd` skip logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/language.go`
- **Purpose:** Core `Tag` model and high-level operations for parsing output, formatting, parent fallback, region/script/base helpers, and Unicode extension key/type mutation.
- **Important symbols/config:** `Tag` fields (`LangID`, `ScriptID`, `RegionID`, `pVariant`, `pExt`, `str`), sizing constants (`maxCoreSize`, etc.), `Parent`, `RemakeString`, `SetTypeForKey`, `TypeForKey`, parse helpers (`ParseBase/Script/Region`), `Region` methods (`Contains`, `TLD`, `Canonicalize`), `Variant`.
- **Dependencies:** Parsing/matching helpers (`parse`, `addTags`, `nextExtension`, `variantIndex`), generated tables (`parents`, region tables), stdlib `errors`, `fmt`, `strings`.
- **Integration role:** Central behavior layer used by callers and by other internal files; bridges raw IDs and canonical BCP 47 strings.
- **Risks:** Multiple string-slice/index manipulations; correctness depends on maintained `pVariant/pExt` invariants.
- **Study notes:** `str` is optional cache-like storage; many methods operate on compact IDs when possible and only materialize/adjust string when needed.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/lookup.go`
- **Purpose:** Low-level ID lookup/canonicalization for language/script/region subtags, plus grandfathered tag mapping.
- **Important symbols/config:** `Language`, `Region`, `Script` types; `getLangISO2/ISO3`, `getRegionISO2/ISO3/M49`, `normLang`, `normRegion`, `grandfatheredMap`, `altTags`.
- **Dependencies:** `golang.org/x/text/internal/tag` index utilities, generated tables (`lang`, `langNoIndex`, `regionISO`, `fromM49`, alias maps, alt-code tables).
- **Integration role:** Parsing pipeline’s conversion engine from token bytes to internal IDs and normalized legacy replacements.
- **Risks:** Heavy dependence on generated table consistency; numeric encodings and offsets are easy to break if table schema changes.
- **Study notes:** Handles canonical and non-canonical forms, including ISO3 alternatives and grandfathered/legacy tags.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/match.go`
- **Purpose:** Implements likely-subtag maximize/minimize behavior and related matching heuristics.
- **Important symbols/config:** `ErrMissingLikelyTagsData`, `Maximize`, `addLikelySubtags`, `addTags`, `minimizeTags`, helper setters and `specializeRegion`.
- **Dependencies:** Generated likely-subtag datasets (`likelyLang`, `likelyScript`, `likelyRegion`, group tables), region containment logic.
- **Integration role:** Locale inference/canonicalization backbone (fills missing script/region/language and computes reduced canonical forms).
- **Risks:** Heuristic branching is table-driven and complex; subtle regressions possible when CLDR data or flags change.
- **Study notes:** Behavior intentionally deviates from strict spec in specific branch (documented in comment referencing tests).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/parse.go`
- **Purpose:** Full BCP 47 parser with normalization, duplicate handling, and partial-recovery behavior.
- **Important symbols/config:** `ErrSyntax`, `ErrDuplicateKey`, `ValueError`, `scanner` state machine, `Parse`, `parseTag`, `parseVariants`, `parseExtensions`, `parseExtension`.
- **Dependencies:** `lookup.go` converters, `tag` package comparisons/case-fixing, variant tables, stdlib `bytes/sort/errors/fmt`.
- **Integration role:** Entry point from user input strings to internal `Tag` representation used everywhere else.
- **Risks:** In-place buffer mutation and token gobbling are efficient but intricate; malformed sequences can trigger non-obvious normalization side effects.
- **Study notes:** Unknown but well-formed subtags become `ValueError` while preserving parseable remainder.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/tables.go`
- **Purpose:** Generated data backbone for all lookups, canonicalization, matching, containment, and variant handling.
- **Important symbols/config:** `CLDRVersion = "32"`, counts (`NumLanguages`, `NumScripts`, `NumRegions`), massive tables (`lang`, `script`, `regionISO`, aliases, likely* data, containment graphs, parents, `variantIndex`).
- **Dependencies:** `golang.org/x/text/internal/tag` for compact index representations.
- **Integration role:** Supplies nearly all runtime knowledge; logic files are mostly algorithms over these arrays/maps.
- **Risks:** Vendored/generated snapshot can become stale versus newer CLDR/IANA data; any manual edit is unsafe (`DO NOT EDIT`).
- **Study notes:** Includes checksum and table sizes; useful for integrity checks and understanding memory/lookup tradeoffs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/tags.go`
- **Purpose:** Convenience panic-on-error constructors and root tag declaration.
- **Important symbols/config:** `MustParse`, `MustParseBase`, `MustParseScript`, `MustParseRegion`, `var Und Tag`.
- **Dependencies:** Parsing functions from `language.go`/`parse.go`.
- **Integration role:** Simplifies static initialization paths where invalid data should fail fast.
- **Risks:** `Must*` functions panic by design; unsafe on untrusted input paths.
- **Study notes:** `Und` acts as zero/root language sentinel across the package.

