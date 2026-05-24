# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/entitlements/security/security_linux.go

Source group: `group-033661-819a5452fb4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/entitlements/security/security_linux.go`

### Purpose
Linux-specific implementation of BuildKit’s insecure entitlement OCI spec mutation. It relaxes container isolation by granting broad capabilities, unmasking paths, loosening device cgroup rules, and adding host device nodes for advanced workloads (FUSE/KVM/loop/tun, etc.).

### Important Symbols / Configuration
- `WithInsecureSpec() oci.SpecOpts`
  - Core entrypoint; mutates `specs.Spec` in-place.
  - Appends all detected capabilities to all capability sets (`Bounding`, `Ambient`, `Effective`, `Inheritable`, `Permitted`).
  - Clears `ReadonlyPaths`, `MaskedPaths`, and AppArmor profile.
  - Sets device cgroup rules to allow all char/block device access (`rwm`).
  - Outside user namespaces, injects fixed device nodes (`/dev/kmsg`, `/dev/fuse`, `/dev/kvm`, `/dev/net/tun`, `/dev/loop-control`, etc.) and a range of `/dev/loopN`.
- `getFreeLoopID()`
  - Uses ioctl `_LOOP_CTL_GET_FREE` on `/dev/loop-control` to find next free loop index.
  - Used to decide loop device range to add (`0 .. loopID+7`).
- Capability caching:
  - `getCurrentCaps()` uses `sync.Once` and `cap.Current()` to cache process capabilities.
  - `getAllCaps(ctx)` returns available caps and logs warnings for capabilities not in `linux35Caps`.
- `linux35Caps`
  - Baseline capability allowlist reference (Linux 3.5 era), used only for warning/logging mismatch.

### Dependencies
- Container runtime/OCI:
  - `github.com/containerd/containerd/v2/pkg/oci`
  - `github.com/opencontainers/runtime-spec/specs-go`
  - `github.com/containerd/containerd/v2/pkg/cap`
- Host/runtime interaction:
  - `golang.org/x/sys/unix` for ioctl syscall
  - `os` for `/dev/loop-control` file access
  - `github.com/moby/sys/userns` for namespace detection
- Error/logging:
  - `github.com/pkg/errors`
  - `github.com/moby/buildkit/util/bklog`

### Integration Role
Used by BuildKit entitlement plumbing when insecure execution is enabled (e.g., privileged build behaviors). This file is a critical policy bridge: converts entitlement intent into low-level OCI runtime settings that materially expand sandbox power and host device reach.

### Risks
- Very broad privilege expansion: effectively weakens confinement and increases host attack surface.
- Capability behavior depends on launcher process caps; unavailable/dropped caps silently degrade behavior (warn logs only).
- Loop device enumeration heuristic (`loopID+7`) may over/under-provision versus workload needs.
- User namespace branch divergence: device injection skipped in userns, potentially causing environment-specific behavior differences.
- Hardcoded ioctl constant and direct syscall path are Linux-kernel-interface sensitive.

### Study Notes
- Compare with non-Linux or rootless variants to understand entitlement parity gaps.
- Trace callers of `WithInsecureSpec` to see when insecure mode is allowed/blocked by higher-level policy.
- Validate runtime effects against containerd/runc behavior for AppArmor clearing + device cgroup wildcarding.
- Review threat model docs around BuildKit entitlements to map this implementation to expected security boundaries.

