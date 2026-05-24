# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/transfer/importexport.proto

Source group: `group-028747-c47459ab5f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `container.pb.go`
- **Purpose:** Generated Go bindings for `ContainerPath` transfer message; runtime glue for protobuf reflection/serialization.
- **Important symbols/config:** `ContainerPath` fields: `container_id`, `path`, `no_walk`, `preserve_ownership`; generated getters/reset/descriptor; `protoimpl.EnforceVersion`.
- **Dependencies:** `google.golang.org/protobuf/{reflect/protoreflect,runtime/protoimpl}`, `reflect`, `sync`.
- **Integration role:** Used as wire-format DTO in transfer flows that read/write paths inside running containers; no RPC service definitions here.
- **Risks:** Generated file (`DO NOT EDIT`); proto3 zero-values can hide omitted-vs-false intent for booleans; ownership/path flags can be security-sensitive if unchecked upstream.
- **Study notes:** Treat `container.proto` as source of truth; use this file mainly to trace Go field names, tags, and runtime behavior.

### `container.proto`
- **Purpose:** Defines `ContainerPath` schema for container filesystem transfer endpoints.
- **Important symbols/config:** `container_id`, `path`, `no_walk`, `preserve_ownership`; `go_package = github.com/containerd/containerd/api/types/transfer`.
- **Dependencies:** No imports; standalone message in `containerd.types.transfer`.
- **Integration role:** Canonical contract for container path transfer semantics.
- **Risks:** Path normalization/validation is out-of-scope here; callers must prevent traversal/privilege issues.
- **Study notes:** Comments capture semantic intent better than generated code; field numbers are API compatibility anchors.

### `doc.go`
- **Purpose:** Package-level doc stub for `transfer`.
- **Important symbols/config:** Declares package comment: “defines the transfer types.”
- **Dependencies:** None.
- **Integration role:** Documentation entrypoint for Go package tooling.
- **Risks:** Minimal; can lag actual scope if package grows.
- **Study notes:** Use as package orientation only, not behavior reference.

### `imagestore.pb.go`
- **Purpose:** Generated Go bindings for image-store transfer types.
- **Important symbols/config:** `ImageStore`, `UnpackConfiguration`, `ImageReference`; map field `labels`; repeated `platforms`, `unpacks`, `extra_references`; `manifest_limit`, `all_metadata`.
- **Dependencies:** protobuf runtime + `github.com/containerd/containerd/api/types` (`types.Platform`), `reflect`, `sync`.
- **Integration role:** Wire DTOs for import/export filtering, image naming, and unpack behavior.
- **Risks:** Complex flag interactions (`is_prefix`, `allow_overwrite`, `add_digest`, `skip_named_digest`) can be miscombined; map/repeated ordering assumptions may break deterministic expectations.
- **Study notes:** Validate business rules in higher layers since schema itself cannot enforce cross-field constraints.

### `imagestore.proto`
- **Purpose:** Source schema for image-store transfer options.
- **Important symbols/config:** `ImageStore` content filters (`platforms`, `all_metadata`, `manifest_limit`), import naming (`extra_references`), unpack config list (`unpacks`); `ImageReference` prefix/digest controls.
- **Dependencies:** Imports `types/platform.proto`.
- **Integration role:** Contract for how transfer code selects manifests, names imported images, and chooses unpack targets.
- **Risks:** Typos/comments suggest human-maintained semantics (“shoudl”); logic ambiguity if both prefix and overwrite/digest flags are set unexpectedly.
- **Study notes:** Start analysis from this file, then trace downstream consumers enforcing intended combinations.

### `importexport.pb.go`
- **Purpose:** Generated Go bindings for stream descriptors used in image import/export.
- **Important symbols/config:** `ImageImportStream` (`stream`, `media_type`, `force_compress`), `ImageExportStream` (`platforms`, `all_platforms`, `skip_compatibility_manifest`, `skip_non_distributable`).
- **Dependencies:** protobuf runtime + `types.Platform`.
- **Integration role:** Carries transfer stream IDs and export/import option flags between client/server.
- **Risks:** Conflicting platform selectors (`platforms` vs `all_platforms`) require external validation; media type correctness is caller-dependent.
- **Study notes:** Generated getters show default behavior; business semantics are in `.proto` comments and service handlers elsewhere.

### `importexport.proto`
- **Purpose:** Schema for import/export stream control messages.
- **Important symbols/config:** Import stream directionality and tar expectation; export compatibility/non-distributable toggles.
- **Dependencies:** Imports `types/platform.proto`.
- **Integration role:** Defines operational knobs for archive transfer compatibility and platform scoping.
- **Risks:** Flags can affect output interoperability and licensing/compliance behavior (non-distributable layers).
- **Study notes:** Pair with transfer service implementation to see precedence rules for platform flags.

### `progress.pb.go`
- **Purpose:** Generated Go binding for progress events in transfer operations.
- **Important symbols/config:** `Progress` fields: `event`, `name`, `parents`, `progress`, `total`, `desc` (`types.Descriptor`).
- **Dependencies:** protobuf runtime + `github.com/containerd/containerd/api/types` (`Descriptor`).
- **Integration role:** Standardized progress payload likely streamed during long-running transfer jobs.
- **Risks:** Event/name are free-form strings (schema doesn’t constrain vocabulary); numeric progress may be inconsistent across producers.
- **Study notes:** Useful for UI/CLI progress mapping; check producer conventions elsewhere for stable event taxonomy.

### `progress.proto`
- **Purpose:** Source schema for transfer progress records.
- **Important symbols/config:** Hierarchical progress via `parents`; optional content linkage via `desc`.
- **Dependencies:** Imports `types/descriptor.proto`.
- **Integration role:** Portable progress contract across transfer subsystems.
- **Risks:** Lack of enum for `event` invites drift across components.
- **Study notes:** Define internal event conventions when integrating to avoid brittle string matching.

### `registry.pb.go`
- **Purpose:** Generated Go bindings for OCI registry source config and auth callback payloads.
- **Important symbols/config:** Enums `HTTPDebug` (`DISABLED/DEBUG/TRACE/BOTH`), `AuthType` (`NONE/CREDENTIALS/REFRESH/HEADER`); messages `OCIRegistry`, `RegistryResolver`, `AuthRequest`, `AuthResponse`.
- **Dependencies:** protobuf runtime + `google.protobuf.Timestamp` (`timestamppb`), `reflect`, `sync`.
- **Integration role:** Encodes resolver behavior (headers/host dir/scheme/debug/log stream) and interactive auth exchange for registry pulls/pushes.
- **Risks:** Secret material (`AuthResponse.secret`, auth headers) can leak if logs/debug streams are misconfigured; `authType` field uses camelCase unlike snake_case peers (naming inconsistency across APIs).
- **Study notes:** Pay attention to security controls around `http_debug` and `logs_stream`; validate credential lifetimes with `expire_at`.

### `registry.proto`
- **Purpose:** Source schema for OCI registry references, resolver config, and auth negotiation messages.
- **Important symbols/config:** `RegistryResolver.auth_stream`, `headers`, `host_dir`, `default_scheme`, `http_debug`, `logs_stream`; `AuthRequest.wwwauthenticate`; `AuthResponse` token fields + expiry.
- **Dependencies:** Imports `google/protobuf/timestamp.proto`.
- **Integration role:** Defines pluggable authentication callback contract and per-transfer resolver overrides.
- **Risks:** Security-sensitive by design; schema comments note unresolved areas (TLS callbacks TODO-style hints), indicating implementation complexity outside this file.
- **Study notes:** Use enum semantics as strict contract; inspect stream protocol implementation to understand auth callback lifecycle.

### `streaming.pb.go`
- **Purpose:** Generated Go bindings for low-level binary stream control messages.
- **Important symbols/config:** `Data` (bytes payload), `WindowUpdate` (flow-control update), `ReadStream`/`WriteStream` identifiers with `media_type`.
- **Dependencies:** protobuf runtime, `reflect`, `sync`.
- **Integration role:** Base protocol primitives for client↔server binary transfer channels (import/read vs export/write directions).
- **Risks:** `WindowUpdate` uses `int32`; large transfers require careful flow-control handling upstream; stream ID collision/validation is external.
- **Study notes:** This file suggests a custom framed streaming protocol; look for transport/session manager implementation to understand backpressure semantics.

### `streaming.proto`
- **Purpose:** Source schema for transfer streaming primitives.
- **Important symbols/config:** Directional contracts in comments: `ReadStream` (client→server), `WriteStream` (server→client).
- **Dependencies:** None beyond protobuf core.
- **Integration role:** Foundational message layer reused by higher-level import/export and auth stream features.
- **Risks:** Protocol correctness (ordering, windowing, stream lifecycle) is not enforceable in schema; must be guaranteed by implementation.
- **Study notes:** Read alongside code handling stream multiplexing and flow control for full behavior.

