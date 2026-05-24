# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/openmetrics_create.go

Source group: `group-028966-c89a54f866ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/decode.go`
- **Purpose:** Implements ingestion-side decoding for Prometheus exposition formats and conversion from `dto.MetricFamily` to `model.Vector` samples.
- **Important symbols/config:** `Decoder` interface, `DecodeOptions.Timestamp`, `ResponseFormat`, `NewDecoder`, concrete decoders (`protoDecoder`, `textDecoder`, `errDecoder`), `SampleDecoder`, `ExtractSamples`.
- **Dependencies:** `mime`/`net/http` for content-type parsing, `protodelim` for protobuf-delimited framing, `client_model/go` DTOs, `prometheus/common/model` for validation/timestamps/labels.
- **Integration role:** Entry point for scrape/parse pipelines; validates names/labels according to escaping scheme; normalizes family types into per-series samples (including summary/histogram synthetic `_sum/_count/_bucket` series).
- **Risks:** `textDecoder` parses whole stream at once (memory spike on large payloads); map iteration over families is non-deterministic; unknown family type returns error; OpenMetrics compatibility is explicitly partial.
- **Study notes:** Histogram/sample count selection prefers float fields when positive, otherwise integer fallback; missing `+Inf` histogram bucket is synthesized.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/encode.go`
- **Purpose:** Implements egress-side content negotiation and encoder selection for protobuf/text/OpenMetrics output.
- **Important symbols/config:** `Encoder`, `Closer`, `Negotiate`, `NegotiateIncludingOpenMetrics`, `NewEncoder`, `encoderCloser`.
- **Dependencies:** `goautoneg` for `Accept` negotiation, protobuf text/delimited encoders, `model.EscapeMetricFamily` for escaping enforcement.
- **Integration role:** Chooses wire format from HTTP headers and serializes `MetricFamily` accordingly; wraps all encoders with `Close()` for forward compatibility and OpenMetrics finalization.
- **Risks:** Unknown format path in `NewEncoder` panics; callers must `Close()` (required for OpenMetrics `# EOF`); escaping parameter is permissive and ignores unknown values.
- **Study notes:** Default fallback is text format; OpenMetrics is excluded from `Negotiate` unless using `NegotiateIncludingOpenMetrics`.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/expfmt.go`
- **Purpose:** Defines format constants/types and utility methods for format classification and escaping scheme handling.
- **Important symbols/config:** `Format`, `FormatType`, constants for Prometheus/OpenMetrics media types/versions, `NewFormat`, `NewOpenMetricsFormat`, `WithEscapingScheme`, `FormatType()`, `ToEscapingScheme()`.
- **Dependencies:** `prometheus/common/model` for escaping key/schemes and defaults.
- **Integration role:** Shared contract layer used by both encode/decode paths for protocol branching and escaping semantics.
- **Risks:** String-based content-type parsing is simple and not fully robust to unusual parameter formatting; many constants are marked deprecated but still relied on.
- **Study notes:** `FormatType()` intentionally collapses many header-string permutations into a small enum for stable branching.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/fuzz.go`
- **Purpose:** `go-fuzz` entrypoint for stress-testing text parsing.
- **Important symbols/config:** build tag `//go:build gofuzz`, `Fuzz(in []byte) int`.
- **Dependencies:** `NewTextParser(model.UTF8Validation)`, `bytes.NewReader`.
- **Integration role:** Offline robustness testing harness; not part of normal builds.
- **Risks:** Limited scope (text parser only); enabled only in fuzz build mode.
- **Study notes:** Success path returns `1`, parse errors return `0`, matching common fuzzing conventions.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/openmetrics_create.go`
- **Purpose:** Serializes `MetricFamily` into OpenMetrics text with optional created timestamps and unit propagation.
- **Important symbols/config:** `EncoderOption`, `WithCreatedLines`, `WithUnit`, `MetricFamilyToOpenMetrics`, `FinalizeOpenMetrics`, helpers for sample/name/exemplar/float formatting.
- **Dependencies:** DTO protobuf types (`timestamppb` for created timestamps), shared writer/number pools and escaping helpers from `text_create.go`, `model` label constants.
- **Integration role:** OpenMetrics-specific output path behind `NewEncoder(TypeOpenMetrics)`; responsible for spec-required shape like `_bucket/_sum/_count` and final `# EOF`.
- **Risks:** Assumes pre-sanitized input (can emit invalid output if upstream is bad); rejects float histograms for OM v1.0; created timestamps use float seconds conversion (precision/overflow TODO noted); exemplar size limits are not enforced.
- **Study notes:** Counter `# TYPE` becomes `unknown` unless metric name ends with `_total`; `WithUnit` can mutate exposed metric names by suffixing unit.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/text_create.go`
- **Purpose:** Serializes `MetricFamily` into classic Prometheus text exposition format.
- **Important symbols/config:** `MetricFamilyToText`, `writeSample`, `writeNameAndLabelPairs`, `writeEscapedString`, `writeFloat`, `writeInt`, `writeName`, `enhancedWriter`, buffer pools.
- **Dependencies:** DTO model types, `prometheus/common/model` validation constants, `sync.Pool`/`bufio` for allocation reduction.
- **Integration role:** Default text encoding backend used by `NewEncoder(TypeTextPlain)`.
- **Risks:** Requires sanitized input and performs minimal semantic checks; does not sort metrics/labels; gauge histograms are emitted as classic histograms (format limitation).
- **Study notes:** Legacy-invalid names/labels are quoted to preserve UTF-8 compatibility behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/common/expfmt/text_parse.go`
- **Purpose:** Stateful parser for Prometheus text format into `map[string]*dto.MetricFamily`.
- **Important symbols/config:** `TextParser` state machine (`stateFn`), `ParseError`, `TextToMetricFamilies`, token readers, summary/histogram reconciliation via label signatures, `normalizeHistogram`.
- **Dependencies:** `bufio`/manual byte parsing, DTO protobuf (`proto` helpers), `model` validation/signature utilities.
- **Integration role:** Core text ingestion path used by `textDecoder`; handles HELP/TYPE directives, labels, samples, timestamps, summary/histogram compound families.
- **Risks:** Non-concurrent parser instance; tolerant parsing can still admit duplicates (documented); summary/histogram handling depends on canonical `_sum/_count/_bucket` naming; malformed escapes/newlines trigger parse errors by line.
- **Study notes:** Supports quoted UTF-8 metric/label names under validation scheme; rejects float strings containing `p`, `P`, or `_` to avoid unsupported float forms.

