# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth_vtproto.pb.go

Source group: `group-033600-7ad8f15aae9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth.go`
- **Purpose:** Runtime helper layer over BuildKit session RPC auth methods (credential lookup, token fetch, token-authority discovery/verification) with a fixed 60s timeout.
- **Important symbols/config:** `sessionAuthTimeout`; process-lifetime `salt` via `getSalt()` (`sync.Once` + 32 random bytes); exported helpers `CredentialsFunc`, `FetchToken`, `GetTokenAuthority`, `VerifyTokenAuthority`.
- **Dependencies:** `session.Manager.Any`/`session.Caller`; generated gRPC client `NewAuthClient`; `grpcerrors.Code`; `codes.Unimplemented`/`Unavailable`; `nacl/sign` for signature verification; constant-time compare from `crypto/subtle`.
- **Integration role:** Bridges BuildKit core logic to whichever session peer can serve auth, with compatibility behavior that skips older peers returning `Unimplemented`.
- **Risks:**  
  - `rand.Read(...)` return errors are ignored (salt/payload entropy failure not surfaced).  
  - In `GetTokenAuthority`, error text uses `len(pubKey)` instead of `len(resp.PublicKey)`, so diagnostic length is wrong.  
  - `sm.Any` + skip-on-`Unimplemented` can yield empty result without explicit “no provider” signal (caller must handle empty session/keys).
- **Study notes:** Focus on how session selection (`Any`) impacts multi-client builds and fallback behavior; trace call sites to see how empty creds / `verified=false` are interpreted.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth.pb.go`
- **Purpose:** Canonical protobuf message/type descriptors for the Auth service contract.
- **Important symbols/config:** Message structs for 8 request/response types; raw descriptor string; package namespace `moby.filesync.v1`; service/method descriptor wiring in `depIdxs`.
- **Dependencies:** `google.golang.org/protobuf` runtime (`protoimpl`, `protoreflect`), `unsafe` for descriptor slicing/compression.
- **Integration role:** Shared serialization schema used by both client/server stubs and higher-level helpers (`auth.go`).
- **Risks:** Generated file; manual edits are unsafe and will be lost/regression-prone.
- **Study notes:** Treat as ABI surface; actual contract intent is clearer in `auth.proto`, while this file is useful for exact field numbers/types and package/service naming.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth.proto`
- **Purpose:** Source-of-truth RPC schema for BuildKit session auth interactions.
- **Important symbols/config:** `service Auth` with unary RPCs: `Credentials`, `FetchToken`, `GetTokenAuthority`, `VerifyTokenAuthority`; token metadata fields `ExpiresIn` (seconds), `IssuedAt` (timestamp); authority handshake fields `Salt`, `Payload`, `Signed`.
- **Dependencies:** Proto3 syntax; `go_package = github.com/moby/buildkit/session/auth`.
- **Integration role:** Defines wire compatibility boundary between daemon and session-side auth providers.
- **Risks:** No explicit versioning/feature flags inside schema; backward compatibility depends on protobuf field evolution discipline.
- **Study notes:** Map each RPC to `auth.go` helper behavior to understand which errors are strict vs compatibility-softened.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth_grpc.pb.go`
- **Purpose:** Generated gRPC client/server bindings for `Auth` service.
- **Important symbols/config:** `AuthClient`, `AuthServer`, method constants (`/moby.filesync.v1.Auth/...`), `RegisterAuthServer`, unary handlers, `UnimplementedAuthServer`.
- **Dependencies:** `google.golang.org/grpc` and `status/codes`; requires gRPC-Go compatibility marker `SupportPackageIsVersion9` (v1.64+).
- **Integration role:** Transport glue used by both daemon callers (`NewAuthClient`) and session-side implementations.
- **Risks:** Version skew risk if grpc runtime is older than generated expectations; service embedding mistakes can panic (guarded by `testEmbeddedByValue` check).
- **Study notes:** All methods are unary; no streaming semantics, so timeout/cancellation behavior is fully caller-driven in contexts.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/auth/auth_vtproto.pb.go`
- **Purpose:** Generated high-performance protobuf routines (vtprotobuf) for Auth messages.
- **Important symbols/config:** Per-message `CloneVT`, `EqualVT`, `MarshalVT`/`MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`; explicit unknown-field preservation.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`; protobuf runtime.
- **Integration role:** Optimized serialization path to reduce allocations/reflection overhead for frequent auth RPC marshalling.
- **Risks:** Large generated low-level code is hard to review manually; correctness relies on generator/toolchain consistency.
- **Study notes:** Useful when profiling encode/decode overhead; behavior should remain wire-compatible with standard `auth.pb.go` types.

