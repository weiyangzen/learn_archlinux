# Research: sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/compression/compression_detect.go

Source group: `group-035332-332b5962f0ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/compression/compression.go`

**Purpose**
- Implements stream-level compression/decompression utilities for tar-like archives.
- Handles format detection handoff (`Detect`) and returns `io.ReadCloser`/`io.WriteCloser` wrappers for callers.
- Optimizes for runtime portability and performance: pure-Go paths where possible, external binaries (`unpigz`, `xz`) when beneficial.

**Important Symbols / Configuration**
- `type Compression int` with enum values: `None`, `Bzip2`, `Gzip`, `Xz`, `Zstd`.
- `(*Compression).Extension()` maps enum to archive filename suffix (`tar`, `tar.gz`, `tar.zst`, etc.).
- `DecompressStream(archive io.Reader)`:
  - Buffers input, peeks first 10 bytes, runs `Detect`.
  - Routes to:
    - `gzipDecompress` (can use `unpigz` or Go gzip)
    - `bzip2.NewReader`
    - `xzDecompress` (`xz -d -c -q`)
    - `zstd.NewReader`
    - pass-through for `None`.
- `CompressStream(dest io.Writer, compression Compression)`:
  - Supports write for `None`, `Gzip`.
  - Explicitly rejects `Bzip2`, `Xz` for write.
- `MOBY_DISABLE_PIGZ` env var:
  - If parseable and true, disables `unpigz` acceleration and forces Go gzip reader.
  - Invalid boolean logs warning and continues normal fallback logic.
- `cmdStream(cmd, in)`:
  - Pipes command stdout back as read stream.
  - Captures stderr and folds it into close error if command fails.
  - Wait synchronization via `done` channel.

**Dependencies**
- Stdlib: `bufio`, `compress/gzip`, `compress/bzip2`, `os/exec`, `io`, `context`, etc.
- External:
  - `github.com/klauspost/compress/zstd` (zstd decode).
  - `github.com/containerd/log` (debug/warn logging).
- Runtime binaries (optional/required by path):
  - Optional: `unpigz`.
  - Required for xz decompression path: `xz`.

**Integration Role**
- Central archive I/O abstraction used by higher-level archive/tar handling code.
- Converts raw reader/writer streams into algorithm-specific processing with consistent close behavior.
- Detect+decompress contract allows callers to pass unknown stream types safely.

**Risks / Edge Cases**
- `Xz` decompression depends on external `xz` binary availability; missing binary yields runtime error.
- `cmdStream` uses subprocesses; failures surface asynchronously on read/close, not always at creation time.
- `DecompressStream` ignores `Peek` EOF for empty input by design (empty layer behavior), which may hide malformed tiny inputs in some contexts.
- `CompressStream` does not support zstd write path even though zstd read is supported.
- Env parsing for `MOBY_DISABLE_PIGZ` logs warning only; invalid values do not hard-fail.

**Study Notes**
- `bufferedReader` + pooled 32KB `bufio.Reader` reduces allocation churn for many decompressions.
- Cancellation strategy (`context.WithCancel`) is tied to returned closer to avoid lingering subprocesses.
- Close ordering in `cmdStream` is deliberate: close pipe reader first, then wait for process exit to avoid deadlock.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/compression/compression_detect.go`

**Purpose**
- Performs lightweight magic-number detection of compression format from a byte prefix.

**Important Symbols / Configuration**
- Magic constants/bytes:
  - `bzip2Magic`, `gzipMagic`, `xzMagic`, `zstdMagic`.
  - Zstd skippable frame range via:
    - `zstdMagicSkippableStart = 0x184D2A50`
    - `zstdMagicSkippableMask = 0xFFFFFFF0`
- `Detect(source []byte) Compression`:
  - Checks in fixed order: `Bzip2`, `Gzip`, `Xz`, `Zstd`.
  - Returns `None` if no matcher matches.
- `magicNumberMatcher(m []byte)` generic prefix matcher.
- `zstdMatcher()` handles:
  - Standard zstd frame magic prefix.
  - Skippable frame magic range (requires at least 8 bytes).

**Dependencies**
- Stdlib only: `bytes`, `encoding/binary`.
- No external binaries or packages here.

**Integration Role**
- Called by `DecompressStream` to select decompression backend.
- Serves as single source of format-identification rules for the compression package.

**Risks / Edge Cases**
- Detection relies on prefix bytes only; truncated headers may classify as `None`.
- Check order is fixed; if future formats share prefixes, ordering will matter.
- Zstd skippable frame logic expects enough bytes and little-endian decoding consistency.

**Study Notes**
- Zstd detection is more nuanced than other formats due to RFC-defined frame variants.
- The map in `Detect` is rebuilt each call; small overhead, likely negligible for archive operations.

