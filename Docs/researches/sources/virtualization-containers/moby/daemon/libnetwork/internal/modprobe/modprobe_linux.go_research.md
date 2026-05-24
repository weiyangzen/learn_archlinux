# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/modprobe/modprobe_linux.go

Source group: `group-032556-c42ab8a2c3a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/modprobe/modprobe_linux.go`

### Purpose
Linux-only helper for loading required kernel modules in libnetwork, with a fallback strategy designed to work even in constrained environments (notably Docker-in-Docker).

### Important Symbols / Configuration
- `LoadModules(ctx, isLoaded, modNames...) error`
  - Main orchestration entrypoint.
  - Uses `isLoaded()` as authoritative readiness check before and after load attempts.
  - Strategy order:
    1. `ioctlLoader` attempt
    2. if still not loaded, `modprobeLoader` attempt
  - Returns the final `isLoaded()` error if unsuccessful.
- `loader` interface
  - `name() string`
  - `load(modName string) error`
  - Encapsulates loading mechanism, enabling multi-strategy retries.
- `tryLoad(...)`
  - Executes one loader against all module names.
  - Aggregates per-module load errors via `errors.Join`.
  - Success/failure decided only by `isLoaded()`, not raw loader errors.
- `ioctlLoader`
  - Opens AF_INET/SOCK_DGRAM socket.
  - Calls `unix.NewIfreq(modName)` then `unix.IoctlIfreq(..., SIOCGIFINDEX, ...)`.
  - Intentionally ignores ioctl return error because load side effect may still happen.
- `modprobeLoader`
  - Runs `modprobe -va <modName>` via `exec.Command`.
  - Includes trimmed command output in wrapped error.

### Dependencies
- Standard library: `context`, `errors`, `fmt`, `os/exec`, `strings`.
- External:
  - `github.com/containerd/log` for structured debug logging.
  - `golang.org/x/sys/unix` for socket/ioctl operations.

### Integration Role
- Acts as internal infrastructure for network module readiness in Moby/libnetwork.
- Delegates correctness to caller-provided `isLoaded` probe, making it reusable across different module sets/check policies.
- Logging captures loader used, module list, joined load errors, and check result for diagnostics.

### Risks / Edge Cases
- `isLoaded` semantics are critical; incorrect probe can cause false success/failure.
- `ioctlLoader` may silently do nothing in restricted privilege contexts; detection depends entirely on post-check.
- `modprobe` binary/path availability is assumed for fallback.
- Load errors are debug-logged but not directly returned if `isLoaded` passes, which may hide partial failures unless logs are inspected.

### Study Notes
- This file prioritizes “state verification” (`isLoaded`) over syscall/command return values, a deliberate reliability pattern.
- The two-step loader order reflects containerized reality: kernel-trigger side effects first, userspace tooling second.
- Linux-kernel link comments in `ioctlLoader` document rationale for the ioctl-trigger behavior and are key to understanding why ioctl errors are ignored.

