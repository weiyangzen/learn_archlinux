# Research: sources/virtualization-containers/podman/pkg/machine/ports/ports_windows.go

Source group: `group-034749-ec4fe50c51f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/pkg/machine/ports/ports.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/machine/ports/ports.go)

- **Purpose**
  - Provides user-scoped machine port reservation/release to avoid cross-machine collisions and race windows during startup.
  - Persists reserved ports in a global data file and serializes access with a lock file.

- **Important symbols / configuration**
  - `AllocateMachinePort()`: lock -> load allocation set -> probe random local port with temporary listener hold -> persist reservation.
  - `ReleaseMachinePort(port int)`: lock -> delete from allocation set -> persist.
  - `IsLocalPortAvailable(port int)`: local bind test on `127.0.0.1:<port>` using OS-specific `ListenConfig`.
  - `getRandomPortHold()`: binds `127.0.0.1:0`, returns listener + chosen port.
  - `portAllocFileName` = `port-alloc.dat`, `portLockFileName` = `port-alloc.lck`.
  - `maxRetries = 10000` for random-port conflict retries.

- **Dependencies**
  - `env.GetGlobalDataDir()` for shared machine state location.
  - `lockfile.GetLockFile` for process coordination.
  - `ioutils.NewAtomicFileWriterWithOpts(... ExplicitCommit: true)` for durable atomic writes.
  - `logrus` for corruption warning logging.
  - `net`, `syscall` behavior indirectly via `getPortCheckListenConfig()`.

- **Integration role**
  - This package is a coordination primitive for Podman machine networking setup; callers can reserve before service bind and release on teardown.
  - Complements dynamic reassignment by removing startup races between concurrently managed machines.

- **Risks / edge cases**
  - **Potential panic bug**: `loadPortAllocations()` does `defer file.Close()` even when `os.OpenFile` returns `os.ErrNotExist` (`file == nil`), which can panic on return.
  - Corrupt `port-alloc.dat` is tolerated (warn + empty set), which favors availability but may allow temporary duplicate reservations with stale real-world listeners.
  - `IsLocalPortAvailable` is a point-in-time check; availability can change immediately after return (expected, mitigated by reservation flow).
  - Retry loop is bounded but could fail under heavy contention/exhaustion.

- **Study notes**
  - Design intentionally keeps probe listeners open during selection to avoid duplicate ephemeral picks in one allocation call.
  - Allocation persistence format is JSON `[]int`; read path is resilient, write path is atomic.

---

### [sources/virtualization-containers/podman/pkg/machine/ports/ports_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/machine/ports/ports_unix.go)

- **Purpose**
  - Unix-family implementation of `getPortCheckListenConfig()` used by `IsLocalPortAvailable`.

- **Important symbols / configuration**
  - `net.ListenConfig.Control` sets `SO_LINGER` to `{Onoff:1, Linger:0}` on the probe socket fd (cast to `int`).

- **Dependencies**
  - `syscall.RawConn` + `syscall.SetsockoptLinger`.
  - Build tag: `darwin || dragonfly || freebsd || linux || netbsd || openbsd`.

- **Integration role**
  - Ensures short-lived probe listener does not linger in a state that blocks immediate rebind by the real consumer process.

- **Risks / edge cases**
  - Low-level socket option calls can fail; errors propagate through `Listen`, making availability check conservative (`false`).

- **Study notes**
  - This is a platform-tuning layer, not allocation logic; core behavior is shared in `ports.go`.

---

### [sources/virtualization-containers/podman/pkg/machine/ports/ports_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/machine/ports/ports_windows.go)

- **Purpose**
  - Windows-specific implementation of `getPortCheckListenConfig()`.

- **Important symbols / configuration**
  - Same linger behavior as Unix (`SO_LINGER` on, timeout 0), but fd cast is `syscall.Handle(fd)`.

- **Dependencies**
  - `syscall.SetsockoptLinger` Windows signature differences require separate file.

- **Integration role**
  - Maintains cross-platform parity for probe socket teardown semantics used in local port availability checks.

- **Risks / edge cases**
  - Same conservative failure mode: socket option/control failure can mark port as unavailable.
  - Duplication between Unix/Windows files can drift if behavior changes in one side only.

- **Study notes**
  - Duplication is deliberate due to syscall type differences; comments document this rationale.

