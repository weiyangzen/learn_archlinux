# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/language.go

Source group: `group-037669-2f8254d26843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/coverage.go`
- **Purpose**: Defines `Coverage` abstraction for i18n capability reporting (`Tags`, `BaseLanguages`, `Scripts`, `Regions`) and helper constructor `NewCoverage` for partial implementations.
- **Important symbols/config**:
  - `Coverage` interface.
  - `Supported` (`allSubtags{}`) returns all known base/script/region subtags; `Tags()` is intentionally `nil`.
  - `coverage` struct stores optional providers (`func() []T`) and derives bases from tags when bases are missing.
  - `NewCoverage(list ...interface{})` accepts `[]T` or `func() []T` for `Tag/Base/Script/Region`; panics on unsupported types.
- **Dependencies**: `golang.org/x/text/internal/language` (counts and base list), `sort`, `fmt`.
- **Integration role**: Used by locale-aware packages to declare supported language scope without implementing all methods manually.
- **Risks**:
  - `NewCoverage` is runtime type-driven; wrong argument type triggers panic.
  - Derived base dedup logic relies on sort+linear dedup; caller-provided slices are not defensively copied if returned via closure.
- **Study notes**: If you need stable/immutable coverage snapshots, cache and copy returned slices at call sites.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/doc.go`
- **Purpose**: Package-level behavior contract and usage guidance for BCP 47 matching/canonicalization.
- **Important symbols/config**:
  - Documents matcher workflow (`NewMatcher`, `MatchStrings`).
  - Emphasizes using a single matched tag across all locale-sensitive services.
  - Explains that returned matched tag may carry user settings and differ from supported literal tag; index return value is for mapping app data.
- **Dependencies**: Documentation-only file; references BCP 47 and CLDR semantics conceptually.
- **Integration role**: Canonical reference for how callers should combine parser/matcher APIs.
- **Risks**: Behavior expectations here may differ from older assumptions (e.g., preservation vs aggressive canonicalization).
- **Study notes**: Treat this as normative API intent before reading matcher internals.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/language.go`
- **Purpose**: Core types and operations for tags/subtags, canonicalization, inference, extensions, and compact indexing.
- **Important symbols/config**:
  - `Tag` wrapper over `internal/language/compact.Tag`.
  - `CanonType` bitmask (`Deprecated*`, `SuppressScript`, `Legacy`, `Macro`, `CLDR`, presets `Default`, `All`, etc.).
  - `canonicalize` implements canonicalization rules and special cases (`sh`, `mo`, `nb/no` CLDR handling).
  - Inference APIs: `Base()`, `Script()`, `Region()` returning `(value, Confidence)`.
  - Extension APIs: `Extension`, `ParseExtension`, `TypeForKey`, `SetTypeForKey`.
  - Subtag types: `Base`, `Script`, `Region`, `Variant` plus parse/string helpers.
- **Dependencies**: `internal/language`, `internal/language/compact`, `strings`.
- **Integration role**: Foundation consumed by parsing, matching, and all higher-level locale packages.
- **Risks**:
  - Inference methods rely on likely-subtags/maximization and are explicitly “subject to change.”
  - Canonicalization flags materially alter output semantics; wrong flag choice can change matching/storage behavior.
  - Some TODOs indicate known future behavior shifts.
