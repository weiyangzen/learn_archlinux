# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/parent.go

Source group: `group-035462-b0e8accd3922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/parent.go`

**Purpose**
Implements the RootlessKit builtin **parent-side port driver** lifecycle: advertise capabilities, handshake with child, add/list/remove forwarded ports, and track active forwarders.

**Important symbols / configuration**
- `NewDriver(logWriter, stateDir)`:
  - Builds IPC paths: `stateDir/.bp.sock` and `stateDir/.bp-ready.pipe`.
  - Recreates FIFO with `0600` via `syscall.Mkfifo`.
  - Initializes in-memory state: `ports`, `stoppers`, `nextID`.
- `driver` struct:
  - Mutable state guarded by `mu`: `ports map[int]*port.Status`, `stoppers map[int]func(context.Context) error`, `nextID`.
- `Info()`:
  - Declares driver name `builtin` and supported protocols `tcp/tcp4/tcp6/udp/udp4/udp6`.
- `OpaqueForChild()`:
  - Exposes IPC coordinates through `opaque.SocketPath` and `opaque.ChildReadyPipePath`.
- `RunParentDriver(...)`:
  - Blocks on child-ready FIFO, then dials Unix socket and runs `msg.Initiate` handshake.
  - Signals `initComplete` after handshake, then waits for `quit`.
- `AddPort(...)`:
  - Validates spec with `portutil.ValidatePortSpec`.
  - Starts protocol-specific forwarder: `tcp.Run(...)` or `udp.Run(...)`.
  - Installs stopper callback + status with generated ID.
  - Enhances bind permission errors via `isEPERM` + `annotateEPERM`.
- `RemovePort(...)`:
  - Stops forwarder (default timeout 5s if caller has no deadline), removes maps entries.
- `annotateEPERM(...)`:
  - Reads `/proc/sys/net/ipv4/ip_unprivileged_port_start` and suggests sysctl/capability/port-range remediation.

**Dependencies**
- Internal RootlessKit packages: `api`, `port`, `msg`, `opaque`, `tcp`, `udp`, `portutil`.
- OS/network primitives: Unix socket dialing, FIFO (`Mkfifo`), `/proc` sysctl file read.
- Concurrency: mutex + stop channels per forwarding routine.

**Integration role**
This file is the parent-driver orchestrator between RootlessKit control plane and protocol-specific forwarding workers. It does not perform packet forwarding directly; it delegates to `parent/tcp` and `parent/udp`, while owning registration, identity (`ID`), and shutdown semantics.

**Risks / edge cases**
- `RemovePort` holds `mu` while calling potentially blocking `stop(ctx)`, which can serialize/stall other operations up to timeout.
- `AddPort` validates under lock, unlocks, then launches forwarder; concurrent adds can pass validation simultaneously (bind likely catches conflict later, but validation is not atomic with install).
- Timeout error in `routineStop` wraps outer `err` variable, which may be stale/nil and can produce confusing error context.
- EPERM annotation is IPv4-centric (`ip_unprivileged_port_start`) and TODO notes IPv6 gap.
- `RunParentDriver` readiness depends on FIFO EOF behavior; incorrect child-side pipe handling can block initialization.

**Study notes**
- Focus first on parent-child bootstrap sequence: FIFO readiness -> Unix socket dial -> `msg.Initiate`.
- Trace add/remove lifecycle with channel-based stop protocol (`routineStopCh`, `routineStoppedCh`).
- Compare with `parent/tcp` and `parent/udp` implementations to understand stopper completion guarantees and failure propagation.

