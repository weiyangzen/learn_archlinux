# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md/chunk-f0e04416c8cb-00001-of-00002_research.md` |
| 2 | 262144-268992 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md/chunk-f0e04416c8cb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f0e04416c8cb-00001-of-00002`

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md` (chunk `00001/00002`)

### Purpose
- Canonical release history for vendored `go.opentelemetry.io/otel` modules (API, SDK, exporters, semconv, logs/metrics/traces).
- Documents behavior changes, deprecations/removals, Go-version support windows, and migration links needed when updating the vendored dependency.

### Important symbols / configuration surfaced in this chunk
- **Versioning structure:** multi-module release tags like `1.43.0/0.65.0/0.19.0` (stable + submodule versions).
- **Feature flags / env vars (high-impact examples):**
  - `OTEL_GO_X_PER_SERIES_START_TIMESTAMPS`
  - `OTEL_GO_X_OBSERVABILITY` (renamed from `OTEL_GO_X_SELF_OBSERVABILITY`)
  - OTLP envs (`OTEL_EXPORTER_OTLP_*`, including per-signal insecure/headers/certs/timeouts)
  - Metrics reader/export controls (`OTEL_METRIC_EXPORT_INTERVAL`, `OTEL_METRIC_EXPORT_TIMEOUT`, exemplar/cardinality settings)
- **API/options churn examples:**
  - `attribute.INVALID` deprecated in favor of `attribute.EMPTY`
  - processor/log filtering interface transitions (`FilterProcessor` removal, `Enabled` on `Processor`)
  - exporter options shifts (e.g., Prometheus translation strategy, OTLP endpoint behaviors)
- **Compatibility gates:** recurring drops of old Go versions and announcements of next required Go version.

### Dependencies and external coupling
- Tracks coupling to:
  - OpenTelemetry spec + semantic convention package versions (`semconv/vX.Y.Z`)
  - OTLP protocol updates
  - Prometheus client behavior changes
  - W3C Trace Context/Baggage compliance changes
- Indicates behavior dependent on upstream ecosystem (collector/exporter protocol expectations, HTTP/gRPC retry semantics).

### Integration role in this repository
- In a vendored Podman tree, this changelog is a **migration/risk reference**, not runtime code.
- Useful for:
  - explaining telemetry behavior regressions after vendor bumps,
  - mapping config/env changes to observed runtime differences,
  - planning safe upgrade paths across OTel versions.

### Risks highlighted by this chunk
- **Silent behavior shifts:** sampling descriptions/compliance fixes, propagation bitmask handling, baggage limits.
- **Operational regressions on upgrade:** Prometheus scrape failure semantics changed in some versions; exporter error handling tightened.
- **Security/stability deltas:** HTTP response body limits added later for OTLP HTTP exporters; race/leak fixes across SDK/exporters.
- **Breaking API/config migrations:** frequent deprecations/removals and env var renames can break existing initialization code.

### Study notes
- Treat this file as a **timeline index**: check target version block before/after current vendored version when diagnosing issues.
- Prioritize review of sections: `Changed`, `Deprecated`, `Removed`, `Fixed` around exporter modules used by Podman.
- This chunk is **partial** (ends mid-link section near `[1.22.0/0.45.0]`), so final release-link map and older entries continue in chunk 2.

### Chunk 2: `chunk-f0e04416c8cb-00002-of-00002`

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/CHANGELOG.md` (chunk `00002/00002`)

- **Purpose (in this chunk):** Footer/reference block for the OpenTelemetry Go changelog. It maps release labels (e.g., `1.22.0`, `1.19.0/0.42.0/0.0.7`) to GitHub release URLs, plus canonical links for Go version docs, OTel API/SDK docs, and one vulnerability advisory.
- **Important symbols/configuration:**
  - Markdown reference labels like `[1.22.0/0.45.0]`, `[0.32.2]`, `[Metrics 0.24.0]`, `[Experimental Metrics v0.22.0]`.
  - Footer marker `<!-- Released section ended -->` indicating changelog body ended earlier and this chunk is reference metadata.
  - Doc references: `[Go 1.18]` … `[Go 1.26]`, `[metric API]`, `[metric SDK]`, `[trace API]`.
  - Security reference: `[GO-2024-2687]`.
- **Dependencies and external links:** Heavy dependency on external canonical sources (`github.com/open-telemetry/opentelemetry-go`, `go.dev`, `pkg.go.dev`) for version history validation and API semantics.
- **Integration role in repo:** Vendored documentation artifact under Podman’s vendor tree; supports traceability/auditability of the pinned OTel Go dependency version lineage rather than runtime behavior.
- **Risks/maintenance concerns:**
  - Link rot or stale references if vendored file is old.
  - Potential mismatch between actual vendored module version and changelog entries humans may consult.
  - Security-reference awareness risk: advisory link exists, but no remediation detail is present in this chunk.
- **Study notes:**
  - Treat this chunk as an index, not behavioral documentation.
  - For impact analysis, pair with `go.mod`/`vendor/modules.txt` to identify the exact OTel version in use, then open the corresponding release notes.
  - If investigating compatibility, use the Go-version reference links to confirm supported toolchain expectations.
