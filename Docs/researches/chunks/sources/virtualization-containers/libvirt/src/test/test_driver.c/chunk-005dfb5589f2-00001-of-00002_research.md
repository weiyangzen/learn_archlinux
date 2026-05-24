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

