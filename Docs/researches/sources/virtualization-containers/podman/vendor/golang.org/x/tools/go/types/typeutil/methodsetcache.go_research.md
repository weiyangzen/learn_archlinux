# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/types/typeutil/methodsetcache.go

Source group: `group-035907-ef84e328dcb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `callee.go`
- **Purpose**: Resolves call targets from typed AST (`*types.Info` + `*ast.CallExpr`), with helpers for generic instantiations and interface-method filtering.
- **Important symbols/configuration**:
  - `Callee(info, call) types.Object`: returns callable object (func/method/builtin/var), but returns `nil` for conversions (`TypeName` target).
  - `StaticCallee(info, call) *types.Func`: returns only static function/method targets; excludes builtins and interface methods.
  - `usedIdent(info, e) *ast.Ident`: internal resolver for the identifier actually recorded in `info.Uses`; handles unparenthesizing and `IndexExpr/IndexListExpr` instantiation forms.
  - `interfaceMethod(f) bool`: checks whether receiver type is interface.
  - `//go:linkname` on `usedIdent` and `interfaceMethod`: exported via symbol linkage to avoid import cycles with internal package placement.
- **Dependencies**: `go/ast`, `go/types`, `unsafe` (blank import for `linkname`).
- **Integration role**: Utility layer for analyses/refactoring tools needing reliable call-target extraction from `go/types` metadata, including generic call syntax.
- **Risks**:
  - `usedIdent` panics if `info.Types` or `info.Uses` is nil.
  - Selector handling assumes `info.Uses` completeness (not `info.Selections`).
  - `linkname` is fragile across refactors/toolchain internals.
- **Study notes**:
  - Key behavior distinction: `Callee` includes builtins/vars; `StaticCallee` is stricter.
  - For instantiated calls, both APIs return the generic declaration-level function/method.

---

### `imports.go`
- **Purpose**: Computes transitive package dependencies and returns them in dependency-first (topological) order.
- **Important symbols/configuration**:
  - `Dependencies(pkgs ...*types.Package) []*types.Package`: DFS over `p.Imports()` with `seen` dedup.
  - Ordering is deterministic relative to import declaration order in source (as exposed by `Imports()`).
- **Dependencies**: `go/types`.
- **Integration role**: Supports analyzers needing full import closure ordered so prerequisites are processed before importers.
- **Risks**:
  - Recursion depth depends on import graph depth.
  - Output order is total but tied to upstream `Imports()` order; consumers should not assume lexical sort.
- **Study notes**:
  - Appends package after visiting imports (`post-order`), giving dependency-before-dependent semantics.

---

### `map.go`
- **Purpose**: Implements `typeutil.Map`, a hash-table keyed by `types.Type` using semantic equality (`types.Identical`) rather than pointer equality.
- **Important symbols/configuration**:
  - `Map` with bucket table `map[uint32][]entry`; tombstones (`entry.key==nil`) for deletions.
  - Core ops: `Set`, `At`, `Delete`, `Len`, `Iterate`, `Keys`, `String`, `KeysString`.
  - `SetHasher` is deprecated/no-op relic.
  - Hashing stack: `Hasher`, `MakeHasher`, `Hash`, internal `hasher` traversal over all major `go/types` forms.
  - Generic-aware hashing: `inGenericSig` toggles `TypeParam` hashing strategy.
  - Interface/union term hashing uses `internal/typeparams` helpers.
  - `shallowHash` avoids recursion cycles when hashing interface method signatures.
  - `hashTypeName` uses `maphash.Comparable` with process seed for pointer-identity-compatible hashing.
- **Dependencies**: `go/types`, `bytes`, `fmt`, `hash/maphash`, `golang.org/x/tools/internal/typeparams`.
- **Integration role**: Foundational cache/map primitive for type-analysis tooling where canonical type pointers are unavailable and semantic identity is required.
- **Risks**:
  - Hash collisions handled by bucket scan; correctness depends on `types.Identical` checks.
  - Not safe for concurrent mutation (only read-only ops are documented as concurrent-safe).
  - Tombstone buckets can grow/fragment over time (no compaction during delete).
  - Panics on unexpected/unsupported type shapes in hash functions.
- **Study notes**:
  - This map is effectively a custom `map[Type]any` with semantic keys and cycle-safe interface hashing.
  - TODOs indicate possible future replacement if Go adds standard type hashing primitives.

---

### `methodsetcache.go`
- **Purpose**: Thread-safe cache for `types.NewMethodSet` results to avoid recomputation across repeated queries.
- **Important symbols/configuration**:
  - `MethodSetCache` has mutex plus two caches:
    - `named`: per `*types.Named` stores both method sets for `T` and `*T`.
    - `others`: method sets keyed by non-named `types.Type` (pointer-equivalence keying).
  - `MethodSet(T)`: nil-cache fallback computes directly; otherwise locked cache lookup/build.
  - `lookupNamed(named)`: precomputes/stores both value and pointer method sets.
- **Dependencies**: `go/types`, `sync`.
- **Integration role**: Performance utility for analyzers/UIs that repeatedly inspect method sets, especially around named/pointer named types.
- **Risks**:
  - `others` uses pointer equivalence, not semantic type identity; distinct but identical type objects won’t share entries.
  - Global mutex may become contention point under heavy parallel calls.
- **Study notes**:
  - Special-casing named types avoids repeated `*T` method-set recompute for distinct pointer wrapper instances.

---

### `ui.go`
- **Purpose**: Provides UI-oriented method-set view matching user intuition for callable methods on addressable values.
- **Important symbols/configuration**:
  - `IntuitiveMethodSet(T, msets) []*types.Selection`:
    - Returns `MethodSet(T)` unchanged for interfaces and pointer-to-concrete types.
    - For other concrete `T`, merges from `MethodSet(*T)` while preferring same-name methods on `T`.
  - Requires `MethodSetCache` for lookups.
- **Dependencies**: `go/types` and local `MethodSetCache`.
- **Integration role**: Presentation helper for IDEs/tooling where strict spec method-set rules are less intuitive to end users.
- **Risks**:
  - Behavior intentionally differs from pure language-spec method set for concrete non-pointer values.
  - Duplicate-name resolution depends on package+name lookup against value method set.
- **Study notes**:
  - This is explicitly a UX abstraction layer, not a semantic substitute for compiler/type-check rules.

