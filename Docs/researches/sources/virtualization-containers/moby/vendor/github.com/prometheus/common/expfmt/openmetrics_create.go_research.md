# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/openmetrics_create.go

Source group: `group-033902-5dc77c3b32c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/decode.go`

- **Purpose**: Input-side decoding for Prometheus exposition formats; converts wire data into `dto.MetricFamily`, and optionally into `model.Vector` samples.
- **Important symbols/config**:
  - `Decoder` interface (`Decode(*dto.MetricFamily) error`).
  - `DecodeOptions{Timestamp model.Time}` default timestamp fill-in.
  - `ResponseFormat(http.Header) Format` parses `Content-Type` into `FmtProtoDelim`/`FmtText`/`FmtUnknown`.
  - `NewDecoder(r, format)` chooses `protoDecoder`, `textDecoder`, or `errDecoder`; validation scheme switches between `LegacyValidation` and `UTF8Validation` via `format.ToEscapingScheme()`.
  - `SampleDecoder`, `ExtractSamples`, and typed extractors (`extractCounter`, `extractGauge`, `extractSummary`, `extractUntyped`, `extractHistogram`).
- **Dependencies**:
  - Protobuf delimited decode: `protodelim.UnmarshalFrom`.
  - Prometheus model validation and sample types: `github.com/prometheus/common/model`.
  - DTO schema: `github.com/prometheus/client_model/go`.
  - Text parsing via local `NewTextParser`.
- **Integration role**: Core bridge from scrape payloads/HTTP responses into normalized metric families and samples used by downstream ingestion/processing.
- **Risks/edge cases**:
  - `textDecoder` parses entire stream in one shot before incremental `Decode` returns; high-memory behavior on large payloads.
  - Unsupported proto text/compact formats return static error decoder.
  - `ExtractSamples` keeps going on per-family errors and returns only last error.
  - Summary/histogram naming conventions (`_sum`, `_count`, `_bucket`) are synthesized; compatibility assumptions baked in.
- **Study notes**:
  - Observe validation split: escaping-aware formats permit UTF-8 path.
  - Histogram extraction auto-adds `+Inf` bucket when missing (value = sample count), preserving expected Prometheus bucket semantics.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/encode.go`

- **Purpose**: Output-side format negotiation and encoder construction for text, protobuf, and OpenMetrics.
- **Important symbols/config**:
  - `Encoder` interface and `Closer` interface.
  - `Negotiate` and `NegotiateIncludingOpenMetrics` parse `Accept` header (`goautoneg`) and include optional `escaping=` parameter handling.
  - `NewEncoder(w, format, options...)` returns encoder implementations with per-format encode/close behavior.
- **Dependencies**:
  - `goautoneg` for header parsing.
  - `protodelim`, `prototext` for proto wire/text encodings.
  - Local `MetricFamilyToText`, `MetricFamilyToOpenMetrics`, `FinalizeOpenMetrics`.
  - `model.EscapeMetricFamily` for name escaping scheme application.
- **Integration role**: Central endpoint response serializer and content-type negotiator; determines wire format emitted by exporters/handlers.
- **Risks/edge cases**:
  - `NewEncoder` panics on unknown format type.
  - OpenMetrics requires `Close()` to emit `# EOF`; callers that skip close can produce invalid stream termination.
  - Escaping parameter silently ignored if unknown.
- **Study notes**:
  - Even legacy `Encoder` instances are wrapped with no-op `Close` for forward compatibility with future interface changes.
  - `Negotiate` intentionally excludes OpenMetrics unless explicitly using the “IncludingOpenMetrics” variant.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/expfmt.go`

- **Purpose**: Shared format/type definitions and helpers for format construction, classification, and escaping scheme extraction.
- **Important symbols/config**:
  - `type Format string`, `type FormatType int`.
  - Content-type constants (`FmtText`, `FmtProtoDelim`, OpenMetrics versions, etc.; many marked deprecated in favor of `NewFormat`).
  - `NewFormat`, `NewOpenMetricsFormat`.
  - `Format.WithEscapingScheme`, `Format.FormatType()`, `Format.ToEscapingScheme()`.
- **Dependencies**:
  - String parsing utilities.
  - `model` for escaping key/scheme conversion.
- **Integration role**: Type system and parser logic used by both encode/decode negotiation paths.
- **Risks/edge cases**:
  - `FormatType()` is strict about some params (e.g., OpenMetrics requires `charset=utf-8`).
  - Unknown escaping term falls back to global `model.NameEscapingScheme`.
- **Study notes**:
  - This file encodes migration from hardcoded legacy constants toward composable `FormatType` + escaping attributes.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/fuzz.go`

- **Purpose**: Fuzz harness for text parser under `gofuzz` build tag.
- **Important symbols/config**:
  - `//go:build gofuzz` gated compilation.
  - `Fuzz(in []byte) int`: parses via `NewTextParser(model.UTF8Validation)`, returns `1` on successful parse, else `0`.
