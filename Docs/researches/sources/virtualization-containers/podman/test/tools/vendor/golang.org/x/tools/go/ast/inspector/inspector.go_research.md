# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/inspector.go

Source group: `group-035074-e69e4664075b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/cursor.go`

- **Purpose**: Defines immutable `Cursor` navigation over the precomputed inspector event stream, enabling efficient AST movement (parent/child/sibling/descendant) without re-walking Go AST objects.
- **Important symbols/configuration**:
  - `type Cursor { in *Inspector; index int32 }` with virtual root at `index=-1`.
  - Navigation APIs: `Parent`, `Children`, `FirstChild`, `LastChild`, `PrevSibling`, `NextSibling`, `Enclosing`, `ChildAt`, `ParentEdge`.
  - Search/traversal APIs: `Preorder`, `Inspect`, `FindNode`, `FindByPos`, `Contains`.
  - Relies on push/pop event pairing (`event.index`) and packed edge metadata (`parent` on pop events).
- **Dependencies**:
  - `go/ast`, `go/token` for node/position semantics.
  - `iter` for sequence iterators.
  - `reflect` for `String()`.
  - Internal helpers: `maskOf`, `packEdgeKindAndIndex`, `unpackEdgeKindAndIndex`, `Inspector.events`.
  - External: `golang.org/x/tools/go/ast/edge`.
- **Integration role**: Main high-level consumer API over `Inspector`; this is the “richer” interface compared with legacy `Inspector.Preorder/Nodes/WithStack`.
- **Risks**:
  - Many methods panic on misuse (`Root` restrictions, bad index, mixed inspectors).
  - Correctness depends on event invariants; corrupted traversal tables break navigation.
  - `FindByPos` contains edge-case logic (overlapping `FuncDecl` name/type, file ordering) that is easy to regress.
  - Sibling semantics can be surprising when parent has mixed child lists from multiple fields.
- **Study notes**:
  - Treat events as a balanced-parenthesis tree: push at `i`, pop at `events[i].index`.
  - Type-mask pruning is a core perf trick (`events[pop].typ` tells if subtree can be skipped).
  - Understand `ParentEdge`/`ChildAt` together; they expose structural field identity, not just adjacency.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/inspector.go`

- **Purpose**: Core `Inspector` implementation that precomputes AST traversal events once, then serves fast filtered traversals.
- **Important symbols/configuration**:
  - `Inspector{events []event}`.
  - `event` fields:
    - `node`: AST node.
    - `typ`: push = node type bit; pop = union of descendant type bits.
    - `index`: paired push/pop index.
    - `parent`: push = parent push index; pop = packed edge kind/index.
  - APIs: `New`, `Preorder`, `Nodes`, `WithStack`.
  - Helpers: `packEdgeKindAndIndex`, `unpackEdgeKindAndIndex`, `traverse`, `visitor.push/pop`.
- **Dependencies**:
  - `go/ast` and `edge` package.
  - `typeOf`/`maskOf` from `typeof.go`.
  - `walk` from `walk.go`.
- **Integration role**: Foundational data structure for all cursor and iterator traversal logic; converts AST into a compact, skip-friendly linear form.
- **Risks**:
  - Bit-packing constraints (`uint25` slice index, int32 event indices) guarded by panic checks.
  - Performance-sensitive code duplication is intentional; refactors can silently degrade runtime.
  - Traversal correctness depends on `walk` being in lockstep with `ast.Inspect` behavior.
- **Study notes**:
  - `events[pop].typ` is the pruning accelerator.
  - `WithStack` maintains explicit stack slice; compare with `Cursor.Enclosing` for newer usage patterns.
  - Capacity preallocation (`extent*33/100`, capped at 1e6) is a key construction optimization.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/iter.go`

- **Purpose**: Go 1.23 iterator-based traversal surface (`iter.Seq`) for inspector users.
- **Important symbols/configuration**:
  - Build tag: `//go:build go1.23`.
  - `PreorderSeq(types ...ast.Node) iter.Seq[ast.Node]`.
  - Generic `All[N, S](in *Inspector) iter.Seq[N]` for typed iteration.
  - Both duplicate loop logic from `Preorder` to avoid extra dynamic-call overhead.
- **Dependencies**:
  - `iter` stdlib package.
  - `go/ast`.
  - Internal `maskOf`, `typeOf`, `Inspector.events`.
- **Integration role**: Convenience/modern API layer; interoperates with same event table and pruning model as other traversals.
- **Risks**:
  - Build-conditional file can cause API differences across toolchains <1.23.
  - Uses type assertions in `All` (`ev.node.(N)`), relying on matching mask/type assumptions.
- **Study notes**:
  - Iterator contract supports early termination via `yield` return false.
  - Functionally near-identical to `Preorder`; differences are ergonomics and break semantics.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/typeof.go`

- **Purpose**: Fast mapping from concrete `ast.Node` type to one-bit `uint64` mask, enabling very cheap filter checks during traversal.
- **Important symbols/configuration**:
  - Node-type constants (`nArrayType` … `nValueSpec`) define bit positions.
  - `typeOf(ast.Node) uint64` uses fast-path `*ast.Ident` + large type switch.
  - `maskOf([]ast.Node) uint64`: empty input => `math.MaxUint64` (“match all”).
- **Dependencies**:
  - `go/ast`, `math`.
- **Integration role**: Shared primitive used across inspector/cursor/iterator traversal to decide callback eligibility and subtree pruning.
- **Risks**:
  - If Go AST adds node types not covered, `typeOf` returns 0 (filter misses).
  - 64-bit mask limits tracked node categories to <=64 distinct bits.
  - Any mismatch between `typeOf` and `walk`/actual AST nodes can cause silent filtering bugs.
- **Study notes**:
  - Comments document benchmark-driven design; type switch chosen for branch prediction.
  - This file encodes a stable performance contract; “cleanups” here can be expensive.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/inspector/walk.go`

- **Purpose**: Custom AST walker (fork of `ast.Inspect`) that emits inspector visitor push/pop events and captures edge-field metadata.
- **Important symbols/configuration**:
  - `walkList` generic helper.
  - `walk(v, ek, index, node)` full node-type dispatch.
  - For each child: calls `walk` with `edge.Kind` and list index (`-1` for scalar fields).
  - Ends with `v.pop(node)`; default case panics on unexpected types.
- **Dependencies**:
  - `go/ast`, `fmt`.
  - `edge` enums (`golang.org/x/tools/go/ast/edge`).
  - `visitor` from `inspector.go`.
- **Integration role**: Single source of truth for traversal order and parent-edge encoding used by all higher-level cursor operations (`ParentEdge`, `ChildAt`, sibling/child navigation).
- **Risks**:
  - Any divergence from upstream `ast.Inspect` ordering/coverage breaks consistency guarantees.
  - New AST fields/types in newer Go versions can cause missed traversal or panic in default branch.
  - Edge kind assignment bugs directly corrupt structural navigation APIs.
- **Study notes**:
  - Keep `switch` case order aligned with `ast.go` as noted.
  - Comments indicate `TestInspectAllNodes` is intended guardrail; this file is high-regression-risk when updating Go versions.

