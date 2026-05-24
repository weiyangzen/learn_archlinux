# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go

Source group: `group-033727-1e545b42b0a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/pkg/stdcopy/stdcopy.go`

### Purpose
`StdCopy` de-multiplexes Docker/Moby’s framed stdio stream format (stdout/stderr/system error) from a single `io.Reader` and routes payloads to separate `io.Writer`s.

### Important Symbols / Configuration
- `type StdType byte`: stream discriminator.
- Constants:
  - `Stdin=0`, `Stdout=1`, `Stderr=2`, `Systemerr=3`.
  - `stdWriterPrefixLen=8`: fixed frame header size.
  - `stdWriterFdIndex=0`: stream type byte offset.
  - `stdWriterSizeIndex=4`: big-endian payload length offset.
  - `startingBufLen=32*1024 + 8 + 1`: initial read buffer.
- `StdCopy(destOut, destErr io.Writer, multiplexedSource io.Reader) (int64, error)`:
  - Reads header, parses stream + frame size.
  - Expands buffer for large frames.
  - Writes payload to `destOut`/`destErr`.
  - Returns daemon error on `Systemerr` frames.

### Dependencies
- Standard library only: `encoding/binary`, `errors`, `fmt`, `io`.
- Format compatibility dependency on paired writer implementation (`NewStdWriter`) that emits the same 8-byte framing contract.

### Integration Role
- Core bridge between Docker daemon/container attach/log stream transport and client-facing stdout/stderr separation.
- Preserves backward compatibility by treating `Stdin` frames as stdout output.
- Converts daemon-side system error frames into returned Go errors, terminating stream processing.

### Risks / Edge Cases
- EOF handling is permissive: truncated header/frame at EOF returns `nil` instead of corruption error, which can hide partial-stream issues.
- Buffer growth is unbounded per frame size; very large declared frames can cause high memory usage.
- On write/read errors, function returns `0, err` even after prior successful writes (loses partial `written` count in those paths).
- Trusts frame size from stream header; malformed or adversarial input can stress memory/copy behavior.

### Study Notes
- Framing contract: byte `0` = stream id, bytes `4..7` = payload length (big-endian), payload follows header.
- Internal loop supports carry-over bytes by shifting unread tail with `copy`.
- `Systemerr` payload is interpreted as daemon error text and surfaced directly.

