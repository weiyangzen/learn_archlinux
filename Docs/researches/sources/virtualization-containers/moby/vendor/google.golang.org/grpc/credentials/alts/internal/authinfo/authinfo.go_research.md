# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/authinfo/authinfo.go

Source group: `group-034415-454e1467606f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/authinfo/authinfo.go`

### Purpose
Defines ALTS-specific `credentials.AuthInfo` implementation used to expose handshake-derived security identity/protocol metadata to gRPC applications.

### Important symbols / configuration
- `type altsAuthInfo struct`
  - Wraps `*altspb.AltsContext` (`p`) plus embedded `credentials.CommonAuthInfo`.
- Compile-time interface check:
  - `var _ credentials.AuthInfo = (*altsAuthInfo)(nil)`
- Constructors:
  - `New(result *altspb.HandshakerResult) credentials.AuthInfo` (public entry)
  - `newAuthInfo(result *altspb.HandshakerResult) *altsAuthInfo` (builds context fields)
- Exported methods exposing ALTS metadata:
  - `AuthType() == "alts"`
  - `ApplicationProtocol()`, `RecordProtocol()`
  - `SecurityLevel() altspb.SecurityLevel`
  - `PeerServiceAccount()`, `LocalServiceAccount()`
  - `PeerRPCVersions()`
  - `PeerAttributes()`
- Hardcoded security level mapping in constructor:
  - ALTS proto level set to `INTEGRITY_AND_PRIVACY`
  - gRPC common level set to `credentials.PrivacyAndIntegrity`
  - Includes TODO to derive from handshake result.

### Dependencies
- `google.golang.org/grpc/credentials` for `AuthInfo`, `CommonAuthInfo`, and framework security level.
- `google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp` (`altspb`) for handshake/result/context/proto enums and RPC version types.

### Integration role
Acts as the boundary object between ALTS handshaker output (`HandshakerResult`) and gRPC transport/application auth metadata APIs (`credentials.AuthInfo`). Consumers can type-assert/use accessor methods to inspect authenticated peer/local identity and protocol capabilities.

### Risks / caveats
- `newAuthInfo` dereferences `result` and nested identities via getters without explicit nil guard in this file; safety depends on protobuf getter behavior and caller guarantees.
- Security level is not derived from handshaker output yet (explicit TODO), so future protocol variations might be misrepresented.
- `PeerAttributes()` returns map from underlying context; mutability expectations are not enforced by deep copy here.

### Study notes
- Compare with ALTS handshaker result schema to verify which fields are intentionally propagated vs omitted.
- Track where callers consume `credentials.CommonAuthInfo.SecurityLevel` vs ALTS proto `SecurityLevel`; both are set and could diverge if TODO is implemented later.
- Since this is vendored code under `moby/vendor`, local fixes may be overwritten by dependency updates; changes should ideally be upstreamed or patched at dependency management layer.

