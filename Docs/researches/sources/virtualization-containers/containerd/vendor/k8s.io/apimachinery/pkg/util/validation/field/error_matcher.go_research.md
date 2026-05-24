# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/validation/field/error_matcher.go

Source group: `group-029355-5db49dcb3c13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/validation/field/error_matcher.go`

- **Purpose**
  - Provides `ErrorMatcher`, a configurable comparator/test helper for `*field.Error` and `ErrorList`, mainly for validation tests.
  - Supports strict matching and flexible matching (type/field/value/origin/detail/stability/source), including field-path normalization across API versions.

- **Important symbols / configuration**
  - `NormalizationRule{Regexp, Replacement}`: precompiled regex rewrite rules for field paths.
  - `ErrorMatcher` flags:
    - `matchType`, `matchField`, `matchValue`, `matchOrigin`, `matchSource`, `matchValidationStabilityLevel`
    - `matchDetail func(want, got string) bool`
    - `requireOriginWhenInvalid`
    - `normalizationRules []NormalizationRule`
  - Builder-style methods: `ByType`, `ByField`, `ByFieldNormalized`, `ByValue`, `ByOrigin`, `RequireOriginWhenInvalid`, `BySource`, `ByValidationStabilityLevel`, and detail modes (`ByDetailExact|Substring|Regexp`).
  - `Exactly()` enables strict checks (`type+field+value+origin+detail exact`).
  - `Test(tb, want, got)` consumes matches and reports unmatched/duplicate errors.

- **Dependencies**
  - Standard: `fmt`, `reflect`, `regexp`, `strings`.
  - Internal coupling: relies on `Error`, `ErrorTypeInvalid`, `ErrorList` from `errors.go`.

- **Integration role**
  - Acts as a test-time abstraction layer so callers can assert validation outcomes without hard-coding exact wording/order/count in some modes (especially `ByOrigin`).
  - Normalization bridges field path shape changes between old API versions and internal/latest format.

- **Risks**
  - `ByDetailRegexp` uses `regexp.MustCompile(want)` at match time; invalid `want` regex will panic tests.
  - Normalization applies only first matching rule and only to `got`; overlapping/incorrect rule ordering can hide mismatches.
  - `ByOrigin` multi-match semantics can intentionally consume multiple `got` entries; if misunderstood, may mask count expectations.

- **Study notes**
  - Read `Test()` carefully: duplicate detection is done with `exactly.Render(g)` before matching.
  - `Render()` is diagnostic-focused and may show normalized field as `Field="normalized" (aka "raw")`.
  - Value matching uses `reflect.DeepEqual`; pointer/value nuances matter.

---

### FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/validation/field/errors.go`

- **Purpose**
  - Defines core field-validation error model (`Error`), error kinds (`ErrorType`), constructors (`Invalid`, `Required`, etc.), and list utilities (`ErrorList`).
  - Centralizes human-readable error formatting and machine-readable metadata (origin, declarative coverage, stability level, imperative source).

- **Important symbols / configuration**
  - `type Error` fields:
    - Core: `Type`, `Field`, `BadValue`, `Detail`
    - Metadata: `Origin`, `CoveredByDeclarative`, `FromImperative`, `ValidationStabilityLevel`
  - `ErrorType` constants map to canonical categories (`FieldValueInvalid`, `FieldValueTooMany`, etc.).
  - `ValidationStabilityLevel` enum (`unknown/alpha/beta`) with `IsAlpha/IsBeta`, `MarkAlpha/MarkBeta`.
  - Constructors for common validation failures: `TypeInvalid`, `NotFound`, `Required`, `Duplicate`, `Invalid`, `NotSupported`, `Forbidden`, `TooLong`, `TooLongCharacters`, `TooMany`, `TooFew`, `TooShort`, `InternalError`.
  - `ErrorList` helpers:
    - Metadata bulk ops: `WithOrigin`, `MarkCoveredByDeclarative`, `PrefixDetail`, `MarkAlpha/Beta`, `MarkFromImperative`
    - Filtering/aggregation: `ToAggregate`, `Filter`, `ExtractCoveredByDeclarative`, `RemoveCoveredByDeclarative`
    - `NewErrorTypeMatcher` for generic utilerrors filtering.

- **Dependencies**
  - Standard: `encoding/json`, `fmt`, `strconv`, `strings`.
  - Kubernetes libs: `k8s.io/apimachinery/pkg/util/errors` and `k8s.io/apimachinery/pkg/util/sets`.
  - Uses `*Path` from `path.go` for field-path string generation.

- **Integration role**
  - This is the foundational data contract used by validators and by matcher/test utilities (`error_matcher.go`).
  - `ToAggregate` deduplicates by rendered message, enabling integration with broader Kubernetes error aggregation patterns.

- **Risks**
  - `fromAggregate` type-asserts each error to `*Error`; passing non-`*Error` aggregates into this path will panic.
  - `ErrorBody()` may expose complex `BadValue` serialization details (JSON/Stringer/`%#v` fallback), which can affect test stability if assertions depend on full strings.
  - Deduplication in `ToAggregate` is message-based, not structural; distinct errors with identical messages collapse.

- **Study notes**
  - `omitValue` sentinel controls whether value text is printed for certain types (used by `TooMany` negative actual handling).
  - `ErrorTypeTypeInvalid` stringifies to same message as `ErrorTypeInvalid` (“Invalid value”), but remains distinct machine type.
  - Origin guidance in comments is important for stable tests and declarative/imperative parity checks.

---

### FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/validation/field/path.go`

- **Purpose**
  - Implements field-path construction/serialization (`Path`) used by validation errors to pinpoint nested fields and indexed/map entries.

- **Important symbols / configuration**
  - `Path` node structure: `name`, `index`, `parent` (linked list from leaf to root).
  - Constructors and builders:
    - `NewPath(name, moreNames...)`
    - `Child(name, moreNames...)`
    - `Index(int)` and `Key(string)` for subscripts
    - `Root()`
  - Options utility:
    - `PathOption`, `WithPath`, `ToPath` (small option-plumbing helper).
  - `String()` renders dotted path and bracketed indices/keys, e.g. `spec.containers[0].image`.

- **Dependencies**
  - Standard: `bytes`, `fmt`, `strconv`.
  - No external Kubernetes package imports; this is a low-level utility within `field`.

- **Integration role**
  - Feeds `Error.Field` strings in `errors.go`; those strings are later matched/normalized by `error_matcher.go`.
  - Provides canonical formatting conventions for field references across validators.

- **Risks**
  - `Key(string)` does not quote/escape key text; unusual key contents may render ambiguously.
  - `String()` returns `"<nil>"` for nil path; callers relying on empty string semantics could mis-handle this.
  - Path immutability is by convention; chain methods return new nodes referencing parent pointers.

- **Study notes**
  - Internal representation is leaf-oriented; `String()` reverses collected chain to root-first output.
  - `Child()` builds a detached chain then attaches root parent to receiver; useful for bulk child segments in one call.

