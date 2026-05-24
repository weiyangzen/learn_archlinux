# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/html/atom/table.go

Source group: `group-035824-7eef25fda2af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/net/html/atom/atom.go`

- **Purpose**: Runtime API for mapping HTML tag/attribute byte slices to compact `Atom` IDs and back to canonical strings.
- **Important symbols/configuration**:
  - `type Atom uint32`: packed encoding (`start` offset in high bits, `length` in low 8 bits).
  - `func (Atom) String()`: safe decode with bounds check against `atomText`.
  - `func (Atom) string()`: internal fast decode without bounds check.
  - `fnv(h, s)`: FNV-1 style hash step used by lookup.
  - `Lookup(s []byte)`: case-sensitive lookup with max-length guard and two hash table probes.
  - `String(s []byte)`: returns canonical interned string if known atom exists; otherwise falls back to `string(s)`.
- **Dependencies**:
  - Uses generated globals from `table.go`: `hash0`, `maxAtomLen`, `table`, `atomText`.
- **Integration role**:
  - Core hot-path utility for `golang.org/x/net/html` tokenization/parsing to reduce allocations and speed comparisons (`Atom` vs string compares).
- **Risks / edge behavior**:
  - Strictly case-sensitive (`DIV` will not match `div`).
  - If generated table/text ever become inconsistent, lookups silently miss or `String()` can return `""` on invalid bounds.
  - Lookup strategy is fixed two-probe; correctness depends on generator guaranteeing coverage.
- **Study notes**:
  - The bit-packing contract (`a>>8`, `a&0xff`) is the key to understanding both memory layout and lookup validation.
  - Public `String()` is defensive; private `string()` assumes trusted atom values from generated data.

## `sources/virtualization-containers/podman/vendor/golang.org/x/net/html/atom/table.go`

- **Purpose**: Generated static data backing atom lookup/decoding; declares the complete known HTML atom set.
- **Important symbols/configuration**:
  - Large `const` block (`A`, `Div`, `Href`, etc.): each `Atom` value already encodes string offset+length.
  - `const hash0`: seed for FNV hashing.
  - `const maxAtomLen = 25`: fast reject bound in `Lookup`.
  - `var table [1<<9]Atom`: 512-slot hashed dispatch table used by the two-probe lookup path.
  - `const atomText`: concatenated string pool for all atom spellings.
  - Header markers: `// Code generated ... DO NOT EDIT` and `//go:generate go run gen.go`.
- **Dependencies**:
  - Consumed directly by `atom.go`; generation depends on `gen.go` (not shown here).
- **Integration role**:
  - Acts as the package’s single source of truth for recognized tag/attribute/event names and their canonical string storage.
- **Risks / maintenance concerns**:
  - Manual edits are unsafe and will be overwritten; must regenerate from `gen.go`.
  - Vendored copy can drift from upstream HTML atom sets/spec changes.
  - Hash table correctness/performance is generator-dependent; bad generation would degrade hits.
- **Study notes**:
  - Presence of both legacy and modern names/events (including older HTML attributes/events) indicates compatibility-oriented coverage.
  - Mixed-case entries like `foreignObject`/`foreignobject` reflect intentional preservation of distinct spellings for case-sensitive matching paths.

