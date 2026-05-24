# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/types.go

Source group: `group-027748-3d0f7b33fc9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/types.go`

**Purpose**
Defines canonical HTTP media type strings used by Moby API request/response `Content-Type` and `Accept` headers, including Docker-specific streaming formats.

**Important symbols / configuration**
- `type MediaType = string`
  - Type alias (not a distinct type), so all values are plain strings.
- `MediaTypeRawStream = "application/vnd.docker.raw-stream"`
  - For raw TTY byte streams.
- `MediaTypeMultiplexedStream = "application/vnd.docker.multiplexed-stream"`
  - For combined stdin/stdout/stderr stream framing.
- `MediaTypeJSON = "application/json"`
- `MediaTypeNDJSON = "application/x-ndjson"`
- `MediaTypeJSONLines = "application/jsonl"`
- `MediaTypeJSONSequence = "application/json-seq"` (RFC 7464)

**Dependencies**
- No code-level imports.
- Doc-level dependency: multiplexed streams are intended to be decoded with `github.com/moby/moby/api/pkg/stdcopy`.
- Spec references: NDJSON, JSON Lines, RFC 7464.

**Integration role**
- Shared constants prevent drift in MIME strings across API client/server code.
- Critical for stream endpoints where transport framing differs (`raw-stream` vs `multiplexed-stream`).
- As vendored code in Buildah, this aligns container tooling behavior with Moby API conventions.

**Risks / pitfalls**
- `MediaType` being an alias gives no compile-time restriction; arbitrary strings can still be passed.
- Mixing `raw-stream` and `multiplexed-stream` handling can corrupt output parsing.
- `application/x-ndjson` vs `application/jsonl` vs `application/json-seq` are similar but not interchangeable framing formats.

**Study notes**
- Trace where these constants are matched in handlers/clients to confirm expected decoder path.
- For stream endpoints, verify whether TTY mode switches output from multiplexed to raw behavior.
- Check callers’ `Accept` header negotiation to ensure format compatibility for incremental JSON streams.

