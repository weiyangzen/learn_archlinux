# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/envconfig/envconfig.go

Source group: `group-034169-7e66096604d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/envconfig/envconfig.go`

### Purpose
Generated helper layer for OTLP trace HTTP exporter environment-variable parsing. It centralizes reading, namespace prefixing, type conversion, and error logging for env-driven config inputs.

### Important symbols / configuration
- `EnvOptionsReader`
  - Fields:
    - `GetEnv func(string) string`: injectable env lookup.
    - `ReadFile func(string) ([]byte, error)`: injectable file loader (for cert/key/CA paths).
    - `Namespace string`: optional prefix (`<NAMESPACE>_<KEY>`).
  - Methods:
    - `Apply(opts ...ConfigFn)`: executes option readers in order.
    - `GetEnvValue(key string) (string, bool)`: trims value, returns present only if non-empty.
- `ConfigFn`: `func(*EnvOptionsReader)`; pluggable reader/action unit.
- Typed readers:
  - `WithString`, `WithBool`, `WithDuration` (milliseconds via `Atoi`), `WithHeaders`, `WithURL`.
  - TLS-specific: `WithCertPool`, `WithClientCert`.
- Helpers:
  - `keyWithNamespace`: prefixes key when namespace exists.
  - `stringToHeader`: parses comma-separated `k=v`, validates header key token chars, URL-unescapes values.
  - `createCertPool`: PEM -> `*x509.CertPool`.
  - `isValidHeaderKey` / `isTokenChar`: RFC-style header token validation (ASCII subset).

### Dependencies
- Stdlib: `crypto/tls`, `crypto/x509`, `net/url`, `strconv`, `strings`, `time`, `unicode`, `errors`, `fmt`.
- OTel internal logging: `go.opentelemetry.io/otel/internal/global` for non-fatal parse/read errors.

### Integration role
This file sits in exporter-internal envconfig and is consumed by higher-level OTLP trace HTTP config assembly. It does not own final config structs; it provides reusable, composable parsers that mutate caller-owned options via callbacks.

### Risks / edge cases
- Empty env values are treated as unset (`TrimSpace` + `v != ""`), so explicit empty-string config is impossible.
- `WithBool` only treats case-insensitive `"true"` as true; everything else becomes false (no parse error).
- `WithDuration` expects integer milliseconds only; duration strings like `5s` fail.
- Header parsing is permissive on values but drops malformed pairs/keys silently except logging.
- Duplicate header names overwrite prior entries.
- TLS loading is all-or-nothing per function; any read/parse failure logs and skips callback.
- Uses internal `global.Error`; behavior depends on global logger setup.

### Study notes
- Pattern is callback-driven, not return-value-driven: side effects happen only through provided `fn`.
- Good file to trace env var behavior precedence with endpoint-specific vs generic OTLP vars in surrounding package.
- Since generated (`gotmpl`), durable fixes belong in source template: `internal/shared/otlp/envconfig/envconfig.go.tmpl`, not this vendored output.

