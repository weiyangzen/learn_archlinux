# Research: sources/virtualization-containers/moby/vendor/go.opencensus.io/resource/resource.go

Source group: `group-034119-d3b548668d82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/resource/resource.go`

**Purpose**
- Defines OpenCensus `Resource` metadata handling for identifying telemetry-producing entities (resource type + labels).
- Provides environment-based detection (`FromEnv`) and detector composition (`MultiDetector`).

**Important symbols / configuration**
- Constants:
  - `EnvVarType = "OC_RESOURCE_TYPE"`
  - `EnvVarLabels = "OC_RESOURCE_LABELS"`
- Types:
  - `type Resource struct { Type string; Labels map[string]string }`
  - `type Detector func(context.Context) (*Resource, error)`
- Core functions:
  - `EncodeLabels(map[string]string) string`: stable serialization via sorted keys.
  - `DecodeLabels(string) (map[string]string, error)`: parses `<key>="<value>",...` with ASCII/length constraints.
  - `FromEnv(context.Context) (*Resource, error)`: reads env vars and decodes labels.
  - `MultiDetector(...Detector) Detector` + `detectAll`: sequential detection with merge.
  - `merge(a,b *Resource) *Resource`: precedence to `a` on type/label collisions.

**Dependencies**
- Stdlib only: `context`, `fmt`, `os`, `regexp`, `sort`, `strconv`, `strings`.
- Regex constraint: `labelRegex` limits keys/values to ASCII and max 256 chars each (value includes quotes in match form).

**Integration role**
- This file is a foundational resource-detection utility in vendored OpenCensus code.
- Expected call pattern: combine detectors (including env detector) then attach resulting resource to telemetry/export pipeline.
- Merge semantics enforce “first detector wins” when wrapped through `detectAll` (`res = merge(res, r)`).

**Risks / edge cases**
- `DecodeLabels` is strict; non-ASCII labels or malformed quoting fail fast.
- Duplicate keys overwrite within the same decoded string (last occurrence wins in map assignment).
- Potential dead/legacy branch: `DecodeLabels` references `match[3]`, but current regex exposes only two capture groups; branch appears unreachable and confusing.
- `FromEnv` may return resource with empty `Type` and nil `Labels` if env vars unset (callers must tolerate partial/empty resource).

**Study notes**
- Precedence model is subtle but important: in multi-detector flows, earlier detector data is retained over later detectors.
- `EncodeLabels` uses `strconv.Quote`, so round-trip behavior depends on strict quoted format.
- Comments include minor typos (`OC_RESOURCE_labelS`, “detectall”), useful as indicators this is vendored upstream code and likely not locally maintained.

