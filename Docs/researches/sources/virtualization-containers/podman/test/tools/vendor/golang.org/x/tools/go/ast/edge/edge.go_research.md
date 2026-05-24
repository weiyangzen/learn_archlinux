# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/edge/edge.go

Source group: `group-035073-34b986535874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/ast/edge/edge.go`

### Purpose
Defines a compact enum-like identifier (`Kind`) for AST child-edge fields (e.g., `FuncDecl_Body`, `IfStmt_Cond`) and provides reflection-based metadata/access helpers so tooling can address AST node relationships generically.

### Important Symbols / Configuration
- `type Kind uint8`: edge identifier type.
- `const (...)`: full list of edge kinds plus `Invalid` and `maxKind`.
  - Comments note ordering is alphabetical and numbering is not stable.
- `func (k Kind) String() string`: prints `Type.Field` label.
- `NodeType()`, `FieldName()`, `FieldType()`: metadata lookup via `fieldInfos`.
- `Get(n ast.Node, idx int) ast.Node`:
  - Requires exact node type match with `k.NodeType()`.
  - Supports slice fields via `idx` (non-slice requires `idx == -1`).
  - Panics on mismatched type / invalid index / invalid cast assumptions.
- `var _ = [1 << 7]struct{}{}[maxKind]`: compile-time guard that kind count fits 7 bits (dependency contract with inspector).
- `type fieldInfo` + generic `info[N ast.Node](fieldName string)`:
  - Builds per-kind metadata from reflection (`reflect.TypeFor`, `FieldByName`).
- `var fieldInfos = [...]fieldInfo{...}`: central static mapping from `Kind` to AST field metadata.

### Dependencies
- Standard library only: `fmt`, `go/ast`, `reflect`.
- Relies on Go reflection features, including `reflect.TypeFor` generics support.
- Semantically coupled to Go AST struct field names/types and to an external “inspector relies on 7-bit encoding” constraint.

### Integration Role
Acts as a low-level bridge for AST traversal/inspection code that wants stable symbolic edge names instead of ad hoc per-node logic. Enables generic child lookup and field introspection while keeping encoding small for downstream inspector internals.

### Risks
- Heavy reflection path; misuse causes runtime panics (type mismatch, bad index).
- Enum numbering intentionally unstable; persisting numeric values across versions is unsafe.
- Tight coupling to `go/ast` internals: upstream field rename/removal would fail at init (`panic` in `info`).
- `Get` assumes caller knows whether field is slice vs non-slice (`idx` contract).

### Study Notes
- Treat `Kind` as symbolic-only, not durable serialized IDs.
- For safe use, always validate node type and field cardinality before calling `Get`.
- `fieldInfos` is the authoritative mapping table; reading it gives immediate coverage of supported AST edges.


