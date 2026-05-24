# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/longpath/longpath.go

Source group: `group-032916-51257408d150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/longpath/longpath.go`

### Purpose
Provides a small Windows-path utility `LongAbs` that normalizes input paths into NT “long path” form so downstream Windows APIs can handle long paths consistently.

### Important symbols / behavior
- `func LongAbs(path string) (string, error)`
  - Fast-path: if input already starts with `\\?\` or `\\.\`, returns unchanged.
  - If path is not absolute, resolves it via `filepath.Abs`.
  - If resulting absolute path is a UNC path (`\\server\share\...`), converts to `\\?\UNC\server\share\...`.
  - Otherwise prefixes local absolute path with `\\?\`.

### Dependencies
- Standard library only:
  - `path/filepath` for `IsAbs` and `Abs`
  - `strings` for prefix checks

### Integration role
- Vendor helper in `hcsshim` internals, likely used before Windows filesystem or container-host interactions where path-length and device-path semantics matter.
- Ensures callers pass canonical long-path-style values without duplicating prefix logic.

### Risks / edge cases
- Purely prefix-based checks; does not validate path correctness beyond absoluteness conversion.
- Behavior is Windows-specific in intent; use outside Windows context may be nonsensical.
- `filepath.Abs` can fail (propagated error), so callers must handle returned error.
- `\\.\` device paths are passed through untouched; caller must ensure that is safe/expected.

### Study notes
- Key Windows mapping here:
  - local absolute path: `C:\x` -> `\\?\C:\x`
  - UNC path: `\\srv\share\x` -> `\\?\UNC\srv\share\x`
- This utility is intentionally minimal and avoids normalization beyond what `filepath.Abs` provides.

