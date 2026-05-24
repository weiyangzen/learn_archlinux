# Research: sources/virtualization-containers/libvirt/tools/virsh-domain-monitor.h

Source group: `group-032287-404b6294dcec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tools/virsh-domain-monitor.c`
- **Purpose**: Implements virsh “monitoring/status” domain commands (`dominfo`, `domstate`, `domstats`, `domblk*`, `domif*`, `dommemstat`, `domtime`, `list`, etc.) and command registration via `domMonitoringCmds[]`.
- **Important symbols/config**:
  - Enum/string adapters via `VIR_ENUM_IMPL` for domain states/reasons, control states, I/O errors, interface-address source.
  - `virshGetDomainDescription()` with metadata API + XML fallback.
  - `virshDomainListCollect()` and `cmdList()` implement filtering/sorting/output modes (table/name/id/uuid/title).
  - Compatibility logic: fallback from newer APIs to older ones (`virDomainBlockStatsFlags` -> `virDomainBlockStats`; `virConnectListAllDomains` -> legacy list APIs).
- **Dependencies**:
  - libvirt domain APIs (`virDomain*`, `virConnect*`), typed params, metadata, stats.
  - XML/XPath helpers (`virshDomainGetXML*`, `virXPath*`), table formatter (`vshTable`), option-parsing macros (`VSH_EXCLUSIVE_OPTIONS*`).
- **Integration role**: Core CLI surface for runtime observability of guests; bridges low-level libvirt data to stable human/legacy CLI output.
- **Risks**:
  - Large monolithic command file; behavior coupling and regression risk when changing shared helpers.
  - Mixed live/config/current flag combinations can be subtle.
  - Some operations depend on backend support; fallback branches must stay tested.
  - Potential race windows (domain disappearing between list/state fetch).
- **Study notes**:
  - Start from `domMonitoringCmds[]` to map command->handler.
  - Trace list/filter behavior through `virshDomainListCollect()` for compatibility semantics.
  - `domblkstat_output[]` preserves legacy field ordering/naming intentionally.

## `sources/virtualization-containers/libvirt/tools/virsh-domain-monitor.h`
- **Purpose**: Public interface for domain monitoring module.
- **Important symbols/config**:
  - Declares `virshGetDomainDescription(...)`.
  - Declares enum type plumbing `VIR_ENUM_DECL(virshDomainInterfaceAddressesSource)`.
  - Exposes `extern const vshCmdDef domMonitoringCmds[]`.
- **Dependencies**: `virsh.h` for shared CLI/libvirt types.
- **Integration role**: Header contract used by virsh command registration and cross-module helpers.
- **Risks**: Minimal; mismatch between declarations and `.c` implementations would break build/link.
- **Study notes**: Thin header; most behavior lives in `virsh-domain-monitor.c`.

## `sources/virtualization-containers/libvirt/tools/virsh-domain.h`
- **Purpose**: Shared declarations for domain *management* (not monitoring) command set.
- **Important symbols/config**:
  - Event callback struct/array declarations.
  - Enums for hostname source, interface source mode, dirty-rate calc mode, and other domain enums via `VIR_ENUM_DECL`.
  - Exposes `domManagementCmds[]`.
- **Dependencies**: `virsh.h` and enum macro system.
- **Integration role**: Central type/command declaration point for domain-management module(s); consumed by dispatch/completion code.
- **Risks**: Enum declaration/implementation drift across compilation units.
- **Study notes**: Pairs conceptually with monitoring header; separation clarifies command grouping.

## `sources/virtualization-containers/libvirt/tools/virsh-edit.c`
- **Purpose**: Macro-driven reusable edit loop for virsh `*-edit` commands.
- **Important symbols/config**:
  - Required macros: `EDIT_GET_XML`, `EDIT_NOT_CHANGED`, `EDIT_DEFINE`; optional `EDIT_RELAX`.
  - Flow: fetch XML -> temp file -> launch editor -> detect changes -> re-read object for concurrent changes -> redefine -> optional retry/force/ignore path.
- **Dependencies**:
  - Editor/temp helpers (`vshEditWriteToTempFile`, `vshEditFile`, `vshEditReadBackFile`, `vshAskReedit`).
  - Common cleanup/labels expected in including translation unit (`cleanup` label contract).
- **Integration role**: Shared implementation included by multiple modules (`network`, `interface`, likely others) to avoid duplicated edit/retry logic.
- **Risks**:
  - Include-time macro misuse can create control-flow bugs.
  - Relies on caller-defined labels/variables; fragile if contract violated.
  - Concurrent edit conflict handling depends on object XML re-fetch behavior.
- **Study notes**: Treat as template code; inspect each includer’s macro definitions to understand real behavior.

## `sources/virtualization-containers/libvirt/tools/virsh-host.c`
- **Purpose**: Implements “Host and Hypervisor” virsh command group (`capabilities`, CPU compare/baseline/models, NUMA memory/pages, node stats, version, URI, hostname, etc.).
- **Important symbols/config**:
  - Command registry `hostAndHypervisorCmds[]`.
  - CPU XML extraction utility `vshExtractCPUDefXMLs()` supports multiple XML container formats.
  - NUMA/page operations: `cmdFreecell`, `cmdFreepages`, `cmdAllocpages`.
  - CPU stats enum mapping (`virshCPUStats`) and percent mode logic.
  - Hypervisor-aware CPU compatibility/baseline commands with flags (`validate`, `migratable`, `ignore-host`, etc.).
