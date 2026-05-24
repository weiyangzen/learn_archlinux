# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/rekor_service_grpc.pb.go

Source group: `group-033930-d696b00f7eb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/dsse.pb.go`

- **Purpose:** Generated protobuf model for Rekor v2 DSSE entry types (`DSSERequestV002`, `DSSELogEntryV002`).
- **Important symbols/configuration:**
  - `DSSERequestV002`: input payload (`envelope`) + verification material (`verifiers`).
  - `DSSELogEntryV002`: persisted/log form (`payloadHash`, `signatures`).
  - Required-field intent is encoded in proto options (seen in raw descriptor), but Go getters still allow zero/nil values.
  - `protoimpl.EnforceVersion(...)` pins compatibility with protobuf runtime.
- **Dependencies:**
  - `io.intoto.Envelope` (`github.com/sigstore/protobuf-specs/.../dsse`).
  - Rekor-local `Verifier`, `Signature` (from `verifier.pb.go`).
  - `dev.sigstore.common.v1.HashOutput`.
- **Integration role:** Bridges user-submitted DSSE envelopes into canonical logged representation used by higher-level `Entry` and service APIs.
- **Risks:**
  - Generated file: manual edits will be lost.
  - Nil/empty fields can still exist in memory despite “required” annotations; validation must happen in service/business layer.
- **Study notes:** Compare request-vs-log shape to understand normalization boundary (`Envelope` input -> `PayloadHash` + verified signatures output).

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/entry.pb.go`

- **Purpose:** Defines top-level Rekor v2 entry envelope and create-entry request union types.
- **Important symbols/configuration:**
  - `Entry{kind, api_version, spec}` is canonicalized/logged object.
  - `Spec` oneof: `hashed_rekord_v002` or `dsse_v002` (logged forms).
  - `CreateEntryRequest` oneof: `hashed_rekord_request_v002` or `dsse_request_v002` (input forms).
  - Oneof wrappers registered in init: critical for runtime type switching.
- **Dependencies:** Imports DSSE and hashedrekord protobuf types; depends on init order of `file_rekor_v2_dsse_proto_init()` and `file_rekor_v2_hashedrekord_proto_init()`.
- **Integration role:** Central polymorphic schema joining all supported entry kinds for both ingestion and canonical representation.
- **Risks:**
  - Oneof misuse can silently drop intent if caller sets wrong branch.
  - Backward compatibility pressure: adding new entry kinds requires oneof expansion and downstream handling.
- **Study notes:** This is the main schema “switchboard”; map it first when tracing end-to-end create/log flows.

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/hashedrekord.pb.go`

- **Purpose:** Generated protobuf types for hashedrekord v0.0.2 request and log entry.
- **Important symbols/configuration:**
  - `HashedRekordRequestV002{digest, signature}` for submission.
  - `HashedRekordLogEntryV002{data(HashOutput), signature}` for persisted form.
  - `digest` is raw bytes in request; log representation wraps algorithm+digest in `HashOutput`.
- **Dependencies:** Rekor `Signature` type + common `HashOutput`; initializer calls `file_rekor_v2_verifier_proto_init()`.
- **Integration role:** Provides non-DSSE path for artifact digest + signature transparency entries, and plugs into `Entry`/`CreateEntryRequest` oneofs.
- **Risks:**
  - Digest encoding/algorithm ambiguity if upstream validation is weak (bytes alone in request).
  - Generated code constraints same as other pb files.
- **Study notes:** Contrast with DSSE path: hashedrekord is single-signature and simpler, useful baseline for verifier handling.

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/rekor_service.pb.go`

- **Purpose:** Generated protobuf service descriptor + request messages for Rekor v2 API surface.
- **Important symbols/configuration:**
  - Messages: `TileRequest{L,N}`, `EntryBundleRequest{N}`.
  - Service methods encoded in descriptor:
    - `CreateEntry(CreateEntryRequest) -> rekor.v1.TransparencyLogEntry`
    - `GetTile(TileRequest) -> google.api.HttpBody`
    - `GetEntryBundle(EntryBundleRequest) -> google.api.HttpBody`
    - `GetCheckpoint(Empty) -> google.api.HttpBody`
  - HTTP annotations define REST mapping:
    - `POST /api/v2/log/entries`
    - `GET /api/v2/tile/{L}/{N=**}`
    - `GET /api/v2/tile/entries/{N=**}`
    - `GET /api/v2/checkpoint`
- **Dependencies:** `entry.proto`, `google.api.httpbody`, `google.protobuf.Empty`, Rekor v1 `TransparencyLogEntry`, grpc-gateway openapi annotations.
- **Integration role:** Contract source for both gRPC stubs and REST gateway generation.
- **Risks:**
  - `N` path format constraints are documented but not enforced here.
  - Output type mixing (`v2` request -> `v1` log entry response) can surprise integrators.
- **Study notes:** Treat this as canonical API contract; `*.gw.go` and `*_grpc.pb.go` are mechanical projections of this file.

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/rekor_service.pb.gw.go`

