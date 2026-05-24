# Research: sources/virtualization-containers/podman/vendor/github.com/google/go-cmp/cmp/report_references.go

Source group: `group-035265-60c9614fba46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `compare.go`
- Purpose: Core comparison engine for `cmp.Equal` and `cmp.Diff`; walks two value trees, applies options/methods/kind-based logic, tracks equality state, and drives reporters.
- Important symbols/configuration: `Equal`, `Diff`, `state`, `newState`, `compareAny`, `tryOptions`, `tryMethod`, `compareStruct/slice/map/ptr/interface`, `report`, `recChecker`, `dynChecker`, `rootStep`, `makeAddressable`.
- Dependencies: `reflect`, `fmt`, `strings`; internal packages `diff` (edit scripts/results), `function` (function signature/name checks), `value` (sorted map keys, pointer helpers).
- Integration role: Central orchestrator that consumes options from `options.go`, path metadata from `path.go`, reporting pipeline from `report*.go`, and unexported access helper from `export.go`.
- Risks: Panics by design on ambiguous options, unsupported/unsafe cases, unexported access without permission, map keys with NaN, recursive transformer patterns, and nondeterministic/non-symmetric user functions.
- Study notes: Rule order is strict (options → `Equal` method → kind logic). Cycle handling differs for slices (per-element pointer checks) vs ptr/map (container-level push/pop). `statelessCompare` is critical for probing ignore behavior and diff computation without polluting main state.

## `export.go`
- Purpose: Unsafe helper to force-read unexported struct fields during comparison/formatting.
- Important symbols/configuration: `retrieveUnexportedField(v, f, addr)`; uses `unsafe.Pointer`, `UnsafeAddr`, field offset arithmetic.
- Dependencies: `reflect`, `unsafe`.
- Integration role: Used by `StructField.Values` and formatting paths to surface private fields when `Exporter`/`AllowUnexported` permits.
- Risks: Unsafe memory access semantics; subtle addressability behavior; intentionally copies to non-addressable when needed to avoid leaking forced-export implementation detail.
- Study notes: Special-cases nil interface field on non-addressable path by returning `reflect.Zero(f.Type)`.

## `options.go`
- Purpose: Defines option system (`Ignore`, `FilterPath`, `FilterValues`, `Transformer`, `Comparer`, `Exporter`, `AllowUnexported`, `Reporter`) and resolution/normalization logic.
- Important symbols/configuration: Interfaces `Option`, `applicableOption`, `coreOption`; types `Options`, `ignore`, `validator`, `pathFilter`, `valuesFilter`, `transformer`, `comparer`, `exporter`, `reporter`; `normalizeOption`, `flattenOptions`; `Result` flags (`ByIgnore`, `ByMethod`, etc.).
- Dependencies: `reflect`, `fmt`, `regexp`, `strings`; internal `function` for signature validation and names.
- Integration role: Supplies the behavior graph used by `state.tryOptions`; validator sentinel bridges missing values/unexported visibility cases into explicit outcomes or panics with guidance.
- Risks: Panics on invalid function signatures, unfiltered `Ignore`, ambiguous applicable comparers/transformers, invalid exporter inputs. User-provided funcs must be pure/symmetric/deterministic.
- Study notes: `Options.filter` precedence is deliberate (`ignore` short-circuits, `validator` outranks compare/transform, conflicts become grouped `Options` and panic on apply).

## `path.go`
- Purpose: Path model for traversal context (`Path`, `PathStep` variants) and cycle bookkeeping (`pointerPath`).
- Important symbols/configuration: `Path`, `PathStep`, `StructField`, `SliceIndex`, `MapIndex`, `Indirect`, `TypeAssertion`, `Transform`, `GoString`, `String`, `pointerPath.Push/Pop`, `isExported`.
- Dependencies: `reflect`, `fmt`, `strings`, unicode/utf8; internal `value`.
- Integration role: Used throughout comparison/reporting for filters, diagnostics, reporter step stack, and cycle-equality semantics.
- Risks: Unexported-field visibility depends on exporter policy and forced retrieval path; pointer pairing logic is subtle and correctness-critical for cyclic graph equality.
- Study notes: `Path.String()` intentionally simplifies to struct fields only; `GoString()` preserves richer traversal syntax. `pointerPath` uses dual maps for O(1) cycle detection with pair consistency.

## `report.go`
- Purpose: Default reporter glue that builds a `valueNode` tree during traversal and renders final diff text.
- Important symbols/configuration: `defaultReporter{root,curr}`, `PushStep`, `Report`, `PopStep`, `String`, `assert`.
- Dependencies: Internal report pipeline types (`valueNode`, `formatOptions`, pointer reference resolver).
- Integration role: Auto-attached by `Diff` when no custom reporter; converts raw traversal callbacks into structured diff output.
- Risks: Assumes strict push/report/pop discipline; inconsistent state triggers assertion panic.
- Study notes: `String()` returns empty when `root.NumDiff == 0`; calls `resolveReferences` to make cycle references readable/stable-ish.

## `report_compare.go`
- Purpose: Core formatter converting `valueNode` trees into textual diff tree (`textNode`) with verbosity/type/diff modes.
- Important symbols/configuration: `formatOptions`, `diffMode`, `typeMode`, `FormatDiff`, `formatDiffList`, `coalesceAdjacentRecords`, verbosity presets.
- Dependencies: `reflect`, `fmt`; downstream helpers in `report_reflect.go`, `report_slices.go`, `report_text.go`, reference wrappers.
- Integration role: Main policy engine for human-readable output (context windows, coalescing, type elision/emission, removed/inserted rendering).
- Risks: Complex heuristics can affect readability and apparent stability; map key ambiguity fallback requires disambiguated key formatting.
- Study notes: Special-cases slices via `CanFormatDiffSlice`; uses multi-pass verbosity escalation when removed/inserted render identically.

## `report_references.go`
- Purpose: Tracks and resolves pointer/cycle references in rendered diff output, replacing raw addresses with `ref#N`.
- Important symbols/configuration: `pointerReferences`, `PushPair`, `Push`, `Pop`; metadata types `trunkReference(s)`, `leafReference`; `resolveReferences`; delimiters `⟪ ⟫`.
- Dependencies: `reflect`, `fmt`, `strings`; internal `flags` (deterministic mode), `value` (pointer abstraction).
- Integration role: Annotates formatted nodes during traversal and post-processes tree so repeated/cyclic structures are understandable.
- Risks: Pair-merging/unpairing logic is subtle; incorrect pairing would mislabel references. Deterministic mode intentionally masks real addresses.
- Study notes: Supports asymmetric diff modes (`removed`/`inserted`) by storing half-pairs with nil counterpart.

