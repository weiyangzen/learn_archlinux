# Research: sources/virtualization-containers/containerd/vendor/k8s.io/klog/v2/internal/serialize/keyvalues_no_slog.go

Source group: `group-029403-3a0915c36ea8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/klog/v2/internal/serialize/keyvalues.go`

- **Purpose**: Core key/value serialization utilities for `klog` structured logging. Handles KV slice merging (`WithValues`), rendering (`FormatKVs`), de-duplication (“last one wins”), and safe value conversion/quoting.
- **Important symbols/config**:
  - `WithValues(oldKV, newKV []interface{})`: appends new pairs, pads odd-length input with `"(MISSING)"`.
  - `Formatter` + `AnyToStringHook`: pluggable fallback stringifier before JSON encoding.
  - `FormatKVs`: writes merged KV output to `bytes.Buffer`, removes obsolete earlier key entries by interval tracking.
  - `formatAsJSON`: `json.Encoder` fallback, strips encoder newline.
  - Panic-safe adapters: `StringerToString`, `MarshalerToValue`, `ErrorToString`, `writeTextWriterValue`.
  - `writeStringValue`: special multiline format `=<\n\t...\n >`; single-line values are quoted via `strconv.Quote`.
- **Dependencies**: stdlib `bytes`, `encoding/json`, `fmt`, `strconv`, `strings`, `slices`; external `github.com/go-logr/logr`.
- **Integration role**: Shared base used by version-specific `KVFormat` implementations (`keyvalues_no_slog.go` / `keyvalues_slog.go`). Ensures stable wire text format and dedup semantics across runtimes.
- **Risks/edge cases**:
  - Key validation is intentionally skipped for performance; malformed keys can break downstream parsing.
  - Dedup logic compares serialized bytes; formatting changes can alter “identical” detection behavior.
  - Multiline string rendering loses distinction between trailing newline vs no trailing newline.
  - AnyToString hook output can be non-JSON/non-escaped (by design), affecting log machine-parseability.
- **Study notes**:
  - Interval-compaction approach avoids map allocation and keeps common-case overhead low.
  - Preallocated slice capacity (`32`) is a performance micro-optimization (stack-friendly backing array).

## `sources/virtualization-containers/containerd/vendor/k8s.io/klog/v2/internal/serialize/keyvalues_no_slog.go`

- **Purpose**: Go `<1.21` build of `Formatter.KVFormat` without `log/slog` support.
- **Important symbols/config**:
  - Build tag: `//go:build !go1.21`.
  - `KVFormat(b, k, v) string`: writes leading space + key + serialized value; returns normalized key.
  - Type-priority dispatch:
    - `textWriter`, `fmt.Stringer`, `string`, `error`, `logr.Marshaler`, `[]byte`, default.
  - `[]byte` formatted with `%+q` (human-readable escaped bytes).
- **Dependencies**: stdlib `bytes`, `fmt`; external `github.com/go-logr/logr`; relies on helpers in `keyvalues.go`.
- **Integration role**: Compatibility path for older Go toolchains, preserving same output contract as slog-enabled implementation.
- **Risks/edge cases**:
  - Must stay in sync with `keyvalues_slog.go`; comment explicitly warns about drift.
  - No native `slog.Value`/`slog.LogValuer` handling on old toolchains.
  - `logr.Marshaler` returning self-like recursive objects is avoided by single invocation, but unexpected types still fall through to generic formatting.
- **Study notes**:
  - Ordering of type switches is tuned for observed Kubernetes hot paths (performance-sensitive logging).

## `sources/virtualization-containers/containerd/vendor/k8s.io/klog/v2/internal/serialize/keyvalues_slog.go`

- **Purpose**: Go `>=1.21` `KVFormat` variant with `log/slog` awareness plus JSON generator for slog values.
- **Important symbols/config**:
  - Build tag: `//go:build go1.21`.
  - `KVFormat` adds handling for `slog.Value` and `slog.LogValuer` before/default paths.
  - `generateJSON`: recursively emits JSON for `slog.Value` kinds (notably `KindGroup` as JSON object), resolves `KindLogValuer`, quotes string-like values consistently.
- **Dependencies**: stdlib `bytes`, `fmt`, `log/slog`, `strconv`; external `github.com/go-logr/logr`; shared helpers from `keyvalues.go`.
- **Integration role**: Modern path that preserves klog text format while correctly serializing slog-native values into valid JSON fragments where needed.
- **Risks/edge cases**:
  - Sync risk with non-slog file remains; both versions should evolve together.
  - `slog.Value` must be handled before `fmt.Stringer` to avoid wrong representation (explicitly documented).
  - `generateJSON` intentionally bypasses `AnyToStringHook` for slog groups to guarantee JSON validity.
- **Study notes**:
  - Distinguishes “string-preferred” formatting in both KV and JSON paths for readability while maintaining JSON correctness for structured slog payloads.

