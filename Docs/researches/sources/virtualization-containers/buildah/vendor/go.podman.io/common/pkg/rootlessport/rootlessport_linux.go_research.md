# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/rootlessport/rootlessport_linux.go

Source group: `group-027927-960b222ac20b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/rootlessport/rootlessport_linux.go`

### Purpose
Linux-only definition of the rootless port-forwarding process contract.  
This file provides the config schema (`Config`) and a process identity constant (`BinaryName`) used by the rootlessport parent/child workflow.

### Important Symbols / Configuration
- `BinaryName = "rootlessport"`
  - Canonical binary name for the parent process.
- `type Config struct`
  - Transported over `stdin` as JSON (explicitly documented).
  - Fields:
    - `Mappings []types.PortMapping`: requested port mapping rules.
    - `NetNSPath string`: target network namespace path.
    - `ExitFD int`: FD used for exit/lifecycle signaling.
    - `ReadyFD int`: FD used to signal readiness.
    - `TmpDir string`: temp working directory.
    - `ChildIP string`: child/container-side IP.
    - `ContainerID string`: container identity context.
    - `RootlessCNI bool`: mode flag for rootless CNI behavior.

### Dependencies
- Imports `go.podman.io/common/libnetwork/types` for `types.PortMapping`.
- Build constrained with `//go:build linux`; no non-Linux applicability in this file.

### Integration Role
- Acts as a shared ABI-like data contract between caller and `rootlessport` process.
- Requires strict JSON field compatibility across producer/consumer.
- FD fields imply close coordination with process management and IPC setup elsewhere.

### Risks
- Schema drift risk: changing field names/types can break JSON compatibility.
- FD misuse risk: invalid or leaked `ExitFD`/`ReadyFD` can cause hangs or missed readiness/exit signaling.
- `stdin` protocol fragility: caller must write JSON and close `stdin`; failure can block startup.
- Linux-only build tag can hide portability issues if referenced from cross-platform code paths.

### Study Notes
- Track where `Config` is marshaled/unmarshaled and where `stdin` close is enforced.
- Verify lifecycle around `ReadyFD`/`ExitFD` (who opens/closes, expected signal semantics).
- Follow `types.PortMapping` definition to understand mapping granularity and edge cases.
- Audit how `RootlessCNI` toggles behavior in downstream logic.

