# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/internal/csi/capability/capability.go

Source group: `group-033790-c6a9b3292c5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/internal/csi/capability/capability.go`

**Purpose**
- Bridges SwarmKit volume assignment/access abstractions (`api.VolumeAssignment`, `api.VolumeAccessMode`) to CSI gRPC-compatible capability objects (`csi.VolumeCapability`).
- Provides lightweight request validation and capability construction used before CSI calls.

**Important symbols / configuration**
- `CheckArguments(req *api.VolumeAssignment) error`
  - Validates only:
    - `req.VolumeID` is non-empty
    - `req.AccessMode` is non-nil
  - Returns gRPC `InvalidArgument` errors via `status.Error`.
- `MakeCapability(am *api.VolumeAccessMode) *csi.VolumeCapability`
  - Maps SwarmKit `Scope` + `Sharing` to CSI access mode enum:
    - Single node: writer / reader-only variants
    - Multi node: reader-only / single-writer / multi-writer
  - Maps access type:
    - `am.GetBlock()` => `VolumeCapability_Block`
    - `am.GetMount()` => `VolumeCapability_Mount` (with `FsType`, `MountFlags`)

**Dependencies**
- CSI spec Go bindings: `github.com/container-storage-interface/spec/lib/go/csi`
- SwarmKit API types: `github.com/moby/swarmkit/v2/api`
- gRPC status/codes: `google.golang.org/grpc/status`, `google.golang.org/grpc/codes`

**Integration role**
- Acts as an adapter layer between SwarmKit scheduler/orchestration volume model and CSI driver-facing RPC payloads.
- Ensures CSI receives capability shape consistent with Swarm’s `VolumeAccessMode` model.

**Risks / edge cases**
- `CheckArguments` does not nil-check `req`; caller passing `nil` would panic.
- `MakeCapability` has no nil-check for `am`; potential panic if caller passes `nil`.
- Unsupported/unmatched `Scope`/`Sharing` combinations leave `mode` at enum zero value (implicit default), with no explicit error path.
- If both block and mount are present, mount assignment runs last and overwrites `AccessType` (implicit precedence, not documented).

**Study notes**
- Compare enum-zero meaning in CSI generated code (`UNKNOWN`/`UNSPECIFIED`) to assess runtime behavior when mapping falls through.
- Trace callers to confirm nil safety and whether invalid mode combinations are filtered earlier.
- Check SwarmKit API invariants for mutual exclusivity of block vs mount to validate overwrite behavior.

