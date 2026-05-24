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
