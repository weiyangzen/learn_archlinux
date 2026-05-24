# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/inspector.go

Source group: `group-034350-cea5bd2fbda9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/cursor.go`
- **Purpose:** Defines immutable `Cursor` navigation API over inspector event stream, including parent/child/sibling traversal, filtered traversal (`Preorder`, `Inspect`), and search (`FindNode`, `FindByPos`).
- **Important symbols/configuration:** `Cursor{in,index}` (`index=-1` is virtual root), `indices()` subtree bounds, edge-aware APIs (`ParentEdge`, `ChildAt`), structural checks (`Contains`), positional query special-casing `*ast.File` and `FuncDecl{Name,Type}` overlap in `FindByPos`.
- **Dependencies:** `go/ast`, `go/token`, `iter`, `reflect`, `fmt`, and internal `edge` packing helpers from `inspector.go`.
- **Integration role:** High-level consumer API over low-level `Inspector.events`; enables efficient local traversals without re-walking AST.
- **Risks:** Many methods panic on invalid/root misuse; correctness depends on push/pop invariants and packed parent metadata; sibling semantics can be surprising across mixed child fields (explicitly documented).
- **Study notes:** Understand event encoding first, then trace `FindByPos` pruning logic and mask-based subtree skipping for performance.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/inspector.go`
- **Purpose:** Core inspector data structure and traversal engine using a balanced push/pop event table for fast repeated AST scans.
- **Important symbols/configuration:** `Inspector.events []event`; `event{node,typ,index,parent}` dual use (`parent` is parent push index on push events, packed edge info on pop); `packEdgeKindAndIndex` uses low 7 bits for `edge.Kind`, upper bits for `index+1`.
- **Dependencies:** `go/ast` plus `golang.org/x/tools/go/ast/edge`; relies on `traverse`/`walk` and `typeOf`/`maskOf`.
- **Integration role:** Construction entrypoint `New(files)` and legacy traversal APIs (`Preorder`, `Nodes`, `WithStack`); foundation consumed by `Cursor` and iterator helpers.
- **Risks:** Bit-packing limits (`int32` event index, 25-bit slice index) guarded by panics; pruning correctness depends on `typAccum` propagation; API performance assumptions rely on many repeated traversals.
- **Study notes:** Focus on push/pop correspondence (`event.index`) and why pop events store descendant type unions for fast subtree elimination.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/iter.go`
- **Purpose:** Go 1.23 iterator-based traversal wrappers (`iter.Seq`) for inspector preorder scans.
- **Important symbols/configuration:** Build tag `//go:build go1.23`; `PreorderSeq(types ...ast.Node)` and generic `All[N]` with type constraint `*S, ast.Node`.
- **Dependencies:** `go/ast`, `iter`, and inspector event/mask machinery.
- **Integration role:** Ergonomic range-based API layer; functionally mirrors `Preorder` but supports early `break` via `yield` return.
- **Risks:** Duplicated traversal logic (intentional for perf) can drift from other traversal methods if edited inconsistently.
- **Study notes:** Compare with `Inspector.Preorder` and `Cursor.Preorder` to understand API evolution toward cursor-first traversal.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/typeof.go`
- **Purpose:** Maps AST node concrete types to a single-bit `uint64` mask for constant-time type filtering.
- **Important symbols/configuration:** Enum constants `nArrayType ... nValueSpec`; `typeOf(ast.Node) uint64`; `maskOf([]ast.Node)` returns `math.MaxUint64` when empty (match-all semantics).
- **Dependencies:** `go/ast`, `math`.
- **Integration role:** Central filter primitive used by all traversal/search APIs to prune non-matching subtrees cheaply.
- **Risks:** 64-bit mask bounds node-kind count; unknown/unhandled node types return `0` (won’t match filters); adding new AST node kinds requires keeping switch/enum synchronized.
- **Study notes:** Performance is intentional (fast-path `*ast.Ident`, large type switch); this is a hotspot underpinning inspector speed claims.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/inspector/walk.go`
- **Purpose:** Forked `ast.Inspect` walker that emits inspector events and records edge-kind/index metadata for each parent→child relation.
- **Important symbols/configuration:** `walkList`, `walk(v, ek, index, node)`, exhaustive type switch matching AST child visitation order, default panic on unexpected node type.
- **Dependencies:** `go/ast`, `fmt`, internal `visitor`/`event` types, and `golang.org/x/tools/go/ast/edge` edge constants.
- **Integration role:** Feeds `traverse` during `Inspector` construction; authoritative source of child ordering and edge labeling used by `Cursor.ParentEdge`/`ChildAt`.
- **Risks:** Must stay behaviorally aligned with upstream `ast.Inspect` (noted by `TestInspectAllNodes`); missing new AST fields/types would break completeness or panic.
- **Study notes:** Treat this as the structural truth table for AST containment; edge constants here explain mixed-sibling behaviors documented in `Cursor.Children`.

