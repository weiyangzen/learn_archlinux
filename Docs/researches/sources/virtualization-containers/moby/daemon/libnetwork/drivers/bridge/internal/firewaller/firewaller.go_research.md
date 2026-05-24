# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/firewaller/firewaller.go

Source group: `group-032527-02072e1c5a8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/firewaller/firewaller.go`

- **Purpose**: Defines the Linux bridge-firewall abstraction layer (interfaces + config types) used by libnetwork bridge code, independent of concrete firewall backend.
- **Important symbols/config**:
  - `IPVersion` with `IPv4`/`IPv6`.
  - `Config`: global firewaller toggles (`IPv4`, `IPv6`, `Hairpin`, `AllowDirectRouting`, `WSL2Mirrored`).
  - `NetworkConfig` + `NetworkConfigFam`: per-bridge and per-address-family settings (`ICC`, `Masquerade`, `TrustedHostInterfaces`, `AcceptFwMark`, `HostIP`, `Prefix`, `Routed`, `Unprotected`).
  - `Firewaller` and `Network` lifecycle API: `NewNetwork`, reapply/delete network rules, endpoint/port/link add/delete.
  - `FirewallCleaner`: migration hook to remove stale rules from previous firewaller implementations.
- **Dependencies**:
  - `context.Context` for cancellable operations.
  - `net/netip` for modern IP/prefix primitives.
  - `github.com/moby/moby/v2/daemon/libnetwork/types` for `PortBinding` and `TransportPort`.
- **Integration role**:
  - Acts as the contract between bridge driver state transitions and firewall rule management.
  - Supports resilience paths (`ReapplyNetworkLevelRules`) after external rule resets (e.g., firewalld reload).
  - Supports backend transitions via `FirewallCleaner`.
- **Risks / caveats**:
  - Comment typo: `Config.IPv6` says “IPv4 firewalling” (documentation drift risk).
  - `Network.DelLink` has no error return unlike most mutators; failure visibility is limited.
  - `FirewallCleaner` intentionally omits link cleanup; legacy-link leftovers are possible across backend migration.
  - `AcceptFwMark` is a raw string contract; format/validation responsibility is external.
- **Study notes**:
  - Lifecycle ordering is central: `NewNetwork` → add endpoints/ports/links → deletions.
  - Distinguish global family enablement (`Config`) from per-network family behavior (`Config4`/`Config6`).
  - `Routed`/`Unprotected` materially change security posture (NAT/filter expectations).

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/firewaller/stub.go`

- **Purpose**: Test-only in-memory `Firewaller` implementation for validating bridge-driver behavior without touching real firewall state.
- **Important symbols/config**:
  - `StubFirewaller` stores `Config` and a `Networks` map keyed by `IfName`.
  - `StubFirewallerNetwork` tracks `Endpoints`, `Ports`, `Links`.
  - Idempotence helpers: `PortExists`, `LinkExists`; matcher `matchLink`.
  - Cleanup gate: `DelNetworkLevelRules` errors if endpoints/ports/links still exist.
- **Dependencies**:
  - `slices` (`DeleteFunc`, `ContainsFunc`, `Clone`) for concise collection ops.
  - `netip` and libnetwork `types` for address/port representations.
- **Integration role**:
  - Lets tests cross-check that driver issues balanced add/remove calls and correct object lifecycles.
  - Encodes stricter invariants than some real firewaller backends to catch driver misuse.
- **Risks / caveats**:
  - No synchronization; unsafe for concurrent test access.
  - `AddPorts`/`AddLink` silently ignore duplicates (returns `nil`), which can mask repeated-call bugs.
  - `DelLink` has no error reporting, matching interface limitation.
  - `matchLink` compares port slices positionally; same set in different order is treated different.
  - `Deleted` field appears unused in this file (possible dead state marker).
- **Study notes**:
  - Defensive copying is explicit (`pb.Copy()`, `slices.Clone(ports)`) to avoid aliasing in tests.
  - Endpoint identity is composite `(IPv4, IPv6)` via comparable struct map key.
  - Behavior is intentionally driver-centric: stub tracks network objects internally even though production firewaller may not.

