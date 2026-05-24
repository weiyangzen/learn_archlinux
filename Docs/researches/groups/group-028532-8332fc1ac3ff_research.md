## FILE: `sources/virtualization-containers/containerd/pkg/oom/v1/v1.go`

### Purpose
Linux-only OOM watcher implementation for cgroup v1 in containerd.  
It builds an `epoll`-based event loop that listens on per-cgroup OOM event FDs and publishes containerd `TaskOOM` events.

### Important symbols and configuration
- `New(publisher events.Publisher) (oom.Watcher, error)`
  - Creates epoll FD via `unix.EpollCreate1(unix.EPOLL_CLOEXEC)`.
  - Returns `*epoller` with internal fd→item map.
- `type epoller`
  - Fields:
    - `mu sync.Mutex`: protects `set`.
    - `fd int`: epoll instance FD.
    - `publisher events.Publisher`: event bus publisher.
    - `set map[uintptr]*item`: tracked OOM event FDs.
- `type item`
  - `id string`: container ID.
  - `cg cgroup1.Cgroup`: cgroup handle.
- `Run(ctx context.Context)`
  - Main wait loop using `unix.EpollWait`.
  - Wrapped in `sys.IgnoringEINTR` to tolerate interrupt signals.
  - On context cancel/deadline: closes epoll fd and exits.
  - Dispatches ready FDs to `process`.
- `Add(id string, cgx any) error`
  - Runtime type assertion to `cgroup1.Cgroup`.
  - Fetches OOM event fd (`cg.OOMEventFD()`), stores in map.
  - Registers fd with epoll for `EPOLLHUP|EPOLLIN|EPOLLERR`.
- `process(ctx, fd uintptr)`
  - Calls `flush(fd)` (reads 8 bytes) to clear eventfd state.
  - Looks up tracked item; if cgroup deleted, removes and closes fd.
  - Otherwise publishes `runtime.TaskOOMEventTopic` with `eventstypes.TaskOOM{ContainerID: ...}`.
- `Close() error`
  - Closes epoll fd only.

### Dependencies
- Kernel/syscall layer: `golang.org/x/sys/unix` (`epoll`, `read`, `close`).
- cgroups v1 API: `github.com/containerd/cgroups/v3/cgroup1`.
- containerd internals:
  - `events.Publisher`
  - `runtime.TaskOOMEventTopic`
  - `eventstypes.TaskOOM`
  - `oom.Watcher` interface
  - `sys.IgnoringEINTR`
  - `log` for error reporting.

### Integration role
Bridges low-level Linux cgroup OOM notifications into containerd’s event system so higher-level runtime/task components can react to OOM at container scope.

### Risks / edge cases
- `Add` type-asserts `any` to `cgroup1.Cgroup`; wrong caller type fails at runtime.
- `Close()` does not iterate/close all tracked event FDs; those are closed only when cgroup state becomes `Deleted` in `process`.
- `process` unlocks before using `item`; concurrent map mutation is guarded, but lifecycle assumptions rely on cgroup object validity.
- `flush` error is ignored in `process`; potential silent read failures.
- Epoll wait errors are logged and loop continues unless context cancellation; persistent syscall errors could spam logs.

### Study notes
- This file is explicitly cgroup v1 (`pkg/oom/v1` + `cgroup1` types); compare with any v2 implementation for behavior differences.
- OOM signal path: `cgroup OOM eventfd -> epoll -> process -> Publish(TaskOOM)`.
- `EPOLL_CLOEXEC` prevents fd leak across exec boundaries, important for daemon hygiene.
