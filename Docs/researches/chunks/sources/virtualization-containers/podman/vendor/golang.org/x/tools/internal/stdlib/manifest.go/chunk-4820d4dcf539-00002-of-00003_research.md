### CHUNK Research Notes: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/manifest.go` (bytes `262144-524288`)

**Purpose**
- This chunk is a large static manifest table mapping stdlib package paths to exported API entries.
- Each entry encodes symbol name plus metadata (symbol kind like `Func`/`Method`/`Type`/`Field`/`Const`/`Var`, a numeric version gate, and optional signature text).

**Important symbols/configuration in this chunk**
- Continues and completes a large `go/types` API block (including generics-era symbols like `TypeParam`, `TypeList`, `Instantiate`, `Satisfies`, `Alias`).
- Covers many packages from `go/version`, `hash/*`, `html/template`, `image/*`, `io`, `net/*`, `os`, `reflect`, `runtime/*`, `slices`, `sync/atomic`, into a very large `syscall` surface.
- Newer-era APIs are present with higher numeric gates (e.g., `log/slog`, `math/rand/v2`, `iter`, `maps`, `slices`, `os.Root`, `net/http` newer helpers), indicating version-aware availability tracking.

**Dependencies and integration role**
- Pure data; no runtime behavior in this chunk beyond compile-time table initialization.
- Intended for `golang.org/x/tools` internals to answer “is symbol X in package Y available for Go version Z?” style queries.
- In this repo, it is vendored under Podman’s dependency tree, so it supports tooling behavior (analysis/lint/type tooling), not Podman domain logic.

**Risks**
- Staleness vs upstream Go releases can cause false positives/negatives in version-gated diagnostics.
- Table size and breadth (especially `syscall`) increases maintenance/error risk if regenerated incorrectly.
- Any mismatch between numeric gate semantics and actual Go version mapping can silently skew tooling results.

**Study notes**
- This is clearly generated/curated manifest data; verify the generator and version-index mapping elsewhere in `internal/stdlib` before editing manually.
- For audits, diff this vendored file against upstream `x/tools` for the exact Go toolchain version used by the project.
