# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream/eventstreamapi/transport_go117.go

Source group: `group-032966-303f3b00b183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `headers.go`
**Purpose**
- Defines reserved EventStream header names and canonical message-type values used by async/event-stream APIs.

**Important symbols / configuration**
- Signature/time/content framing: `ChunkSignatureHeader (":chunk-signature")`, `DateHeader (":date")`, `ContentTypeHeader (":content-type")`.
- Type routing: `MessageTypeHeader (":message-type")` with values `EventMessageType`, `ErrorMessageType`, `ExceptionMessageType`.
- Event identification: `EventTypeHeader (":event-type")`.
- Error/exception metadata: `ErrorCodeHeader`, `ErrorMessageHeader`, `ExceptionTypeHeader`.

**Dependencies**
- None beyond Go constants; pure naming contract.

**Integration role**
- Shared vocabulary for producer/consumer middleware and protocol encoders/decoders. Prevents string drift across call sites.

**Risks**
- Any typo or mismatch with AWS EventStream conventions breaks interoperability.
- These are protocol-level “magic strings”; changing values is breaking.

**Study notes**
- Leading `:` indicates pseudo/system headers in this protocol layer.
- Distinguish `error` vs `exception` paths; both are non-event message types but usually handled differently by SDK codegen/runtime.

---

### `middleware.go`
**Purpose**
- Adds finalize middleware that creates an `io.Pipe`, sets the HTTP request body stream to the pipe reader, and exposes the writer in context for upstream event producers.

**Important symbols / configuration**
- Context key: private `eventStreamWriterKey`.
- Accessor: `GetInputStreamWriter(ctx)` returns `io.WriteCloser` from middleware stack context.
- Middleware: `InitializeStreamWriter` (`ID() == "InitializeStreamWriter"`).
- Registration: `AddInitializeStreamWriter(stack)` adds middleware at `Finalize` step with `middleware.After`.
- Core flow in `HandleFinalize`:
  1. Assert request is `*smithyhttp.Request`.
  2. Create `inputReader, inputWriter := io.Pipe()`.
  3. `request.SetStream(inputReader)` to bind request body.
  4. Store `inputWriter` in context via `setInputStreamWriter`.
  5. Call next finalize handler.

**Dependencies**
- `context`, `fmt`, `io`.
- Smithy middleware stack: `github.com/aws/smithy-go/middleware`.
- Smithy HTTP transport request wrapper: `github.com/aws/smithy-go/transport/http`.

**Integration role**
- Bridge between protocol runtime and operation-specific event writers: operation code retrieves writer from context and writes framed event messages while HTTP body is streamed.

**Risks**
- Writer lifecycle is external; forgetting to close writer can stall request completion.
- On type assertion failure, returns `unknown transport type`.
- Pipe backpressure applies; if downstream send path blocks, producer writes block.
- Context-scoped writer can be `nil` if middleware not installed or wrong stack ordering.

**Study notes**
- Cleanup defer closes pipe ends only when middleware setup fails before/around `next`; success path intentionally leaves stream open for runtime usage.
- Placement in `Finalize` is crucial because request transport form must already exist but before transmission.

---

### `transport.go` (Go 1.18+)
**Purpose**
- Build-tagged transport compatibility shim for newer Go versions.

**Important symbols / configuration**
- Build tags: `//go:build go1.18`.
- `ApplyHTTPTransportFixes(*smithyhttp.Request) error` is a no-op returning `nil`.

**Dependencies**
- `github.com/aws/smithy-go/transport/http`.

**Integration role**
- Provides unified API across Go versions; callers can always invoke transport fix hook.

**Risks**
- Minimal; risk is assuming behavior parity if older-Go workaround is still needed in edge cases.

**Study notes**
- This file exists to satisfy conditional compilation and keep call sites version-agnostic.

---

### `transport_go117.go` (Go <1.18)
**Purpose**
- Legacy transport workaround for pre-1.18 Go HTTP behavior with streaming request bodies.

**Important symbols / configuration**
- Build tags: `//go:build !go1.18`.
- `ApplyHTTPTransportFixes` sets `Expect: 100-continue` on request headers.

**Dependencies**
- `github.com/aws/smithy-go/transport/http`.

**Integration role**
- Applied before send to improve compatibility/reliability of event-stream uploads on older runtimes.

**Risks**
- `Expect: 100-continue` can add handshake latency and may interact poorly with some proxies/servers.
- Behavior divergence across Go versions can complicate debugging mixed-runtime environments.

**Study notes**
- Presence of dual files indicates historically runtime-specific HTTP streaming quirks; this hook centralizes that compatibility logic.