- **Dependencies**:
  - `bytes.NewReader`.
  - Local text parser.
- **Integration role**: Security/robustness testing surface for parser crash/edge-case discovery; not production path.
- **Risks/edge cases**:
  - Only active in fuzz builds; offers no runtime protections by itself.
- **Study notes**:
  - Uses UTF-8 validation mode, so fuzz corpus should include quoted-name and escaping edge cases.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/openmetrics_create.go`

- **Purpose**: OpenMetrics text serialization, including options for `_created` lines and `# UNIT` emission.
- **Important symbols/config**:
  - `EncoderOption` pattern with `WithCreatedLines()` and `WithUnit()`.
  - `MetricFamilyToOpenMetrics(...)` main serializer.
  - `FinalizeOpenMetrics()` writes mandatory `# EOF`.
  - Helpers: `writeOpenMetricsSample`, `writeOpenMetricsNameAndLabelPairs`, `writeOpenMetricsCreated`, `writeExemplar`, `writeOpenMetricsFloat`, `writeUint`.
- **Dependencies**:
  - DTO model + protobuf timestamps (`timestamppb`).
  - Shared writer pools (`bufPool`, `numBufPool`) and shared escaping/name helpers from text writer.
  - `model` constants (`QuantileLabel`, `BucketLabel`) and legacy name validation checks.
- **Integration role**: Spec-oriented output backend when OpenMetrics negotiation is selected.
- **Risks/edge cases**:
  - Function assumes sanitized input; invalid names/duplicates can yield invalid output.
  - Counter without `_total` is emitted as `unknown` type to avoid spec violation.
  - Float timestamp conversion (`UnixNano()/1e9`) noted for precision/overflow caveats.
  - Exemplar label-size limits are not enforced.
- **Study notes**:
  - Keeps compatibility pragmatism: accepts non-ideal Prometheus naming while trying to remain OpenMetrics-valid where possible.
  - `WithUnit` intentionally opt-in to avoid unexpected metric-name mutation.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/text_create.go`

- **Purpose**: Prometheus text-format serializer for `dto.MetricFamily`.
- **Important symbols/config**:
  - `enhancedWriter` abstraction and pooled buffers (`bufPool`, `numBufPool`).
  - `MetricFamilyToText(...)` main serializer.
  - Helpers: `writeSample`, `writeNameAndLabelPairs`, `writeEscapedString`, `writeFloat`, `writeInt`, `writeName`.
- **Dependencies**:
  - DTO types and `model.LegacyValidation`.
  - `sync.Pool` for allocation reduction.
- **Integration role**: Default exposition writer (`FmtText`) used broadly by exporters and HTTP handlers.
- **Risks/edge cases**:
  - Fails fast on empty metric family or missing name.
  - Assumes sanitized data; duplicate/invalid labels are not rejected here.
  - Auto-adds `+Inf` histogram bucket if absent, which may mask malformed upstream bucket sets.
- **Study notes**:
  - Name/label quoting supports legacy-invalid identifiers by moving them into quoted brace form.
  - Numeric writers are performance-tuned vs generic `fmt`.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/common/expfmt/text_parse.go`

- **Purpose**: Stateful parser for Prometheus text exposition into `map[string]*dto.MetricFamily`.
- **Important symbols/config**:
  - `TextParser` struct with state machine fields and summary/histogram assembly caches.
  - `ParseError{Line, Msg}` for line-aware diagnostics.
  - Main flow: `TextToMetricFamilies` + state functions (`startOfLine`, `startComment`, `readingMetricName`, `readingLabels`, `readingValue`, etc.).
  - Validation controlled by `scheme model.ValidationScheme` (`NewTextParser(...)`).
  - Name helpers: `_sum`, `_count`, `_bucket` normalization and family routing.
- **Dependencies**:
  - DTO + protobuf pointer helpers (`proto.String`, etc.).
  - `model` label/metric validation and signature hashing (`LabelsToSignature`).
  - UTF-8 checks for quoted names (`utf8.ValidString`).
- **Integration role**: Canonical parser used by `decode.go` text decoder and fuzz harness; key ingestion compatibility layer.
- **Risks/edge cases**:
  - Not concurrency-safe per parser instance.
  - Duplicate metrics/labels are mostly preserved unless explicitly detected in current-line parsing paths.
  - Summary/histogram reconstruction depends on naming conventions and specific text layout patterns.
  - `parseFloat` rejects `p/P/_` to avoid unsupported float syntaxes.
- **Study notes**:
  - Parser supports quoted UTF-8 metric/label names with escape handling, extending beyond strict legacy identifiers.
  - EOF handling is intentionally normalized: EOF at start-of-line is clean termination; EOF elsewhere is reported as parse error.

