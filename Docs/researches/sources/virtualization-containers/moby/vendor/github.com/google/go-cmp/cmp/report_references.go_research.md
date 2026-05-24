# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/report_references.go

Source group: `group-033427-d0d1dc44c127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `compare.go`
- Purpose: Core execution engine for `cmp.Equal` and `cmp.Diff`; performs recursive comparison with option/method/kind precedence.
- Important symbols/config: `Equal`, `Diff`, `state`, `newState`, `compareAny`, `tryOptions`, `tryMethod`, `compareStruct/slice/map/ptr/interface`, `recChecker`, `dynChecker`, `rootStep`, `report`.
- Dependencies: `reflect`, `internal/diff` (result accounting + edit scripts), `internal/function` (function signature checks/name), `internal/value` (map key sorting).
- Integration role: Central dispatcher used by all option/filter/path/reporting machinery; feeds reporters and consistency-checks `Diff` vs equality result.
- Risks/study notes: Panics on ambiguous options, unsupported visibility, NaN map key edge cases, recursive transformer detection, and non-deterministic/non-symmetric user functions; cycle handling differs by kind (special slice-element handling is critical).

## `export.go`
- Purpose: Unsafe access helper for unexported struct fields.
- Important symbols/config: `retrieveUnexportedField(v, f, addr)` using `reflect.NewAt` + `unsafe.Pointer` and field offset math.
- Dependencies: `reflect`, `unsafe`.
- Integration role: Called from `StructField.Values()` and value formatting paths when unexported access is permitted.
- Risks/study notes: Uses unsafe memory access; correctness depends on addressability and field metadata; includes defensive non-addressable copy behavior to avoid leaking forced-export implementation details.

## `options.go`
- Purpose: Defines public option model (`Option`, filters, comparer/transformer/ignore/exporter/reporter) and normalization/validation logic.
- Important symbols/config: `Option`, `Options`, `FilterPath`, `FilterValues`, `Ignore`, `Transformer`, `Comparer`, `Exporter`, `AllowUnexported`, `Reporter`, `validator`, `normalizeOption`, `flattenOptions`, `identsRx`.
- Dependencies: `reflect`, `regexp`, `internal/function`; tightly coupled with `state` methods (`callTTBFunc`, `report`, `curPath`).
- Integration role: Governs rule-1 option applicability and conflict resolution; produces panic diagnostics for ambiguous or invalid option sets.
- Risks/study notes: Unfiltered `Ignore` forbidden; multiple applicable comparer/transformer causes panic; user-provided functions must be pure/symmetric/deterministic; unexported-field validator emits tailored guidance (proto/errors/comparable hints).

## `path.go`
- Purpose: Path model for traversal context and reporter visibility; also carries cycle-tracking structures.
- Important symbols/config: `Path`, `PathStep` union types (`StructField`, `SliceIndex`, `MapIndex`, `Indirect`, `TypeAssertion`, `Transform`), `Path.String`, `Path.GoString`, `pointerPath`, `isExported`.
- Dependencies: `reflect`, `unicode/utf8`, `internal/value`.
- Integration role: `compareAny` pushes/pops these steps; filters/reporters consume `Path`; `pointerPath` enables graph-structure-aware cycle equality.
- Risks/study notes: Unexported field forcing depends on stored parent addressability/exporter flags; `Path.GoString` has nuanced formatting (batched indirections/transforms).

## `report.go`
- Purpose: Bridges traversal callbacks to final diff string generation.
- Important symbols/config: `defaultReporter` (`PushStep`, `Report`, `PopStep`, `String`), `assert`.
- Dependencies: Internal report tree (`valueNode`), formatter pipeline (`FormatDiff`, reference resolver).
- Integration role: Default reporter added by `Diff` when needed; constructs structured tree then renders.
- Risks/study notes: `String` assumes traversal complete (`root != nil && curr == nil`); invariant violations panic.

## `report_compare.go`
- Purpose: High-level diff renderer from `valueNode` trees to textual nodes, including verbosity/type/diff modes and record coalescing.
- Important symbols/config: `formatOptions`, `diffMode`, `typeMode`, `FormatDiff`, `formatDiffList`, `coalesceAdjacentRecords`, `numContextRecords`, `maxVerbosityPreset`.
- Dependencies: `reflect`, `report_text` structures, `report_reflect` formatting, `pointerReferences`.
- Integration role: Main logic selecting leaf vs structural formatting, context elision, unequal rendering strategy, and map-key disambiguation.
- Risks/study notes: Output intentionally optimized for readability over stability; verbosity heuristics can change emitted shape; map stringification ambiguity explicitly detected and corrected.

## `report_references.go`
- Purpose: Pointer-reference metadata and resolution for readable cycle/cross-reference output.
- Important symbols/config: `pointerReferences` stack, `wrapTrunkReference(s)`, `makeLeafReference`, `resolveReferences`, delimiters `⟪ ⟫`, `formatReference(ref#N)`.
- Dependencies: `reflect`, `internal/value`, `internal/flags` (deterministic mode affects address output).
- Integration role: Used by value/diff formatters to mark trunks/leaves, then post-processes text tree to assign stable local reference IDs.
- Risks/study notes: Pairing logic can merge/split IDs based on observed pointer pairing consistency; deterministic mode masks real addresses.

## `report_reflect.go`
- Purpose: Reflect-value pretty printer with type emission control, verbosity limits, stringer/error handling, and cycle-aware pointer/map/slice formatting.
- Important symbols/config: `formatValueOptions`, `FormatType`, `FormatValue`, `formatString`, `formatMapKey`, `formatHex`, shared types (`anyType`, `byteType`, etc.).
- Dependencies: `reflect`, `fmt`, `strconv`, `unicode/utf8`, `internal/value`, plus reference helpers.
- Integration role: Core leaf/value renderer called from diff formatter; handles both generic values and special-cases (`[]byte` textual detection).
- Risks/study notes: Swallows panics from `String`/`Error`; may forcibly access unexported fields for formatting; verbosity limits drive truncation/ellipsis behavior.

## `report_slices.go`
- Purpose: Specialized high-signal differencing for strings and primitive slices/arrays (chunked, line-based, binary-aware rendering).
- Important symbols/config: `CanFormatDiffSlice`, `FormatDiffSlice`, `formatDiffSlice`, coalescing helpers (`coalesceAdjacentEdits`, `coalesceInterveningIdentical`, `cleanupSurroundingIdentical`), thresholds (`minLength`, chunk sizes).
- Dependencies: `internal/diff`, `reflect`, `unicode/utf8`, `math`.
- Integration role: Fast path chosen by `FormatDiff` for large textual/primitive sequences to avoid noisy element-by-element output.
- Risks/study notes: Heuristic-driven mode selection (line vs byte vs binary) may alter presentation; coalescing intentionally trades exact locality for readability.

## `report_text.go`
- Purpose: Text AST and formatter backend that converts structured diff nodes into final multi-line string output.
- Important symbols/config: `textNode` interface, `textWrap`, `textList`, `textRecord`, `textLine`, `diffStats`, `maxColumnLength`, `indentMode.appendIndent`, `AppendEllipsis`.
- Dependencies: `bytes`, `utf8`, `internal/flags`; random seed used for output instability behavior.
- Integration role: Final rendering layer used by all report formatters; manages compact vs expanded layout, alignment, diff prefixes/comments.
- Risks/study notes: Intentionally unstable whitespace behavior (`randBool`/NBSP) to discourage output-coupled tests; formatting invariants are assertion-guarded.

## `report_value.go`
- Purpose: Structural report tree model (`valueNode`) that accumulates comparison outcomes and hierarchy during traversal.
- Important symbols/config: `valueNode` counters (`NumSame`, `NumDiff`, `NumIgnored`, `NumCompared`, `NumTransformed`, `NumChildren`, `MaxDepth`), `reportRecord`, lifecycle methods `PushStep`, `Report`, `PopStep`.
- Dependencies: `reflect`; consumed by `defaultReporter` and all diff formatters.
- Integration role: Canonical intermediate representation from runtime compare events to formatter-ready tree.
- Risks/study notes: Strong invariants via `assert` (single terminal outcome per leaf, shape constraints on `Value` vs `Records`); correctness of aggregate counters is foundational for all higher-level formatting decisions.

