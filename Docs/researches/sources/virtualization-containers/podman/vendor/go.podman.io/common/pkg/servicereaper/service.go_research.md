# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/servicereaper/service.go

Source group: `group-035646-ff96c6cf383a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/servicereaper/service.go`

### Purpose
Implements a lightweight background child-process reaper (Linux/FreeBSD only) that listens for `SIGCHLD` and non-blockingly `wait4`s tracked PIDs to prevent zombie processes.

### Important Symbols / Configuration
- `type service`:
  - `pidMap map[int]bool`: set of tracked child PIDs.
  - `mutex *sync.Mutex`: guards `pidMap`.
- Package-global singleton `s`: shared state for all callers.
- `AddPID(pid int)`: registers a PID for reaping.
- `Start()`: installs `signal.Notify(..., SIGCHLD)` and launches `reaper` goroutine.
- `reaper(sigc chan os.Signal)`:
  - waits on signal channel indefinitely.
  - iterates tracked PIDs and calls `syscall.Wait4(pid, &status, syscall.WNOHANG, nil)`.
  - removes PID on:
    - `ECHILD` (or any non-nil error),
    - successful exit/signal status.
  - keeps PID when `waitpid == 0` (still running).

### Dependencies
- Stdlib: `os`, `os/signal`, `sync`, `syscall`.
- External: `github.com/sirupsen/logrus` for warning logs.
- Build tags: `//go:build linux || freebsd` constrain platform support.

### Integration Role
Acts as shared process-lifecycle housekeeping for services/components that spawn child processes and need centralized cleanup logic. Callers are expected to:
1. call `Start()` once,
2. call `AddPID(pid)` for spawned children they want reaped.

### Risks / Edge Cases
- `Start()` is not idempotent-safe: repeated calls create multiple goroutines and `signal.Notify` registrations.
- Global singleton state means package-wide coupling and potential test interference.
- Mutex is held while iterating all PIDs and performing `Wait4`; large PID sets could increase lock contention.
- PIDs are removed on any non-`nil` error (except only logging filter for `ECHILD`), which may drop tracking after transient failures.
- No shutdown/unregister path for signal notification/goroutine lifecycle.

### Study Notes
- This is a targeted reaper, not a generic `wait` loop over any child.
- Uses `WNOHANG`, so reaper never blocks per PID.
- `ECHILD` handling implies expected races where process is already reaped elsewhere.

