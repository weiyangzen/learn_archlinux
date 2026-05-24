# Research: sources/virtualization-containers/moby/internal/testutil/netnsutils/context_windows.go

Source group: `group-032775-f7fa455fe248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/internal/testutil/netnsutils/context_unix.go`
- **Purpose**: Provides Linux/FreeBSD test helpers to create, enter, share, and clean up per-test network namespace contexts with strict thread affinity.
- **Important symbols/config**
  - `OSContext`: Holds `origNS`, `newNS`, creator thread id (`tid`), call-site string, and `setNsHandles`.
  - `osContextLock`: Global mutex to serialize contexts when libnetwork `ns` handles are reset.
  - `WithSetNsHandles(bool)`: Option for `SetupTestOSContext*`; default `true`. `false` allows concurrent contexts but disables correctness for code relying on `ns` package global handles.
  - `SetupTestOSContext` / `SetupTestOSContextEx`: Enter new netns, bring up loopback, optionally reset `ns` handles.
  - `Cleanup`: Must run on same goroutine/thread as setup; restores namespace, unlocks thread, resets handles, releases lock.
  - `Set`/`Go`: Allow additional goroutines to join `OSContext`; teardown enforces same-goroutine call and panics on misuse.
- **Dependencies**
  - `github.com/vishvananda/netns` for namespace create/get/set/close.
  - `golang.org/x/sys/unix` for thread id (`Gettid`).
  - `github.com/moby/moby/v2/daemon/libnetwork/ns` for global namespace/netlink handles and link operations.
  - `github.com/pkg/errors`, `runtime`, `testing`, `sync`, `strconv`, `fmt`.
- **Integration role**
  - Core internal test utility for network-isolated integration tests.
  - Bridges Go goroutine model with OS-thread-bound namespace semantics.
  - Ensures loopback exists/up in fresh test netns, so networking tests behave predictably.
- **Risks**
  - Incorrect goroutine usage causes fatal/panic (strict thread affinity).
  - Global `ns.ResetHandles()` side effects can break parallel tests unless serialized or `WithSetNsHandles(false)` is used safely.
  - `netns.New()` non-atomic path is handled, but failure during transition is delicate and relies on robust restore path.
  - Forgetting cleanup can leave locked OS threads and stale namespace state in test process.
- **Study notes**
  - This file encodes the key invariant: “netns changes are thread-local, not goroutine-local.”
  - `Set` is lower-level and composable (`errgroup`, `WaitGroup`); `Go` is ergonomic wrapper with early setup error propagation via channel.

---

### FILE: `sources/virtualization-containers/moby/internal/testutil/netnsutils/context_windows.go`
- **Purpose**: Windows compatibility shim.
- **Important symbols/config**
  - `SetupTestOSContext(*testing.T) func()`: no-op returning empty teardown.
- **Dependencies**
  - Only `testing`.
- **Integration role**
  - Maintains cross-platform API compatibility so tests compile on Windows without Linux netns behavior.
- **Risks**
  - Tests that implicitly assume namespace isolation may pass on Windows without equivalent isolation semantics.
- **Study notes**
  - Minimal stub indicates namespace-context behavior is intentionally platform-specific.

---

### FILE: `sources/virtualization-containers/moby/internal/testutil/netnsutils/sanity_linux.go`
- **Purpose**: Best-effort Linux assertion that a socket belongs to the current thread’s network namespace.
- **Important symbols/config**
  - `AssertSocketSameNetNS(t, conn)`: Uses `syscall.Conn` + `SyscallConn.Control`.
  - `unix.SIOCGSKNS` ioctl fetches socket netns fd; compares with `netns.Get()` current namespace via `NsHandle.Equal`.
  - Graceful downgrade on `EPERM` (missing `CAP_NET_ADMIN`) and `ENOSYS` (kernel lacks support).
- **Dependencies**
  - `syscall`, `testing`, `errors`, `github.com/vishvananda/netns`, `golang.org/x/sys/unix`, `gotest.tools/v3/assert`.
- **Integration role**
  - Diagnostic/guardrail helper for tests verifying namespace correctness around socket operations.
- **Risks**
  - “Best-effort” by design: capability or kernel limitations can skip strict verification.
  - Runs in `Control` callback; failures there are immediate and test-fatal except the two expected downgrade cases.
- **Study notes**
  - Useful paired with `OSContext` tests to detect namespace leaks/mis-bound sockets.

---

### FILE: `sources/virtualization-containers/moby/internal/testutil/netnsutils/sanity_notlinux.go`
- **Purpose**: Non-Linux stub for socket-netns sanity assertion.
- **Important symbols/config**
  - Build tag `//go:build !linux`.
  - `AssertSocketSameNetNS(...)` is a no-op.
- **Dependencies**
  - `syscall`, `testing`.
- **Integration role**
  - Keeps shared test code portable while only enforcing socket/netns checks on Linux.
- **Risks**
  - No validation outside Linux can hide platform-specific namespace-related test assumptions.
- **Study notes**
  - Together with `sanity_linux.go`, this reflects explicit Linux-only observability for socket namespace identity.

