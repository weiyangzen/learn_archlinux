# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protodelim/protodelim.go

Source group: `group-029263-e52149c80929`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protodelim/protodelim.go`

### Purpose
Implements length-delimited protobuf framing using a varint prefix:
- `MarshalTo`: encodes `proto.Message` as `[varint size][wire bytes]` to an `io.Writer`.
- `UnmarshalFrom`: reads one framed message from a byte stream and unmarshals it.

This is stream framing logic, not message schema logic.

### Important symbols / configuration
- `MarshalOptions` embeds `proto.MarshalOptions` and exposes `MarshalTo`.
- `UnmarshalOptions` embeds `proto.UnmarshalOptions` and adds `MaxSize int64`.
- `defaultMaxSize = 4 << 20` (4 MiB) when `MaxSize == 0`.
- `MaxSize == -1` disables size limit, but still checks `size <= math.MaxInt` to prevent panic on allocation.
- `SizeTooLargeError{Size, MaxSize}`: explicit error type for size limit violations.
- `Reader` interface requires both `io.Reader` and `io.ByteReader` (needed for byte-wise varint prefix read).

### Dependencies
- Protobuf internals:
  - `google.golang.org/protobuf/proto`
  - `google.golang.org/protobuf/encoding/protowire`
  - `google.golang.org/protobuf/internal/errors`
- Stdlib:
  - `bufio`, `encoding/binary`, `fmt`, `io`, `math`

### Integration role
In `containerd` vendor tree, this provides reusable wire framing for protobuf-over-stream patterns (e.g., framed IPC/RPC payloads). It sits between raw transport bytes and normal protobuf marshal/unmarshal APIs.

### Behavior details and risks
- Varint prefix parsing reads byte-by-byte up to `binary.MaxVarintLen64`.
- EOF handling is intentionally strict:
  - immediate EOF before any bytes -> `io.EOF`
  - truncated size/message -> non-EOF error (`io.ErrUnexpectedEOF` or parse/read errors)
- Performance path: if reader is `*bufio.Reader`, uses `Peek(size)` + deferred `Discard(size)` to avoid extra allocation/copy.
- Allocation risk is controlled by `MaxSize`; setting `MaxSize=-1` can allow very large allocations (only bounded by `math.MaxInt` check), so callers must trust source or set limits.
- Writer-side partial-write semantics are preserved: returned byte count reflects bytes written before error.

### Study notes
- This file is a clean reference for protobuf stream framing contracts and error semantics.
- The `Reader` + `bufio.Reader` optimization pattern is useful for other framed protocols.
- `SizeTooLargeError` makes upstream retry/telemetry/policy handling easier than generic errors.

