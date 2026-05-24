# Research: sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/release-please-config.json

Source group: `group-033461-ec0f6f598381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/.release-please-manifest.json`
- **Purpose:** Release metadata mapping component `v2` to version `2.15.0`.
- **Important symbols/config:** JSON key `v2` with semantic version string.
- **Dependencies:** Consumed by Release Please tooling, not runtime code.
- **Integration role:** Indicates expected tagged release baseline for automated release workflows.
- **Risks:** Appears out of sync with `CHANGES.md` entries through `2.21.0`; can confuse provenance/audits in vendored trees.
- **Study notes:** Treat as automation state, not authoritative runtime capability list.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/CHANGES.md`
- **Purpose:** Human-readable changelog across gax-go v2 releases.
- **Important symbols/config:** Versioned sections document feature/bugfix history (retry behavior, telemetry, callctx, internallog, content-type, API error handling).
- **Dependencies:** References upstream repos/commits/issues; no direct runtime dependency.
- **Integration role:** Primary historical map for behavior changes that generated clients inherit.
- **Risks:** Includes versions newer than manifest; vendored code may not match every listed entry.
- **Study notes:** For debugging regressions, correlate specific behavior with exact vendored source, not changelog alone.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/LICENSE`
- **Purpose:** BSD-3-Clause-style license grant and warranty disclaimer.
- **Important symbols/config:** Redistribution conditions, non-endorsement clause, “AS IS” liability disclaimer.
- **Dependencies:** Legal/compliance dependency only.
- **Integration role:** Governs redistribution of vendored gax code inside Moby.
- **Risks:** Missing/altered license propagation in binary/source distributions can create compliance issues.
- **Study notes:** Keep license text intact in downstream packaging flows.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/call_option.go`
- **Purpose:** Core call configuration API for retries, timeout, path override, gRPC options, and metrics binding.
- **Important symbols/config:** `CallOption`, `Retryer`, `CallSettings`, `WithRetry`, `OnErrorFunc`, `OnCodes`, `OnHTTPCodes`, `Backoff`, `WithTimeout`, `WithGRPCOptions`, `WithPath`, `WithClientMetrics`.
- **Dependencies:** `google.golang.org/grpc`, `grpc/status/codes`, `google.golang.org/api/googleapi`, stdlib `time/rand/errors`.
- **Integration role:** Used by generated clients and `Invoke` to resolve runtime behavior per RPC.
- **Risks:** `Backoff` is stateful (`cur`) and not goroutine-safe if shared; `rand.Int63n` uses global RNG; `OnCodes` only retries gRPC status errors; timeout applies to whole invoke lifecycle.
- **Study notes:** Retry policy objects are copied/configured per call path; callers should instantiate fresh retryers/backoffs per invocation pattern.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/content_type.go`
- **Purpose:** Detects media content type while preserving stream readability.
- **Important symbols/config:** `DetermineContentType`, `contentSniffer`, `sniffBuffSize=512`, `ContentType()`.
- **Dependencies:** `io`, `net/http` (`DetectContentType`).
- **Integration role:** Supports upload/HTTP flows needing MIME inference without losing initial bytes.
- **Risks:** If sniff read errors, returned reader later surfaces error; callers must use returned reader (not original) after detection.
- **Study notes:** Honors custom `ContentType() string` providers first for backward compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/feature.go`
- **Purpose:** Environment-flag feature gating with one-time cache.
- **Important symbols/config:** `IsFeatureEnabled`, prefixes `GOOGLE_SDK_GO_EXPERIMENTAL_` and `GOOGLE_SDK_GO_`, `featureEnabledOnce`, `featureEnabledStore`, `TestOnlyResetIsFeatureEnabled`.
- **Dependencies:** `os.Environ`, `sync.Once`, `strings`.
- **Integration role:** Gates experimental/runtime features (e.g., tracing/metrics behavior in `Invoke`).
- **Risks:** Cache is process-wide and immutable after first read; runtime env changes won’t apply unless reset helper is used; reset helper is explicitly not thread-safe.
- **Study notes:** Newer behavior allows non-`EXPERIMENTAL` prefix too, widening activation surface.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/gax.go`
- **Purpose:** Package entrypoint and exported library version constant.
- **Important symbols/config:** `Version = internal.Version`.
- **Dependencies:** Internal package `github.com/googleapis/gax-go/v2/internal`.
- **Integration role:** Single source for runtime-reported gax version.
- **Risks:** If vendored internals diverge, version reporting can mislead diagnostics.
- **Study notes:** Minimal file; most behavior lives in sibling modules.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/header.go`
- **Purpose:** Header/metadata construction utilities for gRPC and HTTP calls.
- **Important symbols/config:** `GoVersion`, `goVersion()`, `XGoogHeader`, `InsertMetadataIntoOutgoingContext`, `BuildHeaders`, `insertMetadata`, special handling for `x-goog-api-client`.
- **Dependencies:** `context`, `net/http`, `runtime`, `google.golang.org/grpc/metadata`, `callctx`.
- **Integration role:** Normalizes client headers and merges app-provided metadata with context-carried values.
- **Risks:** Panics on odd key/value counts; key casing/normalization depends on caller behavior; merge semantics append values (can duplicate headers).
- **Study notes:** `goVersion()` sanitizes runtime string for header safety and semver-like formatting.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/invoke.go`
- **Purpose:** Central RPC execution loop with timeout, retry, tracing retry-count annotation, and telemetry metric hook.
- **Important symbols/config:** `APICall`, `Invoke`, internal `invoke`, `Sleep`, `withRetryCount`, feature gates `METRICS` and `TRACING`.
- **Dependencies:** `context/time`, `apierror`, `callctx`, string matching for x509 special-case.
- **Integration role:** Shared invocation wrapper used by generated clients for consistent retry/backoff/error wrapping.
- **Risks:** Certificate retry suppression relies on substring match; retries depend on provided `Retryer`; timeout is whole-call budget, not per-attempt.
- **Study notes:** Converts errors via `apierror.FromError` before retry evaluation; telemetry wrapping is opt-in via env feature flags.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/proto_json_stream.go`
- **Purpose:** Stream decoder for protobuf-JSON arrays into protobuf messages.
- **Important symbols/config:** `ProtoJSONStream`, `NewProtoJSONStreamReader`, `Recv`, `Close`, `errBadOpening`, `AllowPartial`, `DiscardUnknown`.
- **Dependencies:** `encoding/json`, `google.golang.org/protobuf` (`protojson`, `protoreflect`, `proto`), `io`.
- **Integration role:** Internal transport helper for APIs that return JSON array streams rather than gRPC streams.
- **Risks:** Not goroutine-safe; malformed framing (missing `[`/`]`) errors late; comment typo (“obbjects”) indicates doc quality gap but no runtime effect.
- **Study notes:** EOF detection logic attempts decode first, then checks closing token for graceful stream completion.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/release-please-config.json`
- **Purpose:** Release Please policy/config for this module.
- **Important symbols/config:** `release-type: go-yoshi`, `separate-pull-requests: true`, `include-component-in-tag: false`, package component `v2`.
- **Dependencies:** Release automation tooling only.
- **Integration role:** Controls how tags/PRs are generated for upstream releases.
- **Risks:** Vendor context may preserve historical automation config that no longer matches downstream release practice.
- **Study notes:** Pairs with manifest file; useful for understanding upstream versioning conventions.

## `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/telemetry.go`
- **Purpose:** OpenTelemetry metrics plumbing and error classification for gax invocation telemetry.
- **Important symbols/config:** `TransportTelemetryData` (+ inject/extract), `ClientMetrics`, `NewClientMetrics`, `TelemetryOption` set (`WithMeterProvider`, `WithTelemetryAttributes`, `WithExplicitBucketBoundaries`, `WithTelemetryLogger`), `TelemetryErrorInfo`, `ExtractTelemetryErrorInfo`, `recordMetric`, metric name `gcp.client.request.duration`, schema URL `1.39.0`.
- **Dependencies:** `go.opentelemetry.io/otel` metric APIs, `grpc/status/codes`, `apierror`, `callctx`, `slog`, `sync.OnceValue`.
- **Integration role:** Called from `invoke` when metrics feature is enabled; transport layers populate server address/port through context.
- **Risks:** Many APIs marked experimental; attribute keys/constants must remain stable for generated clients; misconfigured attributes can reduce observability quality; logger only reports instrument init failures.
- **Study notes:** Error typing prioritizes local context timeout/cancel, then gRPC status, then parsed API reasons; uses `context.WithoutCancel` so metric emission survives canceled request contexts.

