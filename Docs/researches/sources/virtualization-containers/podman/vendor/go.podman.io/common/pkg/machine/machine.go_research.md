# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/machine/machine.go

Source group: `group-035630-bd3f1f8fb1d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/machine/machine.go`

### Purpose
Provides a small runtime detector for “running inside a Podman machine” and the machine backend type by reading marker files from `/etc`. It centralizes marker parsing and exposes package-level helpers.

### Important symbols / configuration
- `type Marker { Enabled bool; Type string }`
  - `Enabled`: whether marker file was found/read.
  - `Type`: backend string content (trimmed), e.g. `wsl`, `qemu`, `applehv`, `hyperv`.
- Constants:
  - `markerFile = "/etc/podman-machine"` (new path since Podman 6.0)
  - `markerFileOld = "/etc/containers/podman-machine"` (fallback legacy path)
  - Backend labels: `Wsl`, `Qemu`, `AppleHV`, `HyperV`
- `readMarkerOnce = sync.OnceValue(...)`
  - Caches marker detection once per process.
- Core functions:
  - `loadMachineMarker(file, fallbackFile)` reads new path first, then old path only when new path is missing.
  - `GetMachineMarker()` returns cached `*Marker`.
  - Helpers: `IsPodmanMachine()`, `HostType()`, `IsGvProxyBased()` (true for podman-machine except WSL).

### Dependencies
- Standard library only: `os` (file read), `io/fs` + `errors.Is` (`ErrNotExist` handling), `strings.TrimSpace`, `sync.OnceValue`.

### Integration role
This file is a low-level environment probe used by higher-level machine/network logic to branch behavior by host backend, especially gvproxy-related behavior via `IsGvProxyBased()`.

### Risks / edge cases
- Result is process-cached; runtime file changes are ignored after first access.
- Only missing-file error triggers fallback path; permission/I/O errors on new path skip fallback and return disabled marker.
- `Type` is unvalidated free text from file content; unknown values propagate.
- `IsGvProxyBased()` encodes a specific policy (`!= wsl`) that may become stale if new non-gvproxy backends appear.

### Study notes
- `sync.OnceValue` is key: zero-arg accessor with lazy, thread-safe one-time init.
- Behavior intentionally favors compatibility across Podman 6.0 marker path migration.
- `Marker` methods and package-level wrappers provide both testable instance API and convenient global API.

