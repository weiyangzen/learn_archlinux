# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipamutils/utils.go

Source group: `group-032582-77e2f95863a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/ipamutils/utils.go`

### Purpose
Defines small IPAM utility primitives and Docker/libnetwork default address-pool presets for local and global scopes. It centralizes default CIDR blocks and exposes safe accessor helpers.

### Important symbols / configuration
- `localScopeDefaultNetworks`: default private pools for local-scope allocation:
  - `172.17.0.0/16`, `172.18.0.0/16`, `172.19.0.0/16`
  - `172.20.0.0/14`, `172.24.0.0/14`, `172.28.0.0/14`
  - `192.168.0.0/16` split with size `/20`
- `globalScopeDefaultNetworks`: default global-scope pool:
  - `10.0.0.0/8` split with size `/24`
- `NetworkToSplit`:
  - `Base netip.Prefix`: parent CIDR
  - `Size int`: child subnet mask length after splitting
- Methods:
  - `FirstPrefix()`: returns first derived child prefix (`Base` address with `Size`)
  - `Overlaps(p netip.Prefix)`: overlap test against `Base`
- Accessors:
  - `GetGlobalScopeDefaultNetworks()`
  - `GetLocalScopeDefaultNetworks()`
  Both return cloned slices (not the original slice header).

### Dependencies
- `net/netip`: typed IP/prefix parsing and overlap logic.
- `slices`: `Clone` for defensive copy of top-level slice.

### Integration role
This file is a foundational config/helper unit for libnetwork IPAM initialization and validation paths. Other components can read canonical default pools and perform basic overlap/first-subnet operations without duplicating CIDR logic.

### Risks / edge cases
- `netip.MustParsePrefix(...)` panics on invalid constants; safe here only if literals remain valid.
- `slices.Clone` is shallow for `[]*NetworkToSplit`: callers receive a new slice but shared element pointers; mutating pointed structs can alter global defaults.
- No validation that `Size` is sensible relative to `Base` prefix length; misuse elsewhere could create invalid/ambiguous subnet behavior.
- `FirstPrefix()` uses `Base.Addr()` directly; relies on `Base` being canonical for expected first child semantics.

### Study notes
- Distinguish scope defaults: local uses 172.16/12 + 192.168/16 ranges; global uses 10/8.
- `NetworkToSplit` encodes “pool + target subnet mask,” not precomputed subnet list.
- If researching allocator behavior next, follow call sites of `Get*DefaultNetworks()` and mutations of returned `*NetworkToSplit` entries.

