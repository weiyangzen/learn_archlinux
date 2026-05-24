# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/methodsetcache.go

Source group: `group-035078-fa557b269a59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/callee.go`

**Purpose**
Resolves call-site targets from AST + type info: generic `Callee` (func/method/builtin/var) and stricter `StaticCallee` (non-interface `*types.Func`, excluding builtins).

**Important symbols/config**
`Callee`, `StaticCallee`, `usedIdent`, `interfaceMethod`.
`usedIdent` requires both `types.Info.Types` and `types.Info.Uses` populated or it panics.
`go:linkname` exports internal helpers across package boundaries.

**Dependencies**
`go/ast`, `go/types`, `unsafe` (for `linkname`).

**Integration role**
Core utility for analyzers needing stable call target resolution, including instantiated generic calls (returns generic declaration target, not instantiated wrapper).

**Risks**
`linkname` coupling is brittle across upstream refactors.
Nil/incomplete `types.Info` causes panic, not graceful failure.
`StaticCallee` intentionally drops interface method dispatch (may surprise consumers expecting dynamic targets).

**Study notes**
Instantiation handling strips `IndexExpr`/`IndexListExpr` wrappers before lookup.
Selector calls rely on `info.Uses` on `Sel`, not `info.Selections`.

---

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/imports.go`

**Purpose**
Computes transitive package dependencies in topological order.

**Important symbols/config**
`Dependencies(pkgs ...*types.Package) []*types.Package`.
DFS with `seen` dedup; appends package after visiting imports.

**Dependencies**
`go/types`.

**Integration role**
Provides deterministic dependency linearization for analyses that must process imports-before-importers.

**Risks**
Order depends on `Package.Imports()` ordering contract; deterministic only as stable as importer-populated order.
No nil-guard on package elements.

**Study notes**
Produces total order (not just partial) by traversal order; handles import cycles safely via `seen`.

---

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/map.go`

**Purpose**
Implements `types.Type` keyed map using semantic equality (`types.Identical`) instead of pointer equality.

**Important symbols/config**
`Map` (`Set`, `At`, `Delete`, `Iterate`, `Keys`, `Len`), hashing pipeline (`Hasher`, `hash`, `hasher.hash`, `shallowHash`).
Deleted bucket entries are tombstones (`entry.key == nil`) to preserve iteration behavior.
Hash includes extensive handling for generics/type params/unions/interfaces.

**Dependencies**
`go/types`, `hash/maphash`, `golang.org/x/tools/internal/typeparams`, plus formatting helpers.

**Integration role**
Fundamental cache/index structure for type-analysis tools where canonicalization is unavailable.

**Risks**
Not safe for concurrent mutation; only read-only operations are documented safe concurrently.
Hash collisions are expected and resolved by linear bucket scan with `types.Identical` (can degrade performance).
Hash behavior is tightly coupled to `go/types` identity semantics; future language/type-system evolution may require updates.

**Study notes**
Special optimization for type params: inside generic signatures hash by index; outside hash by object identity.
`shallowHash` avoids recursive cycles in interface method-type graphs.

---

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/methodsetcache.go`

**Purpose**
Thread-safe cache for `types.NewMethodSet` results.

**Important symbols/config**
`MethodSetCache` with two stores:
`named` for `N` and `*N` together,
`others` for all other types (pointer-equivalence keyed).
`MethodSet` supports nil receiver as “no cache” mode.

**Dependencies**
`go/types`, `sync`.

**Integration role**
Performance utility for repeated method-set queries in large analyses/UIs.

**Risks**
Global mutex can become contention point under heavy parallel analysis.
`others` uses pointer identity for keys, so structurally identical but distinct type objects cache separately.

**Study notes**
Named-type fast path avoids recomputing `*N` sets for multiple pointer instances.

---

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/types/typeutil/ui.go`

**Purpose**
Builds user-facing “intuitive” method lists (what users expect callable on addressable values), not strict spec method sets only.

**Important symbols/config**
`IntuitiveMethodSet(T, msets) []*types.Selection`.
For concrete non-pointer `T`, merges methods from `T` and `*T`, preferring `T` on name collision.

**Dependencies**
`go/types`; optional `MethodSetCache` (nil-safe through cache method behavior).

**Integration role**
UI/UX layer helper for tool displays (e.g., completion/inspection views) where strict method-set semantics feel unintuitive.

**Risks**
Behavior intentionally diverges from strict language model in edge cases; consumers must not treat it as type-checker truth.
Potential duplicate-style confusion resolved only by pkg+name lookup preference rule.

**Study notes**
Pointer-to-concrete and interface types return plain `MethodSet(T)`; merge logic only applies to other concrete types.

