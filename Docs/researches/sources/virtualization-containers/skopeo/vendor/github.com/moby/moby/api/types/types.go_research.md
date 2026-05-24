# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/types.go

Source group: `group-037339-b02829a50875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/types.go`

### Purpose
Defines canonical HTTP media type constants used by Moby/Docker API endpoints, especially for stream-oriented responses. It centralizes MIME strings so callers avoid hardcoded literals.

### Important symbols / configuration
- `type MediaType = string`
  - Type alias (not a new distinct type), so values interoperate directly with ordinary `string`.
- Stream-specific vendor MIME types:
  - `MediaTypeRawStream = "application/vnd.docker.raw-stream"`
  - `MediaTypeMultiplexedStream = "application/vnd.docker.multiplexed-stream"`
- JSON-family MIME types:
  - `MediaTypeJSON = "application/json"`
  - `MediaTypeNDJSON = "application/x-ndjson"`
  - `MediaTypeJSONLines = "application/jsonl"`
  - `MediaTypeJSONSequence = "application/json-seq"`

### Dependencies
- No imported packages; purely constant/type definitions.
- Doc comment references external demux helper: `github.com/moby/moby/api/pkg/stdcopy` for multiplexed stream handling.

### Integration role
- Shared API contract surface for `Content-Type` / `Accept` negotiation across daemon and clients.
- Supports correct stream decoding behavior:
  - raw TTY stream consumers treat bytes as-is,
  - multiplexed stream consumers must demultiplex stdout/stderr (via `stdcopy`).

### Risks / gotchas
- `MediaType` being an alias means no compile-time protection against arbitrary strings.
- Confusing stream media types can corrupt output handling (e.g., treating multiplexed output as raw).
- Coexistence of multiple JSON stream formats (`ndjson`, `jsonl`, `json-seq`) can cause client incompatibilities if format assumptions are wrong.

### Study notes
- Treat this file as protocol vocabulary, not behavior.
- When tracing API streaming bugs, first verify negotiated media type and matching decoder path.
- For multiplexed endpoints, inspect downstream use of `stdcopy.StdCopy` to ensure proper channel split.

