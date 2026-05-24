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
