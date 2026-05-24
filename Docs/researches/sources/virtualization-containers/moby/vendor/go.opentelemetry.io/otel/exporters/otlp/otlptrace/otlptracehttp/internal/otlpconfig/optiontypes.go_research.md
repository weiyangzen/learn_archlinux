# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/otlpconfig/optiontypes.go

Source group: `group-034171-4ce09b2632fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `envconfig.go`
**Purpose**
- Builds OTLP trace exporter config from environment variables (`OTEL_EXPORTER_OTLP*`) and applies them to either HTTP or gRPC config flows.

**Important symbols / configuration**
- `DefaultEnvOptionsReader`: binds env/file readers and namespace `OTEL_EXPORTER_OTLP`.
- `ApplyGRPCEnvConfigs`, `ApplyHTTPEnvConfigs`: run all parsed env-derived `GenericOption`s against a `Config`.
- `getOptionsFromEnv`: central mapping of env vars to options:
  - Endpoints: `ENDPOINT`, `TRACES_ENDPOINT`
  - TLS CA/client certs: `CERTIFICATE`, `TRACES_CERTIFICATE`, `CLIENT_CERTIFICATE`+`CLIENT_KEY`, `TRACES_CLIENT_CERTIFICATE`+`TRACES_CLIENT_KEY`
  - Security: `INSECURE`, `TRACES_INSECURE`
  - Headers: `HEADERS`, `TRACES_HEADERS`
  - Compression: `COMPRESSION`, `TRACES_COMPRESSION`
  - Timeout: `TIMEOUT`, `TRACES_TIMEOUT`
- `withEndpointScheme`: treats `http` and `unix` schemes as insecure; otherwise secure.
- `withEndpointForGRPC`: for gRPC endpoint uses `path.Join(u.Host, u.Path)`.
- `WithEnvCompression`: only `gzip` maps to `GzipCompression`; everything else becomes `NoCompression`.

**Dependencies**
- Go stdlib: `crypto/tls`, `crypto/x509`, `net/url`, `os`, `path`, `strings`, `time`.
- Internal parser helpers: `internal/envconfig`.

**Integration role**
- This is the env-policy layer for `otlpconfig`: it translates process env into `GenericOption`s consumed by `options.go` constructors.

**Risks**
- Unknown compression silently downgrades to no compression.
- `path.Join` in endpoint handling may normalize paths in ways users do not expect.
- TLS config is only applied if cert pool or client cert is present; no-op otherwise.

**Study notes**
- Endpoint behavior differs intentionally between generic `ENDPOINT` and signal-specific `TRACES_ENDPOINT` (base-path append vs as-is path semantics).

---

## `options.go`
**Purpose**
- Defines the core OTLP trace exporter configuration model and option system, plus constructors for HTTP and gRPC configs with defaults and env/application overrides.

**Important symbols / configuration**
- Constants: `DefaultTracesPath` (`/v1/traces`), `DefaultTimeout` (`10s`).
- Types: `SignalConfig`, `Config`, option interfaces (`GenericOption`, `HTTPOption`, `GRPCOption`) and concrete wrappers (`genericOption`, `splitOption`, `httpOption`, `grpcOption`).
- `NewHTTPConfig`:
  - Defaults endpoint to `localhost:4318`, path `/v1/traces`, no compression, 10s timeout.
  - Applies env first (`ApplyHTTPEnvConfigs`), then explicit options.
  - Normalizes path via `cleanPath`.
- `NewGRPCConfig`:
  - Defaults endpoint to `localhost:4317`, adds user-agent dial option.
  - Applies env first (`ApplyGRPCEnvConfigs`), then explicit options.
  - Transport credential precedence: explicit `GRPCCredentials` > `Insecure` flag > default TLS roots.
  - Adds gzip call option and reconnect params when configured.
- Key option helpers: `WithEndpoint`, `WithEndpointURL`, `WithTLSClientConfig`, `WithInsecure`, `WithSecure`, `WithHeaders`, `WithTimeout`, `WithProxy`, `WithHTTPClient`.

**Dependencies**
- gRPC stack: `google.golang.org/grpc`, `backoff`, `credentials`, `credentials/insecure`, `encoding/gzip`.
- OTel internals: `otlptrace.Version()`, retry config, `global.Error`.
- Go stdlib: TLS, HTTP, URL/path/string/time.

**Integration role**
- This is the central config assembly and option-application engine used by OTLP trace HTTP/gRPC exporters.

**Risks**
- `WithEndpointURL` parse failures only log via `global.Error`; config continues unchanged.
- `WithHeaders` stores map reference directly (no defensive copy).
- Final security state depends on option/env ordering and precedence logic.

**Study notes**
- Design uses sealed interfaces (`private()` methods) to preserve forward compatibility while exposing functional option constructors.

---

## `optiontypes.go`
**Purpose**
- Provides shared constants and enums for collector endpoints and payload encoding/compression semantics.

**Important symbols / configuration**
- Defaults: `DefaultCollectorGRPCPort=4317`, `DefaultCollectorHTTPPort=4318`, `DefaultCollectorHost="localhost"`.
- `Compression` enum: `NoCompression`, `GzipCompression`.
- `Marshaler` enum: `MarshalProto`, `MarshalJSON`.

**Dependencies**
- No external imports; pure type/constant definitions.

**Integration role**
- Foundational type layer referenced by config constructors/options and exporter transport logic.

**Risks**
- Enum values are numeric (`iota`); external serialization relying on ordinal stability could be brittle (if ever changed upstream).

**Study notes**
- `Marshaler` is defined here even if this file set is mostly transport/config-oriented, indicating broader shared template reuse.

---

## `tls.go`
**Purpose**
- Utility to create a client TLS config from PEM certificate bytes for server verification.

**Important symbols / configuration**
- `CreateTLSConfig(certBytes []byte) (*tls.Config, error)`:
  - Builds new cert pool.
  - Appends PEM certs.
  - Returns error if append fails.
  - Returns `tls.Config{RootCAs: cp}` on success.

**Dependencies**
- Go stdlib: `crypto/tls`, `crypto/x509`, `errors`.

**Integration role**
- Small helper used where raw CA certificate material needs conversion into transport-ready TLS config.

**Risks**
- Only validates PEM append success; does not enforce additional TLS hardening parameters (left to caller).

**Study notes**
- Focused, minimal API: single responsibility and easy reuse across HTTP/gRPC config paths.