## `report_reflect.go`
- Purpose: Reflect-based value pretty-printer with type wrapping, cycle-safe pointer/map/slice traversal, and verbosity gating.
- Important symbols/configuration: `formatValueOptions`, `FormatType`, `FormatValue`, `formatString`, `formatMapKey`, `formatHex`, `wrapParens`; type vars `anyType`, `stringType`, `bytesType`, `byteType`.
- Dependencies: `reflect`, `fmt`, `bytes`, `strconv`, `strings`, unicode/utf8; internal `value`.
- Integration role: Low-level serializer used by higher-level diff formatter for leaf and unified-value rendering.
- Risks: Calling `String()`/`Error()` may panic (guarded with recover); unexported access uses unsafe helper; verbosity truncation can hide details.
- Study notes: Special handling for printable `[]byte` as text and map/pointer cycle leaf references; type emission intentionally context-sensitive (`TypeMode`).

## `report_slices.go`
- Purpose: Specialized high-readability diffing for strings/`[]byte`/primitive slices, including line/text/binary strategies.
- Important symbols/configuration: `CanFormatDiffSlice`, `FormatDiffSlice`, `formatDiffSlice`, `coalesceAdjacentEdits`, `coalesceInterveningIdentical`, `cleanupSurroundingIdentical`, `formatASCII`.
- Dependencies: `reflect`, `math`, `strconv`, `strings`, unicode/utf8, `bytes`, `fmt`; internal `diff`.
- Integration role: Plug-in path from `FormatDiff` when node qualifies; avoids noisy per-element output for large sequential data.
- Risks: Heuristic-based mode selection/coalescing can obscure exact minimal edits; performance and output shape depend on edit-script behavior.
- Study notes: Detects multi-line text and may emit triple-quote form; binary mode emits hex + ASCII side comment; chunk size tuned by element width.

## `report_text.go`
- Purpose: Text tree model and renderer (`textNode`) that supports compact/multiline formatting, alignment, comments, and diff prefixes.
- Important symbols/configuration: `textWrap`, `textList`, `textRecord`, `textLine`, `AppendEllipsis`, `alignLens`, `diffStats`, `indentMode.appendIndent`, `maxColumnLength`.
- Dependencies: `bytes`, `fmt`, `strings`, `unicode/utf8`, `math/rand`, `time`; internal `flags`.
- Integration role: Final stage that turns structured diff nodes into string output consumed by `Diff`.
- Risks: Output intentionally unstable (random NBSP vs space unless deterministic flag) to discourage brittle tests; alignment logic is non-trivial.
- Study notes: `diffStats.String()` provides compact human summaries for elided segments; `formatCompactTo` decides single-line vs expanded rendering.

## `report_value.go`
- Purpose: Tree data model (`valueNode`) that accumulates comparison outcomes and structure during reporter callbacks.
- Important symbols/configuration: `valueNode` counters (`NumSame`, `NumDiff`, `NumIgnored`, `NumCompared`, `NumTransformed`, `NumChildren`, `MaxDepth`), `Records`, `Value`, `TransformerName`; methods `PushStep`, `Report`, `PopStep`.
- Dependencies: `reflect`.
- Integration role: Backbone between traversal events and formatter input; preserves both structural and statistical metadata.
- Risks: Invariant-sensitive (`assert` assumptions on leaf reporting, one compare source max); malformed callback ordering would corrupt aggregate stats.
- Study notes: `PushStep` maps `PathStep` kinds to either record entries or single-child edges; `PopStep` performs upward aggregation of subtree metrics.

