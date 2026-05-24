# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/types.go

Source group: `group-033728-5ddf754cb4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/types.go`

### Purpose
Defines canonical API media-type constants used for HTTP `Content-Type` / `Accept` handling in Moby/Docker-related endpoints, especially streaming responses.

### Important symbols / configuration
- `type MediaType = string`
  - Type alias (not a distinct type), so it is fully interchangeable with `string`.
- `MediaTypeRawStream = "application/vnd.docker.raw-stream"`
  - Vendor MIME for raw TTY byte streams.
- `MediaTypeMultiplexedStream = "application/vnd.docker.multiplexed-stream"`
  - Vendor MIME for combined stdin/stdout/stderr stream framing.
- `MediaTypeJSON = "application/json"`
- `MediaTypeNDJSON = "application/x-ndjson"`
- `MediaTypeJSONLines = "application/jsonl"`
- `MediaTypeJSONSequence = "application/json-seq"`

### Dependencies
- No code-level imports in this file.
- Comment-level dependency: `stdcopy.StdCopy` is referenced as the expected demux helper for multiplexed streams.

### Integration role
- Serves as shared protocol vocabulary between API server and clients.
- Reduces hard-coded MIME strings across handlers, client transport logic, and content negotiation paths.
- Helps streaming endpoints communicate framing expectations (raw vs multiplexed vs JSON stream formats).

### Risks / caveats
- `MediaType` being an alias means no compile-time protection from arbitrary strings.
- Similar JSON stream MIME variants (`x-ndjson`, `jsonl`, `json-seq`) can be confused by clients if negotiation is inconsistent.
- Vendor-specific stream MIME types require consumer-side awareness; mismatches can break terminal/attach/log parsing.

### Study notes
- Track where each constant is used in API handlers and client-side decoders to understand negotiated behavior.
- For `MediaTypeMultiplexedStream`, review the frame format and `stdcopy` demux path.
- Compare semantics of NDJSON vs JSON Lines vs JSON Sequence in actual endpoint implementations (delimiter/framing expectations).

