# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go

Source group: `group-027747-9096e65193d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go`

**Purpose**
- Implements `StdCopy(destOut, destErr, multiplexedSource)` to demultiplex a single framed byte stream into stdout/stderr outputs.
- Acts like a protocol-aware `io.Copy` for Moby/Docker-style multiplexed stream frames.

**Important symbols / configuration**
- `type StdType byte`:
  - `Stdin=0` (accepted for backward compatibility; routed to stdout)
  - `Stdout=1`
  - `Stderr=2`
  - `Systemerr=3` (daemon/system-side error channel; returned as Go error)
- Frame format constants:
  - `stdWriterPrefixLen = 8`
  - `stdWriterFdIndex = 0` (stream selector byte)
  - `stdWriterSizeIndex = 4` (4-byte big-endian payload size)
- Buffer policy:
  - `startingBufLen = 32*1024 + stdWriterPrefixLen + 1`
  - Dynamically expands if incoming frame is larger than current buffer.

**Dependencies**
- `encoding/binary` for big-endian frame length decode.
- `io` for Reader/Writer + sentinel errors.
- `errors` for `errors.Is(err, io.EOF)`.
- `fmt` for structured error messages.

**Integration role**
- Decodes streams produced by counterpart multiplexing writers (not shown here, referenced as `NewStdWriter` in docs).
- Core adapter between transport-level framed stream and normal process-like stdout/stderr sinks.

**Risks / edge cases**
- EOF handling is permissive: partial header/frame at EOF can return `nil` (treated like normal end), which may hide truncated/corrupted streams.
- Unbounded frame size can force large allocations (`append(...)`), creating memory-pressure/DoS risk if source is untrusted.
- On many non-EOF errors, function returns `(0, err)` even after prior successful writes, so caller may lose accurate `written` count.
- `Systemerr` payload is converted directly to string in error; potentially large/untrusted content propagates upstream.

**Study notes**
- Protocol is simple: `[1-byte stream][3 unused bytes][4-byte big-endian size][payload]`.
- Loop keeps unread trailing bytes by `copy()` + `nr` adjustment; supports over-read scenarios cleanly.
- `io.ErrShortWrite` is enforced if destination writer writes less than frame size, preserving frame atomicity expectations.

