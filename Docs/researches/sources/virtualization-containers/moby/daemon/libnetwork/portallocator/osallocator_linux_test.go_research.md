# Research: sources/virtualization-containers/moby/daemon/libnetwork/portallocator/osallocator_linux_test.go

Source group: `group-032593-ab8577c9e19e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/osallocator_linux.go`
- **Purpose:** Linux host-port allocator that combines logical reservation (`PortAllocator`) with real OS socket bind/listen to guarantee the selected port is actually available.
- **Important symbols/config:** `OSAllocator`, `RequestPortsInRange`, `attemptAllocation`, `ReleasePorts`, `maxAllocateAttempts=10`, `DetachSocketFilter`, `setSocketFilter` (cBPF drop-all).
- **Dependencies:** `types.Protocol` (TCP/UDP/SCTP), `sctp` package, `golang.org/x/sys/unix`, `golang.org/x/net/bpf`, and internal `PortAllocator`.
- **Integration role:** Used during publish/forward setup to pre-bind ports before DNAT/userland-proxy is fully ready; sockets are returned to caller, who must detach filter and close sockets later.
- **Risks:**  
  - Caller contract is strict: forgetting `DetachSocketFilter` causes traffic blackhole.  
  - Retry loop can still fail under heavy contention/races with external processes.  
  - Uses low-level syscalls and protocol-specific socket options; portability/behavior tied to Linux kernel semantics.
- **Study notes:** The key design is two-phase safety: reserve in-memory, then bind in kernel, with temporary packet-drop BPF to avoid early accepts.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/osallocator_linux_test.go`
- **Purpose:** Integration-style tests for Linux OS allocator behavior across TCP/UDP/SCTP.
- **Important symbols/config:** `TestAllocateExactPort*`, `TestAllocateRangePortInUse`, `TestSocketBacklogEqualsSomaxconn`, `TestPacketsAreDroppedUntilDetachSocketFilter`.
- **Dependencies:** real network stack, `/proc/sys/net/core/somaxconn`, `ss` command, raw syscalls (`Accept`, `Read`), `sctp` listener support.
- **Integration role:** Validates allocator semantics against actual kernel behavior (bind conflicts, backlog sizing, socket filter gating).
- **Risks:**  
  - Environment-sensitive/flaky potential (requires SCTP support, `ss` availability, timing around goroutines/sleeps).  
  - Assertions assume specific error text and output format from `ss`.
- **Study notes:** These tests document the intended operational contract better than comments alone, especially the filter-detach sequencing.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/osallocator_windows.go`
- **Purpose:** Windows OS allocator that reserves ports by creating/listening on sockets and tracking them in-memory.
- **Important symbols/config:** `OSAllocator` (with `osListeners` map + mutex), `AllocateHostPort`, `Deallocate`, `ErrPortMappedForIP`, `ErrPortNotMapped`.
- **Dependencies:** internal `PortAllocator`, Go `net` listeners, `sctp` listener, containerd logger.
- **Integration role:** Maintains active dummy listeners per `(proto, addr:port)` to keep OS-level reservation alive while mappings exist.
- **Risks:**  
  - Listener-close errors are logged and ignored (legacy-compatible), so deallocation can partially fail silently.  
  - In-memory listener map is single-process state; external binders can still race before bind.
- **Study notes:** Windows path differs structurally from Linux: no BPF filter choreography, simpler listener lifecycle map.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator.go`
- **Purpose:** Core cross-platform logical port allocation database (singleton) keyed by IP/protocol/range.
- **Important symbols/config:** `PortAllocator`, `RequestPort*`, `RequestPortsInRange`, `ReleasePort`, `ReleaseAll`, `errAllPortsAllocated`, `errUnknownProtocol`, `alreadyAllocatedErr`; per-range cursor via `portRange.last`.
- **Dependencies:** `net/netip`, mutex synchronization, platform-specific `getDynamicPortRange()`.
- **Integration role:** First-stage reservation used by OS allocators; enforces consistency across specific IPs and wildcard addresses (`0.0.0.0` / `::`) and across multi-IP allocation requests.
- **Risks:**  
  - Singleton (`Get`) introduces global shared state; tests/components must manage resets carefully.  
  - Purely logical reservation can diverge from OS truth until OS bind step confirms.  
  - Nil-IP fallback to default IP is maintained behavior but marked with FIXME.
- **Study notes:** The wildcard/specific-address conflict handling is central; multi-IP allocation atomically checks all relevant maps before marking.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator_freebsd.go`
- **Purpose:** FreeBSD dynamic ephemeral range discovery via `sysctl`.
- **Important symbols/config:** `getDynamicPortRange`, sysctls `net.inet.ip.portrange.hifirst` and `net.ip.portrange.hilast`.
- **Dependencies:** `/sbin/sysctl` command execution and output parsing with `fmt.Sscanf`.
- **Integration role:** Supplies platform-specific default allocation range for `newInstance()`.
- **Risks:**  
  - Parsing assumes command output contains a raw integer; format changes break detection and force fallback upstream.
