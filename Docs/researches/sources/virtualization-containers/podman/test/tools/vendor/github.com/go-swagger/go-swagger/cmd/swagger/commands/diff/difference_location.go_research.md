# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/cmd/swagger/commands/diff/difference_location.go

Source group: `group-034938-81f66d2df729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/cmd/swagger/commands/diff/array_diff.go`
- Purpose: tiny DSL helpers to diff string collections (`[]string`, `map[string]interface{}`) into added/deleted/common sets.
- Important symbols/configuration: `fromStringArray(...).DiffsTo(...)`, `fromStringMap(...).DiffsTo(...)`, `Pair{First,Second}` for common-map values.
- Dependencies: Go stdlib only.
- Integration role: foundational utility used across spec comparison passes (tags, media types, schemes, map-key comparisons).
- Risks: output order is nondeterministic (map iteration); array diff treats values as set-like (duplicates collapse); `nil` source array is treated as “all added”.
- Study notes: map diff stores shared keys as value pairs to allow later deep comparison by callers.

### `.../diff/checks.go`
- Purpose: reusable comparison checks for enums, numeric/string constraints, requiredness, ref-target changes, and primitive/type-hierarchy changes.
- Important symbols/configuration: `CompareEnums`, `CompareProperties`, `CompareFloatValues`, `CompareIntValues`, `CheckRefChange`, `CheckStringTypeChanges`, `checkNumericTypeChanges`, `CheckToFromRequired`.
- Dependencies: `fmt`, `strings`, `github.com/go-openapi/spec`, plus helpers from `schema.go`/`type_adapters.go`.
- Integration role: core “rule engine” invoked by `SpecAnalyser.CompareProps`/schema recursion.
- Risks: likely bug in `CheckStringTypeChanges` (`MaxLength` diff compares `MinLength` fields); message in exclusive-minimum removal path prints maximum flags; added-property scan uses `schema2.Properties` (not flattened `propertiesFor`) so `allOf` additions may be underreported.
- Study notes: many checks return early-useful `[]TypeDiff` fragments and are composed by higher-level analyzers.

### `.../diff/compatibility.go`
- Purpose: central policy mapping each `SpecChangeCode` to `Breaking`, `NonBreaking`, or `Warning` by context.
- Important symbols/configuration: `CompatibilityPolicy{ForResponse, ForRequest, ForChange}`, global `compatibility`, `getCompatibilityForChange`.
- Dependencies: internal enums/types only.
- Integration role: called from `SpecDifferences.addDiff` to auto-assign compatibility classification.
- Risks: policy is hardcoded; missing enum keys in request/response maps default to zero-value lookup behavior if not guarded upstream.
- Study notes: `ForChange` acts as override for global/spec-level codes before request/response fallback.

### `.../diff/difference_location.go`
- Purpose: structured location metadata for each diff (URL, method, response code, schema node path).
- Important symbols/configuration: `DifferenceLocation`, method `AddNode`.
- Dependencies: internal `Node`.
- Integration role: location object threaded through all analyzers so emitted diffs are traceable.
- Risks: none major; correctness depends on `Node.Copy()` to avoid accidental shared mutation.
- Study notes: `AddNode` returns a copy, enabling functional-style location extension.

### `.../diff/difftypes.go`
- Purpose: enum/type definitions and JSON serialization for diff codes + compatibility values.
- Important symbols/configuration: `SpecChangeCode` constants, `Compatibility` constants, `toString...`/`toLongString...` maps, marshal/unmarshal helpers.
- Dependencies: `bytes`, `encoding/json`, `fmt`, `log`.
- Integration role: canonical vocabulary used by analyzer, policy, and reporting layers.
- Risks: string map inconsistencies can break round-trip semantics (`DeletedOptionalParam`/`DeletedRequiredParam` mappings look mismatched); unknown enum strings fail unmarshal hard.
- Study notes: `init()` builds reverse lookup maps; `Description()` logs warning when long description missing.

### `.../diff/node.go`
- Purpose: hierarchical node path model for pinpointing where in schema/params a change occurred.
- Important symbols/configuration: `Node{Field,TypeName,IsArray,ChildNode}`, `String`, `AddLeafNode`, `Copy`, `getSchemaDiffNode`.
- Dependencies: `fmt`, `github.com/go-openapi/spec`, schema-type helpers.
- Integration role: attached to `DifferenceLocation` and rendered in report output.
- Risks: fallback `"Unknown type %v"` may produce noisy output for unexpected schema wrappers.
- Study notes: `String()` encodes type context (`field<type>` / `field<array[type]>`) and dotted child traversal.

