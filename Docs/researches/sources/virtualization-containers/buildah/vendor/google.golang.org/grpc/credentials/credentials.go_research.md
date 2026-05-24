# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/credentials/credentials.go

Source group: `group-028162-761a60ae9599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/credentials/credentials.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/credentials/credentials.go)

- **Purpose**
  - Core credential contracts for grpc-go: per-RPC metadata auth, transport handshake auth, auth metadata types, and channelz security reporting hooks.
  - Acts as the abstraction layer that concrete implementations (like TLS) must satisfy.

- **Important symbols / configuration**
  - `PerRPCCredentials`: per-call metadata injection and transport-security requirement flag.
  - `TransportCredentials`: client/server handshake lifecycle (`ClientHandshake`, `ServerHandshake`), metadata (`Info`), cloning, legacy name override.
  - `Bundle`: combines transport creds + per-RPC creds with mode switching.
  - `SecurityLevel` + `CommonAuthInfo`: normalized security-strength signal (`NoSecurity`, `IntegrityOnly`, `PrivacyAndIntegrity`).
  - `RequestInfo` / `RequestInfoFromContext` / `NewContextWithRequestInfo`: request-scoped auth context for `GetRequestMetadata`.
  - `ClientHandshakeInfo` / `ClientHandshakeInfoFromContext`: handshake-time attribute plumbing.
  - `CheckSecurityLevel`: compatibility-aware guard (permits missing/invalid legacy auth info).
  - Channelz interfaces: `ChannelzSecurityInfo`, `ChannelzSecurityValue`, `OtherChannelzSecurityValue`.

- **Dependencies**
  - Standard: `context`, `net`, `errors`, `fmt`.
  - gRPC internals: `google.golang.org/grpc/attributes`, `google.golang.org/grpc/internal/credentials`.
  - Proto surface for channelz payloads: `google.golang.org/protobuf/proto`.

- **Integration role**
  - This file defines the extension points used by grpc transport stack, resolvers/balancers (via attributes), and security implementations.
  - TLS implementation in `tls.go` is one concrete `TransportCredentials` + `AuthInfo` realization of these interfaces.

- **Risks**
  - Many APIs marked experimental; downstream behavior can change across grpc-go versions.
  - Deprecated fields/methods (`ProtocolInfo` legacy fields, `OverrideServerName`) may mislead users; preferred path is channel/client authority options.
  - `CheckSecurityLevel` intentionally lenient for backward compatibility; callers may assume stronger guarantees than enforced.

- **Study notes**
  - Trace call sites of `RequestInfoFromContext` and `ClientHandshakeInfoFromContext` to see how grpc injects runtime context.
  - Verify custom `AuthInfo` implementations embed/return `CommonAuthInfo` correctly if security-level checks are relied on.

---

### FILE: [sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/credentials/tls.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/credentials/tls.go)

- **Purpose**
  - Concrete TLS-backed implementation of `TransportCredentials` and TLS-specific `AuthInfo` for grpc-go.
  - Applies HTTP/2-compatible TLS defaults and exposes channelz-visible TLS security details.

- **Important symbols / configuration**
  - `TLSInfo`: auth payload (`tls.ConnectionState`, `CommonAuthInfo`, optional `SPIFFEID`), plus `ValidateAuthority` against leaf cert hostname.
  - `tlsCreds`: wraps `*tls.Config`; implements `Info`, `ClientHandshake`, `ServerHandshake`, `Clone`, `OverrideServerName`.
  - ALPN enforcement path:
    - Checks `ConnectionState().NegotiatedProtocol`.
    - If empty and `envconfig.EnforceALPNEnabled` is true, handshake fails with explicit migration message.
    - If disabled, logs warning and permits connection (temporary compatibility behavior).
  - `applyDefaults`:
    - Ensures `h2` in `NextProtos`.
    - Enforces `MinVersion >= TLS1.2` unless caller constrained max below 1.2.
    - Filters out HTTP/2-forbidden TLS 1.2 cipher suites when caller didn’t set `CipherSuites`.
  - Factory helpers:
    - `NewTLS`, `NewClientTLSFromCert`, `NewClientTLSFromFile`, `NewServerTLSFromCert`, `NewServerTLSFromFile`.
  - Channelz type:
    - `TLSChannelzSecurityValue` with cipher name and peer/local cert bytes.

- **Dependencies**
  - Standard crypto/net: `crypto/tls`, `crypto/x509`, `net`, `net/url`, `os`, `context`, `fmt`.
  - gRPC internals: `internal/credentials` (TLS config cloning, syscall wrapping, SPIFFE extraction), `internal/envconfig` (ALPN feature flag), `grpclog`.

- **Integration role**
  - Primary secure transport implementation used by grpc clients/servers in this vendored tree.
  - Bridges raw `net.Conn` into TLS-authenticated conn plus grpc auth metadata and channelz observability.

- **Risks**
  - ALPN enforcement can break legacy peers lacking ALPN; behavior depends on runtime envconfig.
  - `ClientHandshake` overwrites `cfg.ServerName` from `authority`; malformed authority inputs may cause hostname verification surprises.
  - `OverrideServerName` is deprecated/unused by grpc core; relying on it instead of channel authority config can create config drift.
  - Channelz security value may expose certificate bytes; consumers should treat exported data carefully.

- **Study notes**
  - Check where `envconfig.EnforceALPNEnabled` is set/read to understand rollout posture in this repository.
  - Review all call paths that set authority (`grpc.WithAuthority` / per-RPC overrides) because TLS hostname validation and `ValidateAuthority` depend on it.


