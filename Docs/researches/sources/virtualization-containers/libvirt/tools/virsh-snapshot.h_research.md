# Research: sources/virtualization-containers/libvirt/tools/virsh-snapshot.h

Source group: `group-032288-30fc6869b38d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-nodedev.c`
- **Purpose:** Implements `virsh` node-device command group (`nodedev-*`) for create/define/start/update/list/info/xml/event/lifecycle operations against host devices.
- **Important symbols/config:** `vshFindNodeDevice` (name vs `wwnn,wwpn` resolution), `virshNodeDeviceListCollect` (new API + legacy fallback + optional capability filtering), `cmdNodeListDevices` flag composition and option exclusivity checks, `virshNodeDeviceEventCallbacks` + event loop helpers.
- **Dependencies:** libvirt node-device APIs (`virNodeDevice*`, `virConnectListAllNodeDevices`), virsh command framework (`vshCommandOpt*`, `vshEvent*`, `vshTreePrint`), XML/file utilities (`virFileReadAll`, `virshDumpXML`), enum/capability conversion (`virNodeDevCapTypeFromString`).
- **Integration role:** Registers `nodedevCmds[]`; acts as CLI-to-libvirt translation layer with user-facing validation/errors and compatibility behavior for older daemons.
- **Risks:** Large option/flag matrix can drift from libvirt semantics; fallback filtering logic is easy to regress; tree output depends on parent consistency; typo-preserving legacy path (`nodedev-dettach` alias and `virNodeDeviceDettach`) is intentional but fragile for maintenance.
- **Study notes:** Follow `cmdNodeListDevices` + `virshNodeDeviceListCollect` together to understand modern-vs-legacy behavior; event command is a reusable pattern matching pool/secret event implementations.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-nodedev.h`
- **Purpose:** Public interface for node-device virsh module.
- **Important symbols/config:** `virshNodeDeviceEventCallback` struct, `virshNodeDeviceEventCallbacks[]`, `nodedevCmds[]`.
- **Dependencies:** `virsh.h` for `vshCmdDef` and libvirt callback types.
- **Integration role:** Shared declarations used by completers/event-name mapping and command registration.
- **Risks:** Callback signature/type must stay aligned with libvirt event callback typedefs.
- **Study notes:** Minimal header; most behavior lives in `.c`.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-nwfilter.c`
- **Purpose:** Implements network filter and network filter binding command groups (`nwfilter-*`, `nwfilter-binding-*`).
- **Important symbols/config:** `virshCommandOptNWFilterBy` (UUID/name lookup), `virshNWFilterListCollect` (all-API + fallback), `cmdNWFilterEdit` using `virsh-edit.c` macro pattern, `virshCommandOptNWFilterBindingBy` (lookup by port dev), binding list collectors/sorters.
- **Dependencies:** libvirt NWFilter/NWFilterBinding APIs, virsh option parsing/table output, XML dump helper.
- **Integration role:** Converts CLI requests into filter/binding define/undefine/list/dump/edit operations; exposes lookup helpers declared in header/macros.
- **Risks:** Fallback paths rely on legacy APIs and manual object re-lookup; error handling around mixed API generations can be subtle; edit flow correctness depends on macro contract from shared `virsh-edit.c`.
- **Study notes:** Compare filter vs binding flows; bindings have no legacy fallback list path here (expects modern `ListAll` API).

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-nwfilter.h`
- **Purpose:** Header for nwfilter command module and lookup helpers.
- **Important symbols/config:** `virshCommandOptNWFilterBy`, `virshCommandOptNWFilterBindingBy`, convenience macros `virshCommandOptNWFilter` and `virshCommandOptNWFilterBinding`, `nwfilterCmds[]`.
- **Dependencies:** `virsh.h` and `VIRSH_BY*` flag conventions.
- **Integration role:** Standardizes lookup semantics across nwfilter subcommands.
- **Risks:** Macro defaults can hide lookup constraints if callers assume different key types.
- **Study notes:** Good example of virsh “By + macro default” API style.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-pool.c`
- **Purpose:** Large storage-pool management module (`pool-*`, source discovery, events, capabilities), including XML construction for `*-as` commands.
- **Important symbols/config:** `virshCommandOptPoolBy`; `virshBuildPoolXML` (many source/auth/adapter knobs); `virshStoragePoolListCollect` (new API, invalid-arg retry masking, legacy fallback, simulated filtering); `cmdPoolList` formatting and multi-filter handling; `virshPoolEventCallbacks`.
- **Dependencies:** libvirt storage pool APIs, virsh utility/table/event layers, storage conf enums (`virStoragePoolTypeFromString`), buffer/time helpers.
- **Integration role:** Core CLI surface for pool lifecycle and inspection; also exports list collection/free functions via header for reuse.
- **Risks:** Complex fallback/filter emulation is regression-prone; `virshBuildPoolXML` manual assembly can miss schema subtleties; many mutually-exclusive options require careful validation coverage.
- **Study notes:** Trace `pool-list` end-to-end for best understanding of flag semantics, compatibility behavior, and display shaping.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-pool.h`
- **Purpose:** Pool module interface and shared list/event types.
- **Important symbols/config:** `virshCommandOptPoolBy` + macro `virshCommandOptPool`; `virshPoolEventCallback`; `storagePoolCmds[]`; `virshStoragePoolList` struct with collect/free prototypes.
- **Dependencies:** `virsh.h`, libvirt storage callback typedefs.
- **Integration role:** Exposes lookup and list APIs to other virsh components/completers.
- **Risks:** Shared list ownership contract (`collect`/`free`) must remain consistent with callers.
- **Study notes:** Header indicates pool code is both command handler and reusable utility provider.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-secret.c`
- **Purpose:** Implements secret management commands (`secret-*`) including value set/get, listing, XML, lifecycle events.
- **Important symbols/config:** `virshCommandOptSecret` (UUID lookup only), `cmdSecretSetValue` input modes (`--file`, `--base64`, `--interactive`, `--plain`) with exclusivity checks, explicit secure erase (`virSecureErase*`), `virshSecretListCollect` fallback, `virshSecretEventCallbacks` with `"value-changed"`.
- **Dependencies:** libvirt secret APIs, secure erase utility, base64 helpers (GLib), virsh event/table/xml helpers.
- **Integration role:** Security-sensitive CLI interface for libvirt secrets with cautious memory handling and user warnings.
- **Risks:** Secret exposure via CLI args is warned but still possible; file read limit for secret input is hardcoded (`1024` in set-value path); correct erase paths must be preserved during refactors.
- **Study notes:** This file is a key security review target; verify every branch that touches `secret_val`/`value` reaches erase.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-secret.h`
- **Purpose:** Secret command module declarations.
- **Important symbols/config:** `virshSecretEventCallback`, `virshSecretEventCallbacks[]`, `secretCmds[]`.
- **Dependencies:** `vsh.h`.
- **Integration role:** Shares event callback table and command registry.
- **Risks:** Event callback type drift if libvirt callback signatures evolve.
- **Study notes:** Very small; behavior concentrated in `.c`.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-snapshot.c`
- **Purpose:** Full domain snapshot command implementation (`snapshot-*`) for create/edit/list/info/current/revert/delete and snapshot tree navigation.
- **Important symbols/config:** `virshSnapshotCreate` compatibility emulation (`--validate` retry, `--halt` fallback); parsers `virshParseSnapshotMemspec`/`virshParseSnapshotDiskspec`; `virshLookupSnapshot`; heavy `virshSnapshotListCollect` supporting modern APIs plus older global-list emulation/filtering/tree/descendants; XML-based metadata parsing for state/location/parent.
- **Dependencies:** libvirt domain snapshot APIs, libxml/XPath, virsh table/tree/event-style helpers, shared `virsh-edit.c` macro workflow.
- **Integration role:** One of the most compatibility-heavy virsh modules, bridging many libvirt versions and feature subsets.
- **Risks:** High algorithmic complexity in old-API descendant filtering (`O(n^3)` comment); many flag combinations and mutually exclusive options; XML scraping fallbacks depend on schema assumptions for older versions.
- **Study notes:** Start from `cmdSnapshotList` + `virshSnapshotListCollect` to understand the module’s core complexity and compatibility strategy.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-snapshot.h`
- **Purpose:** Snapshot command registry declaration.
- **Important symbols/config:** `snapshotCmds[]`.
- **Dependencies:** `vsh.h`.
- **Integration role:** Lets central virsh command loader include snapshot group.
- **Risks:** None beyond registration consistency.
- **Study notes:** Intentionally minimal header.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-util.c`
- **Purpose:** Shared virsh helper implementations used across command modules (lookup, state fallback, stream callbacks, object free wrappers, XML helpers, generic `virshDumpXML` xpath filtering).
- **Important symbols/config:** `virshLookupDomainInternal` lookup order by ID/UUID/name; `virshDomainState` fallback from `virDomainGetState` to `virDomainGetInfo`; stream callbacks (`virshStreamSink/Source/Skip/InData`); safe free wrappers preserving libvirt helper errors; `virshDumpXML` optional xpath extraction and `--wrap` node packaging.
- **Dependencies:** libvirt core APIs, file/string/XML helpers, low-level I/O (`saferead/safewrite/lseek/ftruncate`), GLib/libxml.
- **Integration role:** Cross-cutting utility layer reducing duplication and enforcing consistent error/reporting/resource behavior in all virsh submodules.
- **Risks:** Subtle behavior contracts (error preservation, stream sparse-vs-block handling) can break many commands if modified; lookup heuristics may surprise if identifiers overlap.
- **Study notes:** This is foundational code; changes here have repository-wide blast radius.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-util.h`
- **Purpose:** Public declarations for shared virsh utilities and RAII cleanup typedefs.
- **Important symbols/config:** `virshCommandOptDomain*`, typed aliases (`virshDomain`, `virshStoragePool`, etc.) with `G_DEFINE_AUTOPTR_CLEANUP_FUNC`, stream callback data struct, XML helper prototypes, `virshDumpXML`, `VIR_ENUM_DECL(virshDomainBlockJob)`.
- **Dependencies:** `virsh.h`, libxml headers, libvirt object pointer types.
- **Integration role:** Common contract imported by most virsh command modules for lookup, memory ownership, and XML extraction.
- **Risks:** Header-level typedef/autoptr changes can trigger broad compile/runtime ownership issues.
- **Study notes:** Read together with `virsh-util.c` to understand resource-management conventions used throughout virsh.

