# Research: sources/virtualization-containers/libvirt/src/test/test_driver.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/test/test_driver.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/test/test_driver.c/chunk-005dfb5589f2-00001-of-00002_research.md` |
| 2 | 262144-339733 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/test/test_driver.c/chunk-005dfb5589f2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-005dfb5589f2-00001-of-00002`

## Chunk Notes: `sources/virtualization-containers/libvirt/src/test/test_driver.c` (bytes 0-262144)

### Purpose
This chunk implements most of libvirt’s **test/mock hypervisor driver**: an in-memory backend that emulates domains, networks, interfaces, storage pools/volumes, and node devices for unit/integration testing without real virtualization.

### Important Symbols and Configuration
- `struct _testDriver`: central per-connection state (`nodeInfo`, object lists, auth users, NUMA cells, `caps`, `xmlopt`, `eventState`, domain ID counter).
- `defaultPrivconn` + `defaultLock`: shared singleton state for `test:///default`; file-backed URIs get isolated state.
- `defaultConnXML`: embedded seed topology (domain, network, interface, pool, node devices).
- Parser hooks:
  - `testDomainDefNamespaceParse` for `<test:...>` extension fields (`runstate`, `transient`, `hasmanagedsave`, inline snapshot nodes).
  - Post-parse callbacks (`testDomainDevicesDefPostParse`, `testDomainDefPostParse`) to fill defaults.
- Capabilities model:
  - `testBuildCapabilities` creates i686 host/guest caps, host features, NUMA pages/cells, security model `"testSecurity"`.

### Key Dependencies
- Heavy use of libvirt internal subsystems:
  - Domain model/list/event/snapshot/checkpoint APIs
  - Network/interface/storage/nodedev object lists and XML parsers
  - Typed parameter helpers, CPU model helpers, bitmap helpers
- XML stack: libxml2 XPath + node copy/replace helpers.
- GLib memory/container helpers (`g_autoptr`, `GArray`, `g_strdup_printf`, etc.).

### Integration Role
- Implements driver entry-point behavior for many public libvirt APIs:
  - Connection open/close/auth/capabilities/node info
  - Domain lifecycle, XML define/create/lookup/list, CPU/memory tuning, pinning, FS freeze/thaw/trim, metadata, save/restore, core dump
  - Network define/create/destroy/update/list
  - Interface transaction model (begin/commit/rollback)
  - Storage pool/volume lifecycle and lookup
  - Node device lookup/create/destroy
  - Event registration and event queueing across object types
- Queues lifecycle/metadata/refresh events via `virObjectEventStateQueue`, enabling cross-connection event tests.

### Behavior and State Model Notes
- Domain runtime state is explicit via helpers:
  - `testDomainStartState`, `testDomainShutdownState`, `testDomainActionSetState`.
- Transient/persistent semantics are emulated (e.g., transient objects removed on stop in many paths).
- `testDomainObjPrivate` stores mock runtime-only fields:
  - freeze bits for `/` and `/boot`
  - mock guest time
  - mock iothread polling tunables
- Save image format is custom and simple:
  - magic header `TEST_SAVE_MAGIC`
  - `int` XML length + serialized domain XML (range-checked to 8192 on read).

### Risks and Edge Cases
- `testNodeGetCellsFreeMemory` returns `cells[cell].mem` instead of `freeMem`; likely intentional simplification or a fidelity bug.
- `testNodeDeviceMockCreateVport` loop appears suspicious: `while (caps) { if (caps->data.type != ... ) continue; ... caps = caps->next; }` can infinite-loop when first cap is non-SCSI-host.
- Mock values are synthetic/time-based; callers must not treat stats as realistic.
- Many APIs validate flags/arguments but intentionally do minimal real behavior (test-only fidelity).
- Snapshot revert logic is **truncated at chunk end** (`testDomainRevertToSnapshot` incomplete here), so final transition handling cannot be fully assessed from this partial view.

### Study Notes (for next chunk)
- Continue from `testDomainRevertToSnapshot` to confirm:
  - final transition event ordering
  - current snapshot pointer updates
  - force/revert flag semantics
- Locate final driver registration tables (`virDriver`, `virNetworkDriver`, etc.) to map which functions are wired.
- Verify whether the potential `vport` loop issue is resolved later or already known/guarded elsewhere.

### Chunk 2: `chunk-005dfb5589f2-00002-of-00002`

