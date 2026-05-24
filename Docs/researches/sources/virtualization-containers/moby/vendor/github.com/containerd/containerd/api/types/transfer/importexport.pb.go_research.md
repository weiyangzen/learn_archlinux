# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/importexport.pb.go

Source group: `group-033131-0c44711afecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/doc.go`
- **Purpose:** Package doc stub for `transfer`; only declares package intent (“defines the transfer types”).
- **Important symbols/configuration:** `package transfer`.
- **Dependencies:** None in file.
- **Integration role:** Anchor for Go package docs in vendored containerd transfer API types.
- **Risks:** No functional logic; drift risk is only documentation becoming stale.
- **Study notes:** Treat as package metadata, not behavior.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/imagestore.pb.go`
- **Purpose:** Generated Go bindings for image-store transfer schema (`imagestore.proto`).
- **Important symbols/configuration:** `ImageStore`, `UnpackConfiguration`, `ImageReference`; protobuf reflection/state methods; field tags preserve wire numbers (`name=1`, `labels=2`, `platforms=3`, `all_metadata=4`, `manifest_limit=5`, `extra_references=6`, `unpacks=10`).
- **Dependencies:** `github.com/containerd/containerd/api/types` (`Platform`), protobuf runtime (`protoreflect`, `protoimpl`), `sync`, `reflect`.
- **Integration role:** Runtime serialization/deserialization contract used by transfer APIs for import naming, platform filtering, and unpack directives.
- **Risks:** Generated file should not be hand-edited; semantic misuse risk around `ImageReference` flags (`IsPrefix`, `AllowOverwrite`, `AddDigest`, `SkipNamedDigest`) causing unexpected name matching or dedupe behavior.
- **Study notes:** Use `.proto` for intent; use `.pb.go` to verify actual wire field numbers/types and Go getter defaults.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/imagestore.proto`
- **Purpose:** Source schema for image store transfer configuration.
- **Important symbols/configuration:**  
  `ImageStore` (naming + content filtering + unpack rules),  
  `UnpackConfiguration` (`platform`, `snapshotter`),  
  `ImageReference` prefix/digest/overwrite policy knobs.
