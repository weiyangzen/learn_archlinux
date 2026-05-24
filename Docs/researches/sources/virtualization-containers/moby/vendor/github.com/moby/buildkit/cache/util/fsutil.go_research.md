# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/util/fsutil.go

Source group: `group-033545-c4778dadec61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/util/fsutil.go`

### Purpose
Utility helpers for safe-ish filesystem access under a provided `root` in BuildKit cache code: read file bytes (optionally ranged), list directory entries (with optional include filter), and stat a single path, while normalizing path-related errors for caller-facing reporting.

### Important Symbols / Configuration
- `ReadRequest { Filename, Range }`
- `FileRange { Offset, Length }`
- `ReadFile(ctx, root, req) ([]byte, error)`
  - Resolves `root + Filename` via `fs.RootPath`.
  - Optional ranged read via `io.NewSectionReader`.
  - Rewrites `os.PathError.Path` back to request path for clearer errors.
- `ReadDirRequest { Path, IncludePattern }`
- `ReadDir(ctx, root, req) ([]*fstypes.Stat, error)`
  - Builds `fsutil.FilterOpt` with `IncludePatterns` when provided.
  - Uses `fsutil.Walk`; collects `info.Sys().(*fstypes.Stat)`.
  - Calls `filepath.SkipDir` for directories (prevents recursion).
- `StatFile(ctx, root, path) (*fstypes.Stat, error)`
  - `fsutil.Stat` on rooted path, with error-path rewrite via `replaceErrorPath`.
- `replaceErrorPath(err, path)`
  - Mutates `*os.PathError` in wrapped chain.

### Dependencies
- `github.com/containerd/continuity/fs` (`fs.RootPath`) for rooted path resolution.
- `github.com/tonistiigi/fsutil` + `fstypes` for stat/walk metadata.
- `github.com/pkg/errors` for wrapping/stack and `errors.As`.
- Go stdlib: `os`, `io`, `filepath`, `context`.

### Integration Role
Acts as a boundary layer between higher-level cache/build logic and raw filesystem operations. It standardizes:
- root-constrained path handling,
- lightweight filtering during directory reads,
- consistent error wrapping and path presentation.

### Risks / Edge Cases
- `ctx` is unused in `ReadFile`/`StatFile` (no cancellation during `ReadAll`/`Stat`).
- `FileRange` fields are `int`; negative or overflow-prone values are not validated here.
- `ReadFile` uses `io.ReadAll`; large files can cause memory pressure.
- `ReadDir` assumes `info.Sys()` is `*fstypes.Stat`; treated as impossible but guarded with hard error.
- `replaceErrorPath` mutates wrapped error objects; comment notes this is library-behavior-dependent and potentially brittle.

### Study Notes
- `fs.RootPath` is key to avoiding path traversal outside `root`.
- `ReadDir` behavior is “list immediate matched entries” rather than deep traversal due to `SkipDir`.
- Error-path rewriting mirrors `os.DirFS.Open` style UX: internal mount path hidden, request path shown.


