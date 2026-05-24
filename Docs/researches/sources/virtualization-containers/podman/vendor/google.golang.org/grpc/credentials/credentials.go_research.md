# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/credentials/credentials.go

Source group: `group-035940-6b5785014f42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/credentials/credentials.go`

**Purpose**
- Defines core gRPC credential interfaces and shared auth metadata types used by all transport/per-RPC auth implementations.
- Acts as the abstraction layer between gRPC transport internals and concrete credential providers (TLS, OAuth-like per-RPC tokens, bundles).

**Important symbols / configuration**
- `PerRPCCredentials`: per-call metadata injection (`GetRequestMetadata`) + security requirement (`RequireTransportSecurity`).
- `SecurityLevel` enum: `NoSecurity`, `IntegrityOnly`, `PrivacyAndIntegrity` (plus `InvalidSecurityLevel` for compatibility behavior).
- `CommonAuthInfo`: embeddable struct carrying `SecurityLevel`.
- `TransportCredentials`: handshake lifecycle (`ClientHandshake`, `ServerHandshake`), cloning, protocol info, deprecated authority override.
- `Bundle`: mode-switchable composite of transport and per-RPC credentials.
- Context plumbing:
  - `RequestInfo`, `RequestInfoFromContext`, `NewContextWithRequestInfo`.
  - `ClientHandshakeInfo`, `ClientHandshakeInfoFromContext`.
- `CheckSecurityLevel`: compatibility-aware enforcement helper.
- Channelz hooks:
  - `ChannelzSecurityInfo`, `ChannelzSecurityValue`, `OtherChannelzSecurityValue`.

**Dependencies**
- Standard libs: `context`, `errors`, `fmt`, `net`.
- gRPC internals: `google.golang.org/grpc/attributes`, `internal/credentials`.
- Protobuf: `google.golang.org/protobuf/proto` (for channelz “other” values).

**Integration role**
- Contract surface consumed by concrete credential implementations (e.g., TLS in `tls.go`) and by gRPC transport code.
- Enables auth-related data flow via `context` into handshake and per-RPC metadata code paths.
- Supports observability via channelz security value interfaces.

**Risks / edge cases**
- Many APIs marked experimental: upgrade churn risk.
- Backward-compat behavior in `CheckSecurityLevel` may allow weaker-than-expected enforcement if `AuthInfo` omits `CommonAuthInfo` or leaves invalid level.
- Deprecated fields/methods (`ProtocolInfo.ServerName`, `OverrideServerName`) can mislead consumers if treated as primary authority controls.
- `ErrConnDispatched` indicates ownership transfer; misuse can cause double-close or leaks.

**Study notes**
- Read this file as “interface contract + compatibility semantics,” not implementation logic.
- Pay attention to comments defining retry semantics around handshake errors and authority validation expectations.
- Track how context keys (`requestInfoKey`) are intentionally unexported to constrain write paths.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/credentials/tls.go`

**Purpose**
- Implements `TransportCredentials` using Go `crypto/tls` for gRPC, including sane HTTP/2 defaults, ALPN enforcement behavior, and TLS auth info exposure.

**Important symbols / configuration**
- `TLSInfo`:
  - Implements `AuthInfo` (`AuthType() == "tls"`).
  - Embeds `CommonAuthInfo` with `PrivacyAndIntegrity`.
  - Supports per-RPC authority override validation via certificate hostname check (`ValidateAuthority`).
  - Exposes channelz data via `GetSecurityValue`.
- `tlsCreds`:
  - Core TLS credential object with methods `Info`, `ClientHandshake`, `ServerHandshake`, `Clone`, `OverrideServerName`.
- ALPN handling:
  - Enforces presence of negotiated protocol depending on `envconfig.EnforceALPNEnabled`.
  - Logs/warns when ALPN missing but tolerated.
- `applyDefaults`:
  - Ensures HTTP/2 protocol advertisement (`h2`).
  - Sets `MinVersion` to TLS 1.2 unless caller explicitly constrains lower.
  - Filters forbidden HTTP/2 TLS 1.2 cipher suites (RFC7540 Appendix A).
- Constructors:
  - `NewTLS`, `NewClientTLSFromCert`, `NewClientTLSFromFile`, `NewServerTLSFromCert`, `NewServerTLSFromFile`.
- `TLSChannelzSecurityValue`: channelz-visible cipher/cert bytes.

**Dependencies**
- Standard libs: `crypto/tls`, `crypto/x509`, `net`, `net/url`, `os`, `context`, `fmt`.
- gRPC internals: `internal/credentials` (TLS config clone, SPIFFE extraction, syscall conn wrapping), `internal/envconfig`.
- Logging: `google.golang.org/grpc/grpclog`.

**Integration role**
- Concrete implementation of `TransportCredentials` defined in `credentials.go`.
- Used by gRPC clients/servers in this vendored Podman dependency path for secure HTTP/2 channels.
- Bridges TLS handshake results into gRPC auth/context/channelz ecosystems (`TLSInfo`, SPIFFE ID, wrapped conns).

**Risks / edge cases**
- ALPN mismatch/absence can hard-fail depending on env config; interoperability issue with legacy/non-compliant peers.
- `ClientHandshake` derives `ServerName` from authority host parsing; malformed authority can impact hostname verification behavior.
- Deprecated `OverrideServerName` mutates config state; risky in shared mutable use unless cloned as intended.
- Certificate loading helpers rely on PEM parse success and file IO; failures surface at startup/credential build time.

**Study notes**
- Key behavior lives in `ClientHandshake`/`ServerHandshake` plus `applyDefaults`; focus there first.
- Default hardening is opinionated toward HTTP/2 compliance; compare with caller-provided `tls.Config` to understand override boundaries.
- SPIFFE extraction is best-effort (`nil` when absent), so callers should not assume identity always populated.

