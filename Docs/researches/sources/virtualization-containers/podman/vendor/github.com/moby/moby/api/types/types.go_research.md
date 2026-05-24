# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/types.go

Source group: `group-035336-c390a487390c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/types.go`

### Purpose
Defines canonical HTTP media type string constants used by Moby API request/response headers (`Content-Type`, `Accept`), especially for streaming endpoints.

### Important symbols / configuration
- `type MediaType = string`
- `MediaTypeRawStream = "application/vnd.docker.raw-stream"`
- `MediaTypeMultiplexedStream = "application/vnd.docker.multiplexed-stream"`
- `MediaTypeJSON = "application/json"`
- `MediaTypeNDJSON = "application/x-ndjson"`
- `MediaTypeJSONLines = "application/jsonl"`
- `MediaTypeJSONSequence = "application/json-seq"`

### Dependencies
- No imports in this file.
- Comment references external demux helper: `github.com/moby/moby/api/pkg/stdcopy` for multiplexed streams.
- Comment references external format specs (NDJSON, JSON Lines, RFC 7464).

### Integration role
- Acts as a shared constants module for API layers to avoid hardcoded MIME strings.
- Supports content negotiation consistency across standard JSON and stream-oriented endpoints.
- Vendor-specific stream media types indicate Docker/Moby wire-format behavior for TTY and multiplexed IO streams.

### Risks / caveats
- `MediaType` is an alias (`=`) to `string`, not a distinct type; no compile-time type safety beyond plain strings.
- Similar JSON stream formats (`ndjson`, `jsonl`, `json-seq`) can be confused by callers/parsers if headers and parser expectations diverge.
- Vendor-specific MIME values may reduce interoperability with non-Moby tooling unless explicitly handled.

### Study notes
- Trace callsites that set/inspect these constants in API handlers/clients to map exact endpoint behavior.
- For multiplexed stream paths, confirm downstream use of `stdcopy.StdCopy` or equivalent demux logic.
- Compare usage of `NDJSON` vs `JSONLines` vs `JSONSequence` in event/log streaming paths to understand framing expectations.

