# Research: sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-individual-add-result-live.xml

Source group: `group-029783-ad67cfdc2f1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-bulk-domain.xml`
- **Purpose:** Input domain fixture for PPC64 “modern bulk” CPU hotplug test; starts with `current='8'` out of max `32`.
- **Key config/symbols:** `arch='ppc64'`, `machine='pseries'`, CPU model `POWER9`, topology `sockets=1 cores=4 threads=8` (32 vCPU capacity), emulator `qemu-system-ppc64`.
- **Dependencies:** libvirt domain XML parser + QEMU pseries/spapr CPU hotplug support.
- **Integration role:** Baseline state consumed before QMP-driven add operations reflected in result XMLs.
- **Risks/study notes:** Topology implies hotplug granularity by 8-thread core on pseries; this is central to interpreting later monitor/output behavior.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-bulk-monitor.json`
- **Purpose:** Recorded QMP dialogue for bulk PPC64 hotplug, adding two CPU cores (`core-id` 8 then 16).
- **Key config/symbols:** `query-hotpluggable-cpus`, `query-cpus-fast`, `device_add` with `driver=host-spapr-cpu-core`; `vcpus-count=8` per hotpluggable unit.
- **Dependencies:** QMP command semantics, QOM paths (`/machine/peripheral/vcpu1`, `vcpu2`), spapr core-id mapping.
- **Integration role:** Behavioral oracle proving state transitions: active CPUs go `8 -> 16 -> 24`; remaining slot (`core-id 24`) stays unplugged.
- **Risks/study notes:** `thread-id`, `nip`, and some QOM numbering are runtime-volatile in real environments; tests must compare structure/meaning, not fragile process IDs.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-bulk-result-conf.xml`
- **Purpose:** Expected persistent/config XML after bulk add on PPC64.
- **Key config/symbols:** `<vcpu current='24'>32</vcpu>`; `<vcpus>` marks IDs `0-23` enabled and `24-31` disabled; base 0-7 non-hotpluggable, added ranges hotpluggable.
- **Dependencies:** libvirt CPU map synthesis from QMP + topology normalization (`dies='1' clusters='1'` added explicitly).
- **Integration role:** Conf-side assertion for how libvirt stores CPU hotplug outcome.
- **Risks/study notes:** Conf XML omits live `order` attributes; device list is expanded vs input fixture (controllers/balloon/panic auto materialization).

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-bulk-result-live.xml`
- **Purpose:** Expected live XML state for same PPC64 bulk sequence.
- **Key config/symbols:** Same enabled set (`0-23`) plus `order` grouping: boot CPUs order `1`, first added core order `2`, second added core order `3`.
- **Dependencies:** Live domain introspection path (adds aliases like `pci.0`, `balloon0`).
- **Integration role:** Verifies runtime view and plug ordering semantics, not just enabled bitmask.
- **Risks/study notes:** Live-only metadata (`id='7'`, aliases, order) can drift by environment unless test harness stabilizes expected values.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-individual-domain.xml`
- **Purpose:** Input fixture for PPC64 “individual target” hotplug case.
- **Key config/symbols:** Same base as bulk fixture (`current=8`, max `32`, POWER9, `1x4x8` topology).
- **Dependencies:** Same pseries/spapr hotplug capability.
- **Integration role:** Baseline for test that adds a non-adjacent core-id directly.
- **Risks/study notes:** Despite label “individual,” spapr still plugs whole 8-thread core unit.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-individual-monitor.json`
- **Purpose:** QMP trace adding only `core-id=16` (not `8`) from initial 8 CPUs.
- **Key config/symbols:** `device_add id=vcpu16 core-id=16`; post-state shows `/machine/peripheral/vcpu16` and CPUs `8-15` present.
- **Dependencies:** QEMU accepting explicit core-id selection for host-spapr-cpu-core.
- **Integration role:** Validates libvirt can hotplug a specific logical vCPU range tied to selected core-id.
- **Risks/study notes:** Naming (`vcpu16`) maps to core-id choice, not single vCPU; interpretation errors are easy if assuming x86-like 1-vCPU device units.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-individual-result-conf.xml`
- **Purpose:** Persistent expected XML after plugging only core-id 16 group.
- **Key config/symbols:** `current='16'`; enabled sets are `0-7` and `16-23`; `8-15` remain disabled.
- **Dependencies:** libvirt vCPU bitmap generation from sparse core hotplug.
- **Integration role:** Confirms non-contiguous enablement is represented correctly.
- **Risks/study notes:** Sparse enablement is a key edge case for schedulers/pinning logic consuming this XML.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/ppc64-modern-individual-result-live.xml`
- **Purpose:** Live expected XML for sparse PPC64 add case.
- **Key config/symbols:** Same enabled IDs as conf; order `1` for boot block, order `2` for added `16-23`.
- **Dependencies:** Live-state serializer with hotplug order tracking.
- **Integration role:** Ensures runtime ordering remains coherent with sparse enablement.
- **Risks/study notes:** Consumer code must not assume enabled IDs are contiguous when reading live XML.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-bulk-domain.xml`
- **Purpose:** Input fixture for x86 modern bulk add test.
- **Key config/symbols:** `arch='x86_64'`, machine `pc`, max `8`, current `5`, topology `sockets=4 cores=2 threads=1`.
- **Dependencies:** QEMU x86 CPU hotplug with per-vCPU device model (`qemu64-x86_64-cpu` in later outputs).
- **Integration role:** Baseline before adding two vCPUs.
- **Risks/study notes:** Initial XML lacks explicit CPU model; libvirt later canonicalizes to custom `qemu64`.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-bulk-monitor.json`
- **Purpose:** QMP trace for two sequential x86 vCPU additions (`vcpu5`, `vcpu6`).
- **Key config/symbols:** `device_add driver=qemu64-x86_64-cpu` with `{socket-id, core-id, thread-id}` tuples; each hotplug slot has `vcpus-count=1`.
- **Dependencies:** x86 topology-addressable CPU devices, QOM paths `/machine/peripheral/vcpu5`, `vcpu6`.
- **Integration role:** Demonstrates active CPU count `5 -> 6 -> 7` and slot occupancy updates.
- **Risks/study notes:** Hotpluggable list ordering appears reverse-like by socket/core/thread in output; logic should match coordinates, not list position.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-bulk-result-conf.xml`
- **Purpose:** Persistent expected XML after x86 bulk add.
- **Key config/symbols:** `current='7'`; enabled `0-6`, disabled `7`; hotpluggable set starts at `5`; canonical CPU model `qemu64`.
- **Dependencies:** libvirt canonical domain expansion (controllers/input/audio/balloon).
- **Integration role:** Confirms conf-side CPU map and canonicalized CPU mode/topology (`dies/clusters` filled).
- **Risks/study notes:** Input had `threads=1` but monitor props still include `thread-id`; naming can mislead if interpreted as SMT-enabled.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-bulk-result-live.xml`
- **Purpose:** Live expected XML for x86 bulk add.
- **Key config/symbols:** Same enablement as conf; explicit `order` increments per plugged CPU (`0..6` ordered 1..7); aliases on live devices.
- **Dependencies:** Live serializer + QEMU runtime alias allocation.
- **Integration role:** Validates order tracking for x86 where each hotplug operation adds one vCPU device.
- **Risks/study notes:** `order` semantics differ from PPC grouped-core behavior; cross-arch consumers should not generalize ordering patterns.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-individual-add-domain.xml`
- **Purpose:** Input fixture for x86 individual-add scenario.
- **Key config/symbols:** Same as x86 bulk baseline (`current=5`, max `8`, `4x2x1` topology).
- **Dependencies:** x86 hotplug and coordinate-based slot addressing.
- **Integration role:** Start state for adding one specific remaining slot.
- **Risks/study notes:** File is structurally identical to bulk-domain; test intent comes from monitor trace, not XML differences.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-individual-add-monitor.json`
- **Purpose:** QMP trace for single specific add of top remaining slot (`socket=1,core=1,thread=1`, id `vcpu7`).
- **Key config/symbols:** Pre/post `query-hotpluggable-cpus` shows that exact slot gaining `qom-path`; `query-cpus-fast` grows from 5 to 6 CPUs.
- **Dependencies:** Correct mapping of libvirt vCPU ID to QEMU topology tuple.
- **Integration role:** Verifies targeted, non-next-in-sequence hotplug behavior.
- **Risks/study notes:** Added vCPU becomes `cpu-index=5` although labeled `vcpu7`; index != logical vCPU ID, important for tooling.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-individual-add-result-conf.xml`
- **Purpose:** Persistent expected XML after targeted x86 single add.
- **Key config/symbols:** `current='6'`; enabled `0-4` and `7`; IDs `5-6` remain disabled.
- **Dependencies:** Sparse x86 vCPU enablement representation in libvirt.
- **Integration role:** Confirms non-contiguous vCPU enabling is persisted correctly for x86 too.
- **Risks/study notes:** Easy regression point if code assumes enabled IDs are prefix-contiguous up to `current-1`.

### `sources/virtualization-containers/libvirt/tests/qemuhotplugtestcpus/x86-modern-individual-add-result-live.xml`
- **Purpose:** Live expected XML for targeted x86 add.
- **Key config/symbols:** Same sparse enablement as conf; new `vcpu id='7'` carries `order='6'`; live aliases included.
- **Dependencies:** Runtime order assignment and live domain device aliasing.
- **Integration role:** Final runtime assertion for targeted single-slot add path.
- **Risks/study notes:** Order reflects operation sequence, not vCPU numeric order; monitoring/automation should track both separately.

