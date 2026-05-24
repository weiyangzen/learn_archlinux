# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/metadata_supplier.go

Source group: `group-028790-5b38aeefc89b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/.gitignore`
- **Purpose:** Keeps local build/test artifacts out of VCS for this vendored Go module.
- **Important symbols/configuration:** Ignores `/bin/`, platform binaries (`*.exe`, `*.dll`, `*.so`, `*.dylib`), Go test binaries (`*.test`), and coverage outputs (`*.out`, `coverage.txt`).
- **Dependencies:** None (repo hygiene only).
- **Integration role:** Matches the `Makefile` outputs (`coverage.txt`) and typical Go build artifacts.
- **Risks:** Low; if coverage naming changes, stale artifacts may start appearing in git status.
- **Study notes:** Confirms expected dev workflow is local compile/test + optional coverage generation.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/LICENSE`
- **Purpose:** Apache 2.0 license text for the module.
- **Important symbols/configuration:** Standard Apache terms: redistribution conditions, patent grant/termination, NOTICE handling, warranty disclaimer, liability limits.
- **Dependencies:** Legal dependency for downstream redistribution/compliance.
- **Integration role:** Governs use of this vendored instrumentation in containerd and downstream distributions.
- **Risks:** Compliance risk if redistributors omit required notices or fail to mark modifications.
- **Study notes:** Dual copyright headers in code align with provenance from containerd + OpenTelemetry ecosystems.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/Makefile`
- **Purpose:** Developer automation for lint/build/test/coverage/vendor verification.
- **Important symbols/configuration:**
  - Tool vars: `GO`, `GOTEST`, `GOBUILD`, `GOINSTALL`.
  - Build/tag flags: `GO_BUILDTAGS`, `GO_TAGS`, `TESTFLAGS*`.
  - Package selection excludes `/example`, `/cmd`, `/integration` depending on target.
  - Targets: `lint`, `build`, `test`, `coverage`, `vendor`, `verify-vendor`, `help`.
- **Dependencies:** `go`, `golangci-lint`, `git`, shell tools (`find`, `grep`, `sed`, `sort`).
- **Integration role:** Canonical local CI-like entrypoints for the module; `verify-vendor` enforces clean `go.sum` after tidy.
- **Risks:**
  - `coverage` suppresses stderr for initial test run (`2> /dev/null`), potentially hiding setup failures.
  - `-trimpath` construction depends on first GOPATH entry; unusual envs may behave unexpectedly.
- **Study notes:** Emoji logging (`WHALE`, `ONI`) is cosmetic; practical gate is `verify-vendor` + test/lint coverage.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/README.md`
- **Purpose:** Usage and scope documentation for ttRPC OpenTelemetry instrumentation.
- **Important symbols/configuration:** Public entrypoints are `UnaryClientInterceptor()` and `UnaryServerInterceptor()` passed into `ttrpc` client/server options.
- **Dependencies:** `github.com/containerd/ttrpc`, `github.com/containerd/otelttrpc`, OpenTelemetry pipeline configured by host app.
- **Integration role:** Explains how spans are generated for unary calls on both client and server.
- **Risks:** Explicit limitation: no streaming instrumentation yet; users may assume full RPC coverage incorrectly.
- **Study notes:** Points to example client/server paths for end-to-end reference.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/config.go`
- **Purpose:** Defines instrumentation configuration model and option pattern.
- **Important symbols/configuration:**
  - `config` fields: `Propagators`, `TracerProvider`, `MeterProvider`, `ReceivedEvent`, `SentEvent`.
  - Telemetry objects initialized in `newConfig`: meter and `rpc.server.duration` histogram (`ms`).
  - Option constructors: `WithPropagators`, `WithTracerProvider`, `WithMeterProvider`, `WithMessageEvents`.
  - Constant `TTRPCStatusCodeKey = "rpc.ttrpc.status_code"`.
- **Dependencies:** OTel APIs (`otel`, `trace`, `metric`, `propagation`, semconv `v1.17.0`).
- **Integration role:** Shared setup layer consumed by interceptors to standardize tracing/metrics behavior.
- **Risks:**
  - Metric instrument creation failure is only routed to `otel.Handle(err)`; instrumentation degradation may be silent operationally.
  - Version tag relies on `Version()` currently returning placeholder (`0.0.0`).
