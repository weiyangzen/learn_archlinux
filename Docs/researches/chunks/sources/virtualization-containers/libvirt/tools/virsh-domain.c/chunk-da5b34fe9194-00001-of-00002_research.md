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
