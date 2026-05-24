# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/compression/compression_detect.go

Source group: `group-027744-2feddebfdf77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/compression/compression.go`

- **Purpose**
  - Provides archive stream decompression/compression helpers for `tar`-style payloads.
  - Detects compression by peeking header bytes, then wraps the right reader/writer implementation.

- **Important symbols / configuration**
  - `type Compression` with values: `None`, `Bzip2`, `Gzip`, `Xz`, `Zstd`.
  - `(*Compression).Extension()` maps enum to file suffix (`tar`, `tar.gz`, `tar.zst`, etc.).
  - `DecompressStream(archive io.Reader)`:
    - Uses `newBufferedReader` + `Peek(10)` for non-destructive detection input.
    - Dispatches to:
      - `gzipDecompress` (Go gzip or external `unpigz`)
      - `bzip2.NewReader`
      - `xzDecompress` (external `xz -d -c -q`)
      - `zstd.NewReader`
  - `CompressStream(dest, compression)`:
    - Supports `None` and `Gzip` writing.
    - Explicitly rejects `Bzip2` and `Xz` writes.
  - Env flag: `MOBY_DISABLE_PIGZ` (bool parse) disables `unpigz` path and forces Go gzip.
  - Process streaming helper: `cmdStream(cmd, in)` wires `stdin/stdout/stderr`, returns `io.ReadCloser`, propagates stderr on failure.

- **Dependencies**
  - Stdlib: `bufio`, `compress/gzip`, `compress/bzip2`, `context`, `os/exec`, `io`, `sync`, etc.
  - External: `github.com/containerd/log` (debug/warn logging), `github.com/klauspost/compress/zstd` (zstd decode).

- **Integration role**
  - Core adapter between archive consumers and compression backends.
  - Used in vendorized archive flows where layer/tar streams may be compressed with different algorithms.
  - External tool integration (`unpigz`, `xz`) is optional/fallback-driven for performance/format support.

- **Risks / edge cases**
  - Runtime dependency on `xz` binary for XZ decompression; missing binary likely causes start failure.
  - `cmdStream` relies on caller `Close()` to unblock/wait process cleanup.
  - `Detect` decision is header-based only (first bytes), so malformed streams may fail later at decoder stage.
  - `CompressStream` lacks `Zstd`/`Xz`/`Bzip2` write support despite read support for some formats.
  - `Peek(10)` EOF is intentionally treated as empty non-compressed stream.

- **Study notes**
  - `bufferedReader` + `sync.Pool` avoids per-call `bufio.Reader` allocations and returns reader to pool on EOF.
  - `readCloserWrapper` centralizes “reader + optional close hook” pattern for mixed backends.
  - Cancellation strategy (`context.WithCancel`) is used for subprocess-backed decoders and tied to returned closer.

---

### `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/compression/compression_detect.go`

- **Purpose**
  - Implements compression format detection from leading bytes (“magic numbers”).

- **Important symbols / configuration**
  - Magic constants/bytes:
    - `bzip2Magic`, `gzipMagic`, `xzMagic`, `zstdMagic`.
    - Zstd skippable frame support via:
      - `zstdMagicSkippableStart = 0x184D2A50`
      - `zstdMagicSkippableMask = 0xFFFFFFF0`
  - `Detect(source []byte) Compression`:
    - Tries matchers in fixed order: `Bzip2`, `Gzip`, `Xz`, `Zstd`; defaults to `None`.
  - `magicNumberMatcher` uses `bytes.HasPrefix`.
  - `zstdMatcher` handles both standard zstd frame prefix and skippable-frame range check with little-endian uint32.

- **Dependencies**
  - Stdlib only: `bytes`, `encoding/binary`.

- **Integration role**
  - Called by `DecompressStream` to choose decoder backend before actual stream consumption.
  - Encapsulates signature logic so decompression dispatch code stays simple.

- **Risks / edge cases**
  - Detection is prefix-based; partial/short input can return `None` (or false negatives until more bytes exist).
  - `Detect` rebuilds a `compressionMap` on every call (minor alloc overhead in hot paths).
  - Order-dependent matching is explicit; current signatures are distinct, but this is a maintenance point.

- **Study notes**
  - Zstd skippable-frame handling is a notable correctness detail often missed in simple magic-byte detection.
  - Using `[]Compression{...}` iteration keeps deterministic matching order independent of map iteration behavior.

