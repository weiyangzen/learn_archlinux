# Research: sources/virtualization-containers/moby/client/internal/jsonmessages_test.go

Source group: `group-032346-b66eaf84ca52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/client/internal/json-stream.go`
- **Purpose**: Builds JSON decoders for streamed API responses with content-type-aware handling, including JSON Text Sequences (`application/json-seq`) that use ASCII RS (`0x1E`) delimiters.
- **Important symbols/config**:
  - `const rs = 0x1E`: record separator byte.
  - `type DecoderFn func(v any) error`: abstraction over decode calls.
  - `NewJSONStreamDecoder(r, contentType)`: switches decoder behavior by `types.MediaType`.
  - `NewRSFilterReader` / `rsFilterReader.Read`: strips RS bytes before JSON decode.
- **Dependencies**:
  - stdlib: `encoding/json`, `io`, `slices`.
  - Moby type enum: `github.com/moby/moby/api/types` media types.
- **Integration role**: Normalizes wire formats so upstream callers can repeatedly call `Decode` regardless of whether the server emits plain JSON, NDJSON/JSON Lines, or RFC7464-like JSON sequence framing.
- **Risks/edge cases**:
  - `Read` loops until non-empty filtered data or error; avoids illegal `(0,nil)` progress stalls.
  - Filtering occurs only within current read buffer; safe for RS delimiter semantics but assumes RS is never meaningful payload.
  - `fallthrough default` means unknown media type is treated as plain JSON decoder.
- **Study notes**:
  - Key behavioral nuance is EOF handling: if EOF arrives with some non-RS bytes, returns data first (`n,nil`) so decoder can consume final token.

### `sources/virtualization-containers/moby/client/internal/json-stream_test.go`
- **Purpose**: Verifies JSON sequence decode path and RS-filter reader correctness under tricky read chunking.
- **Important symbols/config**:
  - `TestJSONStreamDecode_JSONSequence`: validates two-message decode with RS+LF framing.
  - `TestRSFilterReader_SkipsRSOnlyRead`: ensures RS-only chunk does not cause `(0,nil)`.
  - `TestRSFilterReader_SkipsRSBeforeEOF`: ensures RS-only then EOF returns `(0, io.EOF)`.
  - `chunkedReader`: deterministic fake reader for chunk boundary control.
- **Dependencies**:
  - `gotest.tools/v3/assert`.
  - Moby media type constants.
- **Integration role**: Protects stream decoder behavior against deadlock-like read contract violations and confirms compatibility with JSON-seq framing.
- **Risks/coverage gaps**:
  - No explicit test for mixed RS and JSON in same read chunk.
  - No test for zero-length buffer input (`len(p)==0`) path.
- **Study notes**:
  - Tests target I/O contract correctness more than JSON semantics; this is critical for decoders that may block/retry on `(0,nil)`.

### `sources/virtualization-containers/moby/client/internal/jsonmessages.go`
- **Purpose**: Wraps a response `io.ReadCloser` into a stream abstraction that can iterate JSON progress/error messages and collapse them into a terminal `Wait` error.
- **Important symbols/config**:
  - `NewJSONMessageStream(rc)`: panics on nil, stores `close` as `sync.OnceValue(rc.Close)` to enforce idempotent close.
  - `type Stream`: lightweight wrapper implementing `io.ReadCloser`.
  - `JSONMessages(ctx) iter.Seq2[jsonstream.Message,error]`: pull-style iterator with context-triggered close via `context.AfterFunc`.
  - `Wait(ctx)`: drains iterator, returning decode/transport/context errors or `jm.Error` converted by HTTP status.
  - `httpError` + `httpErrorFromStatusCode`: wraps message error plus errdefs classification (`Is` delegates to `errdef`).
- **Dependencies**:
  - stdlib: `context`, `encoding/json`, `errors`, `io`, `iter`, `sync`.
  - `github.com/moby/moby/api/types/jsonstream`.
  - `github.com/containerd/errdefs/pkg/errhttp` for status→native error mapping.
- **Integration role**: Core client-side bridge from daemon JSON progress streams to Go error semantics that higher-level API calls can reason about (`errors.Is` with errdefs).
- **Risks/edge cases**:
  - Context cancellation races with decode are handled intentionally: if context is canceled, returns `ctx.Err()` instead of parse noise.
  - `panic` on nil `ReadCloser` is strict; callers must validate inputs.
  - Status-code mapping quality depends on `errhttp.ToNative` coverage.
- **Study notes**:
  - `iter.Seq2` design keeps streaming composable while centralizing close/cancel behavior in one place.

### `sources/virtualization-containers/moby/client/internal/jsonmessages_test.go`
- **Purpose**: Validates `Stream.Wait` terminal behavior for success, daemon-reported errors, and cancellation.
- **Important symbols/config**:
  - Table test in `TestStreamWait` checks:
    - success (`{"status":"ok"}`),
    - code 500 → `cerrdefs.IsInternal`,
    - code 403 → `cerrdefs.IsPermissionDenied`.
  - `TestStreamWait_ContextCanceled`: uses blocking read closer; cancel should unblock via close and return `context.Canceled`.
  - `blockingReadCloser`: close signals a channel; read waits for close then returns `io.ErrClosedPipe`.
- **Dependencies**:
  - `gotest.tools` assertions/comparators.
  - `github.com/containerd/errdefs` classifiers.
  - package under test: `github.com/moby/moby/client/internal`.
- **Integration role**: Confirms user-visible error typing and cancellation semantics that callers rely on for retry/authorization handling.
- **Risks/coverage gaps**:
  - No explicit malformed-JSON decode test.
  - No explicit multi-message stream with later failure test.
- **Study notes**:
  - Tests validate both message-level error propagation and transport/cancellation behavior, matching the dual error channels in `Wait`.

