# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/inspector.go

Source group: `group-035903-ed89d089911c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/cursor.go`
- **Purpose:** Defines immutable `Cursor` navigation over the precomputed inspector event stream, enabling fast parent/child/sibling/descendant traversal without re-walking AST nodes.
- **Important symbols/config:** `Cursor{in,index}` (`index==-1` is virtual root), `Root`, `At`, `Preorder`, `Inspect`, `Enclosing`, `ParentEdge`/`ChildAt`, sibling/child helpers, `FindNode`, `FindByPos`, and interval helper `indices()`.
- **Dependencies:** Uses `Inspector.events` invariants, `go/ast`, `token.Pos`, `iter.Seq`, and edge encoding helpers (`packEdgeKindAndIndex` / `unpackEdgeKindAndIndex`) from `inspector.go`; edge enums from `golang.org/x/tools/go/ast/edge`.
- **Integration role:** Primary modern API layer over the same event table used by legacy `Inspector.Preorder/Nodes/WithStack`; enables composable local traversals and structural queries (`ParentEdge`, `Contains`, positional lookup).
- **Risks:** Many methods panic on invalid/root misuse; correctness depends on push/pop pairing and overloaded `event.parent` semantics; `FindByPos` has positional edge-case logic (notably `FuncDecl.Name` vs `FuncDecl.Type` overlap) that can regress if AST behavior changes.
- **Study notes:** Internal model is a balanced-parenthesis stream (`push` event points to matching `pop` and vice versa). Traversal speedups come from subtree type-bit pruning (`events[pop].typ & mask`).

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/inspector.go`
- **Purpose:** Core inspector construction and legacy traversal APIs; builds and scans compact push/pop events for repeated high-performance AST traversals.
- **Important symbols/config:** `Inspector{events}`, `event{node,typ,index,parent}`, `New`, `Preorder`, `Nodes`, `WithStack`, `traverse`, `visitor.push/pop`, `packEdgeKindAndIndex` (7-bit kind + 25-bit index+1 packing).
- **Dependencies:** `go/ast`, edge kind definitions, `walk` (in `walk.go`), and type-bit functions (`typeOf`, `maskOf`).
- **Integration role:** Foundational data structure provider for the whole package; `Cursor` methods are built on top of this event representation.
- **Risks:** Hard limits guarded by panics (`int32` event index, 25-bit slice index packing). Performance heuristics (prealloc capacity from file extents) are approximate; malformed assumptions can impact memory/perf but not API semantics.
- **Study notes:** Pop-event `typ` stores union of descendant types (excluding node’s own bit), enabling cheap “subtree can’t match filter” skips.

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/iter.go`
- **Purpose:** Go 1.23 iterator-based traversal adapters (`iter.Seq`) for ergonomic `for range` consumption.
- **Important symbols/config:** Build tag `//go:build go1.23`; `PreorderSeq(types ...ast.Node)` and generic `All[N]`.
- **Dependencies:** `iter` package, `Inspector.events`, `maskOf`/`typeOf`.
- **Integration role:** Convenience API parallel to `Inspector.Preorder` and complementary to `Cursor.Preorder`; keeps same pruning/performance strategy.
- **Risks:** Logic is intentionally duplicated for speed; future behavior drift risk if one traversal implementation changes and others do not. `All[N]` relies on type-bit correctness for safe cast `ev.node.(N)`.
- **Study notes:** Early termination is enabled via `yield` returning `false`, unlike callback-only legacy methods.

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/typeof.go`
- **Purpose:** Maps AST node dynamic types to a `uint64` single-bit mask for fast filter matching and subtree pruning.
- **Important symbols/config:** `n*` constants, `typeOf(ast.Node) uint64`, `maskOf([]ast.Node)` (`len==0` returns `math.MaxUint64` to match all).
- **Dependencies:** `go/ast`, `math`.
- **Integration role:** Shared filter primitive used during event construction (`visitor.pop` accumulation) and all traversal/query paths (`Preorder`, `Inspect`, `FindNode`, etc.).
- **Risks:** Bitset capacity is fixed to 64 categories; missing/new AST node types yield `0` and can silently disable matching/pruning correctness for those nodes. Constant ordering must stay coherent with any code comparing explicit bits (e.g., `nFuncType`, `nFuncDecl` checks in `FindByPos`).
- **Study notes:** Optimized for hot path via fast `*ast.Ident` check and large type switch (chosen over map/search for branch-prediction performance).

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/inspector/walk.go`
- **Purpose:** Forked `ast.Inspect` walker that records traversal events plus precise parent-edge metadata (`edge.Kind` + optional list index).
- **Important symbols/config:** `walkList`, `walk(v, ek, index, node)`, exhaustive type switch over supported AST node kinds, `default` panic for unexpected types.
- **Dependencies:** `go/ast`, `fmt`, `golang.org/x/tools/go/ast/edge`, and `visitor.push/pop` from `inspector.go`.
- **Integration role:** Sole producer of the event stream consumed everywhere else; enforces traversal order compatibility with `ast.Inspect` while adding edge identity needed by `Cursor.ParentEdge/ChildAt`.
- **Risks:** Must be kept in sync with upstream AST evolution; unhandled new node types cause panic. Correctness of sibling/edge navigation depends entirely on this walker’s field-to-edge mapping and visitation order.
- **Study notes:** `*ast.File.Comments` is intentionally not walked directly because comments are reached from owning nodes; tests (`TestInspectAllNodes`) are the regression guard for parity.

