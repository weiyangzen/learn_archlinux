# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/framer/framer.go

Source group: `group-029344-9fe866095253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/framer/framer.go`

**Purpose**
- Provides two stream-framing adapters over `io.ReadCloser`/`io.Writer`:
  - Length-delimited binary framing (`uint32` big-endian length prefix + payload).
  - JSON-object framing (each frame is one decoded JSON value/object).

**Important Symbols / Behavior**
- `NewLengthDelimitedFrameWriter(w io.Writer) io.Writer`
  - Wraps a writer; `Write` emits 4-byte big-endian length header then payload.
  - Returns `io.ErrShortWrite` if header write is incomplete.
- `NewLengthDelimitedFrameReader(r io.ReadCloser) io.ReadCloser`
  - Stateful reader with `remaining` bytes for current frame.
  - `Read` loads next 4-byte header when no frame is active, then reads frame bytes.
  - Returns `io.ErrShortBuffer` when caller buffer cannot hold full frame; subsequent reads continue same frame.
- `NewJSONFramedReader(r io.ReadCloser) io.ReadCloser`
  - Uses `json.Decoder` to parse one JSON value per frame.
  - Handles partial delivery via `remaining []byte` when output buffer is too small.
  - Carefully accounts for `json.RawMessage` realloc behavior and preserves overflow bytes.

**Dependencies**
- Standard library only: `encoding/binary`, `encoding/json`, `io`.
- No external config/constants; protocol details are hardcoded (4-byte big-endian length for binary framing).

**Integration Role**
- Utility layer for Kubernetes/apimachinery stream protocols used by vendored containerd/K8s paths.
- Normalizes framed transport reads/writes for higher-level components that expect message boundaries over byte streams.

**Risks / Edge Cases**
- Length-prefixed writer truncates size to `uint32`; payloads >4GiB would overflow.
- Reader allocates no per-frame buffer itself, but callers must handle `io.ErrShortBuffer` loops correctly.
- Length reader treats incomplete header/body as EOF-related errors (`io.ReadAtLeast` / `io.ErrUnexpectedEOF` paths).
- JSON framing depends on valid sequential JSON values; parse error terminates stream consumption.
- `jsonFrameReader` mutates provided buffer content/underlying array semantics; callers must not assume stable backing storage across calls.

**Study Notes**
- This file is about framing semantics, not transport security/retries.
- The two reader implementations share a contract: `Read` may return data with `io.ErrShortBuffer` to indicate “frame not finished; call again.”
- `Close()` in both readers simply delegates to wrapped `io.ReadCloser`.