- **Dependencies:** Imports `platform.proto`; package `containerd.types.transfer`; `go_package` set to containerd transfer types.
- **Integration role:** Defines cross-component contract for how images are selected, named, and unpacked during transfer/import workflows.
- **Risks:** Multiple interacting booleans in `ImageReference` are easy to misconfigure; `manifest_limit` semantics depend on caller interpretation; typo in comment (“shoudl”) indicates doc quality is imperfect.
- **Study notes:** Read this first for semantics, then confirm concrete defaults in generated getters.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/importexport.pb.go`
- **Purpose:** Generated Go bindings for import/export stream schema.
- **Important symbols/configuration:** `ImageImportStream` (`stream`, `media_type`, `force_compress`), `ImageExportStream` (`stream`, `media_type`, `platforms`, `all_platforms`, compatibility/non-distributable skip flags).
- **Dependencies:** `types.Platform`, protobuf runtime packages, `sync`, `reflect`.
- **Integration role:** Encodes transport-level options for tar-based image import/export over containerd transfer binary streams.
- **Risks:** Flag combinations can produce incompatible artifacts (`skip_compatibility_manifest`) or incomplete exports (`skip_non_distributable`); `all_platforms` vs explicit `platforms` conflict handling is external.
- **Study notes:** Generated code confirms no services/RPCs here, only message types consumed by higher-level transfer APIs.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/importexport.proto`
- **Purpose:** Source schema describing image import/export stream parameters.
- **Important symbols/configuration:** `ImageImportStream`, `ImageExportStream`; stream IDs identify binary channels; media type and platform selection fields.
- **Dependencies:** Imports `platform.proto`; same transfer package and `go_package`.
- **Integration role:** Contract for tar-stream import/export behavior and output shaping.
- **Risks:** Ambiguity if callers set both `all_platforms=true` and non-empty `platforms`; omitting compatibility manifest may break Docker-oriented consumers.
- **Study notes:** Comments explicitly define stream direction: client sends import stream, server sends export stream.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/progress.pb.go`
- **Purpose:** Generated Go bindings for transfer progress events.
- **Important symbols/configuration:** `Progress` fields: `event`, `name`, `parents`, `progress`, `total`, `desc`.
- **Dependencies:** `types.Descriptor`, protobuf runtime, `sync`, `reflect`.
- **Integration role:** Standard progress payload for transfer operations, including optional content descriptor context.
- **Risks:** `progress/total` are plain `int64` with no in-file constraints (zero/negative/overflow semantics depend on producers); event-name taxonomy not enforced by schema.
- **Study notes:** Use `parents` for DAG-like progress hierarchies if upstream emits them.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/progress.proto`
- **Purpose:** Source schema for reporting transfer progress.
- **Important symbols/configuration:** Single `Progress` message with basic counters + `containerd.types.Descriptor`.
- **Dependencies:** Imports `descriptor.proto`; transfer package + `go_package`.
- **Integration role:** Minimal neutral progress contract usable across import/export/pull/push style operations.
- **Risks:** Lack of enum for `event` can fragment event naming across implementations.
- **Study notes:** Keep producer/consumer conventions documented elsewhere; schema alone is intentionally lightweight.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/registry.pb.go`
- **Purpose:** Generated Go bindings for OCI registry transfer/auth/resolver schema.
- **Important symbols/configuration:**  
  Enums: `HTTPDebug` (`DISABLED/DEBUG/TRACE/BOTH`), `AuthType` (`NONE/CREDENTIALS/REFRESH/HEADER`).  
  Messages: `OCIRegistry`, `RegistryResolver`, `AuthRequest`, `AuthResponse`.
- **Dependencies:** Protobuf runtime, `google.protobuf.Timestamp` (`timestamppb`), `sync`, `reflect`.
- **Integration role:** Core registry endpoint + auth callback contract for transfer operations requiring remote OCI registry access.
- **Risks:** Sensitive values (`secret`, auth headers) travel through typed fields/streams; debug/trace can leak credentials or request metadata if logging not controlled; `AuthResponse` has TODO for stream error modeling.
- **Study notes:** `auth_stream` and `logs_stream` indicate side-channel streaming design for interactive auth and logging.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/registry.proto`
- **Purpose:** Source schema for registry reference resolution and auth negotiation.
- **Important symbols/configuration:** `RegistryResolver` options (`headers`, `host_dir`, `default_scheme`, `http_debug`, `logs_stream`), `AuthRequest/AuthResponse`, enums for auth/debug modes.
- **Dependencies:** Imports `google/protobuf/timestamp.proto`; transfer package + `go_package`.
- **Integration role:** Defines how transfer clients/servers coordinate registry auth callbacks and resolver behavior.
- **Risks:** Misconfigured `default_scheme`/`host_dir` can alter trust path; `HEADER` auth mode allows direct Authorization injection (high sensitivity).
- **Study notes:** Comments hint at future TLS/verify controls (“Force skip verify”, “CA callback? Client TLS callback?”) but not yet modeled.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/streaming.pb.go`
- **Purpose:** Generated Go bindings for low-level transfer streaming primitives.
- **Important symbols/configuration:** `Data` (`bytes data`), `WindowUpdate` (`int32 update`); standard proto reflection boilerplate.
- **Dependencies:** Protobuf runtime, `sync`, `reflect`.
- **Integration role:** Likely supports flow-controlled binary stream transport used by higher-level import/export/auth/log channels.
- **Risks:** `int32` window update range may constrain throughput/window math; incorrect flow-control handling can stall streams.
- **Study notes:** No services in schema; these are reusable message fragments for stream protocols elsewhere.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/types/transfer/streaming.proto`
- **Purpose:** Source schema for primitive binary stream frames.
- **Important symbols/configuration:** `Data` frame and `WindowUpdate` control frame.
- **Dependencies:** No external imports; transfer package + `go_package`.
- **Integration role:** Foundational protocol pieces underpinning transfer stream multiplexing/flow-control behaviors referenced by other transfer message comments.
- **Risks:** Protocol correctness depends entirely on external sender/receiver logic; schema alone does not enforce ordering, ack rules, or window invariants.
- **Study notes:** Keep this file in sync with stream protocol implementation docs/tests; tiny schema, high behavioral impact.

