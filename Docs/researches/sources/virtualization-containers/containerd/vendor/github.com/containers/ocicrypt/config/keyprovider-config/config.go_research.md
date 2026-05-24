# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/config/keyprovider-config/config.go

Source group: `group-028817-3af6ecb28c16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/config/keyprovider-config/config.go`

**Purpose**
- Defines the config schema and load path for ocicrypt key-provider configuration.
- Reads a JSON config file path from `OCICRYPT_KEYPROVIDER_CONFIG` and unmarshals into Go structs.
- Treats missing config file as non-fatal (`nil, nil`).

**Important symbols / configuration**
- `type Command`: executable invocation descriptor (`Path`, `Args`).
- `type KeyProviderAttrs`: provider transport options:
  - `Command *Command` via JSON key `cmd`
  - `Grpc string` via JSON key `grpc`
- `type OcicryptConfig`: top-level map `key-providers` → `map[string]KeyProviderAttrs`.
- `const ENVVARNAME = "OCICRYPT_KEYPROVIDER_CONFIG"`: single discovery mechanism.
- `parseConfigFile(filename string)`: file existence check, file read, `json.Unmarshal`.
- `GetConfiguration()`: entrypoint; reads env var, parses config, wraps parse errors.

**Dependencies**
- Standard library only: `encoding/json`, `fmt`, `os`.
- No direct runtime coupling in this file to containerd APIs; it is a vendored helper package consumed by ocicrypt integration paths.

**Integration role**
- Provides a minimal contract for external key-provider registration and invocation metadata.
- Upstream callers can use returned `OcicryptConfig` to decide whether to invoke command-based providers or gRPC endpoints.
- `nil` config is an expected state when env var unset or file absent.

**Risks / edge cases**
- Comment mentions `"/etc/ocicrypt_keyprovider.yaml"` but parser is JSON-only (`json.Unmarshal`), which can mislead operators.
- If `os.Stat` fails for reasons other than non-existence (e.g., permission), code continues to `ReadFile`; error still surfaces but flow is slightly indirect.
- No schema validation beyond JSON shape (e.g., both `cmd` and `grpc` set, empty provider map, empty command path).
- Environment variable is the only lookup source; no fallback default path logic implemented here.

**Study notes**
- JSON tags (`key-providers`, `cmd`, `grpc`) are the effective external interface; compatibility depends on these exact keys.
- `omitempty` on fields keeps serialized output sparse and allows partial provider definitions.
- Error wrapping in `GetConfiguration()` preserves root cause while adding context, useful for troubleshooting config path issues.

