# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipams/drivers.go

Source group: `group-032576-ae0c392781fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/ipams/drivers.go`

### Purpose
Central bootstrap for built-in IPAM driver registration in libnetwork. It wires up built-in IPAM providers in a fixed sequence and returns on first failure.

### Important Symbols / Configuration
- `func Register(r ipamapi.Registerer, pg plugingetter.PluginGetter, lAddrPools, gAddrPools []*ipamutils.NetworkToSplit) error`
- Inputs:
  - `r`: shared IPAM registry (`ipamapi.Registerer`) where drivers are installed.
  - `pg`: plugin getter passed only to remote IPAM registration; comment notes it may be `nil` for Windows non-managed plugin scenarios.
  - `lAddrPools`, `gAddrPools`: local/global default address pool splits, forwarded only to `defaultipam.Register`.
- Registration order:
  1. `defaultipam`
  2. `windowsipam`
  3. `null`
  4. `remoteIpam`

### Dependencies
- Internal packages:
  - `ipamapi`
  - `defaultipam`
  - `null`
  - `remote` (aliased as `remoteIpam`)
  - `windowsipam`
  - `ipamutils`
- External-in-repo utility:
  - `plugingetter`

### Integration Role
Acts as the top-level composition point for IPAM drivers during daemon/libnetwork init. Other startup code can call this one function rather than handling each driver module individually.

### Risks / Behavior Notes
- Fail-fast model: any single registration error aborts remaining registrations.
- Ordering is implicit policy; changing order could affect availability/overrides if registry behavior is order-sensitive.
- `pg` nil handling is delegated to `remoteIpam.Register`; correctness depends on that implementation.

### Study Notes
- Follow-up files to inspect for behavior details:
  - `defaultipam.Register` (pool handling semantics)
  - `windowsipam.Register` (platform-specific conditions)
  - `remoteIpam.Register` (plugin discovery, `pg == nil` path)
- Verify whether registry enforces unique names and how duplicate/partial registration states are handled after an error.

