# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/envconfig/envconfig.go

Source group: `group-034146-49a96d79760f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/envconfig/envconfig.go`

### Purpose
Generated helper module for OTLP metric gRPC exporter env-var parsing. It centralizes reading, namespacing, parsing, and light validation of environment-provided config values (strings, bools, durations, headers, URLs, TLS cert material).

### Important symbols / configuration
- `EnvOptionsReader`
  - `GetEnv func(string) string`: injectable env lookup.
  - `ReadFile func(string) ([]byte, error)`: injectable file reader (used for cert/key paths).
  - `Namespace string`: prepended to keys via `keyWithNamespace(ns, key)` as `NS_KEY`.
- `ConfigFn func(*EnvOptionsReader)` + `Apply(opts ...ConfigFn)`: composable config readers.
- `GetEnvValue(key)`: trims whitespace; returns `(value, value != "")` (empty string treated as unset).
- Parsing helpers:
  - `WithString`
  - `WithBool` (`true` only when lowercased value equals `"true"`; everything else => `false`)
  - `WithDuration` (integer milliseconds via `strconv.Atoi`)
  - `WithHeaders` (`stringToHeader`)
  - `WithURL` (`url.Parse`)
  - `WithCertPool` (reads PEM file, `AppendCertsFromPEM`)
  - `WithClientCert` (requires both cert+key vars, builds `tls.X509KeyPair`)
- Header validation:
  - `isValidHeaderKey` + `isTokenChar` enforce ASCII token-char key set.
  - Values are URL-decoded with `url.PathUnescape`, then trimmed.

### Dependencies
- Stdlib: `crypto/tls`, `crypto/x509`, `net/url`, `strconv`, `strings`, `time`, `unicode`, plus `errors`, `fmt`.
- OTel internal logging: `go.opentelemetry.io/otel/internal/global` for parse/read errors.

### Integration role
Internal vendor component used by OTLP metric gRPC exporter setup to map OTEL/OTLP env vars into runtime exporter options. It is non-throwing: failures are logged and individual option application is skipped, allowing partial configuration.

### Risks / edge cases
- Error handling is log-only; caller may proceed with defaults silently if logs are missed.
- `WithBool` is permissive but potentially surprising (`"1"`, `"yes"` => `false`).
- `WithDuration` only accepts integer ms (no `time.ParseDuration` formats like `5s`).
- Header parsing is simple CSV split on `,`; no quoting/escaping for embedded commas.
- Duplicate header keys overwrite earlier values.
- Empty env values are treated as absent due to trim+non-empty check.

### Study notes
- This file is generated (`gotmpl`); behavior changes should be made in template source, not vendored output.
- Useful to compare with sibling OTLP envconfig generators to confirm consistent semantics across traces/metrics/logs exporters.

