# Research: sources/virtualization-containers/moby/integration/internal/testutils/networking/l3_segment_linux.go

Source group: `group-032729-1d7168c0ead5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration/internal/testutils/networking/firewall.go`

**Purpose**
- Test helper for firewall state control in integration tests.
- Provides controlled mutation of `FORWARD` chain policy (IPv4/IPv6) and firewalld reload synchronization.

**Important symbols / configuration**
- `rePolicy`: regex extracting policy from `iptables -L FORWARD` output (`policy <WORD>`).
- `SetFilterForwardPolicies(t, policy)`: sets `FORWARD` default policy via `iptables` and `ip6tables`, restores original policy with `t.Cleanup`.
- `FirewalldRunning()`: checks `firewall-cmd --state == running`.
- `FirewalldReload(t, d *daemon.Daemon)`: triggers `firewall-cmd --reload`, then polls daemon reload timestamp change via `d.FirewallReloadedAt`.

**Dependencies**
- External binaries: `iptables`, `ip6tables`, `firewall-cmd`.
- Moby internal: `internal/testutil/daemon` for reload timestamp.
- Test libs: `gotest.tools` (`assert`, `cmp`, `icmd`, `poll`).

**Integration role**
- Bridges host firewall state and daemon-observed firewall reconciliation.
- Lets tests enforce known forwarding defaults and wait for daemon to re-apply expected rules after firewalld changes.

**Risks / edge cases**
- Global/shared namespace side effect: `FORWARD` policy is singleton; parallel tests can interfere.
- Output parsing depends on `iptables -L` format and locale.
- Requires elevated privileges and firewall tools availability.
- Cleanup only runs for changed policy; failures in cleanup are logged, not fatal.

**Study notes**
- Any test using this should avoid parallel execution in same netns.
- `FirewalldReload` readiness is inferred from timestamp delta; correctness depends on `FirewallReloadedAt` implementation fidelity.


### FILE: `sources/virtualization-containers/moby/integration/internal/testutils/networking/l3_segment_linux.go`

**Purpose**
- Linux-only network test harness that simulates a switched L3 segment with per-host network namespaces and veth links.

**Important symbols / configuration**
- `CurrentNetns = ""`: sentinel meaning “run in current namespace”.
- `L3Segment`: owns `Hosts` map and `bridge` host.
- `NewL3Segment(t, nsName, addrs...)`: creates bridge namespace/host, bridge interface `br0`, assigns provided prefixes.
- `AddHost(t, hostname, nsName, ifname, addrs...)`: creates host namespace, veth pair to bridge, brings up links/loopback, enables IPv4/IPv6 forwarding sysctls, assigns addresses.
- `Host` methods:
- `Run` / `MustRun`: run commands in host namespace (via `ip netns exec` when needed).
- `Do`: execute Go function after thread-locked namespace switch (`vishvananda/netns`).
- `Destroy`: explicitly deletes host veth before netns deletion to avoid delayed peer cleanup and `EEXIST` races.
- Name-length guards: checks against `syscall.IFNAMSIZ` for host/veth interface naming constraints.

**Dependencies**
- External binaries: `ip`, `sysctl`.
- Go packages: `net/netip`, `vishvananda/netns`, `runtime`, `syscall`.
- Linux netns/veth/bridge kernel features.

**Integration role**
- Reusable foundation for integration tests requiring realistic multi-host, dual-stack routing/forwarding behavior around dockerd/networking paths.
- Encapsulates namespace lifecycle and command execution plumbing so tests can focus on network scenarios.

**Risks / edge cases**
- Heavy reliance on shell commands and host capabilities; failures are environment-sensitive.
- Namespace names are caller-provided; no built-in uniqueness/collision handling.
- `Destroy` assumes interface exists; partial setup failures can cascade.
- `Do` changes thread netns and restores with deferred `netns.Set(origNs)` without explicit error handling on restore.

**Study notes**
- Cleanup rationale is explicit and important: veth-first delete avoids flaky `EEXIST` in subsequent tests.
- Forwarding sysctls are enabled per host namespace, suggesting tests may depend on host-to-host forwarding behavior rather than pure L2 bridging only.

