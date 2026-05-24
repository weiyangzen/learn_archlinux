# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/internal/jsonmessages.go

Source group: `group-027767-19249c582a22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/internal/json-stream.go`

- **Purpose:** Builds a JSON decode function (`DecoderFn`) that matches stream framing by media type, including RFC7464-style JSON text sequences that use ASCII Record Separator (`0x1E`).
- **Important symbols/configuration:**
  - `const rs = 0x1E`: delimiter byte to strip for JSON sequence mode.
  - `type DecoderFn func(v any) error`: lightweight decode callback abstraction.
  - `NewJSONStreamDecoder(r, contentType)`: selects decoding path by `types.MediaType`.
  - `NewRSFilterReader` + `rsFilterReader.Read`: adapter that removes RS bytes before JSON decoding.
- **Dependencies:**
  - Stdlib: `encoding/json`, `io`, `slices`.
  - Moby API types: `github.com/moby/moby/api/types` for media type constants.
- **Integration role:** Internal client utility used where daemon responses may come as `application/json-seq` vs plain JSON/NDJSON/JSON Lines; normalizes input so `json.Decoder` can parse stream records consistently.
- **Risks/edge cases:**
  - Unknown content types fall back to plain `json.Decoder`; if upstream still sends RS-framed data, decode will fail.
  - Filtering is chunk-based; logic correctly avoids `(0, nil)` after consuming only separators, preventing read-loop stalls.
  - No context/cancellation awareness in this layer; caller must manage reader lifecycle.
- **Study notes:** `slices.DeleteFunc(p[:n], ...)` compacts in-place and returns resized slice; code updates `n` from filtered length, which is key to returning only cleaned bytes.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/internal/jsonmessages.go`

- **Purpose:** Provides a safe stream wrapper for Docker/Moby JSON progress/error messages, with iterator-style consumption and wait-until-complete semantics.
- **Important symbols/configuration:**
  - `NewJSONMessageStream(rc io.ReadCloser) Stream`: constructor; panics on `nil`.
  - `Stream{rc, close}`: wraps reader and memoizes close via `sync.OnceValue` for idempotent close.
  - `JSONMessages(ctx) iter.Seq2[jsonstream.Message, error]`: decodes message-by-message and auto-closes on completion/cancel.
  - `Wait(ctx) error`: drains stream, returning transport/decode/context errors or message-level error (`jm.Error`).
  - `httpError` + `httpErrorFromStatusCode`: maps status code to containerd `errdefs` categories while preserving original error text.
- **Dependencies:**
  - Stdlib: `context`, `encoding/json`, `errors`, `io`, `iter`, `sync`.
  - `github.com/moby/moby/api/types/jsonstream` for message schema.
  - `github.com/containerd/errdefs/pkg/errhttp` for status-to-typed-error mapping.
- **Integration role:** Central client-side path for consuming push/pull/build-like streaming responses, ensuring cancellation closes transport and callers get typed failure semantics.
- **Risks/edge cases:**
  - Constructor panic on `nil` can crash if caller does not validate inputs.
  - On cancellation, decode errors are intentionally suppressed in favor of `ctx.Err()`, which may hide low-level transport details (by design).
  - `Wait` stops at first `jm.Error`; later messages are not observed.
- **Study notes:** Uses Go iterator pattern (`iter.Seq2`) to avoid bespoke channel plumbing; `context.AfterFunc` plus deferred `Close` ensures underlying body is closed both on normal end and cancellation paths.

