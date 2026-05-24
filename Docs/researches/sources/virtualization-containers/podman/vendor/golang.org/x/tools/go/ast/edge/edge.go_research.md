# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/edge/edge.go

Source group: `group-035902-1b63044365da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/ast/edge/edge.go`

**Purpose**
- Defines a compact enum (`Kind`) for AST parent→child field edges (`ast.Node` struct fields that themselves hold `ast.Node` or slices of them).
- Provides runtime metadata and accessors so callers can map `Kind` ⇄ `(node type, field)` and fetch child nodes generically.

**Important symbols / configuration**
- `type Kind uint8`: edge identifier; `Invalid` is root/sentinel.
- `const (...)`: exhaustive edge list (alphabetically named `Type_Field`), ending with `maxKind`.
- `var _ = [1 << 7]struct{}{}[maxKind]`: compile-time guard that edge encoding stays within 7 bits (inspector dependency).
- `type fieldInfo`: stores `nodeType`, `field name`, struct field index, and declared field type.
- `func info[N ast.Node](fieldName string) fieldInfo`: reflection helper binding enum entry to actual AST struct field; panics if field missing.
- `var fieldInfos = [...]fieldInfo{...}`: authoritative table mapping every `Kind` to metadata.
- Methods:
  - `String()`: prints `Type.Field`.
  - `NodeType()`, `FieldName()`, `FieldType()`: metadata access.
  - `Get(n ast.Node, idx int) ast.Node`: reflected child retrieval; `idx=-1` for scalar fields, otherwise slice index.

**Dependencies**
- Standard library only: `go/ast`, `reflect`, `fmt`.
- Implicit contract with Go AST struct shapes and names (e.g., `*ast.FuncDecl.Body`).

**Integration role**
- Serves as a low-level schema for traversal/inspection components in `x/tools` that need stable(ish) programmatic edge identity instead of ad-hoc type switches.
- Likely consumed by inspector/walker internals that encode edges densely and need fast metadata lookup.

**Risks / caveats**
- Panics on misuse:
  - wrong node dynamic type passed to `Get`,
  - invalid slice index in `Get`,
  - stale field mapping in `info(...)` if upstream AST API changes.
- Enum numbering explicitly unstable; persisted serialized values across versions are unsafe.
- Reflection-based access is flexible but can hide type mistakes until runtime.

**Study notes**
- This file is generated/maintained as a canonical edge catalog; treat `fieldInfos` as source of truth.
- `Kind` is intentionally small (`uint8` + 7-bit bound), indicating performance/encoding constraints in downstream inspector logic.
- When debugging traversal bugs, check `(Kind, NodeType, FieldType, idx)` consistency first; many failures manifest as `panic` from `Get`.

