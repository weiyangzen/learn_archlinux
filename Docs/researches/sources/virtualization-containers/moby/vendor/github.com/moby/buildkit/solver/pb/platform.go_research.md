# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/platform.go

Source group: `group-033628-a1b3f4610978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/attr.go`
- **Purpose:** Central string key registry for `SourceOp.Attrs` and related source/build attributes used across BuildKit LLB protobuf operations.
- **Important symbols/config:** Git attrs (`AttrKeepGitDir`, `AttrGitChecksum`, signature-verify keys), local context attrs (`AttrIncludePatterns`, `AttrExcludePatterns`, `AttrMetadataTransfer`), HTTP attrs (`AttrHTTPChecksum`, `AttrHTTPHeaderPrefix`, signature keys), image/OCI attrs (`AttrImageResolveMode*`, `AttrOCILayout*`), and local differ modes (`AttrLocalDifferNone`, `AttrLocalDifferMetadata`).
- **Dependencies:** Coupled to `SourceOp.Attrs` in `ops.proto` and capability gates in `caps.go`; no imports, pure constants.
- **Integration role:** Acts as cross-package contract so clients/solver/frontend agree on exact attr names without hardcoded literals spread across code.
- **Risks:** String-key drift or typos silently break feature behavior; attr additions must stay consistent with capability declarations and source handlers.
- **Study notes:** Track attr families by prefix (`git.`, `local.`, `http.`, `image.`, `oci.`). `AttrHTTPHeaderPrefix` indicates dynamic per-header key expansion.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/caps.go`
- **Purpose:** Defines BuildKit API capability IDs and initializes the global capability catalog (`Caps`) with status/enablement metadata.
- **Important symbols/config:** Large `Cap*` constant set for source types, exec features, file ops, metadata, cache exporters, merge/diff ops, policies, GC/history filters; `init()` registers each with `Enabled` and `Status`.
- **Dependencies:** Imports `github.com/moby/buildkit/util/apicaps`; capability IDs map conceptually to fields/options in `ops.proto` and attrs in `attr.go`.
- **Integration role:** Negotiation/compatibility layer between clients and daemon for backward/forward compatibility and feature gating.
- **Risks:** Historical typo preserved as API (`"soruce.http.uidgid"`); changing/removing IDs breaks compatibility. New proto features must add matching capability rows or negotiation gaps appear.
- **Study notes:** Comment policy is key: non-compatible changes require new cap; stable caps should not be disabled. Most entries are `Experimental`, `CapFileBase` is `Prerelease` with version hints.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/const.go`
- **Purpose:** Defines shared index types/sentinels and special LLB build constants.
- **Important symbols/config:** `InputIndex`, `OutputIndex`, `RootMount="/"`, sentinels `SkipOutput=-1`, `Empty=-1`, `LLBBuilder=-1`, and definition markers `LLBDefinitionInput`/`LLBDefaultDefinitionFile`.
- **Dependencies:** Used by higher-level build graph/file action logic and JSON adapters (`json.go` casts around input/output indices).
- **Integration role:** Provides semantic meaning for special numeric values so graph wiring and nested build behavior are consistent.
- **Risks:** Sentinel `-1` reused for multiple meanings; misuse can cause subtle graph routing bugs.
- **Study notes:** Distinguish “absent content” (`Empty`) vs “disabled output” (`SkipOutput`) vs “special builder input” (`LLBBuilder`) even though numerically equal.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/json.go`
- **Purpose:** Custom JSON marshaling/unmarshaling for protobuf oneof-heavy types (`Op`, `FileAction`, `UserOpt`) to produce stable ergonomic JSON.
- **Important symbols/config:** Shadow structs `jsonOp`, `jsonFileAction`, `jsonUserOpt`; oneof switch logic in both marshal/unmarshal paths; explicit field mappings for indices and actions.
- **Dependencies:** Uses `encoding/json`; tightly coupled to oneof variants defined in `ops.proto`/`ops.pb.go`.
- **Integration role:** Ensures JSON round-trip compatibility for APIs/debugging/export where default protobuf JSON may not match expected schema.
- **Risks:** Manual mapping must be updated whenever proto oneofs change (explicit comments warn this); currently `FileAction_Symlink` is present in proto but not handled here, creating potential JSON data-loss/parse mismatch for symlink actions.
- **Study notes:** Unmarshal uses first non-nil branch; multiple fields set in malformed JSON are resolved by branch order, not validation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/ops.go`
- **Purpose:** Small wrapper methods around protobuf/vtprotobuf serialization for core types.
- **Important symbols/config:** `Definition.IsNil()`, `Definition.Marshal/Unmarshal` via `MarshalVT`/`UnmarshalVT`, `Op.Marshal` using deterministic protobuf options, `Op.Unmarshal` via `UnmarshalVT`.
- **Dependencies:** `google.golang.org/protobuf/proto` and generated VT methods from codegen pipeline.
- **Integration role:** Centralizes serialization behavior and enforces deterministic `Op` bytes, important for digesting/caching DAG vertices.
- **Risks:** Mixed marshal backends (`proto.MarshalOptions` vs VT methods) require compatibility assumptions; any mismatch affects digest stability.
- **Study notes:** Deterministic encoding for `Op` is likely cache-key critical; review alongside code that computes op digests.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/ops.pb.go`
- **Purpose:** Generated Go implementation of `ops.proto`: enums, messages, getters, oneof wrappers, descriptors, and type metadata.
- **Important symbols/config:** Core graph model (`Op`, `Input`, `Definition`), execution model (`ExecOp`, `Meta`, `Mount*`, secret/ssh/cache options), source/build ops, file actions, metadata/source maps, merge/diff ops, plus enum sets (`NetMode`, `SecurityMode`, etc.).
- **Dependencies:** Protobuf runtime (`protoreflect`, `protoimpl`), Go `unsafe`/`sync` for descriptor compression/init; generated from `protoc-gen-go`.
- **Integration role:** Canonical wire-format layer used by solver/frontend/session components to exchange LLB DAGs and metadata.
- **Risks:** Generated file must not be edited manually; schema changes require regenerating plus syncing custom code (`json.go`, `caps.go`, attr constants). Large oneof/map surface increases compatibility burden.
- **Study notes:** Comments embedded from proto flag maintenance contracts (for example “changes must be represented in `json.go`” on `Op`, `FileAction`, `UserOpt`).

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/ops.proto`
- **Purpose:** Source-of-truth protobuf schema for BuildKit LLB DAG and associated execution/source/file metadata.
- **Important symbols/config:** `Op` oneof (`exec/source/file/build/merge/diff`), `Definition` with marshaled op bytes + per-op metadata, `SourceOp.attrs` map (keys from `attr.go`), rich mount/secret/ssh/cache config, file mutation action model, capability-relevant fields (`validExitCodes`, `progress_group`, etc.).
- **Dependencies:** `proto3`; `go_package` targets `github.com/moby/buildkit/solver/pb`; generated into `ops.pb.go` and VT serializers used in `ops.go`.
- **Integration role:** Compatibility contract across client and daemon boundaries; drives code generation and feature negotiation mapping.
- **Risks:** Field number/oneof changes are wire-compat sensitive; comments indicate experimental areas (`BuildOp`). Naming quirks (`Source Source = 3`) and legacy decisions can constrain future cleanup.
- **Study notes:** Treat this file as authoritative for semantics; verify any consumer assumptions against field comments before refactoring generated/custom serializers.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/pb/platform.go`
- **Purpose:** Conversion helpers between protobuf `pb.Platform` and OCI `ocispecs.Platform`.
- **Important symbols/config:** `(*Platform).Spec()`, `PlatformFromSpec`, slice converters `ToSpecPlatforms`/`PlatformsFromSpec`, defensive cloning of `OSFeatures`.
- **Dependencies:** Go `slices` package and `github.com/opencontainers/image-spec/specs-go/v1`.
- **Integration role:** Bridges solver protobuf types with OCI-platform-aware components (image resolution, multi-platform builds).
- **Risks:** Methods assume non-nil receiver in `Spec()`; caller must avoid nil pointer. Field parity depends on OCI spec evolution.
- **Study notes:** `OSFeatures` cloning avoids shared-slice mutation bugs across API boundaries.

