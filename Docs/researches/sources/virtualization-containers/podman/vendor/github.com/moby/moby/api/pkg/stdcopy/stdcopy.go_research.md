# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go

Source group: `group-035335-942755243dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go`

**Purpose**
- Implements `StdCopy`, a demultiplexing copy routine for Docker/Moby-style multiplexed stream frames.
- Splits a single input reader into stdout/stderr targets based on an 8-byte frame header.
- Preserves backward behavior where `Stdin` frames are treated as stdout output.

**Important symbols / configuration**
- `type StdType byte`: stream discriminator.
- Stream constants:
- `Stdin=0`, `Stdout=1`, `Stderr=2`, `Systemerr=3`.
- Header/layout constants:
- `stdWriterPrefixLen=8`, `stdWriterFdIndex=0`, `stdWriterSizeIndex=4`.
- Buffer sizing:
- `startingBufLen = 32*1024 + stdWriterPrefixLen + 1`.
- `StdCopy(destOut, destErr io.Writer, multiplexedSource io.Reader) (int64, error)`:
- Reads header, chooses output writer, reads payload, writes full frame, tracks total written bytes.
- `Systemerr` frame payload is returned as an error string and stops processing.

**Dependencies**
- Standard library only: `encoding/binary` (big-endian length decode), `errors`, `fmt`, `io`.
- Protocol dependency is implicit: expects frames encoded by companion `NewStdWriter` format from Moby.

**Integration role**
- Vendored utility in Podman’s Moby compatibility surface for handling container attach/log stream multiplexing.
- Acts as the decode-side bridge between daemon/API framed stream and local stdout/stderr consumers.

**Risks / edge cases**
- Truncated stream returns `nil` on EOF if a full header/frame is not available; this can mask upstream truncation as normal completion.
- Any unknown stream type hard-fails (`unrecognized stream`).
- `Systemerr` payload is surfaced as plain formatted error text; no structured error semantics.
- Single growing buffer may expand for large frames and remain allocated for loop lifetime.
- `out.Write` must fully write frame; partial writes are treated as fatal `io.ErrShortWrite`.

**Study notes**
- Frame format expectation: byte `0` = stream type, bytes `4..7` = payload size (big-endian), payload follows header.
- `nr` tracks buffered unread bytes across iterations; processed frame bytes are shifted down with `copy`.
- Behavior is deliberately not identical to `io.Copy`: EOF is considered clean termination for this multiplexed protocol.

