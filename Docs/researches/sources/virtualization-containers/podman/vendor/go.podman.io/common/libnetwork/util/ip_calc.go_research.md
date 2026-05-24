# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/ip_calc.go

Source group: `group-035611-3efd27c2b6d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/filters.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/filters.go)
- **Purpose:** Builds `types.FilterFunc` predicates from API-style filter maps for network listing and pruning.
- **Important symbols/configuration:**  
  - `GenerateNetworkFilters`: converts `map[string][]string` into predicate list for general network filtering.  
  - `createFilterFuncs`: supports `name`, `driver`, `id`; otherwise delegates to prune filters.  
  - `GenerateNetworkPruneFilters`: strict prune filter builder.  
  - `createPruneFilterFuncs`: supports `label`, `label!`, `until`; rejects unknown keys.
- **Dependencies:** `types.Network`/`types.FilterFunc`, `filters.FilterID`, `filters.MatchLabelFilters`, `filters.MatchNegatedLabelFilters`, `filters.ComputeUntilTimestamp`, `util.StringMatchRegexSlice`, `slices.Contains`.
- **Integration role:** This is a translation layer from user filter syntax to executable predicates; actual predicate combination/order semantics are handled by callers.
- **Risks:**  
  - Map iteration order is non-deterministic; predicate order may vary (usually fine if caller treats all predicates as commutative).  
  - `driver` match is exact and case-sensitive on values.  
  - `name` allows regex via helper, so invalid/expensive patterns can affect behavior/perf.  
  - TODO indicates missing filter support (`dns enabled`, `internal`).
- **Study notes:** Filter key handling is case-insensitive (`strings.ToLower(key)`), but value matching rules differ by field (`regex`, exact match, ID-prefix helper, time cutoff).

### [sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/ip.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/ip.go)
- **Purpose:** Utility helpers for IP family checks, subnet boundary derivation, normalization, and local-host address discovery.
- **Important symbols/configuration:**  
  - `IsIPv6` / `IsIPv4`: family checks using `To4()`.  
  - `LastIPInSubnet`: returns highest address in CIDR (all host bits set).  
  - `FirstIPInSubnet`: returns first host-style address by incrementing network base (`+1`) unless host-only mask.  
  - `NormalizeIP`: canonicalizes IPv4 to 4-byte representation.  
  - `GetLocalIP` / `GetLocalIPExcluding`: scans interface addresses, prefers first global-unicast IPv4, falls back to IPv6.
- **Dependencies:** Go `net` package (`IP`, `IPNet`, `ParseCIDR`, `InterfaceAddrs`, `IsGlobalUnicast`).
- **Integration role:** Shared address math and host IP selection used by network setup/allocation code to avoid duplicate logic.
- **Risks:**  
  - `FirstIPInSubnet`/`LastIPInSubnet` do not enforce “usable host” policies (e.g., broadcast/network reservations are caller concerns).  
  - `FirstIPInSubnet` increments last byte directly; caller must ensure semantic fit for IPv6 and edge subnets.  
  - `GetLocalIPExcluding` selection depends on interface enumeration order, so chosen address may vary across hosts.
- **Study notes:** Re-parsing `addr.String()` via `ParseCIDR` intentionally cleans any non-canonical `IPNet` before math.

### [sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/ip_calc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/util/ip_calc.go)
- **Purpose:** Minimal arithmetic/comparison primitives over IP addresses using big integers.
- **Important symbols/configuration:**  
  - `NextIP` / `PrevIP`: increment/decrement by 1.  
  - `Cmp`: ordering comparator (`-1/0/1`).  
  - `ipToInt`: IPv4 mapped from `To4()` bytes; otherwise `To16()`.  
  - `intToIP`: converts integer bytes back to `net.IP`.
- **Dependencies:** `math/big`, `net`.
- **Integration role:** Low-level primitive layer used by subnet iteration/range logic elsewhere in networking components.
- **Risks:**  
  - No overflow/underflow guards; boundary operations can produce surprising results.  
  - `intToIP` returns variable-length byte slices, so family/width normalization is not preserved automatically.  
  - Cross-family comparisons are numeric, not semantic by address family.
- **Study notes:** This file is CNI-derived; correctness expectations are “numeric IP math,” so callers should normalize width/family and enforce bounds/policies explicitly.

