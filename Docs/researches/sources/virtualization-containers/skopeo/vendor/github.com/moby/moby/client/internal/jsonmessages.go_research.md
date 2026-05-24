# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/jsonmessages.go

Source group: `group-037358-dac4b9758c8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/json-stream.go`

**Purpose**
- Provides JSON stream decoding helpers for Docker/Moby client internals.
- Handles media-type-specific framing, especially JSON Text Sequences (`RS`-prefixed records, RFC 7464 style).

**Important symbols / configuration**
- `const rs = 0x1E`: ASCII Record Separator byte.
- `type DecoderFn func(v any) error`: abstraction over decoder `Decode`.
- `NewJSONStreamDecoder(r, contentType)`: chooses decoder behavior by `types.MediaType`.
  - `MediaTypeJSONSequence` => wraps reader with `NewRSFilterReader` before `json.Decoder`.
  - `MediaTypeJSON`, `MediaTypeNDJSON`, `MediaTypeJSONLines`, default => plain `json.Decoder`.
- `rsFilterReader.Read`: strips `RS` bytes from each read chunk and avoids returning `(0, nil)` after consuming input.

**Dependencies**
- Stdlib: `encoding/json`, `io`, `slices`.
- Moby API types: `github.com/moby/moby/api/types` (media type constants).

**Integration role**
- Normalizes stream framing so upper layers can decode JSON messages uniformly, regardless of whether transport uses JSON sequence or line/record style.

**Risks / caveats**
- Per-read filtering adds byte-scan overhead on large/high-throughput streams.
- Filtering is chunk-local; works for single-byte RS delimiters, but behavior assumes only RS needs removal.
- Default branch accepts unknown content types as plain JSON, which may hide upstream content-type mismatches.

**Study notes**
- `slices.DeleteFunc` mutates in place and returns a shortened slice; `n` is updated accordingly.
- EOF handling intentionally returns remaining filtered bytes before final EOF to preserve decoder progress.


### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/jsonmessages.go`

**Purpose**
- Wraps an `io.ReadCloser` stream and exposes:
  - iterative decoding of `jsonstream.Message`
  - lifecycle-safe close behavior
  - terminal wait/error semantics for pull/push-like progress streams.

**Important symbols / configuration**
- `NewJSONMessageStream(rc)`:
  - panics on `nil` input.
  - stores `close: sync.OnceValue(rc.Close)` to make `Close()` idempotent.
- `type Stream`:
  - Implements `io.ReadCloser` via `Read`/`Close`.
  - `Read` returns EOF if `rc` is nil.
- `JSONMessages(ctx) iter.Seq2[jsonstream.Message, error]`:
  - Registers `context.AfterFunc` to close stream on cancellation.
  - Decodes JSON objects in a loop (`json.Decoder`).
  - Stops cleanly on `io.EOF`.
  - On decode failure with canceled context, yields `ctx.Err()` (not raw decode noise).
- `Wait(ctx)`:
  - Consumes `JSONMessages`.
  - Returns first transport/decode/context error.
  - Converts `jm.Error` into typed HTTP-classified error via `httpErrorFromStatusCode`.
- `httpError` + `Is`:
  - wraps original error while enabling `errors.Is` against errdefs.
- `httpErrorFromStatusCode(err, code)`:
  - maps HTTP status code to native errdef via `errhttp.ToNative`.

**Dependencies**
- Stdlib: `context`, `encoding/json`, `errors`, `io`, `iter`, `sync`.
- Containerd errdefs mapping: `github.com/containerd/errdefs/pkg/errhttp`.
- Moby json message type: `github.com/moby/moby/api/types/jsonstream`.

**Integration role**
- Core stream-consumption primitive for client operations that emit JSON progress/events; gives callers both iterator-style access and a single `Wait` success/failure contract.

**Risks / caveats**
- `NewJSONMessageStream` panics on nil reader (strict constructor contract).
- Cancellation-triggered close can surface decode errors; code intentionally masks these with `ctx.Err()` when canceled.
- `Wait` stops at first `jm.Error`; callers needing full message history must consume `JSONMessages` directly.

**Study notes**
- `iter.Seq2` enables `for ... range` iteration over `(message, error)` pairs.
- `sync.OnceValue` is used as a close-once guard without explicit `sync.Once` field.

