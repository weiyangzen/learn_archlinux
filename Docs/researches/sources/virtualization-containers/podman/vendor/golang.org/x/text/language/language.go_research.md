# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/language/language.go

Source group: `group-035893-6d6052ef213b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `coverage.go`
- **Purpose**: Defines a `Coverage` abstraction for i18n service capability reporting (supported tags/bases/scripts/regions), plus helper implementations.
- **Important symbols/config**:
  - `type Coverage interface` (`Tags`, `BaseLanguages`, `Scripts`, `Regions`).
  - `Supported Coverage = allSubtags{}`: global coverage over all known subtags (except undefined values).
  - `type coverage struct` + `NewCoverage(list ...interface{})`: flexible builder from slices/functions.
  - `BaseLanguages()` fallback logic derives bases from `Tags()` when bases are not provided.
- **Dependencies**:
  - `golang.org/x/text/internal/language` for counts and base-language iteration.
  - `sort` for base-language dedupe/sort.
- **Integration role**: Utility layer for packages that need to declare locale coverage without implementing a full custom type.
- **Risks**:
  - `NewCoverage` panics on unsupported argument types.
  - Returned slices come directly from provided funcs/slices; mutability/aliasing depends on caller discipline.
  - `Tags()` for `Supported` is intentionally `nil`, which callers must treat as “not enumerated,” not “empty support.”
- **Study notes**:
  - Fallback derivation for bases is sorted + deduped by internal `langID`.
  - TODOs indicate missing coverage dimensions (variants, numbering systems, CLDR levels).

## `doc.go`
- **Purpose**: Package-level conceptual guide for BCP 47 tags and matching behavior.
- **Important symbols/config**:
  - Documents `NewMatcher`, `MatchStrings`, canonicalization philosophy, and result-index usage.
- **Dependencies**: Documentation-only; no runtime behavior.
- **Integration role**: Defines expected usage contract across `x/text` locale-aware packages.
- **Risks**:
  - Examples/descriptions can diverge from implementation over time.
- **Study notes**:
  - Explicitly notes returned matched tag may carry user settings and differ from raw supported tag; index is the stable linkage to app-specific data.

## `language.go`
- **Purpose**: Core public types/APIs for language tags, canonicalization, decomposition, inference, extensions, and region/script/base helpers.
- **Important symbols/config**:
  - `type Tag compact.Tag`; wrapper over compact/internal representation.
  - `CanonType` bitmask (`Deprecated*`, `SuppressScript`, `Legacy`, `Macro`, `CLDR`, composites like `Default`, `All`).
  - `canonicalize(c, t)` central transform logic.
  - Inference APIs with confidence: `Base()`, `Script()`, `Region()`.
  - Extension APIs: `Extension`, `ParseExtension`, `TypeForKey`, `SetTypeForKey`.
  - Compact-index API: `NumCompactTags`, `CompactIndex`.
  - Subtag types: `Base`, `Script`, `Region`, `Variant` plus parse/string helpers.
- **Dependencies**:
  - `internal/language` for parse/maximize/canonical tables.
  - `internal/language/compact` for compact tag encoding and parent/index logic.
- **Integration role**: Main façade used by consumers and by matcher/parser code in this package.
- **Risks**:
  - Canonicalization choices deviate in places from CLDR defaults unless `CLDR` flag set.
  - Inferred values are probabilistic (`Low`/`High` confidence), not guaranteed true locale intent.
  - Some APIs depend on generated/internal data; behavior can shift when tables update.
- **Study notes**:
  - Fast-path keeps compact tags unchanged when canonicalization yields no changes.
  - Special-case mappings (`sh`, `mo`, `no`/`nb`, `Qaai`) are embedded in logic.

## `match.go`
- **Purpose**: Implements language matching engine (`Matcher`) over preferred vs supported tags with confidence and tie-break rules.
- **Important symbols/config**:
  - `type Matcher`, `NewMatcher`, `MatchStrings`, `Comprehends`.
  - `MatchOption` currently includes `PreferSameScript`.
  - Internal types: `matcher`, `matchHeader`, `haveTag`, `bestMatch`.
  - Core flow: precompute index (`newMatcher`) -> select best (`getBest`) -> tie-break (`bestMatch.update`).
  - `ErrMissingLikelyTagsData` exported sentinel.
- **Dependencies**:
  - `internal/language` for tags, builder, alias maps, maximize/canonical data.
  - Generated tables from `tables.go`: `matchLang`, `matchScript`, `matchRegion`, `paradigmLocales`, `regionToGroups`.
- **Integration role**: Locale negotiation engine for application/user language preference handling.
- **Risks**:
  - Complexity-heavy ranking/tie-break code is correctness-sensitive.
  - Matching ignores extensions for scoring, then reapplies user extensions; subtle behavior if callers expect extension-sensitive matching.
  - Behavior depends on static CLDR-derived data; table version drift changes outcomes.
- **Study notes**:
  - Uses pinning heuristics (language/region-group) to stabilize preference interpretation.
  - Canonicalization and CLDR equivalence are pre-expanded to reduce runtime lookups.

## `parse.go`
- **Purpose**: Parsing/composition APIs for tags and `Accept-Language` headers.
- **Important symbols/config**:
  - `ValueError` interface for “well-formed but unknown” subtags.
  - `Parse`, `CanonType.Parse` with panic recovery to `ErrSyntax`.
  - `Compose`, `CanonType.Compose` + `update` multiplexer over parts (`Tag`, `Base`, `Script`, `Region`, `Variant`, `Extension`, slices, `error`).
  - `ParseAcceptLanguage` returns sorted tags/weights; removes weight `<= 0`.
  - Guardrails: `errTagListTooLarge` if hyphen count > 1000, `errInvalidWeight`.
  - `acceptFallback` map for common non-BCP inputs (`english`, `deutsch`, `*`, etc.).
- **Dependencies**:
  - `internal/language` parse/builder/canonicalization internals.
  - `sort`, `strconv`, `strings`.
- **Integration role**: Input boundary for external locale strings and header negotiation; feeds matcher.
- **Risks**:
  - Partial/permissive parsing may still return data with an error; callers must check `err`.
  - Fallback map is intentionally narrow and opinionated.
  - `update` silently ignores unsupported part types (no default error path), so bad inputs can fail “quietly” except for explicit invalid variant/extension.
- **Study notes**:
  - `Compose` can merge/overwrite in nontrivial ways (especially `-u` extension semantics delegated to builder behavior).
  - Stable sort preserves original order for equal q-values.

## `tables.go`
- **Purpose**: Generated CLDR-derived lookup constants/tables used by matching/canonicalization heuristics.
- **Important symbols/config**:
  - `CLDRVersion = "32"`.
  - Internal ID constants for languages/regions/scripts (e.g., `_en`, `_GB`, `_Latn`).
  - Matching datasets: `matchLang`, `matchScript`, `matchRegion`.
  - Region grouping/paradigm locale data: `regionToGroups`, `paradigmLocales`.
- **Dependencies**: Generated artifact; consumed by runtime logic in `match.go` and other files.
- **Integration role**: Data backbone for intelligibility and regional distance calculations.
- **Risks**:
  - CLDR v32 is old relative to modern CLDR releases; locale relationships may be outdated.
  - Manual edits are unsafe (`DO NOT EDIT`); regeneration process must be trusted.
- **Study notes**:
  - Compact binary-like tables prioritize runtime size/speed over readability.
  - Checksum comment provides quick integrity signal for generated content.

## `tags.go`
- **Purpose**: Convenience constructors (`MustParse*`) and exported predefined common `Tag` variables.
- **Important symbols/config**:
  - Panic-on-error helpers: `MustParse`, `CanonType.MustParse`, `MustParseBase/Script/Region`.
  - Canonical exported tags (`English`, `AmericanEnglish`, `Chinese`, etc.) sourced from `compact`.
  - `Und`/`und` root/undefined tag values.
- **Dependencies**:
  - `internal/language/compact` static tag constants.
- **Integration role**: Ergonomic API for initialization-time literals and common language constants.
- **Risks**:
  - `MustParse*` panics; safe for static init/tests, unsafe for untrusted runtime input.
  - Predefined tag set is curated, not exhaustive.
- **Study notes**:
  - Constants are variables (`var`), not `const`, because `Tag` is structured data.
  - Good entry point for app code that needs readable locale defaults without string parsing at call sites.

