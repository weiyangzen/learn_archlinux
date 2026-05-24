# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/jsonmessages.go

Source group: `group-035355-25a3273560d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/json-stream.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/json-stream.go)

- **Purpose**: Builds decode functions for streamed JSON responses, with special handling for JSON Text Sequences (`RS`-prefixed records, RFC 7464 style).
- **Important symbols/config**:
  - `const rs = 0x1E`: ASCII Record Separator byte.
  - `type DecoderFn func(v any) error`: adapter type for decode call sites.
  - `NewJSONStreamDecoder(r, contentType)`: selects decoder strategy by `types.MediaType`.
  - `NewRSFilterReader` + `rsFilterReader.Read`: strips `RS` bytes before handing data to `encoding/json.Decoder`.
- **Dependencies**:
  - Stdlib: `encoding/json`, `io`, `slices`.
  - Moby API media types: `github.com/moby/moby/api/types`.
- **Integration role**:
  - Internal client utility used when server response framing differs by content type (`application/json-seq` vs plain JSON/NDJSON/JSONL).
  - Keeps downstream decode logic uniform (`DecoderFn`).
- **Risks / edge cases**:
  - `Read` loops until non-empty post-filter output; correct for avoiding `(0,nil)`, but can spin if upstream sends long runs of only `RS`.
  - Filtering occurs per read chunk, so behavior depends on upstream chunking but remains semantically safe for JSON tokenization.
  - `default` path in `NewJSONStreamDecoder` accepts unknown media types as plain JSON decoder (lenient, but may mask mismatched content-type issues).
- **Study notes**:
  - `slices.DeleteFunc` is used as an in-place compact/filter pattern for byte slices.
  - EOF handling is deliberate: if bytes remain after filtering, returns data first (`n,nil`) before final EOF on a later read.

### [sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/jsonmessages.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/jsonmessages.go)

- **Purpose**: Wraps an `io.ReadCloser` stream of `jsonstream.Message`, provides iteration (`JSONMessages`) and terminal wait semantics (`Wait`) with context-aware shutdown and error mapping.
- **Important symbols/config**:
  - `NewJSONMessageStream(rc)`: constructor; panics on `nil` input.
  - `Stream{rc, close}`: stores reader and a once-only close function via `sync.OnceValue`.
  - `JSONMessages(ctx) iter.Seq2[jsonstream.Message, error]`: lazy sequence decoder using `json.Decoder`.
  - `Wait(ctx)`: consumes sequence to completion; returns first transport/decode/context error or first message-level error.
  - `httpError` + `httpErrorFromStatusCode`: wraps message errors and maps status codes through `errhttp.ToNative`.
- **Dependencies**:
  - Stdlib: `context`, `encoding/json`, `errors`, `io`, `sync`.
  - Go iterators: `iter`.
  - Containerd errdefs mapping: `github.com/containerd/errdefs/pkg/errhttp`.
  - Message schema: `github.com/moby/moby/api/types/jsonstream`.
- **Integration role**:
  - Client-side bridge from raw HTTP/body stream to structured progress/error events.
  - `Wait` gives higher-level operations (pull/push/build-like flows) a single blocking success/failure API while preserving typed errdefs behavior.
- **Risks / edge cases**:
  - `NewJSONMessageStream` panics on `nil`; callers must guarantee non-nil body.
  - On context cancel, decode errors are intentionally suppressed in favor of `ctx.Err()` to avoid reporting cancellation-induced decode noise.
  - `Stream.Read` on zero-value `Stream` returns EOF, which is safe but can hide accidental uninitialized use.
  - `TODO` indicates duplicate error-mapping logic versus other client package locations; divergence risk over time.
- **Study notes**:
  - `context.AfterFunc` is used to close the stream on cancellation without requiring separate goroutine management.
  - `sync.OnceValue(rc.Close)` ensures idempotent `Close`, important because close can be triggered by defer path and cancel hook concurrently.

