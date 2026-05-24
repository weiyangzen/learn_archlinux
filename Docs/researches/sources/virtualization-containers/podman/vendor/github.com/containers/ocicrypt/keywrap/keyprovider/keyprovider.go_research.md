# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go

Source group: `group-035164-60f930e47f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/keyprovider/keyprovider.go`

**Purpose**
Implements an `ocicrypt` key wrapper that delegates key wrapping/unwrapping to an external **key provider** via either:
- local command execution (`command` mode), or
- gRPC service (`grpc` mode, optional TLS).

It bridges `ocicrypt`’s `keywrap.KeyWrapper` interface to a JSON protocol exchanged with provider backends.

**Important symbols and configuration**
- `type keyProviderKeyWrapper`:
  - fields: `provider string`, `attrs keyproviderconfig.KeyProviderAttrs`.
  - `GetAnnotationID()` returns annotation key: `org.opencontainers.image.enc.keys.provider.<provider>`.
- `NewKeyWrapper(...)` creates wrapper instance.
- Protocol types:
  - `KeyProviderKeyWrapProtocolInput` / `...Output`
  - `KeyWrapParams`, `KeyUnwrapParams`, `KeyWrapResults`, `KeyUnwrapResults`
  - operation enum-like strings: `OpKeyWrap`, `OpKeyUnwrap`.
- `WrapKeys(ec, optsData)`:
  - marshals protocol input JSON.
  - only runs provider if `ec.Parameters[kw.provider]` exists.
  - selects `attrs.Command` or `attrs.Grpc`; returns wrapped annotation bytes.
- `UnwrapKey(dc, annotation)`:
  - always attempts configured provider (cmd/grpc).
  - returns unwrapped `optsdata`.
- gRPC path:
  - `getProviderGRPCOutput(...)` sets TLS from `GrpcTLS` (`RootCAFile`, `CertFile`, `KeyFile`, `ServerName`, `InsecureSkipVerify`), then calls `WrapKey` or `UnWrapKey`.
- command path:
  - `getProviderCommandOutput(...)` executes configured binary via `utils.CommandExecuter`.

**Dependencies**
- Internal ocicrypt packages: `config`, `config/keyprovider-config`, `keywrap`, `utils`, protobuf client in `utils/keyprovider`.
- External: `google.golang.org/grpc`, `grpc/credentials`, `logrus`, Go crypto/x509/tls/json/context/os.

**Integration role**
This file is the adapter layer between container image encryption/decryption flow and pluggable key management providers. It allows runtime selection of provider transport without changing core encryption logic.

**Risks / notable behaviors**
- Uses `grpc.WithInsecure()` when TLS config is absent (plaintext transport).
- `InsecureSkipVerify` is directly configurable; misconfiguration weakens TLS verification.
- `context.Background()` with no timeout/cancellation can hang on slow/unresponsive providers.
- `WrapKeys` silently returns `(nil, nil)` if provider key not present in `EncryptConfig.Parameters`; caller must handle absence carefully.
- Minimal output validation: assumes provider returns structurally valid JSON and expected fields.

**Study notes**
- The protocol payload is nested JSON even over gRPC (protobuf message contains raw JSON bytes), so provider compatibility depends on exact JSON schema.
- Unwrap path comments indicate errors are meant to be ignorable so other providers can be tried by upstream orchestration.
- Methods like `NoPossibleKeys`, `GetPrivateKeys`, `GetKeyIdsFromPacket`, `GetRecipients` are intentionally no-op for this provider model (interface compliance only).

