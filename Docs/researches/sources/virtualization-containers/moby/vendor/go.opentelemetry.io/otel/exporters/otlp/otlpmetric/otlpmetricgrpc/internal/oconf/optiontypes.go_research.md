# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/oconf/optiontypes.go

Source group: `group-034147-8d9b8bff4cf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../internal/oconf/envconfig.go`
- **Purpose:** Builds exporter `Config` from OTLP environment variables (`OTEL_EXPORTER_OTLP*`) and applies them to HTTP/gRPC via `ApplyHTTPEnvConfigs` / `ApplyGRPCEnvConfigs`.
- **Important symbols/configuration:** `DefaultEnvOptionsReader`; `getOptionsFromEnv`; env keys like `ENDPOINT`, `METRICS_ENDPOINT`, `*_CERTIFICATE`, `*_CLIENT_*`, `*_INSECURE`, `*_HEADERS`, `*_COMPRESSION`, `*_TIMEOUT`, `METRICS_TEMPORALITY_PREFERENCE`, `METRICS_DEFAULT_HISTOGRAM_AGGREGATION`.
- **Behavior details:** Endpoint handling differs by transport (`newSplitOption`): HTTP uses URL host + path semantics (base path vs signal path rules), gRPC uses host/path target via `withEndpointForGRPC`. Scheme drives security (`http`/`unix` => insecure, else secure). Compression accepts only `gzip` explicitly; otherwise defaults to `NoCompression`.
- **Dependencies:** Internal env parser `internal/envconfig`; OTEL metric SDK selectors; `global.Warn` for invalid preference values; TLS/x509/url/path/time stdlib.
- **Integration role:** Central env-to-option bridge used by config constructors in `options.go`, so env vars are layered before explicit options.
- **Risks:** Ordering can override earlier settings (generic then signal-specific); gRPC endpoint uses `path.Join(u.Host, u.Path)` which may be surprising for unusual URL/path forms; invalid temporality/aggregation silently ignored except warning; TLS config is only applied if certs were actually loaded.
- **Study notes:** Track precedence carefully: defaults -> env options -> user options. Validate expected behavior for `ENDPOINT` vs `METRICS_ENDPOINT` and HTTP path normalization edge cases.

## FILE: `.../internal/oconf/options.go`
- **Purpose:** Defines core OTLP metric exporter configuration types/options and constructors for HTTP and gRPC runtime config.
- **Important symbols/configuration:** `SignalConfig`, `Config`, `NewHTTPConfig`, `NewGRPCConfig`, `GenericOption`/`HTTPOption`/`GRPCOption`, `With*` option functions, defaults (`DefaultTimeout`, `DefaultMetricsPath`, retry defaults).
- **Behavior details:** `NewHTTPConfig` and `NewGRPCConfig` initialize defaults, apply env configs, then apply passed options. `cleanPath` normalizes URL path. `NewGRPCConfig` derives dial options including service config, transport creds selection priority, gzip call option, and reconnect params.
- **Dependencies:** gRPC packages (`grpc`, `credentials`, `insecure`, `backoff`, `gzip`), OTEL retry internal package, OTEL metric SDK selectors, OTEL global logger.
- **Integration role:** This is the option-composition hub used by exporter setup: all explicit setters (`WithEndpoint`, `WithTLSClientConfig`, `WithHeaders`, etc.) mutate `Config` via functional option interfaces.
- **Risks:** `WithEndpointURL` parse failures only log errors (no hard failure); `WithInsecure` may conflict semantically with TLS expectations unless option order is understood; gRPC credentials and insecure mode precedence is subtle; map/header assignment is by reference (caller mutation risk).
- **Study notes:** Understand split-option pattern (`newSplitOption`) because it explains transport-specific behavior under one API. Verify final `DialOptions` ordering effects if debugging connection issues.

## FILE: `.../internal/oconf/optiontypes.go`
- **Purpose:** Declares shared constants/types for collector defaults, compression enum, and legacy-style retry settings struct.
- **Important symbols/configuration:** `DefaultCollectorGRPCPort=4317`, `DefaultCollectorHTTPPort=4318`, `DefaultCollectorHost="localhost"`, `Compression` (`NoCompression`, `GzipCompression`), `RetrySettings`.
- **Dependencies:** Only `time` stdlib.
- **Integration role:** Provides canonical defaults and enums consumed by `options.go` and env parsing logic.
- **Risks:** `RetrySettings` exists alongside `retry.Config` usage in `Config`; potential confusion/duplication for maintainers if both are referenced in wider code.
- **Study notes:** Treat this file as type/default vocabulary; actual retry behavior is governed in practice by `internal/retry.Config` in constructors.

## FILE: `.../internal/oconf/tls.go`
- **Purpose:** Utility helpers to construct TLS client config from PEM cert file or raw PEM bytes.
- **Important symbols/configuration:** `ReadTLSConfigFromFile`, `CreateTLSConfig`; `x509.NewCertPool` + `AppendCertsFromPEM`; returned `tls.Config{RootCAs: cp}`.
- **Dependencies:** `crypto/tls`, `crypto/x509`, `os`, `errors`.
- **Integration role:** Supports certificate-based secure transport setup; complementary to env-driven cert loading in `envconfig.go`.
- **Risks:** Only sets `RootCAs` (no client cert, server name, min TLS version tuning); invalid PEM returns generic append failure.
- **Study notes:** Use when custom CA trust is needed. For mutual TLS or stricter security policy, additional `tls.Config` fields must be set elsewhere.