- **Dependencies**:
  - libvirt host/node/connect APIs (`virNode*`, `virConnect*`), XML parsing/XPath, typed params, capability XML.
  - Utility formatting (`vshTable`, `virBitmapDataFormat`, `virshDumpXML`).
- **Integration role**: Main operational diagnostics/tuning interface for host-level state and CPU capability workflows.
- **Risks**:
  - Host-level mutating commands (`allocpages`, `node-memory-tune`, `nodesuspend`) are high-impact.
  - Capability XML structure assumptions can vary by driver/version.
  - Percent CPU stats fallback depends on two-sample timing and available fields.
- **Study notes**:
  - Separate read-only from mutating commands when reviewing safety.
  - CPU commands are a dense cluster; follow `vshExtractCPUDefXMLs()` first.

## `sources/virtualization-containers/libvirt/tools/virsh-host.h`
- **Purpose**: Header for host/hypervisor command module.
- **Important symbols/config**:
  - Exposes `hostAndHypervisorCmds[]`.
  - Declares `virshNodeSuspendTarget` enum mapping via `VIR_ENUM_DECL`.
- **Dependencies**: `vsh.h`, `virenum.h`.
- **Integration role**: Registration/type boundary for host command group.
- **Risks**: Low; mostly declaration consistency.
- **Study notes**: Minimal API surface by design.

## `sources/virtualization-containers/libvirt/tools/virsh-interface.c`
- **Purpose**: Implements host interface management commands (`iface-*`) including list/lookup, XML define/edit, start/destroy, transactional change, bridge/unbridge transformations.
- **Important symbols/config**:
  - Lookup helper `virshCommandOptInterfaceBy()` supports name/MAC routing.
  - `virshInterfaceListCollect()` with modern+legacy listing fallback.
  - `cmdInterfaceBridge` / `cmdInterfaceUnbridge` perform XML tree rewrites (move `mac`/`bond`/`vlan`, retype interface, define new object).
  - Uses shared `virsh-edit.c` for `iface-edit`.
- **Dependencies**:
  - libvirt interface APIs (`virInterface*`, change transaction APIs).
  - libxml document mutation APIs and virXML helpers.
  - virsh table/output and option parsing infrastructure.
- **Integration role**: Critical CLI for physical host interface lifecycle and topology changes.
- **Risks**:
  - `cmdInterfaceDestroy` ends with `return false;` even on success (likely behavioral bug for command status/reporting).
  - Bridge/unbridge XML mutation paths are complex and can leave networking disrupted on partial failures.
  - Heavy reliance on interface XML assumptions (`type`, `name`, single attached interface on unbridge).
- **Study notes**:
  - Audit transactional safety around define/destroy/create order in bridge/unbridge.
  - Validate command return semantics across all handlers, especially `iface-destroy`.

## `sources/virtualization-containers/libvirt/tools/virsh-interface.h`
- **Purpose**: Interface-module declarations and lookup macro wrapper.
- **Important symbols/config**:
  - Declares `virshCommandOptInterfaceBy(...)`.
  - Macro `virshCommandOptInterface(...)` defaults to name+MAC lookup.
  - Exposes `ifaceCmds[]`.
- **Dependencies**: `virsh.h`.
- **Integration role**: Shared entrypoints used by interface command handlers and potentially completers/helpers.
- **Risks**: Low; macro defaults must stay aligned with handler expectations.
- **Study notes**: Straightforward glue header.

## `sources/virtualization-containers/libvirt/tools/virsh-network.c`
- **Purpose**: Implements virtual network and network-port management (`net-*`, `net-port-*`), metadata/edit/event handling, list/filter, DHCP lease querying, and update operations.
- **Important symbols/config**:
  - Lookup helpers: `virshCommandOptNetworkBy()`, `virshCommandOptNetworkPort()`.
  - `virshGetNetworkDescription()` mirrors domain-description metadata+XML fallback pattern.
  - `virshNetworkListCollect()` has modern API path plus legacy fallback + simulated filtering.
  - `cmdNetworkUpdate` parses command/section enums and supports XML literal-or-file input.
  - Event subsystem: `virshNetworkEventCallbacks[]`, `cmdNetworkEvent` loop/listener wiring.
  - Network port subcommands: create/list/dumpxml/delete.
- **Dependencies**:
  - libvirt network APIs (`virNetwork*`, `virNetworkPort*`, metadata/event APIs).
  - shared edit template (`virsh-edit.c`), XML dump helper, table utilities, typed enums.
- **Integration role**: Full lifecycle and observability CLI for libvirt virtual networks and attached network ports.
- **Risks**:
  - Fallback branches and filter emulation add behavioral complexity across libvirt versions.
  - Metadata/edit/update commands can alter live and/or persistent configs; flag selection errors are impactful.
  - Event loop correctness depends on cleanup/deregister paths.
- **Study notes**:
  - Compare `cmdNetworkList` semantics with domain/interface list modules for consistency.
  - Track live/config/current option handling in `net-desc`, `net-metadata`, `net-update`.

## `sources/virtualization-containers/libvirt/tools/virsh-network.h`
- **Purpose**: Public declarations for network command module.
- **Important symbols/config**:
  - Declares network and network-port option lookup helpers.
  - Macro `virshCommandOptNetwork` defaults to UUID+name lookup.
  - Declares event callback struct/array and enum declarations for network update command/section.
  - Exposes `networkCmds[]`.
- **Dependencies**: `virsh.h`.
- **Integration role**: Contract used by network command implementation and command dispatcher.
- **Risks**: Declaration drift (especially callback/enum types) would break module coupling.
- **Study notes**: Header clearly separates lookup helpers, event callback typing, and command export.

