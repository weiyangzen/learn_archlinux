# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/struct_filter.go

Source group: `group-033428-75bc08fe301c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/equate.go`

**Purpose**  
Provides reusable equality semantics for `cmp.Equal` beyond strict Go equality: empty collections, approximate floats/times, NaN handling, error equivalence, and direct `==` for explicitly allowed comparable types.

**Important symbols / configuration**  
- `EquateEmpty()`: treats zero-length `map`/`slice` as equal even if `nil` vs non-`nil` (`isEmpty` gate).
- `EquateApprox(fraction, margin)`: float32/float64 approximate equality with formula `|x-y| <= max(margin, fraction*min(|x|,|y|))`; panics on negative/NaN params.
- `EquateNaNs()`: equates NaN with NaN for both float widths.
- `EquateApproxTime(margin time.Duration)`: compares non-zero `time.Time` values within margin; avoids duration-overflow via `x.Add(margin).Before(y)` pattern.
- `AnyError` + `EquateErrors()`: matches errors using symmetric `errors.Is`.
- `EquateComparable(typs...)`: registers specific comparable types for direct `==`; panics on non-comparable or duplicate type declarations.

**Dependencies**  
- Stdlib: `errors`, `fmt`, `math`, `reflect`, `time`.
- External: `github.com/google/go-cmp/cmp`.

**Integration role**  
Acts as the core “equivalence policy” layer for tests using vendored `go-cmp`, letting Moby comparisons express semantic equality instead of representation equality.

**Risks / sharp edges**  
- Multiple API paths panic on invalid setup (bad params/types), so caller misuse fails hard at runtime.
- `EquateComparable` can encode unsafe semantics if used with types where `==` is documented as non-semantic (e.g., `time.Time`).
- Approximate float comparison ignores NaN/Inf unless combined with dedicated options.

**Study notes**  
- Notice heavy use of `cmp.FilterValues` / `cmp.FilterPath` to scope comparers precisely.
- Time comparison intentionally handles monotonic clock behavior through `time.Time` methods, not raw duration subtraction.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/ignore.go`

**Purpose**  
Defines ignore policies for fields, types, interfaces, unexported members, and selected slice/map elements during comparison.

**Important symbols / configuration**  
- `IgnoreFields(typ, names...)`: ignores named fields (supports dotted paths through nesting/embedding).
- `IgnoreTypes(typs...)`: ignores values assignable to listed concrete types.
- `IgnoreInterfaces(struct{...}{})`: ignores values assignable to embedded interface types in an anonymous struct descriptor.
- `IgnoreUnexported(typs...)`: ignores only immediate unexported fields for listed struct types.
- `IgnoreSliceElements(discardFunc)`: predicate-based element suppression (`func(T) bool`).
- `IgnoreMapEntries(discardFunc)`: predicate-based map entry suppression (`func(K,V) bool`).

**Dependencies**  
- Stdlib: `fmt`, `reflect`, `unicode`, `unicode/utf8`.
- External: `cmp`, and internal signature validator `cmp/internal/function`.

**Integration role**  
Supports robust test comparisons where irrelevant/internal noise (private fields, unstable entries, transient values) should not fail assertions.

**Risks / sharp edges**  
- Many constructors panic for invalid descriptors (nil type, wrong function shape, bad interface wrapper struct).
- Overusing `IgnoreUnexported` on foreign types can hide behavioral regressions when upstream internals change.
- Predicate-based ignores run via reflection calls on both sides (`x`/`y`) and can be costly or surprising if predicates are broad.

**Study notes**  
- `IgnoreInterfaces` intentionally rejects empty interface because it would match effectively everything.
- `IgnoreSliceElements` / `IgnoreMapEntries` inspect `cmp.Path` terminal step types (`cmp.SliceIndex`, `cmp.MapIndex`) to target only collection entries.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/sort.go`

**Purpose**  
Provides canonicalization transforms so unordered or order-insensitive data (`[]T`, `map[K]V`) can be compared deterministically.

**Important symbols / configuration**  
- `SortSlices(lessOrCompareFunc)`: sorts slices assignable to comparator input type.
- `SortMaps(lessOrCompareFunc)`: flattens map to sorted `[]struct{K,V}` then compares.
- `sliceSorter` / `mapSorter`: encapsulate type filtering, sort logic, and validation.
- `checkSort` methods enforce comparator contract assumptions and panic on invalid partial/incomparable ordering.

**Dependencies**  
- Stdlib: `fmt`, `reflect`, `sort`.
- External: `cmp`, `cmp/internal/function`.

**Integration role**  
Critical for stable equality in tests where insertion order, map iteration nondeterminism, or logically unordered collections would otherwise cause flaky diffs.

**Risks / sharp edges**  
- Invalid less/compare functions can panic at runtime (`checkSort` detects partial order/incomparability).
- Reflection + allocation cost: slices are copied; maps are transformed into synthetic struct slices.
- `SortSlices` avoids recursive transformer cycles by first checking if already sorted.

**Study notes**  
- `SortSlices` uses `sort.SliceStable` to preserve relative order for elements considered equal.
- `SortMaps` requires total ordering for keys; this is stricter than slice mode.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/struct_filter.go`

**Purpose**  
Implements field-path filtering infrastructure used by higher-level options (notably `IgnoreFields`) to target specific struct fields, including embedded-field canonicalization.

**Important symbols / configuration**  
- `filterField(...)`: internal helper to scope an option to one struct field selector.
- `structFilter{t, ft}`: root-type plus selector tree matcher.
- `fieldTree`: trie-like selector storage with `insert` and `matchPrefix`.
- `canonicalName(t, sel)`: resolves selectors to canonical embedded-path form and validates existence/ambiguity.

**Dependencies**  
- Stdlib: `fmt`, `reflect`, `strings`.
- External: `cmp`.

**Integration role**  
Supplies precise path matching that lets public ignore APIs handle embedded structs correctly and avoid naive string matching bugs.

**Risks / sharp edges**  
- Panics on invalid root type or invalid/ambiguous selectors.
- Unexported field handling works around reflect quirks (`FieldByName` behavior), which is subtle and easy to misread.
- Pointer-vs-struct traversal correctness depends on `canonicalName` recursion and `cmp.Path` shape.

**Study notes**  
- Matching allows `cmp.Indirect` path steps, so selectors remain effective through pointer dereference layers.
- Canonicalization expands forwarded embedded fields (`Foo` -> `EmbeddedType.Foo`) for deterministic selector behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/cmpopts/xform.go`

**Purpose**  
Prevents recursive self-application of a transformer by wrapping it with a path filter.

**Important symbols / configuration**  
- `AcyclicTransformer(name, xformFunc)`: returns filtered `cmp.Transformer`.
- `xformFilter.filter`: scans `cmp.Path` for an existing `cmp.Transform` using the same option instance and blocks re-entry.

**Dependencies**  
- External only: `github.com/google/go-cmp/cmp`.

**Integration role**  
Safety utility for custom transformations in tests (especially structural-expansion transforms) to avoid infinite transform chains.

**Risks / sharp edges**  
- Protection is identity-based (`t.Option() == xf.xform`), so it blocks only the same transformer instance; separate equivalent transformers are not deduplicated.
- Does not validate semantic correctness of `xformFunc`; only cycle prevention.

**Study notes**  
- This is a small but important guardrail around `cmp.Transformer`, useful whenever output type could match future transformer input paths.

