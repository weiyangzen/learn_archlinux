## `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/manifest.go` (chunk 1/3)

### Purpose
This is a generated API manifest for Go’s standard library inside `x/tools/internal/stdlib`.  
It defines:

- `var PackageSymbols = map[string][]Symbol`

where each key is a stdlib import path (`"archive/tar"`, `"crypto/tls"`, etc.), and each value is the exported symbol inventory for that package.

### Important symbols/configuration
- File is **generated** (`generate.go`) and marked **DO NOT EDIT**.
- Core data structure in this chunk:
  - `PackageSymbols map[string][]Symbol`
- Each symbol entry appears to encode:
  - symbol name (including receiver-qualified methods like `(*Writer).AddFS`)
  - symbol kind (`Func`, `Method`, `Type`, `Const`, `Var`, `Field`)
  - version index/int (e.g., `22`, `24`, `26`) indicating first availability
  - optional signature string (present for many funcs)

### Dependencies
- No imports in this file; it is pure data initialization.
- Depends on package-local types/constants defined elsewhere in `internal/stdlib`:
  - `Symbol`
  - kind constants (`Func`, `Method`, `Type`, etc.)

### Integration role
- Serves as lookup data for toolchain logic that needs stdlib API knowledge by package/symbol/version.
- Likely used by `x/tools` analyzers and version-gating checks (symbol existence and “introduced in Go X” behavior).
- Since this is vendored in Podman’s tree, Podman tooling indirectly relies on this snapshot for Go-analysis behavior.

### Risks / caveats
- **Snapshot drift**: vendored manifest can become stale vs the active Go toolchain.
- **Generated file edits** are fragile; manual edits will be overwritten.
- **Large static table**: impacts source size/readability and can affect compile/load overhead.
- Version integers require external mapping logic; interpretation is not self-describing in this chunk alone.

### Study notes
- Read `generate.go` and the `Symbol` definition in the same package to confirm schema and version mapping.
- Use this file as authoritative symbol inventory, not behavioral docs.
- This chunk is only part 1/3; later chunks are needed for full package coverage and complete `go/types` tail.
