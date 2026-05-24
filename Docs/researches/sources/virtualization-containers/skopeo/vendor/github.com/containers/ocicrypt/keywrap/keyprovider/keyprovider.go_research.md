# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go

Source group: `group-037263-8de5847e2a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go`

### Purpose
Implements an `ocicrypt` key wrapper backend that delegates key wrapping/unwrapping to an external **key provider** via either:
- a local command (`command.Path` + `command.Args`), or
- a gRPC service (`attrs.Grpc`, optional TLS config).

It translates between in-process Go structs and a JSON protocol used by those external providers.

### Important symbols and configuration
- `type keyProviderKeyWrapper`
  - Fields: `provider` (name), `attrs` (`KeyProviderAttrs` with command/gRPC details).
  - Implements `keywrap.KeyWrapper`.
- `GetAnnotationID()`
  - Returns annotation namespace: `org.opencontainers.image.enc.keys.provider.<provider>`.
- `NewKeyWrapper(p, a)`
  - Factory for this wrapper.
- Protocol types:
  - `KeyProviderKeyWrapProtocolInput` (`op`, `keywrapparams`, `keyunwrapparams`)
  - `KeyProviderKeyWrapProtocolOutput` (`keywrapresults`, `keyunwrapresults`)
  - `OpKeyWrap`, `OpKeyUnwrap`
- `WrapKeys(ec, optsData)`
  - Only runs if `ec.Parameters` contains this provider key.
  - Invokes command or gRPC and returns `KeyWrapResults.Annotation`.
- `UnwrapKey(dc, jsonString)`
  - Always attempts invocation and returns `KeyUnwrapResults.OptsData`.
- `getProviderGRPCOutput(...)`
  - Handles gRPC dial, optional TLS (`RootCAFile`, `CertFile`, `KeyFile`, `ServerName`, `InsecureSkipVerify`), calls `WrapKey`/`UnWrapKey`, unmarshals JSON payload.
- `getProviderCommandOutput(...)`
  - Executes external binary using `runner.Exec(...)`, unmarshals JSON payload.
- Interface no-op methods for non-applicable concepts:
  - `NoPossibleKeys`, `GetPrivateKeys`, `GetKeyIdsFromPacket`, `GetRecipients`.

### Dependencies
- Internal ocicrypt packages:
  - `config`, `config/keyprovider-config`, `keywrap`, `utils`, `utils/keyprovider` (protobuf client).
- External libs:
  - `google.golang.org/grpc`, `grpc/credentials`
  - `crypto/tls`, `crypto/x509`
  - `github.com/sirupsen/logrus`
- Runtime dependency on an external executable or reachable gRPC keyprovider endpoint.

### Integration role
Acts as the bridge between OCI image encryption flow and pluggable key management providers. It allows skopeo/ocicrypt to keep encryption logic generic while offloading key operations to provider-specific implementations.

### Risks and edge cases
- Security:
  - Supports insecure gRPC mode (`grpc.WithInsecure()`), and TLS can disable verification (`InsecureSkipVerify`).
- Operational:
  - Command/gRPC output must be valid JSON with expected schema; failures surface at unmarshal/runtime.
  - No explicit request timeout (`context.Background()`), so RPC calls may hang depending on transport behavior.
- Behavior:
  - `WrapKeys` silently returns `(nil, nil)` when provider not present in `ec.Parameters`; caller must treat this correctly.
  - `UnwrapKey` returns errors but comments indicate higher-level code should continue trying other providers.
- TLS setup:
  - Misconfigured CA/client cert paths fail at runtime; errors are wrapped but only at invocation time.

### Study notes
- Verify upstream call sites for:
  - how `ec.Parameters[provider]` is populated,
  - fallback behavior when unwrap fails for one provider.
- Compare protobuf contract (`keyproviderpb`) with JSON structs here to ensure schema alignment.
- If hardening, consider:
  - replacing deprecated insecure dialing pattern,
  - adding context deadlines/timeouts for RPC calls,
  - explicit validation of mutually exclusive command vs gRPC config.

