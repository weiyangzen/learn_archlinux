# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/stdlib/stdlib.go

Source group: `group-035092-ba0751613177`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `deps.go` — generated stdlib package graph data and bootstrap set

- **Purpose**: Pure data file backing `internal/stdlib` graph queries. It defines package names plus compactly encoded direct-import edges, and the bootstrap package allowlist.
- **Important symbols/config**:
  - `type pkginfo { name string; deps string }`: each std package entry.
  - `var deps = [...]pkginfo{...}`: sorted package table; `deps` field stores varint-encoded **delta** indices into the same table.
  - `var bootstrap = map[string]bool{...}`: package membership set for toolchain bootstrap constraints.
  - `const BootstrapVersion = Version(24) // go1.24.6`: policy boundary for `IsBootstrapPackage`.
- **Dependencies**: None beyond built-in types; consumed by `import.go`.
- **Integration role**: Generated artifact (`generate.go`) vendored from `golang.org/x/tools`; provides stable embedded metadata so tooling can answer stdlib import/dependency questions without reading a live GOROOT.
- **Risks**:
  - Manual edits are unsafe (`DO NOT EDIT`); encode/order mismatches would corrupt graph traversal.
  - Data can drift from host Go tree; comments explicitly note graph may differ from analyzed source tree.
  - Bootstrap list/version staleness can misclassify packages for language-version checks.
- **Study notes**:
  - Delta+varint encoding is space-optimized and assumes deterministic package ordering.
  - Large scope includes internal/vendor std packages, not just public top-level APIs.

### `import.go` — query API over embedded import graph

- **Purpose**: Implements runtime API for direct imports, transitive dependencies, package lookup, and bootstrap classification using the data in `deps.go`.
- **Important symbols/config**:
  - `Imports(pkgs ...string) iter.Seq[string]`: yields direct imports in table order.
  - `Dependencies(pkgs ...string) iter.Seq[string]`: DFS over encoded edges; yields deterministic topological order (postorder), including the root package.
  - `find(pkg string)`: binary search over `deps[:]` using `slices.BinarySearchFunc` + `strings.Compare`.
  - `IsBootstrapPackage(pkg string) bool`: map lookup into `bootstrap`.
- **Dependencies**:
  - Standard libs: `encoding/binary`, `slices`, `strings`.
  - Go iterator package: `iter` (Go 1.23+ style sequence API).
  - Data globals from `deps.go`: `deps`, `pkginfo`, `bootstrap`.
- **Integration role**: Operational layer used by tools needing fast stdlib graph introspection (e.g., analyzers/version checks) in vendored `x/tools`.
- **Risks**:
  - Assumes `deps` sorted by name; if generation invariant breaks, `find` fails silently (unknown package behavior = empty).
  - Recursive DFS in `Dependencies` could be stack-sensitive in pathological graphs (stdlib graph is bounded, so low practical risk).
  - Graph excludes compiler implicit runtime deps (explicitly documented), so results are semantic imports, not full link-time closure.
- **Study notes**:
  - Bitset `seen` is fixed-size at compile time: `[1 + len(deps)/8]byte`.
  - Unknown packages intentionally produce no output, not errors.

### `stdlib.go` — core stdlib symbol/version model helpers

- **Purpose**: Defines primary public types for stdlib symbol metadata (name/kind/version/signature) and helper parsing utilities.
- **Important symbols/config**:
  - `type Symbol`: fields `Name`, `Kind`, `Version`, optional `Signature`.
  - `type Kind int8` + constants: `Type`, `Func`, `Var`, `Const`, `Field`, `Method`.
  - `type Version int8`, `String()` via prefilled `versions` table.
  - `init()`: initializes `versions[i] = "go1.%d"`.
  - `HasPackage(path string)`: checks `PackageSymbols` membership (defined elsewhere in package).
  - `(*Symbol).SplitField()` and `SplitMethod()`: structured parsing; both panic if called on wrong kind.
- **Dependencies**: `fmt`, `strings`, and package-level `PackageSymbols` generated data from sibling files.
- **Integration role**: Data model foundation for version-aware symbol availability and API surface checks in `x/tools/internal/stdlib`.
- **Risks**:
  - `Version`/`versions` table bounded to 30 entries; future Go minors require table size updates.
  - `SplitField`/`SplitMethod` panic on misuse; callers must enforce `Kind`.
  - `Signature` format is intentionally not fully unambiguous/parseable (noted TODO), limiting machine parsing reliability.
- **Study notes**:
  - `//go:generate go run generate.go` indicates package is largely generated/derived.
  - Method receiver parsing expects canonical `"(T).M"` / `"(*T).M"` shape.

