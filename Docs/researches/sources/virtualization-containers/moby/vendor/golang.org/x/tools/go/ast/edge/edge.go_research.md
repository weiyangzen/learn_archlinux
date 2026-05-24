# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/edge/edge.go

Source group: `group-034349-b88f4425b8b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/ast/edge/edge.go`

- **Purpose:** Defines a compact `edge.Kind` enum for AST child-field edges (`ast.Node` struct fields that reference other nodes), plus runtime metadata/access helpers.
- **Core symbols:** `Kind`, `fieldInfo`, `fieldInfos`, `info[N ast.Node]`, and methods `String()`, `NodeType()`, `FieldName()`, `FieldType()`, `Get(n, idx)`.
- **Enum design:** Constants are `Type_Field` (e.g., `FuncDecl_Body`), with `Invalid` for traversal root and `maxKind` sentinel. Comment mandates stable numeric values even if sort order changes.
- **Reflection mapping:** `info[*ast.X]("Field")` resolves each enum entry to `(node type, field name, field index, declared field type)` at init time via `reflect.TypeFor` + `FieldByName`.
- **Child extraction contract:** `Get` enforces exact node pointer type match (`k.NodeType() == reflect.TypeOf(n)`), supports slice fields via `idx`, requires `idx == -1` for non-slices, then type-asserts to `ast.Node`.
- **Configuration/constraints:** Hard limit check `var _ = [1 << 7]struct{}{}[maxKind]` guarantees encoding fits 7 bits (inspector dependency).
- **Dependencies:** Standard `fmt`, `go/ast`, `reflect`; no external runtime deps in this file.
- **Integration role:** Serves as the canonical edge registry used by traversal/inspection code to refer to AST child links by stable numeric ID instead of repeated reflection logic.
- **Risks:** Panics on wrong node type, wrong `idx`, or missing field names during initialization; tightly coupled to Go AST definitions and Go version changes; enum growth must preserve backward-compatible numbering and stay within 7-bit bound.
- **Study notes:** Treat this as a generated-like compatibility table maintained manually. When Go AST adds fields/types, new `Kind` values should be appended (not inserted), with corresponding `fieldInfos` entries and awareness of encoding limit.

