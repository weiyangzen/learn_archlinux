# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/converter/tarconverter/tarconverter.go

Source group: `group-033656-26f9a205e8e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/converter/tarconverter/tarconverter.go`

### Purpose
Implements a streaming tar transformer: `NewReader` wraps an input tar stream and returns an `io.ReadCloser` that emits the same entries while optionally mutating each `tar.Header` via a callback.

### Important symbols / behavior
- `type HeaderConverter func(*tar.Header)`
  - Hook to mutate per-entry metadata (name, mode, uid/gid, etc.) before header write.
- `func NewReader(srcContent io.Reader, headerConverter HeaderConverter) io.ReadCloser`
  - Creates `io.Pipe()` and runs conversion in a goroutine.
  - Reads source entries via `tar.NewReader(srcContent)`.
  - Writes transformed tar via `tar.NewWriter(w)`.
  - Loop:
    1. `srcTar.Next()`
    2. On `io.EOF`: closes tar writer, then **drains remaining `srcContent` to EOF** (`io.Copy(io.Discard, srcContent)`), then closes pipe (or with error).
    3. Applies `headerConverter` if non-nil.
    4. `WriteHeader`, then copies file payload `io.Copy(rebasedTar, srcTar)`.

### Dependencies
- Standard library only:
  - `archive/tar` for archive parsing/writing.
  - `io` for stream piping/copying/discard.
  - `errors` for `errors.Is(err, io.EOF)` checks.

### Integration role
- Vendored under BuildKit utility path; used as a low-level adapter when archive headers must be rewritten without fully materializing archives.
- Enables composable tar stream processing in container build/archive flows while preserving streaming behavior.

### Risks / caveats
- Goroutine lifecycle depends on downstream reading from returned pipe; slow/non-reading consumers can block conversion.
- No context/cancellation support in this helper; cancellation must come from surrounding stream closure.
- Explicitly suppresses GoSec G110 concern around copy/decompression-bomb risk; upstream callers must enforce trust/limits on input streams.
- Header mutation happens in-place; incorrect converter logic can produce invalid or unsafe tar metadata.

### Study notes
- EOF path is intentionally non-trivial: after tar EOF, it drains the underlying `srcContent` to hard EOF (linked PR discussion), which matters when tar is embedded in a larger framed stream or when callers expect full source consumption.
- Error propagation strategy is via `w.CloseWithError(err)`, so reader-side consumers should check read/close errors to detect conversion failures.

