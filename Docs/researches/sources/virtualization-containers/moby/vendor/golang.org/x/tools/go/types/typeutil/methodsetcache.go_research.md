# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/methodsetcache.go

Source group: `group-034354-f74890a843f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/callee.go`
- **Purpose:** Helpers to resolve call targets from `go/ast` + `go/types` data: `Callee` (function/method/builtin/var, excluding conversions) and `StaticCallee` (only static `*types.Func`, excluding interface dispatch and builtins).
- **Important symbols/config:** `Callee`, `StaticCallee`, internal `usedIdent`, `interfaceMethod`; `//go:linkname` exports `usedIdent`/`interfaceMethod` names for cross-package internal reuse; requires populated `types.Info.Types` and `types.Info.Uses`.
- **Dependencies:** `go/ast`, `go/types`, and linkname behavior via `_ "unsafe"`.
- **Integration role:** Core call-resolution primitive used by analyzers/refactoring tools that need stable symbolic targets (including generic instantiations mapped back to generic declarations).
- **Risks:**  
  - `usedIdent` panics if `types.Info` is partially populated.  
  - Returns `nil` for non-static/interface method dispatch in `StaticCallee`, which callers must handle.  
  - `go:linkname` is fragile across internal API/layout changes.
- **Study notes:** Understand how it strips parens and instantiation syntax (`IndexExpr`/`IndexListExpr`) before reading `info.Uses`; note design choice to rely on `info.Uses` rather than `info.Selections`.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/imports.go`
- **Purpose:** Computes transitive package dependencies in topological order with DFS.
- **Important symbols/config:** `Dependencies(pkgs ...*types.Package) []*types.Package`; `seen` map prevents revisits; import traversal order follows source import order, yielding deterministic total order.
- **Dependencies:** `go/types` only.
- **Integration role:** Utility for analysis passes that need ordered package closure (process imports before importers).
- **Risks:** Assumes `*types.Package` graph is valid and complete; order depends on `Package.Imports()` ordering contract.
- **Study notes:** Postorder append (`visit(imports); append(p)`) is the reason for dependency-before-dependent ordering.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/map.go`
- **Purpose:** Custom hash map keyed by `types.Type` using `types.Identical` semantics, solving the fact that type interface implementations are pointer-based and not directly usable with `==` as semantic identity.
- **Important symbols/config:**  
  - `Map` with bucket table `map[uint32][]entry`, tombstone deletion (`entry.key==nil`), `Set/At/Delete/Iterate/Keys/Len`.  
  - Hashing stack: `Hasher`, `hasher.hash`, `shallowHash`, `hashTypeParam`, `hashTypeName`, `hashTermSet`; generic-aware behavior via `inGenericSig`.  
  - Uses `typeparams.InterfaceTermSet` / `UnionTermSet` and `maphash.Comparable` for `*types.TypeName`.
- **Dependencies:** `go/types`, `hash/maphash`, `bytes`, `fmt`, `golang.org/x/tools/internal/typeparams`.
- **Integration role:** Foundational container for many type-analysis caches/indexes where semantic type identity is required and high lookup throughput matters.
- **Risks:**  
  - Tombstones can accumulate under heavy churn (no bucket compaction).  
  - Hash collisions are expected; correctness relies on secondary `types.Identical` checks.  
  - Concurrent writes are not safe (only read-only ops are documented as safe).  
  - Future Go type-system/proposal shifts may require hash logic updates.
- **Study notes:** Pay attention to interface hashing cycle-avoidance (`shallowHash`), and distinct handling of type params inside vs. outside generic signatures for performance and identity consistency.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/methodsetcache.go`
- **Purpose:** Thread-safe cache for `types.NewMethodSet` results, with special handling for named types and their pointers.
- **Important symbols/config:** `MethodSetCache` (`mu`, `named`, `others`), `MethodSet`, `lookupNamed`; nil receiver behavior makes `(*MethodSetCache)(nil).MethodSet(T)` a direct pass-through.
- **Dependencies:** `go/types`, `sync`.
- **Integration role:** Performance accelerator for repeated method-set queries in analyzers/type-driven tooling.
- **Risks:**  
  - `others` map keys use pointer equivalence for non-named types, so semantically identical but distinct allocations won’t share cache entries.  
  - Coarse mutex can become contention point in highly parallel workloads.
- **Study notes:** Key optimization is caching both `MethodSet(N)` and `MethodSet(*N)` once per `*types.Named`, avoiding recomputation for many pointer wrappers.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/types/typeutil/ui.go`
- **Purpose:** Builds an “intuitive” method set for UI display, approximating what users expect callable on addressable values.
- **Important symbols/config:** `IntuitiveMethodSet(T, msets)`; behavior split for interface, pointer-to-concrete, and other concrete types; merges `MethodSet(T)` with `MethodSet(*T)` preferring same-name methods from `T`.
- **Dependencies:** `go/types`; relies on `MethodSetCache`.
- **Integration role:** Presentation-layer helper for IDEs/tools/docs where strict spec method-set rules are less user-friendly.
- **Risks:** It is intentionally UI-oriented, not a formal type-checking primitive; using it in semantic correctness paths could mislead behavior.
- **Study notes:** Method conflict policy is name+pkg lookup on `T` first, then pointer method fallback; output order follows underlying `types.MethodSet` ordering.

