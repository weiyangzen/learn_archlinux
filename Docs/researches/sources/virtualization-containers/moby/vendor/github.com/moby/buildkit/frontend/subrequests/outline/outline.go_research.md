# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/outline/outline.go

Source group: `group-033596-8043628cfb1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/outline/outline.go`

### Purpose
Defines BuildKit frontend subrequest support for `"frontend.outline"`: a machine-readable and human-readable outline of supported build target inputs (args, secrets, ssh, cache mounts, metadata).

### Important Symbols / Configuration
- `const RequestSubrequestsOutline = "frontend.outline"`
  - Canonical subrequest name used for discovery/invocation.
- `var SubrequestsOutlineDefinition subrequests.Request`
  - Protocol contract:
  - `Version: "1.0.0"`
  - `Type: subrequests.TypeRPC`
  - `Opts`: supports `target` (build stage selector)
  - `Metadata`: declares `result.json` and `result.txt` output keys.
- `type Outline`
  - Main payload model: `Name`, `Description`, `Args`, `Secrets`, `SSH`, `Cache`, `Sources`.
- `func (o Outline) ToResult()`
  - Serializes outline to JSON (`result.json`), renders formatted text (`result.txt`), adds `"version"` metadata.
- `func PrintOutline(dt []byte, w io.Writer)`
  - Parses JSON -> `Outline`, prints tabulated sections for target/description, args, secrets, ssh.
- Supporting structs:
  - `Arg`, `Secret`, `SSH`, `CacheMount` include optional `*pb.Location` for source mapping.

### Dependencies
- Stdlib: `bytes`, `encoding/json`, `fmt`, `io`, `text/tabwriter`.
- BuildKit internals:
  - `frontend/gateway/client` (`client.Result`, metadata transport)
  - `frontend/subrequests` (request definition schema)
  - `solver/pb` (`Location` provenance pointers)

### Integration Role
- Acts as the schema + formatter layer for frontend outline subrequest responses.
- Bridges frontend metadata API (`client.Result`) with both:
  - structured consumer workflows (`result.json`)
  - CLI/operator readability (`result.txt`).
- Version metadata allows callers to gate behavior by subrequest protocol version.

### Risks / Caveats
- `PrintOutline` only renders Args/Secrets/SSH; `Cache` and `Sources` exist in JSON but are not shown in text output (possible UX mismatch).
- Formatting silently prints empty required fields as blank rather than explicit `false`; may reduce clarity.
- `ToResult` depends on successful `PrintOutline` after JSON marshal; any future schema/text mismatch can fail whole response.
- `Location` data is preserved in JSON only, not visible in text output.

### Study Notes
- Good example of dual-output API design (machine + human channels).
- `SubrequestsOutlineDefinition` is effectively the public contract to inspect when tracking compatibility.
- If extending outline semantics, update:
  1. `Outline` struct,
  2. text renderer (`PrintOutline`),
  3. `Metadata` docs/versioning (`SubrequestsOutlineDefinition.Version`).