- **Study notes**: Distinguish raw tag contents (`Raw`) from inferred values (`Base/Script/Region`) when debugging locale bugs.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/match.go`
- **Purpose**: Implements language matching engine (`Matcher`) with confidence scoring, tie-breakers, and CLDR-derived intelligibility/region heuristics.
- **Important symbols/config**:
  - Public API: `MatchOption`, `PreferSameScript`, `MatchStrings`, `Matcher`, `NewMatcher`, `Comprehends`.
  - Core structs: `matcher`, `matchHeader`, `haveTag`, `bestMatch`.
  - `newMatcher` builds indexed/pre-expanded structures including canonical aliases and mutual intelligibility edges.
  - `Match` preserves some user preferences in result (`u` extensions, region hints via `rg` key).
  - `init` precomputes `notEquivalent` and maximizes paradigm locale regions.
- **Dependencies**: `internal/language`, generated tables (`matchLang`, `matchScript`, `matchRegion`, `paradigmLocales`, `regionToGroups`), `strings`, `errors`.
- **Integration role**: Primary runtime selector between user language preferences and app-supported locales.
- **Risks**:
  - Heuristic-heavy tie-breaking can be non-obvious; changes in CLDR tables may alter match results.
  - Fallback script preference (`preferSameScript`) defaults true and can affect unexpected matches.
  - Matching currently compares extensions in `equalsRest` (TODO says this is not ideal).
- **Study notes**: For regressions, inspect `bestMatch.update` path and pre-expansion in `newMatcher` before suspecting parser issues.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/parse.go`
- **Purpose**: Parsing/composition utilities for BCP 47 tags and `Accept-Language` headers.
- **Important symbols/config**:
  - `Parse`/`CanonType.Parse`: parse then canonicalize by selected `CanonType`.
  - `Compose`/`CanonType.Compose`: build tags from typed parts via `language.Builder`.
  - `ValueError` interface marks well-formed-but-unknown subtags.
  - `ParseAcceptLanguage` parses entries + `q` weights, drops `q<=0`, stable-sorts by weight.
  - Guards: panic recovery to `ErrSyntax`, and `errTagListTooLarge` when `-` count exceeds 1000.
  - `acceptFallback` supports non-standard tokens (`english`, `deutsch`, `*`, etc.).
- **Dependencies**: `internal/language`, `strings`, `strconv`, `sort`, `errors`.
- **Integration role**: Input normalization boundary for HTTP headers and direct tag strings before matcher use.
- **Risks**:
  - Permissive header parsing plus fallback aliases may accept inputs stricter parsers reject.
  - `update` ignores unsupported part types silently except through prior errors; callers must pass typed parts correctly.
- **Study notes**: For header issues, verify both parsed tags and sorted `q` outputs, not just final matcher result.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/tables.go`
- **Purpose**: Generated CLDR-backed constants and matching tables consumed by matching/canonicalization internals.
- **Important symbols/config**:
  - `CLDRVersion = "32"`.
  - Key numeric constants for selected languages/regions/scripts (`_en`, `_US`, `_Latn`, etc.).
  - Heuristic datasets: `regionToGroups`, `paradigmLocales`, `matchLang`, `matchScript`, `matchRegion`.
- **Dependencies**: No imports; data-only file generated from upstream tooling.
- **Integration role**: Parameterizes matcher behavior; changing tables changes runtime matching outcomes.
- **Risks**:
  - Regeneration from newer CLDR can cause broad behavior drift.
  - Manual edits are forbidden and fragile (`DO NOT EDIT`).
- **Study notes**: Treat as versioned model data; if behavior changes, compare table diffs and `CLDRVersion` first.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/language/tags.go`
- **Purpose**: Convenience constructors (`MustParse*`) and exported predefined language `Tag` constants.
- **Important symbols/config**:
  - `MustParse`, `CanonType.MustParse`, `MustParseBase/Script/Region` panic on parse errors.
  - `Und`/`und` root tag definitions.
  - Large set of predefined tags mapped from `compact` package (e.g., `English`, `AmericanEnglish`, `TraditionalChinese`).
- **Dependencies**: `golang.org/x/text/internal/language/compact`.
- **Integration role**: Ergonomic API surface for compile-time/static language selection in applications and tests.
- **Risks**:
  - `MustParse*` panics are unsafe for untrusted input paths.
  - Predefined constants depend on compact table mappings; upstream changes can affect exact tag identity.
- **Study notes**: Prefer non-panicking parse APIs at runtime boundaries; use predefined tags for stable app defaults.

