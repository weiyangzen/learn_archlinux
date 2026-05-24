# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/util/ip_calc.go

Source group: `group-027905-a61b4d1c43d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/util/filters.go`

- **Purpose**: Builds network filter predicate functions (`types.FilterFunc`) from user-supplied filter maps, for general listing and prune-specific selection.
- **Important symbols/config**:
  - `GenerateNetworkFilters(map[string][]string)` converts each filter key/value set into one predicate via `createFilterFuncs`.
  - `createFilterFuncs` supports:
    - `name`: regex/name matching via `util.StringMatchRegexSlice`
    - `driver` (`types.Driver`): exact membership via `slices.Contains`
    - `id`: partial/full ID match via `filters.FilterID`
    - fallback to prune filters (`label`, `label!`, `until`)
  - `GenerateNetworkPruneFilters` only allows prune filters by calling `createPruneFilterFuncs`.
  - `createPruneFilterFuncs`:
    - `label` / `label!` over `net.Labels`
    - `until` parsed once with `filters.ComputeUntilTimestamp`, then checks `net.Created.Before(until)`
    - unknown key -> `invalid filter` error.
- **Dependencies**:
  - `go.podman.io/common/libnetwork/types` (`Network`, `FilterFunc`, `Driver` constant)
  - `go.podman.io/common/pkg/filters` (ID/label/time helpers)
  - `go.podman.io/common/pkg/util` (regex slice matching)
  - stdlib `fmt`, `strings`, `slices`.
- **Integration role**: Core adapter between CLI/API-style filter maps and executable predicates used by network list/prune code paths.
- **Risks/edge cases**:
  - Map iteration order is non-deterministic; function ordering varies, but should be logically safe if combined as AND externally.
  - `driver` matching is case-sensitive (no normalization of values), unlike key normalization.
  - TODO indicates missing filters (`dns enabled`, `internal`) not yet implemented.
  - `until` parse failure aborts filter construction early.
- **Study notes**:
  - Useful pattern: parse expensive filter state once (e.g., timestamp) outside returned closure.
  - Verify caller semantics (AND/OR across predicates) when tracing behavior.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/util/ip.go`

- **Purpose**: Utility helpers for IP family checks, subnet boundary calculations, IP normalization, and local host IP discovery.
- **Important symbols/config**:
  - `IsIPv6` / `IsIPv4`: based on `To4()` behavior.
  - `LastIPInSubnet(*net.IPNet)`:
    - reparses CIDR from `addr.String()` for normalized network base.
    - returns exact IP for host-prefix (`ones == bits`), else bitwise OR with inverted mask.
  - `FirstIPInSubnet(*net.IPNet)`:
    - reparses CIDR and returns base for host-prefix.
    - otherwise increments last byte to get first usable-ish address.
  - `NormalizeIP(*net.IP)` converts IPv4-mapped/16-byte form to 4-byte form.
  - `GetLocalIP` delegates to `GetLocalIPExcluding(nil)`.
  - `GetLocalIPExcluding([]net.IP)` scans `InterfaceAddrs`, selects first global-unicast IPv4 not excluded; falls back to first matching IPv6; returns `""` on failure.
- **Dependencies**: stdlib `net` only.
- **Integration role**: Shared low-level IP logic for network setup/allocation and host address selection in container networking workflows.
- **Risks/edge cases**:
  - `FirstIPInSubnet` is arithmetic-only; does not explicitly skip reserved/broadcast rules for all cases.
  - Returning first global-unicast interface address can be non-deterministic across interface ordering.
  - Exclusion check uses `IP.Equal` correctly; cannot use direct slice membership.
  - Empty string on errors hides cause; caller must treat as “no usable local IP found.”
- **Study notes**:
  - Re-parse pattern avoids dirty `IPNet` inputs.
  - IPv6 fallback behavior matters in IPv6-only or dual-stack hosts.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/util/ip_calc.go`

- **Purpose**: CNI-derived IP arithmetic/comparison utilities using integer conversion.
- **Important symbols/config**:
  - `NextIP(ip)` / `PrevIP(ip)` increment/decrement by 1 using `big.Int`.
  - `Cmp(a, b)` returns standard ordering (-1/0/1).
  - `ipToInt` normalizes to IPv4 4-byte integer when possible, else IPv6 16-byte.
  - `intToIP` returns `net.IP(i.Bytes())`.
- **Dependencies**: stdlib `math/big`, `net`.
- **Integration role**: Primitive operations for IP range traversal, allocation stepping, and ordering checks in networking/IPAM code.
- **Risks/edge cases**:
  - `intToIP` drops fixed-width padding; resulting `net.IP` length may be shorter than 4/16 bytes, which can affect formatting/assumptions.
  - No explicit underflow/overflow guards (e.g., `PrevIP(0.0.0.0)`).
  - Family consistency is implicit; mixing IPv4/IPv6 in compare paths may produce unintended ordering semantics.
- **Study notes**:
  - This style is compact and general, but callers may need post-normalization (`To4`/`To16`) when strict byte length is required.
  - Copyright header indicates upstream lineage; behavior likely mirrors CNI expectations.

