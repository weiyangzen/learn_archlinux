# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/ioutil/readcloser.go

Source group: `group-034103-538583c02ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/ioutil/pagewriter.go`

**Purpose**
- Implements `PageWriter`, an `io.Writer` wrapper that prefers page-aligned writes and buffered flushing.
- Optimizes write behavior by buffering small/un-aligned input, then writing full pages directly when possible.

**Important symbols / configuration**
- `defaultBufferBytes = 128 * 1024`: default buffered payload size before flush pressure.
- `PageWriter` fields:
  - `pageBytes`: page size (must be `> 0` via `verify.Assert`).
  - `pageOffset`: tracks current position modulo page size.
  - `bufferedBytes`, `buf`, `bufWatermarkBytes`: buffering + slack handling.
- `NewPageWriter(w, pageBytes, pageOffset)`: allocates buffer as `defaultBufferBytes + pageBytes` to allow slack completion.
- `Write(p []byte)`:
  - Fast-path buffers if under watermark.
  - Completes current partial page (“slack”) before flush.
  - Flushes aligned buffered data.
  - Writes full pages directly to underlying writer.
  - Recurses to buffer tail remainder.
- `Flush()/flush()`: writes pending buffer, updates `pageOffset`, clears buffer.

**Dependencies**
- Standard: `io`.
- etcd internal: `go.etcd.io/etcd/client/pkg/v3/verify` for invariant assertion.

**Integration role**
- Acts as a low-level write adaptor for components that care about page boundaries and batching semantics.
- Useful where unaligned writes are undesirable but caller still emits arbitrary chunk sizes.

**Risks / edge cases**
- No internal synchronization: not safe for concurrent writers.
- `flush()` resets `bufferedBytes` even if underlying `Write` returns partial success (`n < bufferedBytes` with error), so retry semantics depend on caller/underlying writer reliability.
- Recursive tail write is simple but could complicate debugging in failure paths.
- `pageOffset` is modulo page size only; absolute position is not tracked.

**Study notes**
- Key behavior is “fill slack page first, then flush aligned buffer, then direct-write full pages”.
- Buffer oversizing (`+pageBytes`) is intentional for alignment slack without forcing unaligned flush.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/ioutil/readcloser.go`

**Purpose**
- Provides small `io.ReadCloser` helpers:
  - `ReaderAndCloser`: structural composition of separate `Reader` and `Closer`.
  - `NewExactReadCloser`: enforces exact-byte read contract over an underlying `io.ReadCloser`.

**Important symbols / configuration**
- Errors:
  - `ErrShortRead`: stream ended before expected byte count.
  - `ErrExpectEOF`: stream produced more bytes than expected.
- `exactReadCloser` fields:
  - `rc`: wrapped stream.
  - `br`: bytes read so far.
  - `totalBytes`: required exact total.
- `Read` logic:
  - increments `br`,
  - fails if `br > totalBytes`,
  - fails if `br < totalBytes` and `n == 0`.
- `Close`:
  - closes wrapped stream first,
  - then validates `br >= totalBytes`.

**Dependencies**
- Standard: `fmt`, `io`.

**Integration role**
- Defensive wrapper for fixed-size payload protocols/records where under-read or over-read must be surfaced explicitly.

**Risks / edge cases**
- If underlying reader returns `(n>0, err!=nil)`, caller must still process bytes; wrapper preserves that pattern.
- Over-read is detected and returned as `ErrExpectEOF` (discarding that read’s data by returning `0`), which may surprise code expecting partial progress semantics on overflow.

**Study notes**
- Validation is split across `Read` and `Close`; close-time short-read detection catches cases where caller stops early.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/ioutil/reader.go`

**Purpose**
- `NewLimitedBufferReader` returns a reader that limits each individual `Read` call to at most `n` bytes.

**Important symbols / configuration**
- `limitedBufferReader{r io.Reader, n int}`.
- `Read(p []byte)` truncates the provided destination slice to `n` before delegating.

**Dependencies**
- Standard: `io`.

**Integration role**
- A per-call read-size limiter (buffer-shaping), not a total-byte cap across stream lifetime.

**Risks / edge cases**
- `n` is not decremented; total data is unbounded over multiple reads.
- If `n <= 0`, behavior effectively becomes zero-length reads, which may lead to no-progress loops depending on caller logic.

**Study notes**
- Name can be misread as total-limit reader; actual behavior is “max chunk size per read”.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/ioutil/util.go`

**Purpose**
- `WriteAndSyncFile` mirrors stdlib-style write-file behavior but adds explicit fsync before close for durability.

**Important symbols / configuration**
- Opens file with `os.O_WRONLY|os.O_CREATE|os.O_TRUNC`.
- Checks short write (`io.ErrShortWrite`).
- Calls `fileutil.Fsync(f)` when write succeeds.
- Closes file always; close error is returned only if no earlier error occurred.

**Dependencies**
- Standard: `io`, `os`.
- etcd internal: `go.etcd.io/etcd/client/pkg/v3/fileutil` (`Fsync` abstraction).

**Integration role**
- Utility for persistence-sensitive writes where “write completed” should imply synced data on success.

**Risks / edge cases**
- Truncates existing file before writing; failure after truncate can leave partial/empty file.
- No atomic temp-file+rename pattern; durability is improved, atomicity is not.
- Metadata durability details depend on platform/filesystem and `Fsync` semantics.

**Study notes**
- Error precedence is deliberate: write/fsync errors dominate; close error only reported if prior steps succeeded.

