# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/v2/tlsconfigstore/tlsconfigstore.go

Source group: `group-033453-065bbecf6106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/v2/tlsconfigstore/tlsconfigstore.go`

### Purpose
Builds Go `*tls.Config` objects by delegating TLS policy/material decisions to S2A v2 (certificate chains, TLS versions, client-cert policy, cipher suites), while keeping private-key operations remote via a signer wrapper.

### Important symbols / configuration
- `GetTLSConfigurationForClient(...)`
  - Sends `SessionReq_GetTlsConfigurationReq` with client side.
  - Parses returned PEM chain into `tls.Certificate`.
  - Uses `remotesigner.New(...)` as `PrivateKey` when cert chain exists.
  - Sets:
    - `VerifyPeerCertificate` to custom verifier from `certverifier.VerifyServerCertificateChain(...)`
    - `InsecureSkipVerify: true` intentionally, so Go default verification is bypassed and custom verifier is authoritative.
    - `SessionTicketsDisabled: true`, `NextProtos: []{"h2"}`, min/max TLS from S2A config.
- `GetTLSConfigurationForServer(...)`
  - Returns config with `GetConfigForClient` callback from `ClientConfig(...)`.
- `ClientConfig(...)`
  - SNI-aware dynamic server config fetch per client hello.
  - Parses server cert chain, attaches remote private key signer.
  - Sets client cert verification callback (`VerifyClientCertificateChain(...)`), cipher suites, TLS min/max, client-auth mode.
- `getServerConfigFromS2Av2(...)`
  - Requests server-side TLS config (includes `Sni` in request).
- `getTLSClientAuthType(...)`
  - Maps S2A client-cert request policy to Go `tls.ClientAuthType`.
  - Several “verify” S2A modes intentionally map to `tls.RequireAnyClientCert` to avoid Go default verification and rely on custom verification callback.
- `getAuthMechanisms(...)`
  - Builds S2A auth mechanisms from token manager (`DefaultToken` or identity-scoped `Token(identity)`).
- `getTLSMinMaxVersionsClient/Server(...)`
  - Maps protobuf TLS enum to Go constants; validates `min <= max`.
- `getCipherSuites(...)` / `getTLSCipherSuite(...)`
  - Converts supported protobuf cipher enums to Go IDs, drops unknown (`0xffff` sentinel).

### Dependencies
- Crypto/parsing: `crypto/tls`, `crypto/x509`, `encoding/pem`.
- S2A internals:
  - `stream.S2AStream` for request/response control plane.
  - `tokenmanager.AccessTokenManager` for auth tokens.
  - `certverifier` for peer cert chain validation callbacks.
  - `remotesigner` for delegated private key ops.
- Protos:
  - `commonpb` (identities, TLS enums, cipher enums).
  - `s2av2pb` (session and TLS config RPC messages).
- gRPC status/logging: `codes`, `grpclog`.

### Integration role
This file is the translation layer between S2A policy/config responses and concrete Go TLS runtime settings for both client and server handshakes. It centralizes:
- handshake-time S2A config acquisition,
- custom trust verification hooks,
- remote-key signing integration,
- enum/proto-to-Go TLS mapping.

### Risks / edge cases
- `s2AStream` reuse/concurrency: server `GetConfigForClient` may be called concurrently; shared stream safety is not enforced here.
- Client path skips remote signer setup when cert chain is empty (supports no-client-cert mode), but server path unconditionally creates signer and may fail if chain/leaf missing.
- Unknown cipher enums are silently dropped; can lead to empty/weakly constrained cipher list depending on TLS version behavior.
- Intentional `InsecureSkipVerify: true` is safe only if custom verifier always runs correctly; verifier regressions are high impact.
- Token acquisition failures in `getAuthMechanisms` are mostly logged/ignored, potentially sending partial/no mechanisms.
- TODO-noted status branches lack dedicated unit tests (error-path coverage gap).

### Study notes
- Verify how `stream.S2AStream` is lifecycle-managed and whether per-handshake calls need locking/pooling.
- Check `certverifier` implementations to confirm hostname/authz-policy semantics and failure behavior.
- Review `remotesigner` latency/retry characteristics since it is in handshake/signing path.
- Compare behavior under TLS 1.3 where `CipherSuites` handling differs from pre-1.3 Go semantics.

