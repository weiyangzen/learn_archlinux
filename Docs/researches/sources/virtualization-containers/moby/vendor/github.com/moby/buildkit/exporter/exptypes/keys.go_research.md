# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/exptypes/keys.go

Source group: `group-033568-851032e70e66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/exptypes/keys.go`

### Purpose
Defines canonical exporter option keys used by BuildKit exporters, specifically around reproducible-build timestamp control.

### Important symbols / configuration
- `const ExporterEpochKey = "source.date.epoch"`
  - Canonical metadata/config key form (dot-separated).
- `type ExporterOptKey string`
  - Strongly-typed alias for exporter option keys.
- `var OptKeySourceDateEpoch ExporterOptKey = "source-date-epoch"`
  - User-facing exporter option key (dash-separated).
  - Comment documents expected value type: integer seconds since Unix epoch.
  - Semantics: clamp produced timestamps according to `SOURCE_DATE_EPOCH`.

### Dependencies
- No imports; self-contained.
- Semantic dependency on the `SOURCE_DATE_EPOCH` reproducible-build convention/spec.
- Consumed by exporter implementations and option parsing paths elsewhere in BuildKit.

### Integration role
- Acts as shared key registry to avoid string drift across exporters.
- Bridges config/metadata forms (`source.date.epoch`) and exporter option form (`source-date-epoch`).
- Enables consistent timestamp normalization behavior across all exporters.

### Risks / edge cases
- Key-form mismatch risk: dot vs dash variants can be confused if callers use wrong key in wrong context.
- Value parsing risk: comments specify `int`, but runtime parsing/validation occurs elsewhere; invalid/non-integer input handling is not visible here.
- Time unit ambiguity risk is mitigated by comment (“seconds since Unix epoch”), but only if downstream code enforces it.

### Study notes
- Track where each key is read to confirm mapping/normalization logic.
- Verify whether downstream treats epoch as `int`, `int64`, or string and how overflow/negative values are handled.
- Cross-check how exporters apply clamping (file mtimes, layer metadata, manifest timestamps) to assess reproducibility completeness.

