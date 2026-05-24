# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/jsonmessages.go

Source group: `group-033748-945389ffdb81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/json-stream.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/json-stream.go)

- **Purpose**: Provides decoder selection for streamed JSON responses and a reader adapter that strips ASCII RS (`0x1E`) framing used by JSON Text Sequences.
- **Important symbols/configuration**:
  - `const rs = 0x1E`: record-separator byte for RFC 7464-style streams.
  - `type DecoderFn func(v any) error`: abstraction for decode function.
  - `NewJSONStreamDecoder(r, contentType)`: switches decoder behavior by `types.MediaType`.
  - `NewRSFilterReader` / `rsFilterReader.Read`: removes RS bytes before JSON decoding.
- **Dependencies**:
  - Stdlib: `encoding/json`, `io`.
  - Go `slices.DeleteFunc` for in-place filtering behavior.
  - Moby API media-type enum: `github.com/moby/moby/api/types`.
- **Integration role**:
  - Used in client internals to normalize different stream encodings (`JSONSequence` vs plain/NDJSON/JSONLines) so callers can decode JSON objects uniformly.
- **Risks/edge cases**:
  - `Read` may loop when a chunk contains only RS bytes; implemented intentionally to avoid returning `(0, nil)` after consuming input.
  - On `EOF` with filtered bytes present, returns data first (`n, nil`), then EOF later; correct but subtle.
  - `default` falls through to plain `json.Decoder`, so unknown media types are treated as regular JSON stream.
- **Study notes**:
  - Verify behavior with inputs split across reads, RS-only chunks, and EOF boundaries.
  - Confirm compatibility expectations for `MediaTypeJSONSequence` sources that interleave RS and payload.

### [sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/jsonmessages.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/jsonmessages.go)

- **Purpose**: Wraps an `io.ReadCloser` stream of Docker/Moby JSON progress/error messages and exposes:
  - iterator-style decoding (`JSONMessages`)
  - terminal wait semantics (`Wait`) with error mapping.
- **Important symbols/configuration**:
  - `NewJSONMessageStream(rc)`: constructs `Stream`; panics on `nil`.
  - `Stream{rc, close}` with `close: sync.OnceValue(rc.Close)` ensures close executes once.
  - `JSONMessages(ctx) iter.Seq2[jsonstream.Message,error]`: decodes message-by-message, auto-closes on completion/cancel via `context.AfterFunc`.
  - `Wait(ctx)`: consumes sequence and returns first decode/transport/context error or message-level error (`jm.Error`).
  - `httpErrorFromStatusCode(err, statusCode)`: wraps original error + `errdefs` classification using `errhttp.ToNative`.
- **Dependencies**:
  - Stdlib: `context`, `encoding/json`, `errors`, `io`, `sync`.
  - Go iterator package: `iter`.
  - External: `github.com/moby/moby/api/types/jsonstream`, `github.com/containerd/errdefs/pkg/errhttp`.
- **Integration role**:
  - Bridges raw engine response streams into typed progress/error handling for pull/push-like operations.
  - Converts API-reported status codes into native error categories for `errors.Is` matching.
- **Risks/edge cases**:
  - Constructor panic on `nil` enforces strict call-site contract.
  - Context cancellation can trigger close during decode; code intentionally prefers context error over decode noise.
  - `Wait` returns first error only; later stream information is dropped.
  - Error classification quality depends on `jm.Error.Code` being accurate/non-zero.
- **Study notes**:
  - Test cancellation timing around decode boundaries to confirm expected returned error.
  - Validate `errors.Is` behavior against errdefs targets (e.g., not found/unauthorized) from `httpError.Is`.
  - Check iterator early-stop (`yield == false`) still closes stream correctly.

