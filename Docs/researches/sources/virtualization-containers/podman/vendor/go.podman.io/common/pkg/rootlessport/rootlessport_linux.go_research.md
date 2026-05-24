# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/rootlessport/rootlessport_linux.go

Source group: `group-035639-9942e07a2bce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/rootlessport/rootlessport_linux.go`

**Purpose**
- Defines Linux-only config surface for the `rootlessport` helper process used by Podman rootless networking/port-forwarding flow.
- Acts as a small shared contract: parent process writes JSON `Config` to stdin, then closes stdin to signal end of payload.

**Important symbols / configuration**
- `BinaryName = "rootlessport"`: canonical process name expected for the parent/launcher side.
- `type Config` fields:
  - `Mappings []types.PortMapping`: requested port forwarding rules.
  - `NetNSPath string`: target network namespace path.
  - `ExitFD int`, `ReadyFD int`: file descriptors for lifecycle signaling/coordination.
  - `TmpDir string`: temp runtime directory for helper state/artifacts.
  - `ChildIP string`: child/container-side IP used in forwarding logic.
  - `ContainerID string`: identity/correlation for logging/state.
  - `RootlessCNI bool`: feature-path toggle for rootless CNI behavior.

**Dependencies**
- Imports `go.podman.io/common/libnetwork/types` for `types.PortMapping`.
- No runtime logic in this file; it is a data model and constant definition.

**Integration role**
- Sits between Podman command layer (`podman/cmd/rootlessport`) and helper execution path.
- Stability of field names/types is important because config is serialized as JSON across process boundary.

**Risks / pitfalls**
- Cross-process schema drift: changing field names/types can break parent-child compatibility.
- FD misuse risk: invalid `ExitFD`/`ReadyFD` values can deadlock startup/shutdown signaling.
- Linux build tag (`//go:build linux`) means behavior/config may differ on non-Linux builds.
- JSON protocol relies on stdin close; failing to close can block child parser.

**Study notes**
- Next step for deeper understanding: inspect code that marshals this `Config` and child-side code that consumes it (especially FD handling and namespace setup).
- Trace `types.PortMapping` definition to understand mapping semantics (host/container port ranges, protocol handling).

