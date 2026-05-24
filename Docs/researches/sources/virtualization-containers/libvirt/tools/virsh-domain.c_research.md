# Research: sources/virtualization-containers/libvirt/tools/virsh-domain.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tools/virsh-domain.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tools/virsh-domain.c/chunk-da5b34fe9194-00001-of-00002_research.md` |
| 2 | 262144-438764 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tools/virsh-domain.c/chunk-da5b34fe9194-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-da5b34fe9194-00001-of-00002`

## `sources/virtualization-containers/libvirt/tools/virsh-domain.c` (chunk `da5b34fe...` 0–262144)

### Purpose
Core `virsh` command implementation file for domain lifecycle and device management.  
This chunk covers helper infrastructure plus many command handlers (`attach-*`, block jobs, save/restore, CPU/vCPU/IOThread tuning, power actions, etc.).

### Important symbols and configuration patterns
- Address parsing/formatting:
  - `enum virshAddressType`, `virshAddressParse()`, `virshAddressFormat()`
  - Supports `pci/scsi/ide/ccw/usb/sata` syntax and emits `<address .../>` XML.
- FD passing helper:
  - `virshFetchPassFdsList()` parses `--pass-fds` CSV into `int[]`.
- Domain define compatibility:
  - `virshDomainDefine()` prefers `virDomainDefineXMLFlags`, falls back to old API on `VIR_DOMAIN_DEFINE_VALIDATE` unsupported.
- Shared option semantics:
  - Repeated `--live/--config/--current/--persistent` handling via `VSH_EXCLUSIVE_OPTIONS_*` and `VIR_DOMAIN_AFFECT_*` flags.
- XML construction style:
  - Extensive `virBuffer` + `virXMLFormatElement` use (e.g., `cmdAttachDisk`, `cmdAttachInterface`).
- Typed parameter plumbing:
  - Heavy use of `virTypedParameter*` helpers for tune/set/query commands (`blkiotune`, `blkdeviotune`, `domiftune`, `schedinfo`, etc.).
- Long-running job watch infra:
  - `virshPrintJobProgress()`, `virshBlockJobWait*()`, `virshWatchJob()` for progress, timeout, SIGINT abort, and fallback polling.
- Compatibility fallbacks:
  - Frequent old/new API fallback paths (`blockcopy`, `vcpucount`, start/save/restore flows, undefine flags handling).

### Dependencies
- Libvirt domain/storage APIs (`virDomain*`, `virStorageVol*`, event APIs, job APIs).
- `virsh` command framework (`vshControl`, `vshCmd`, option parsing, error/print helpers, completers).
- Internal utility libs:
  - XML/XPath (`libxml2`, `virxml`), string/parse helpers, bitmap/cpumap utilities, typed params, buffers.
- GLib ownership patterns (`g_autoptr`, `g_autofree`, `GMainLoop`, `GSource`, `GIOChannel`).

### Integration role
- This is the domain-command backend for `virsh`: each command has:
  - `vshCmdInfo` help metadata,
  - `vshCmdOptDef[]` option schema/completion hooks,
  - `cmd*()` executor.
- Integrates with other virsh modules (`virsh-console`, `virsh-domain-monitor`, host helpers) and is part of the command registry assembled elsewhere.
- Balances user-facing CLI behavior with daemon capability differences across libvirt versions.

### Risks / sharp edges
- Manual XML assembly mixes escaped and unescaped fields; some user-provided values are inserted with `virBufferAsprintf` directly in places, which is fragile.
- Large option/flag combinatorics increase risk of subtle semantic drift (`current/live/config/persistent`, async/pivot/finish).
- Compatibility fallback paths are complex and error-prone (different API behavior and unit semantics, especially bandwidth bytes vs MiB).
- Signal/event-driven wait loops are intricate; race/fallback behavior around block job events can be hard to reason about.
- Destructive operations (`undefine --remove-all-storage`, wipe/delete snapshots) have high operational risk despite checks.

### Study notes
- Good anchor functions to understand file architecture:
  - `cmdAttachDisk`, `cmdBlockcopy`, `cmdUndefine`, `cmdSave`, `cmdDomjobinfo`, `cmdVcpucount`.
- Track recurring implementation template:
  1. parse options,
  2. validate exclusivity/requirements,
  3. map to libvirt flags/typed params,
  4. execute API,
  5. print/report.
- This chunk ends mid-function (`virshDomainCreateXMLHelper`), so command registration tables and remaining handlers are in later bytes/chunk.

### Chunk 2: `chunk-da5b34fe9194-00002-of-00002`

### `sources/virtualization-containers/libvirt/tools/virsh-domain.c` (chunk `da5b34fe9194-00002-of-00002`)

**Purpose (chunk scope)**
- Implements a large set of `virsh` domain-management command handlers: lifecycle (`create/define/destroy`), metadata/description, memory/NUMA tuning, migration, QEMU monitor/agent passthrough, XML conversion/dump/edit, display discovery, device detach/update, media change, guest-agent filesystem/user info operations.
- Ends with `domManagementCmds[]`, the command dispatch table wiring CLI names to handler/opts/info metadata.

**Important symbols and configuration patterns**
- Handler naming: `cmd*` functions, `info_*` descriptions, `opts_*` option schemas.
- Frequent state-target flags: `VIR_DOMAIN_AFFECT_{CURRENT,CONFIG,LIVE}` and command-specific flags (e.g., `VIR_DOMAIN_DEVICE_MODIFY_FORCE`, migration flags, XML flags).
- Strict option semantics via macros: `VSH_EXCLUSIVE_OPTIONS*`, `VSH_REQUIRE_OPTION`.
- Typed parameter construction for libvirt APIs: `virTypedParamsAdd*`, `virTypedParamsFree`.
- XML manipulation helpers:
  - `virshGetUpdatedMemoryXML` for memory-device XML patching.
  - `virshFindDisk`, `virshUpdateDiskXML`, `virshDomainDetachInterface` for disk/interface/media workflows.
- Migration core:
  - `doMigrate` builds flags + parameter map and executes `virDomainMigrate3`/`virDomainMigrateToURI3`.
  - `cmdMigrate` orchestrates thread, event loop, timeout/postcopy behavior.
- QEMU passthrough helpers:
  - `cmdQemuMonitorCommandQMPWrap` tries to wrap user args into QMP JSON.
  - `cmdQemuMonitorEvent` registers/deregisters event callbacks.

**Dependencies**
- Heavy libvirt API surface: domain control, migration, QEMU monitor/agent, metadata, typed params, events.
- GLib utilities (`g_autoptr`, `g_autofree`, `GStrv`, `g_strsplit`, etc.).
- libxml/XPath for in-place XML inspection/editing.
- Shared virsh framework utilities (`vshCommandOpt*`, `vshPrint*`, `vshError`, `virshDomainGetXMLFromDom`, etc.).
- Platform branching (`#ifndef WIN32`) for console behavior, signal masking, and namespace entry paths.

**Integration role**
- This chunk is the main CLI glue layer between parsed `virsh` options and low-level libvirt domain APIs.
- `domManagementCmds[]` is the registration point consumed by command dispatch; changing handlers/options here changes public `virsh` behavior.

**Risks / sharp edges**
- High option/flag combinatorics (live/config/current/persistent) can cause subtle behavior differences.
- Destructive or privileged operations are exposed (`destroy`, monitor command, agent command, migration knobs, namespace entry).
- XML/XPath-based device targeting can be ambiguous if identifiers are missing/duplicated (mitigated in some paths with explicit checks).
- Migration path is complex (threading, events, timeout/postcopy transitions); error propagation and partial-failure states are non-trivial.
- QMP/QGA passthrough accepts arbitrary commands by design; misuse risk is user-facing.

**Study notes**
- Reusable pattern: parse options -> build `flags`/typed params -> call libvirt -> normalize output/errors.
- For behavior tracing, start from `domManagementCmds[]` entry, then inspect corresponding `opts_*` + `cmd*`.
- For migration understanding, read `cmdMigrate` and `doMigrate` together (control plane vs execution plane).