### `.../diff/reporting.go`
- Purpose: top-level compare entrypoint plus shared reporting/type utilities.
- Important symbols/configuration: `Compare(spec1,spec2)`, `TypeDiff`, `DataDirection`, `numberWideness`, `JSONMarshal`, `prettyprint`, `getParams`.
- Dependencies: stdlib (`bytes`,`encoding/json`,`fmt`,`io`) and `go-openapi/spec`.
- Integration role: orchestrates `SpecAnalyser` execution; provides helpers used by analyzer and output formatting.
- Risks: `numberWideness` only covers known aliases; unknown numeric formats may degrade type-compat classification.
- Study notes: `getParams` applies path-level params first, then operation-level overrides by name.

### `.../diff/schema.go`
- Purpose: schema-type introspection helpers (type name extraction, array/ref handling, string formatting).
- Important symbols/configuration: `getSchemaType`, `getTypeFromSchema*`, `formatTypeString`, `definitionFromRef`, `isArray`, `isPrimitive`.
- Dependencies: `fmt`, `strings`, `go-openapi/spec`.
- Integration role: shared by checks, node creation, and analyzer for consistent type normalization.
- Risks: direct indexing like `schema.Type[0]` can panic on malformed/empty type arrays; array item dereference assumes nested structures present.
- Study notes: refs are normalized to trailing fragment token (definition name), not full JSON pointer path.

### `.../diff/spec_analyser.go`
- Purpose: main diff engine comparing two Swagger specs across metadata, endpoints, params, schemas, responses, definitions, and extensions.
- Important symbols/configuration: `SpecAnalyser`, `Analyse`, `CompareProps`, `compareSchema`, `compareSimpleSchema`, extension analyzers, endpoint add/delete detection, `schemasCompared` cycle guard.
- Dependencies: `fmt`, `reflect`, `golang.org/x/text/cases/language`, `go-openapi/spec`, and local helpers.
- Integration role: produces `SpecDifferences` consumed by report/CLI; central coordinator of all other files in this package.
- Risks: several potential logic issues: `compareDescription` classifies any non-empty-to-different text as `DeletedDescription`; `CompareProps` returns early after first diff class (may hide additional simultaneous changes); recursive extension comparison over `Items.Schemas` uses cross-product loops (costly/possibly noisy).
- Study notes: reference resolution marks `ReferencedDefinitions` so unreferenced definitions are analyzed separately in `AnalyseDefinitions`.

### `.../diff/spec_difference.go`
- Purpose: diff collection model, matching/filtering, compatibility summaries, and human-readable report generation.
- Important symbols/configuration: `SpecDifference`, `SpecDifferences`, `Matches`, `ReportAllDiffs`, `ReportCompatibility`, `addDiff`, `reportChanges`.
- Dependencies: `bytes`, `errors`, `fmt`, `io`, `sort`, `strings`.
- Integration role: final aggregation/output layer between analyzer results and CLI output/JSON.
- Risks: equality is strict (including exact node shape and `DiffInfo`), so semantically equivalent diffs with different text/order won’t match ignore rules.
- Study notes: compatibility is assigned centrally in `addDiff` via `getCompatibilityForChange`, not by analyzer callers.

### `.../diff/type_adapters.go`
- Purpose: adapters to normalize headers/params/items into schema-like structures and helpers for path-operation indexing and property flattening.
- Important symbols/configuration: `forItems`, `forHeader`, `forParam`, `toMap`, `getURLMethodsFor`, `propertiesFor`, `getRef`.
- Dependencies: `go-openapi/spec`.
- Integration role: bridges Swagger object model variants into a uniform comparison path used by `SpecAnalyser`.
- Risks: `getURLMethodsFor` assumes `spec.Paths` exists; `propertiesFor` merges `allOf` recursively with later keys overwriting earlier ones.
- Study notes: `propertiesFor` tracks required flags per schema segment and flattens `allOf` into a single `PropertyMap` for recursive property diffing.

