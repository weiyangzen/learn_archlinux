# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/internal/function/func.go

Source group: `group-033431-43f348c7d18f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/cmp/internal/function/func.go`

### Purpose
Utility helpers for `go-cmp` internals to:
- Classify reflection function signatures into expected comparator/transformer/predicate shapes.
- Derive a readable function name from a runtime function pointer.

This supports validation and diagnostics around user-supplied callbacks.

### Important symbols / configuration
- `type funcType int` + constants:
  - Internal shapes: `tbFunc`, `ttbFunc`, `ttiFunc`, `trbFunc`, `tibFunc`, `trFunc`.
  - Public aliases (within package scope) mapping semantic roles to shapes: `Equal`, `EqualAssignable`, `Transformer`, `ValueFilter`, `Less`, `Compare`, `ValuePredicate`, `KeyValuePredicate`.
- `var boolType`, `var intType`: cached `reflect.Type` values used for fast output-type checks.
- `IsType(t reflect.Type, ft funcType) bool`:
  - Rejects `nil`, non-functions, and variadics.
  - Performs arity/type constraints per `funcType`.
  - Notable rule: `tibFunc` (`EqualAssignable`) uses `t.In(0).AssignableTo(t.In(1))`, allowing broader second-arg interface types.
- `lastIdentRx`:
  - Regex for final identifier extraction: `[_\p{L}][_\p{L}\p{N}]*$`.
- `NameOf(v reflect.Value) string`:
  - Uses `runtime.FuncForPC(v.Pointer())`.
  - Handles method closure suffix `-fm`.
  - Iteratively reconstructs dotted identifiers, including receiver/method contexts, from runtime’s full symbol name.

### Dependencies
- Standard library only:
  - `reflect` (type inspection, function pointer extraction from `reflect.Value`)
  - `runtime` (PC → function metadata)
  - `regexp`, `strings` (name parsing/cleanup)

### Integration role
- Acts as a low-level internal gatekeeper for callback compatibility in compare options and filters.
- Provides stable-ish human-readable names for error messages/debugging when invalid or conflicting functions are registered.
- Since this is vendored under Moby, behavior is pinned to the vendored `go-cmp` version.

### Risks / edge cases
- `NameOf` relies on Go runtime symbol naming conventions; output can vary across toolchains/optimizations and may degrade to `"<unknown>"`.
- Regex-based parsing is heuristic; unusual generated names may produce partial names.
- Signature checks are strict by exact type equality except where explicitly assignable (`tibFunc`), so seemingly compatible funcs may still fail.
- Variadic functions are always rejected, which may surprise callers expecting flexibility.

### Study notes
- Focus first on `IsType` switch branches: each branch maps directly to semantic callback categories used elsewhere.
- `EqualAssignable` (`func(T, I) bool`) is the key polymorphism enabler; understand `AssignableTo` semantics in Go reflect.
- `NameOf` is primarily for diagnostics, not identity; avoid treating its output as canonical or stable keys.