## `sources/virtualization-containers/libvirt/src/test/test_driver.c` (chunk `00002/00002`)

### Purpose
This chunk implements the later-stage behavior of libvirt’s **test hypervisor driver**, mainly:
- Domain checkpoint lifecycle APIs.
- IOThread query/mutation and stats reporting.
- Live device attach/detach/update logic (net/hostdev/disk focus).
- Network metadata getters/setters.
- Final driver vtable wiring (`virHypervisorDriver`, `virNetworkDriver`, etc.) and `testRegister()`.

### Important Symbols and Configuration
- Checkpoint path:
  - `testDomainCheckpointCreateXML`, `...ListAll...`, `...LookupByName`, `...GetParent`, `...GetXMLDesc`, `...Delete`.
  - Guardrails include active-domain requirement and snapshot/checkpoint mutual exclusion (`cannot create checkpoint while snapshot exists`).
  - Uses many `VIR_DOMAIN_CHECKPOINT_*` flags and parse/format helpers.
- IOThread path:
  - `testDomainGetIOThreadInfo`, `testDomainAddIOThread`, `testDomainDelIOThread`, `testDomainPinIOThread`, `testDomainSetIOThreadParams`.
  - Shared helper `testDomainChgIOThread` with `VIR_DOMAIN_IOTHREAD_ACTION_{ADD,DEL,MOD}`.
  - Per-domain runtime state stored in `testDomainObjPrivate->iothreads` (`GArray`).
- Stats path:
  - Worker table `testDomainGetStatsWorkers[]` dispatches `VIR_DOMAIN_STATS_STATE` and `VIR_DOMAIN_STATS_IOTHREAD`.
  - `testConnectGetAllDomainStats` handles filtering/enforcement flags and builds `virDomainStatsRecord` arrays.
- Device hotplug/unplug:
  - Attach: `testDomainAttachDeviceLive` delegates to `testDomainAttachNetDevice`, `testDomainAttachHostDevice`, `testDomainAttachDeviceDiskLive`.
  - Detach: prep helpers (`testDomainDetachPrep*`) then `testDomainRemove*`.
  - Alias generation helpers: `testAssignDeviceNetAlias`, `testAssignDeviceDiskAlias`, `testDomainDeviceAliasIndex`.
  - Compatibility/validation uses libvirt core helpers before mutating domain defs.
- Driver integration:
  - Massive function-pointer registration tables expose implemented operations and API version markers.
  - `testRegister()` registers the connect driver with URI scheme `"test"`.

### Dependencies
- Strong reliance on libvirt internal object model and helpers:
  - `virDomainObj`, `virDomainDef`, `virDomainMomentObj`, checkpoint/snapshot/device APIs.
  - Event system: `virObjectEventStateQueue`, domain/network event constructors.
  - Typed parameters/stat APIs (`virTypedParamList`, `virTypedParams*`).
- GLib memory/container patterns:
  - `g_autoptr`, `g_autofree`, `GArray`, `GPtrArray`, `g_steal_pointer`, `g_new0`.

### Integration Role
- Acts as a conformance-oriented backend for libvirt API behavior without real hypervisor execution.
- Encodes what the test driver claims to support vs reject (explicit unsupported errors by device/bus/type).
- Provides event emission and state transitions expected by upper libvirt layers and tests.

### Risks and Edge Cases
- Partial-state hazards are consciously handled but still subtle:
  - Checkpoint creation comments acknowledge “can’t fully roll back” after certain commit points.
  - Current-checkpoint pointer reassignment during delete/reparent is delicate.
- Alias-dependent detach paths can fail if aliasing is missing/inconsistent.
- Capability asymmetry is intentional but can surprise tests:
  - Many live operations reject most device types/buses.
  - Stats only support `STATE` and `IOTHREAD`.
- Ownership transfer is critical:
  - Several paths null out `dev->data.*` after insertion/removal to avoid double free; easy maintenance footgun.

### Study Notes
- Read this chunk alongside earlier definitions of `testDriver`, `testDomainObjPrivate`, and domain object acquisition helpers to complete mental model.
- For behavior tracing, follow one full flow each:
  - Checkpoint create/delete with current-parent transitions.
  - Disk hotplug (media-change overload vs true attach).
  - `connectGetAllDomainStats` with `ENFORCE_STATS` and domain filters.
- The vtable block is the best index for what the test backend exposes and since which libvirt version.
