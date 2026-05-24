# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/client/attestation.go

Source group: `group-033588-accc3f1669aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/client/attestation.go`

- **Purpose:** Bidirectional adapter between internal BuildKit attestation model (`result.Attestation[T]`) and gateway protobuf transport model (`pb.Attestation`).
- **Important symbols:**
- `AttestationToPB[T any]`: Serializes internal attestation for gateway transport; explicitly rejects `ContentFunc` callbacks.
- `AttestationFromPB[T any]`: Deserializes protobuf attestation back to internal type; validates non-nil top-level object and non-nil subjects.
- `digestSliceToPB` / `digestSliceFromPB`: Convert digest arrays between `[]digest.Digest` and `[]string`.
- **Configuration/data shape:** Maps `Kind`, `Metadata`, `Path`, in-toto `PredicateType`, and per-subject (`Kind`, `Name`, `Digest`).
- **Dependencies:**  
- `frontend/gateway/pb` for wire structs,  
- `solver/result` for internal attestation structs,  
- `opencontainers/go-digest` for digest type,  
- `pkg/errors` for error construction.
- **Integration role:** Sits at frontend gateway boundary so attestations can cross process/API boundaries without leaking executable callbacks.
- **Risks / edge cases:**
- `ContentFunc` cannot be transported; callers relying on lazy callback content must handle this before gateway crossing.
- No digest format validation during conversion from strings; malformed values can propagate.
- Nil subject entries are hard errors on decode; upstream producer must ensure clean subject arrays.
- **Study notes:**
- Generics parameter `T` is preserved at type level but not encoded into protobuf payload.
- Conversion functions clone slices, reducing accidental aliasing between internal and wire representations.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/client/client.go`

- **Purpose:** Defines the frontend gateway client contract and core data types for solve/build operations, container execution, file access, warnings, and option/state transport.
- **Important symbols:**
- Type aliases: `Result`, `Attestation` bind generic solver types to gateway `Reference`.
- `Client` interface: core API (`Solve`, `ResolveImageConfig`, `Inputs`, `NewContainer`, `Warn`, plus `MetaResolver`).
- `Container` / `ContainerProcess` interfaces: process lifecycle (`Start`, `Wait`, `Signal`, `Resize`, `Release`) and filesystem inspection helpers.
- `Reference` interface: bridge from solved refs to LLB state and read/stat operations.
- `SolveRequest` + `Clone()`: request payload and defensive deep-copy behavior.
- `BuildOpts`, `WorkerInfo`, `WarnOpts`: execution/session capabilities and warning metadata.
- **Configuration/data shape:**
- `SolveRequest` carries frontend name/options, optional LLB definition, named frontend inputs, cache imports, and source policies.
- `NewContainerRequest` includes mounts, networking, hostname, platform, and worker constraints.
- `StartRequest` includes argv/env, tty, stdio streams, security mode, and mount-stub cleanup flag.
- **Dependencies:**
- Build graph and solver types: `llb`, `solver/pb`, `solver/result`.
- Source/policy types: `sourceresolver`, `sourcepolicy/pb`.
- OCI/platform and filesystem metadata: `ocispecs`, `fsutil/types`.
- Capabilities: `util/apicaps`.
- Go stdlib helpers: `maps`, `slices`, `context`, `io`, `syscall`.
- **Integration role:** This file is the stable boundary between frontend implementations and BuildKit backend services, especially for remote/gateway-executed frontends.
- **Risks / edge cases:**
- Interface-heavy boundary means behavior depends on implementations elsewhere; contracts here do not enforce semantics like cancellation timing, partial read behavior, or mount index validity.
- `SolveRequest.Clone()` deep-copies several fields, but future fields added to the struct could be missed if clone logic is not updated.
- `WarnOpts.Detail` (`[][]byte`) is passed through as-is in this file’s types; consumers should verify ownership/copy expectations.
- **Study notes:**
- The clone implementation is careful about protobuf cloning (`CloneVT`) and map/slice copying, signaling intent to avoid shared mutable request state.
- `WinSize` is duplicated locally to avoid package cycles, indicating boundary design constraints in BuildKit package structure.

