# Research: sources/virtualization-containers/moby/api/pkg/stdcopy/stdcopy.go

Source group: `group-032318-04c73ef10c87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/api/pkg/stdcopy/stdcopy.go`

**Purpose**
- Implements Docker/Moby stream demultiplexing for framed stdio data.
- `StdCopy` reads a single multiplexed byte stream and routes payload frames to `destOut`/`destErr`.
- Handles daemon-side control/error frames (`Systemerr`) as returned Go errors instead of output bytes.

**Important symbols / configuration**
- `type StdType byte`: frame stream discriminator.
- `const` stream values:
  - `Stdin=0` (legacy compatibility; routed to stdout on read)
  - `Stdout=1`
  - `Stderr=2`
  - `Systemerr=3` (terminates with error)
- Frame layout constants:
  - `stdWriterPrefixLen=8`
  - `stdWriterFdIndex=0` (stream byte)
  - `stdWriterSizeIndex=4` (big-endian uint32 payload length)
- Buffer strategy:
  - `startingBufLen = 32*1024 + 8 + 1`
  - Dynamically grows when incoming frame exceeds current capacity.

**Dependencies**
- `encoding/binary`: parses big-endian frame size.
- `io`: reader/writer interfaces, `io.EOF`, `io.ErrShortWrite`.
- `errors.Is`: robust EOF checks.
- `fmt`: formatted errors.

**Integration role**
- Consumer-side counterpart to multiplexed writers (comment references `NewStdWriter`).
- Likely used by Docker client/SDK attach/log/exec paths where stdout/stderr are interleaved over one transport.
- Ensures backward-compatible handling of `Stdin` frames and explicit daemon error propagation.

**Risks / edge cases**
- `frameSize` is trusted from stream header; malicious/corrupt input can force large memory growth (`append`), enabling memory-pressure/DoS behavior.
- On read-side EOF before full header/frame, function returns `written, nil` (treated as clean termination), which can mask truncation/corruption.
- Partial writes are treated as hard failure (`io.ErrShortWrite`), appropriate but may surface on unusual writers.
- Unknown stream type immediately aborts with error.

**Study notes**
- Wire format is fixed 8-byte header with stream id + payload length; confirm writer-side exact symmetry in `NewStdWriter`.
- Semantics are intentionally different from plain `io.Copy`: EOF is non-error completion, while `Systemerr` is elevated to returned error.
- `written` counts only payload bytes successfully written to stdout/stderr, not header bytes.

