# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/util/epoch/parse.go

Source group: `group-033572-2feb56fc9f7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/util/epoch/parse.go`

**Purpose**
- Centralizes parsing/validation of `SOURCE_DATE_EPOCH` inputs for BuildKit exporters/frontends.
- Converts string epoch seconds into `time.Time` (UTC) and separates handled exporter attrs from remaining attrs.

**Important symbols / configuration**
- `frontendSourceDateEpochArg = "build-arg:SOURCE_DATE_EPOCH"`: frontend build-arg key recognized by `ParseBuildArgs`.
- `type Epoch struct { Value *time.Time }`: optional wrapper used by exporter attr parsing.
- `ParseBuildArgs(opt map[string]string) (string, bool)`:
  - Looks for frontend build arg key.
  - Validates format via `parseTime`; returns raw string only if valid.
- `ParseExporterAttrs(opt map[string]string) (*Epoch, map[string]string, error)`:
  - Consumes `commonexptypes.OptKeySourceDateEpoch`.
  - Returns parsed epoch + `rest` map of unconsumed attrs.
- `ParseSource(inp *exporter.Source, p *imageexptypes.Platform) (*time.Time, error)`:
  - Reads epoch from source metadata.
  - Prefers platform-specific key `ExporterEpochKey/<platformID>`, then global `ExporterEpochKey`.
- `parseTime(key, value string) (*time.Time, error)`:
  - Empty string => `nil, nil`.
  - Parses base-10 int64 seconds, returns `time.Unix(...).UTC()`.

**Dependencies**
- Stdlib: `fmt`, `strconv`, `time`.
- BuildKit internals:
  - `exporter.Source` metadata input.
  - `containerimage/exptypes.Platform` for per-platform metadata lookup.
  - `exporter/exptypes` for well-known option/metadata keys.
- `github.com/pkg/errors` for wrapped errors with context.

**Integration role**
- Acts as shared utility between frontend build-arg intake, exporter attribute parsing, and source metadata interpretation.
- Supports reproducible-build timestamp propagation through multiple BuildKit layers with consistent validation.

**Risks / edge cases**
- Empty values are treated as “unset” (`nil`) rather than error; callers must distinguish unset vs invalid.
- `ParseBuildArgs` silently drops invalid values (`false`) instead of returning error; may hide user misconfiguration upstream.
- `time.Unix` accepts negative epochs; no range/business-rule validation beyond int parse.
- Error wrapping message in `parseTime` can duplicate error text (`invalid <key>: <parse err>`), mildly noisy but functional.

**Study notes**
- Key precedence in `ParseSource` is platform-specific first, then global fallback.
- `ParseExporterAttrs` pattern (consume-known-key + return `rest`) is useful for layered option parsing in exporters.
- Reproducibility flow likely spans:
  1. frontend arg acceptance,
  2. exporter option parsing,
  3. metadata readback per platform/global.

