# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/config/keyprovider-config/config.go

Source group: `group-035158-3e291e4c3e72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/config/keyprovider-config/config.go`

**Purpose**
- Defines the ocicrypt key-provider configuration schema and loads it from a file path provided via environment variable.
- Converts JSON config content into typed Go structs used by upstream ocicrypt/podman encryption key-provider plumbing.

**Important symbols / configuration**
- `Command`: executable invocation descriptor (`path`, `args`).
- `GrpcTLS`: TLS client settings for gRPC key providers:
  - `root-ca-file`, `cert-file`, `key-file`, `server-name`, `insecure-skip-verify`.
- `KeyProviderAttrs`: per-provider transport choice:
  - `cmd` (`*Command`) or `grpc` endpoint plus optional `grpc-tls`.
- `OcicryptConfig`: top-level mapping:
  - `key-providers` → `map[string]KeyProviderAttrs`.
- `ENVVARNAME` = `OCICRYPT_KEYPROVIDER_CONFIG`: only lookup source for config path.
- `parseConfigFile(filename)`:
  - Missing file is treated as non-error (`nil, nil`).
  - Reads file and `json.Unmarshal`s into `OcicryptConfig`.
- `GetConfiguration()`:
  - Reads env var, parses file if set, wraps parse errors.
  - Returns `nil, nil` when env var is unset.

**Dependencies**
- Standard library only: `encoding/json`, `fmt`, `os`.
- No direct runtime wiring here to command execution or gRPC dialing; this file is config-only.

**Integration role**
- Vendor-side boundary module between environment/file-based configuration and the rest of ocicrypt key-provider logic.
- Provides typed config objects for downstream components that actually launch command-based providers or connect to gRPC providers.

**Risks / edge cases**
- Comment says default path (`/etc/ocicrypt_keyprovider.yaml`), but implementation does **not** fall back; env var is mandatory.
- Parser is JSON (`json.Unmarshal`) despite comment naming a `.yaml` file; potential operator confusion/misconfiguration.
- No schema validation beyond JSON decode:
  - accepts empty/partial provider entries,
  - no mutual exclusivity checks (`cmd` vs `grpc`),
  - no path/endpoint sanity checks.
- `insecure-skip-verify` is exposed and potentially dangerous if enabled.

**Study notes**
- If tracing behavior in Podman, follow callsites of `GetConfiguration()` to see how nil config is handled.
- Verify whether higher layers enforce semantic validation (required fields, transport choice, TLS constraints).
- Confirm expected on-disk format in docs/tests; comments and implementation suggest possible format/path drift.

