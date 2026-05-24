# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/compression/compression_detect.go

Source group: `group-033719-599d0f43de15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/compression/compression.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/compression/compression.go)
- **Purpose**: Core stream-level compression/decompression utilities for tar archives, including format detection handoff, reader/writer wrapping, and external-command-backed decompression paths.
- **Important symbols/config**:
  - `type Compression` with enum values `None/Bzip2/Gzip/Xz/Zstd` and `(*Compression).Extension()`.
  - `DecompressStream(io.Reader)` probes first bytes (`Peek(10)`), then dispatches to gzip/bzip2/xz/zstd handlers.
  - `CompressStream(io.Writer, Compression)` only supports `None` and `Gzip` for writing; bzip2/xz writes are explicit errors.
  - `MOBY_DISABLE_PIGZ` controls whether gzip decompression may use `unpigz` acceleration.
  - `bufioReader32KPool` + `bufferedReader` reuse 32KiB readers and return them to pool on EOF.
- **Dependencies**:
  - Stdlib: `gzip`, `bzip2`, `os/exec`, `context`, `io.Pipe`, `sync.Pool`.
  - External: `github.com/klauspost/compress/zstd`, `github.com/containerd/log`.
  - System binaries at runtime: `unpigz` (optional), `xz` (required for xz path).
- **Integration role**:
  - Acts as the package’s execution layer after detection, abstracting caller code from per-format details and process lifecycle (`cmdStream` wraps subprocess stdout as `io.ReadCloser`).
  - Balances portability and performance: pure-Go fallback for gzip, external tools for xz/unpigz.
- **Risks / edge cases**:
  - Runtime dependency on `xz` binary for xz decompression; missing binary becomes runtime failure.
  - `CompressStream` asymmetry (read supports more formats than write) can surprise integrators.
  - `Detect`-then-decompress uses initial peek bytes; malformed headers can route incorrectly to codec errors later.
  - Subprocess paths (`cmdStream`) require careful close discipline; code mitigates with `done` channel + wrapper `Close()`.
- **Study notes**:
  - Trace callers of `DecompressStream` to see error propagation and cleanup behavior.
  - Verify operational environments include `xz`/`unpigz` expectations.
  - Check whether zstd write support is intentionally absent here or implemented elsewhere.

### [sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/compression/compression_detect.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/compression/compression_detect.go)
- **Purpose**: Byte-signature detection for archive compression type before decompression dispatch.
- **Important symbols/config**:
  - Magic constants for `bzip2`, `gzip`, `xz`, `zstd`.
  - `Detect(source []byte) Compression` checks formats in fixed order: `Bzip2`, `Gzip`, `Xz`, `Zstd`; returns `None` if no match.
  - `zstdMatcher()` supports both standard zstd frames and RFC8878 skippable frames via masked little-endian magic check.
- **Dependencies**:
  - Stdlib-only: `bytes`, `encoding/binary`.
- **Integration role**:
  - Provides the format classification used by `DecompressStream`; correctness here directly controls codec selection.
- **Risks / edge cases**:
  - Detection is prefix-based and non-validating; true decode validity is deferred to actual decoder.
  - `Detect` builds a map each call (small overhead, likely negligible but avoidable).
  - Skippable-frame detection requires at least 8 bytes; shorter inputs default to non-zstd.
- **Study notes**:
  - Good place to add/verify tests for ambiguous/short/truncated headers.
  - If new formats are introduced, ordering and matcher specificity should be reviewed to prevent false positives.

