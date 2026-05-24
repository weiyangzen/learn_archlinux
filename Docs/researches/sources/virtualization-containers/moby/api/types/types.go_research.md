# Research: sources/virtualization-containers/moby/api/types/types.go

Source group: `group-032323-11bc7e2183a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/api/types/types.go`

### Purpose
Defines canonical HTTP media type strings used by Moby API request/response headers, especially for stream-oriented endpoints (raw TTY vs multiplexed streams) plus JSON streaming formats.

### Important symbols / configuration
- `type MediaType = string`
  - Type alias (not a distinct type), used for semantic clarity in API code.
- Constants:
  - `MediaTypeRawStream = "application/vnd.docker.raw-stream"`
  - `MediaTypeMultiplexedStream = "application/vnd.docker.multiplexed-stream"`
  - `MediaTypeJSON = "application/json"`
  - `MediaTypeNDJSON = "application/x-ndjson"`
  - `MediaTypeJSONLines = "application/jsonl"`
  - `MediaTypeJSONSequence = "application/json-seq"`

### Dependencies
- No code-level imports in this file.
- Comment-level dependency: multiplexed stream consumers should use `stdcopy.StdCopy` to demultiplex combined stream payloads.

### Integration role
- Acts as a shared “source of truth” for `Content-Type` / `Accept` values across API handlers/clients.
- Reduces string literal drift and clarifies wire-format expectations for streaming endpoints.

### Risks / caveats
- `MediaType` is an alias, so compile-time type safety is minimal; arbitrary strings can still flow through APIs.
- Multiple JSON-stream media types (`ndjson`, `jsonl`, `json-seq`) may be confused if producer/consumer expectations are not aligned.
- Vendor-specific types (`vnd.docker.*`) require explicit client support; generic HTTP tooling may not handle stream semantics automatically.
- Mismatch between raw vs multiplexed stream handling can corrupt output parsing if demux is skipped.

### Study notes
- This file is declarative only (constants + docs), so behavior is determined by call sites that set/parse headers.
- For stream debugging, first verify which media type is negotiated; parsing strategy depends on it.

