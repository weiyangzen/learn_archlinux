# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go

Source group: `group-028821-db1329662d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go`

### Purpose
Implements an `ocicrypt` `keywrap.KeyWrapper` backed by an external **key provider** (either command execution or gRPC). It serializes wrap/unwrap requests as JSON, sends them to the provider, and parses returned JSON annotations / decrypted key material.

### Important symbols and configuration
- `type keyProviderKeyWrapper`  
  Holds provider identity (`provider`) and invocation settings (`attrs keyproviderconfig.KeyProviderAttrs`).
- `GetAnnotationID()`  
  Produces OCI annotation key prefix: `org.opencontainers.image.enc.keys.provider.<provider>`.
- `NewKeyWrapper(p, a)`  
  Factory returning this wrapper as `keywrap.KeyWrapper`.
- Protocol model types:
  - `KeyProviderKeyWrapProtocolInput` with `Operation` (`"keywrap"` / `"keyunwrap"`), plus operation-specific params.
  - `KeyProviderKeyWrapProtocolOutput` with operation-specific results.
  - `KeyWrapParams`, `KeyUnwrapParams`, `KeyWrapResults`, `KeyUnwrapResults`.
- Operation constants:
  - `OpKeyWrap`, `OpKeyUnwrap`.
- Execution path selectors in `WrapKeys` / `UnwrapKey`:
  - `attrs.Command != nil` => execute local binary via `runner.Exec`.
  - `attrs.Grpc != ""` => gRPC client call.
- Global `runner utils.CommandExecuter` initialized to `utils.Runner{}` in `init()` (injectable/testing seam).

### Dependencies
- Internal ocicrypt:
  - `config` (`EncryptConfig`, `DecryptConfig`)
  - `config/keyprovider-config` (`KeyProviderAttrs`, `Command`)
  - `keywrap` interface contract
  - `utils` command execution abstraction
  - `utils/keyprovider` protobuf-generated gRPC client
- External:
  - `google.golang.org/grpc` (uses `grpc.WithInsecure()`)
  - `github.com/sirupsen/logrus` (close-error logging)
  - stdlib `context`, `encoding/json`, `errors`, `fmt`

### Integration role
- Acts as adapter between container image encryption flows and pluggable key management providers.
- `WrapKeys` only activates when `ec.Parameters` contains this provider key; otherwise returns `(nil, nil)` so other wrappers/providers can proceed.
- `UnwrapKey` always attempts configured provider and returns errors upward; caller is expected to continue trying other providers (noted in comments).
- Provides placeholder no-op implementations for unrelated keywrapper methods (`NoPossibleKeys`, `GetPrivateKeys`, etc.) to satisfy interface compatibility.

### Risks / edge cases
- gRPC security: `grpc.WithInsecure()` means no TLS/auth by default; sensitive key operations may be exposed if connection is not otherwise protected.
- No request timeout/cancellation: uses `context.Background()`; hangs can block operations.
- Input/output contract is JSON-in-bytes over both command and gRPC; malformed provider output fails unmarshalling.
- `WrapKeys` silently returns nil if provider not present in `ec.Parameters`; misconfiguration may look like “no keys wrapped” instead of hard failure.
- Error handling differs by phase:
  - Wrap: provider errors are wrapped and returned.
  - Unwrap: comments indicate errors should be ignored by higher-level caller, but this function still returns raw error.
- Typo variable name `protocolOuput` is harmless but can reduce readability and maintainability.

### Study notes
- Track how this wrapper is registered/iterated among other `keywrap` implementations to understand multi-provider fallback behavior.
- Verify provider-side JSON schema compatibility with these structs (field names/tags are protocol-critical).
- Review newer grpc APIs/security posture (this vendored code likely predates stricter transport defaults).