- **Purpose:** grpc-gateway reverse proxy bindings from HTTP routes to Rekor gRPC client/server calls.
- **Important symbols/configuration:**
  - Request translators: `request_Rekor_*` and `local_request_Rekor_*`.
  - Registration entry points:
    - `RegisterRekorHandlerServer` (direct server, no gRPC interceptors).
    - `RegisterRekorHandlerFromEndpoint` / `RegisterRekorHandler` / `RegisterRekorHandlerClient`.
  - Route patterns: `pattern_Rekor_CreateEntry_0`, etc., matching paths from proto annotations.
- **Dependencies:** `grpc-gateway/v2/runtime`, gRPC metadata/status/codes, generated `RekorClient/RekorServer`.
- **Integration role:** Enables REST/JSON access layer for the same gRPC API contract.
- **Risks:**
  - Path param parsing errors map to `InvalidArgument`; strictness may affect compatibility.
  - `RegisterRekorHandlerServer` bypasses normal gRPC interceptor chain (explicitly documented).
  - `io.Copy(io.Discard, req.Body)` drains bodies for GET handlers; custom middleware assumptions may break.
- **Study notes:** Use this file to debug HTTP-level behavior (routing, parameter decoding, error shape), not business logic.

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/rekor_service_grpc.pb.go`

- **Purpose:** Generated gRPC client/server interfaces, method constants, handlers, and service descriptor.
- **Important symbols/configuration:**
  - Full method names like `"/dev.sigstore.rekor.v2.Rekor/CreateEntry"`.
  - `RekorClient`/`rekorClient` invoke unary RPCs with `grpc.StaticMethod()`.
  - `RekorServer` interface + `UnimplementedRekorServer` forward-compat pattern.
  - `RegisterRekorServer` includes runtime check for embedding by value.
  - `grpc.SupportPackageIsVersion9` requires gRPC-Go v1.64.0+.
- **Dependencies:** gRPC core, `httpbody.HttpBody`, `emptypb.Empty`, Rekor v1 `TransparencyLogEntry`.
- **Integration role:** Primary typed gRPC integration surface for internal/external callers and server implementations.
- **Risks:**
  - The file comment typo (`pancis`) is harmless but signals generated source should not be edited.
  - Embedding `UnimplementedRekorServer` incorrectly (pointer nil) can panic; generator includes guard.
- **Study notes:** When implementing server behavior, this is the interface contract; actual wire mappings come from proto service descriptors.

---

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/generated/protobuf/verifier.pb.go`

- **Purpose:** Core signature verification material schema shared by DSSE and hashedrekord flows.
- **Important symbols/configuration:**
  - `PublicKey{raw_bytes}` (DER-encoded).
  - `Verifier` oneof: `public_key` or `x509_certificate`, plus required `key_details` enum (`PublicKeyDetails`).
  - `Signature{content, verifier}` pairs bytes with verification identity.
- **Dependencies:** `dev.sigstore.common.v1` types (`X509Certificate`, `PublicKeyDetails`), protobuf runtime.
- **Integration role:** Reusable cryptographic identity/signature abstraction used by request and log entry types across Rekor v2.
- **Risks:**
  - Inconsistent `key_details` vs actual key/cert content can break verification if not validated upstream.
  - Oneof branch selection errors can produce structurally valid but semantically unusable verifiers.
- **Study notes:** This is the shared cryptographic primitive layer; understand it before auditing DSSE/hashedrekord verification paths.

