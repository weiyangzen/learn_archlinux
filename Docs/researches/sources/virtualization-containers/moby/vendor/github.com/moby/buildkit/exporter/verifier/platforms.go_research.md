# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/verifier/platforms.go

Source group: `group-033573-421a2deda39e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/verifier/opts.go`

**Purpose**
- Captures frontend request options (requested platforms, labels, request ID) into build result metadata for later verifier checks.
- Reads those options back from metadata.

**Important symbols / configuration**
- `requestOptsKeys = "verifier.requestopts"`: metadata key used to persist serialized request options.
- Input key conventions:
- `platformsKey = "platform"` (comma-separated list)
- `labelsPrefix = "label:"` (frontend opts prefixed labels)
- `keyRequestID = "requestid"`
- `RequestOpts`:
- `Platforms []string`
- `Labels map[string]string`
- `Request string`
- `CaptureFrontendOpts[T comparable](m, res)`:
- Defaults platform to normalized host default spec when `platform` is absent.
- Extracts all `label:*` keys.
- Marshals to JSON and stores with `res.AddMeta(...)`.
- `getRequestOpts[T comparable](res)`:
- Returns `nil, nil` if metadata key is absent.
- Unmarshals JSON into `RequestOpts`.

**Dependencies**
- `github.com/containerd/platforms` for normalization/formatting.
- `github.com/moby/buildkit/solver/result` metadata container.
- `encoding/json`, `strings`.

**Integration role**
- Produces the request-side context used by `verifier/platforms.go` checks to compare requested vs produced platforms.

**Risks**
- If upstream forgets to call `CaptureFrontendOpts`, downstream code relying on non-nil `RequestOpts` may fail.
- Platform list parsing is plain `strings.Split` (no trimming); whitespace in input can cause parse warnings later.

**Study notes**
- Track lifecycle of `requestOptsKeys` end-to-end.
- Confirm whether `Request` (request ID) is consumed in other verifier files for correlation/debugging.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/verifier/platforms.go`

**Purpose**
- Validates exporter platform output against requested platforms and emits `client.VertexWarning` on mismatches instead of always hard-failing.

**Important symbols / logic**
- `CheckInvalidPlatforms[T comparable](ctx, res)`:
- Loads request opts via `getRequestOpts`.
- Requires `exptypes.ExporterPlatformsKey` when refs exist; errors for inconsistent multi-ref state.
- Parses produced platforms via `exptypes.ParsePlatforms(res.Metadata)`.
- Validates requested platform strings (`platforms.Parse`, normalize, dedupe).
- Special-case for 1 requested + 1 result platform: tolerates result-only `OSVersion`.
- Detects:
- invalid requested platforms
- duplicate requested platforms
- single vs multi-platform shape mismatch
- set mismatch between requested and result platforms
- `platformsString(...)` sorts normalized formatted platforms for stable warning text.

**Dependencies**
- BuildKit: `client`, `result`, `exptypes`.
- Containerd `platforms`.
- `github.com/pkg/errors`, plus stdlib `fmt`, `slices`, `strings`.

**Integration role**
- Acts as verifier-stage guardrail after export metadata is available, surfacing user-facing warnings about platform intent drift.

**Risks**
- `getRequestOpts` can return `nil, nil`; current code dereferences `req.Platforms` unguarded, so missing request metadata would panic.
- OSVersion leniency is only implemented for single-platform case; multi-platform comparisons may warn in cases that single-platform path accepts.
- Invalid parse path still proceeds to normalize/add to maps before early warning return, which can slightly muddy duplicate diagnostics.

**Study notes**
- Verify call-order contract guaranteeing request metadata existence.
- Check whether warnings are promoted/ignored by callers and what UX path displays `VertexWarning.Short`.

