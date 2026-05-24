# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/compression/compression.go

Source group: `group-033178-ae04e6724d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/compression/compression.go`

### Purpose
Implements stream-level compression detection, decompression, and compression helpers for container archive data. It abstracts algorithm handling behind a small `Compression` enum and reader/writer wrappers.

### Important symbols and configuration
- `type Compression int` with values: `Uncompressed`, `Gzip`, `Zstd`, `Unknown`.
- `DetectCompression(source []byte) Compression`: detects format from magic bytes.
- `DecompressStream(archive io.Reader) (DecompressReadCloser, error)`: peeks header, picks decompressor, returns wrapped `ReadCloser` that also exposes `GetCompression()`.
- `CompressStream(dest io.Writer, compression Compression) (io.WriteCloser, error)`: creates gzip/zstd/uncompressed writer.
- `(*Compression).Extension() string`: maps enum to file extension (`gz`, `zst`, `unknown`, or empty).
- Gzip external-tool toggles:
  - `CONTAINERD_DISABLE_PIGZ`
  - `CONTAINERD_DISABLE_IGZIP`
- `gzipDecompress(...)`: one-time runtime selection (`sync.Once`) of `igzip` then `unpigz`, fallback to Go `gzip.NewReader`.

### Dependencies
- Stdlib: `bufio`, `bytes`, `compress/gzip`, `context`, `encoding/binary`, `fmt`, `io`, `os`, `os/exec`, `strconv`, `sync`.
- External:
  - `github.com/klauspost/compress/zstd` for zstd encode/decode.
  - `github.com/containerd/log` for debug/warn logging.
- OS/process dependency for optional external gzip decompression (`igzip`/`unpigz` via `exec.LookPath` + `exec.CommandContext`).

### Integration role
- Sits in containerd archive pipeline: upstream code can pass any archive stream and get transparent decompression plus detected original format.
- Uses pooled `bufio.Reader` (`32KiB`) to reduce allocations for repeated stream handling.
- `cmdStream` bridges external decompressor stdout to returned reader via `io.Pipe`, allowing streaming behavior rather than full-buffering.

### Risks and edge cases
- `DetectCompression` iterates a map; iteration order is nondeterministic, but current magic checks are non-overlapping so behavior is effectively stable.
- `writeCloserWrapper.Close()` ignores errors from `closer` (calls but does not return), which may hide close failures in uncompressed wrapper usage.
- External command path probing/logging: `detectCommand` shadows `path` variable; debug log may print resolved path var name awkwardly when lookup fails.
- `DecompressStream` treats `io.EOF` from `Peek` as empty/uncompressed stream (intentional for zero-byte layer tar behavior).
- For gzip via external tool, failure details surface through `stderr` text in `CloseWithError`; consumers must read/close to observe these errors.

### Study notes
- Zstd detection handles both standard frames and RFC 8878 skippable frames (`0x184D2A50`..`0x184D2A5F`), not just the canonical zstd magic.
- Gzip decompression prioritizes performance by preferring `igzip`, then `unpigz`, unless disabled via env vars.
- `DecompressReadCloser` is useful when caller needs both decompressed bytes and original compression metadata for downstream decisions.