- **Study notes:** Error wrapping is explicit and useful for diagnosing host misconfiguration.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator_linux.go`
- **Purpose:** Linux dynamic ephemeral range discovery.
- **Important symbols/config:** `getDynamicPortRange`, reads `/proc/sys/net/ipv4/ip_local_port_range`, parses `start\tend`.
- **Dependencies:** procfs availability and expected format.
- **Integration role:** Feeds runtime port range to core allocator initialization.
- **Risks:** Non-standard procfs formatting/read failures trigger fallback defaults.
- **Study notes:** Lightweight and direct; fallback behavior is implemented in caller (`dynamicPortRange`).

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator_test.go`
- **Purpose:** Unit/benchmark coverage for logical allocator semantics.
- **Important symbols/config:** tests for specific vs ephemeral allocation, range validation, release/reuse, unknown protocol, exhaustion (`errAllPortsAllocated`), multi-IP behavior, wildcard/specific interaction; `BenchmarkAllocatePorts`.
- **Dependencies:** internal allocator only (no kernel bind), `gotest.tools`.
- **Integration role:** Guards invariants the OS allocators rely on before doing real socket operations.
- **Risks:** Does not validate OS-level races/binds (covered separately by `osallocator_*` tests).
- **Study notes:** `TestRequestPortForMultipleIPs` and `TestMixUnspecAndSpecificAddrs` are key to understanding cross-address conflict rules.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator_unix.go`
- **Purpose:** Unix default port-range constants when dynamic lookup is unavailable.
- **Important symbols/config:** `defaultPortRangeStart=49153`, `defaultPortRangeEnd=65535`.
- **Dependencies:** build tag `!windows`.
- **Integration role:** Fallback bounds used by `dynamicPortRange()` on Unix platforms.
- **Risks:** Defaults may differ from host tuning; allocator may not mirror kernel ephemeral range if lookup fails.
- **Study notes:** Comment ties upper bound to Linux conventional setting.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/portallocator_windows.go`
- **Purpose:** Windows defaults and stub dynamic-range provider.
- **Important symbols/config:** defaults `60000-65000`; `getDynamicPortRange()` returns defaults unconditionally.
- **Dependencies:** none beyond core package.
- **Integration role:** Gives deterministic allocator range on Windows.
- **Risks:** Ignores actual host ephemeral range tuning.
- **Study notes:** Simpler than Unix path; no runtime probe.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/sctp_linux_386.go`
- **Purpose:** 32-bit Linux SCTP `setsockopt` path using legacy `socketcall`.
- **Important symbols/config:** `setSCTPInitMsg`, `sysSetsockopt=14`, `SYS_SOCKETCALL`, unsafe pointer to `sctp.InitMsg`.
- **Dependencies:** architecture-specific syscall ABI, `ishidawataru/sctp`.
- **Integration role:** Enables SCTP init-message configuration in Linux allocator (`bindSCTP`) on 386.
- **Risks:** Unsafe/syscall ABI fragility; tightly coupled to kernel/userspace calling convention.
- **Study notes:** Separate file avoids ABI mismatch with non-386 syscall path.

### `sources/virtualization-containers/moby/daemon/libnetwork/portallocator/sctp_linux_others.go`
- **Purpose:** Non-386 Linux SCTP `setsockopt` implementation.
- **Important symbols/config:** `setSCTPInitMsg` via `SYS_SETSOCKOPT` and unsafe pointer to `sctp.InitMsg`.
- **Dependencies:** Linux syscall interface and `sctp` constants.
- **Integration role:** Same functional role as 386 variant, selected by build tags.
- **Risks:** Unsafe pointer/syscall error-surface; must match kernel SCTP option layout.
- **Study notes:** Architecture split is minimal but critical for compatibility.

