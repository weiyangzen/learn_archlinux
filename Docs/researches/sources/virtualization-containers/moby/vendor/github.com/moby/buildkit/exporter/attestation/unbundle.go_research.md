# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/attestation/unbundle.go

Source group: `group-033565-da0057bc211d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/attestation/filter.go`

- **Purpose:** Filters `[]exporter.Attestation` by exact metadata matches (`include`) and exact metadata non-matches (`exclude`).
- **Important symbols/config:**
  - `Filter(attestations, include, exclude)` is pure selection logic.
  - `bytes.Equal(meta[k], v)` is used for both include/exclude checks.
  - `meta == nil` is normalized to an empty map for safe lookup.
- **Dependencies:** `bytes`, `github.com/moby/buildkit/exporter`.
- **Integration role:** Likely used after attestation collection/unbundling to apply policy-driven selection before downstream conversion/export.
- **Risks/edge cases:**
  - Missing metadata key returns `nil`; with `bytes.Equal`, `nil` compares equal to empty slice, so filters using empty values may match unexpectedly.
  - Matching is strict byte equality only; no partial/regex semantics.
- **Study notes:** Inclusion is AND across all include keys, then exclusion is AND-not across all exclude keys; order is deterministic and preserves original attestation order.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/attestation/make.go`

- **Purpose:** Reads attestation payloads and converts them into in-toto `Statement` objects.
- **Important symbols/config:**
  - `ReadAll(...)` reads content from either `ContentFunc` or mounted `Ref` + `Path`.
  - `MakeInTotoStatements(...)` processes attestations concurrently via `errgroup`.
  - `makeInTotoStatement(...)` maps BuildKit `InToto.Subjects` into in-toto subjects and sets `Predicate` as `json.RawMessage(content)`.
  - Bundle attestations are explicitly rejected here (`must be un-bundled first`).
- **Dependencies:** `continuity/fs`, in-toto Go types, BuildKit exporter/session/snapshot/result/gateway pb, `errgroup`, `pkg/errors`.
- **Integration role:** Conversion stage from BuildKit attestation representation to canonical in-toto statements for signing/export.
- **Risks/edge cases:**
  - Concurrency closure over loop vars (`i`, `att`) depends on Go range semantics; safe on modern toolchains, problematic on older ones.
  - Empty content is normalized to `nil`; downstream JSON behavior for nil predicate should be understood.
  - Unknown subject kind errors out the whole batch.
- **Study notes:** `Self` subjects can duplicate entries (`defaultSubject.Name` and optional override name both emitted) while reusing the same digest.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/attestation/unbundle.go`

- **Purpose:** Validates attestations, expands bundle attestations into individual in-toto attestations, enforces provenance restrictions, and returns a sorted flattened list.
- **Important symbols/config:**
  - `Unbundle(...)` handles `InToto` passthrough vs `Bundle` expansion.
  - `unbundle(root, bundle)` reads JSON statement files from bundle directory and converts each to `exporter.Attestation` with `ContentFunc`.
  - `sort(...)` prioritizes “core SBOM” attestations using metadata key `result.AttestationSBOMCore` and path-prefix matching.
  - `Validate/validate` enforce required path/content invariants.
- **Dependencies:** `continuity/fs`, in-toto, BuildKit exporter/session/snapshot/result/gateway pb, `errgroup`, `pkg/errors`, stdlib JSON/IO/path.
- **Integration role:** Normalization and policy gate before downstream filtering/statement generation.
- **Risks/edge cases:**
  - `os.Open` handles in `unbundle` are not explicitly closed, risking FD leaks on large bundles.
  - Closure over per-entry `predicate` in `ContentFunc` depends on Go range semantics (modern-safe, older-toolchain risk).
  - Provenance (`https://slsa.dev/provenance/`) is tightly restricted to BuildKit-generated paths; frontend injection/bundling is rejected.
  - Single-JSON-object enforcement is strict (`EOF` check after decode), which intentionally rejects concatenated JSON.
- **Study notes:** Bundled entries inherit `bundle.Metadata`; subjects are converted to raw digest/name subjects, and path is rewritten as `bundle.Path/<entry>`.