- **Study notes:** Defaults to global OTel providers, so behavior is host-process configurable without explicit options.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/doc.go`
- **Purpose:** Package-level GoDoc narrative.
- **Important symbols/configuration:** Declares `package otelttrpc`; documents unary client/server interceptor model and tracing expectations.
- **Dependencies:** Documentation-only.
- **Integration role:** Serves as canonical package synopsis for `go doc` and API readers.
- **Risks:** Low; docs can drift from behavior if interceptors evolve.
- **Study notes:** Mirrors README claims; good consistency signal.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/interceptor.go`
- **Purpose:** Core runtime logic for client/server unary ttRPC OpenTelemetry interceptors.
- **Important symbols/configuration:**
  - `UnaryClientInterceptor(opts ...Option)`:
    - Starts client span (`SpanKindClient`), injects propagation metadata, optional sent/received message events.
    - Maps RPC error to span status and `rpc.ttrpc.status_code`.
  - `UnaryServerInterceptor(opts ...Option)`:
    - Extracts context, starts server span (`SpanKindServer`) with remote span context.
    - Records optional message events and `rpc.server.duration` histogram in ms with attributes.
    - Uses `serverStatus` mapping for span status severity.
  - Helpers: `spanInfo`, `peerAttr`, `statusCodeAttr`, `serverStatus`.
- **Dependencies:**
  - `github.com/containerd/ttrpc`
  - OTel trace/metric/semconv
  - gRPC status/codes for status normalization
  - internal parser: `github.com/containerd/otelttrpc/internal.ParseFullMethod`
- **Integration role:** Main instrumentation hook point used by application/service wiring in README.
- **Risks:**
  - `peerFromCtx` currently returns empty string (TODO), so peer network attributes are generally absent.
  - Duration unit is integer milliseconds; sub-ms precision is dropped.
  - Only unary path is covered.
- **Study notes:** Error-status mapping is selective (`Unknown`, `DeadlineExceeded`, `Unimplemented`, `Internal`, `Unavailable`, `DataLoss` => `codes.Error`); others remain `Unset`.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/metadata_supplier.go`
- **Purpose:** Adapts `ttrpc.MD` to OTel propagation carrier and handles inject/extract flows.
- **Important symbols/configuration:**
  - `metadataSupplier` implements `propagation.TextMapCarrier` (`Get`, `Set`, `Keys`).
  - `inject(...)`:
    - Reads metadata from context; clones when present to avoid concurrent map access panic.
    - Injects propagated headers into cloned metadata.
    - Merges with existing `req.Metadata`, preserving request key-values unless overridden by context metadata.
  - `extract(...)`: pulls metadata from context and calls propagator extraction.
- **Dependencies:** `ttrpc` metadata API and OTel propagators.
- **Integration role:** Critical bridge enabling trace-context propagation across ttRPC boundaries.
- **Risks:**
  - Merge behavior may yield duplicate keys with multiple values; correctness depends on downstream metadata semantics.
  - Context metadata absence is handled by empty map creation, which is safe.
- **Study notes:** Concurrency-safety clone is an important implementation detail for high-throughput RPC paths.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/semconv.go`
- **Purpose:** Defines semantic attribute keys/values used by this package.
- **Important symbols/configuration:**
  - Keys: `RPCNameKey ("name")`, `RPCMessageTypeKey ("message.type")`, `RPCMessageIDKey ("message.id")`.
  - Values: `RPCSystemTTRPC`, `RPCMessageTypeSent`, `RPCMessageTypeReceived`.
- **Dependencies:** OTel `attribute` + semconv `v1.17.0`.
- **Integration role:** Shared constants used by interceptors/events to keep span metadata consistent.
- **Risks:** Some keys (`"name"`) are generic and could conflict semantically if mixed with stricter conventions elsewhere.
- **Study notes:** Version-pinned semconv import indicates stable schema target for emitted telemetry.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/otelttrpc/version.go`
- **Purpose:** Exposes instrumentation library version for OTel instrumentation metadata.
- **Important symbols/configuration:** `Version() string` currently returns `"0.0.0"`.
- **Dependencies:** Used by tracer/meter initialization in `config.go` and `interceptor.go`.
- **Integration role:** Populates `instrumentation.version` in emitted telemetry.
- **Risks:** Placeholder version weakens observability attribution/debugging across mixed deployments.
- **Study notes:** If this is vendored snapshot behavior, upstream release tagging may patch this at build/release time; verify in non-vendored source when needed.

