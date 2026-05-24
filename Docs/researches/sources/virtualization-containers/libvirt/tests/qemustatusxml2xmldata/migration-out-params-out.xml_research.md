# Research: sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-params-out.xml

Source group: `group-029794-e5e1b989fad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-params-in.xml`
- **Purpose:** Input fixture for migration status round-trip; models a VM paused in outbound live migration (`reason='migration'`, `async='migration out'`, `phase='perform3'`).
- **Important symbols/config:** `<job><migParams>` includes compression, CPU throttling, TLS placeholders, bandwidth and downtime limits, and `block-incremental='no'`; large `<qemuCaps>` matrix gates feature-aware parsing.
- **Dependencies:** Depends on qemustatus XML parser/formatter, migration parameter schema, disk migration metadata (`<disk dev='vda' migrating='no'/>`), and domain runtime/device aliases.
- **Integration role:** Baseline for verifying migration parameter persistence in `qemustatusxml2xml` conversion tests.
- **Risks/study notes:** Empty TLS values and massive capability list are easy regression points (drop/reorder/type coercion).

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-params-out.xml`
- **Purpose:** Expected output for the above migration case.
- **Important symbols/config:** Same migration job and `<migParams>` payload preserved.
- **Dependencies:** Same parser/serializer path as input fixture.
- **Integration role:** Confirms no unintended normalization for this case (expected output is effectively unchanged).
- **Risks/study notes:** Any serializer “cleanup” (e.g., removing empty TLS fields) would fail this test.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/modern-in.xml`
- **Purpose:** Rich “modern” status fixture covering advanced disk/network/hostdev/privateData forms.
- **Important symbols/config:** Complex `<backingStore>` metadata, `<diskSecretsPlacement>`, storage nodenames/fdsets/nbdkit metadata, mixed interface types, NUMA/numad, and broad capability coverage (`blockdev`, `blockdev-hostdev-scsi`, etc.).
- **Dependencies:** QEMU capability registry, block layer XML schema, secret/object alias handling, PCI/virtio topology mapping.
- **Integration role:** Stress test for preserving contemporary domain status structures through parse+format.
- **Risks/study notes:** High-risk areas are nested `<privateData>` trees and object aliases that are not user-facing but critical for runtime reconstruction.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/modern-out.xml`
- **Purpose:** Expected output for `modern-in`.
- **Important symbols/config:** Retains the same deep structures and aliases.
- **Dependencies:** Same as modern input path.
- **Integration role:** Validates lossless round-trip for complex modern status XML.
- **Risks/study notes:** Even minor node-order or attribute-default changes in nested private metadata could break this fixture.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/qcow2-data-file-in.xml`
- **Purpose:** Input fixture for qcow2 external data-file representation in status XML.
- **Important symbols/config:** `<source file='/tmp/image.qcow2'><dataStore type='file'>...<source file='/tmp/data-file' index='8'>` plus storage nodename in privateData.
- **Dependencies:** Block storage schema supporting qcow2 data-file topology and node naming.
- **Integration role:** Ensures parser supports qcow2 split metadata/data representation.
- **Risks/study notes:** `index='8'` and private nodename linkage are likely fragile if block-node generation logic changes.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/qcow2-data-file-out.xml`
- **Purpose:** Expected output for qcow2 data-file case.
- **Important symbols/config:** Data-file subtree is preserved verbatim.
- **Dependencies:** Same block layer XML serialization path.
- **Integration role:** Confirms no normalization removes `<dataStore>` or nested privateData.
- **Risks/study notes:** Regressions commonly appear when serializers flatten uncommon disk source subtrees.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/throttlefilter-in.xml`
- **Purpose:** Input fixture for throttle group + throttle filter serialization behavior.
- **Important symbols/config:** Domain-level `<throttlegroups>` and disk-level `<throttlefilters>` with group links (`limit0`, `limit012`), plus per-disk `iotune` on a second disk.
- **Dependencies:** QEMU block throttling schema, group-reference consistency, nodename mapping for throttle-filter nodes.
- **Integration role:** Validates combined use of throttlegroups, throttlefilters, and regular iotune.
- **Risks/study notes:** Alias consistency is tricky (`devices` list has `virtio-disk0` while disks use `virtio-disk1/2`); good canary for state/model mismatch handling.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/throttlefilter-out.xml`
- **Purpose:** Expected output for throttlefilter case.
- **Important symbols/config:** Adds/normalizes `<memoryBackingDir path='/var/lib/libvirt/qemu/ram/4-copy'/>`; `<throttlegroup>` child ordering is canonicalized (`group_name` moved after limits).
- **Dependencies:** Serializer canonical ordering rules and default-path population logic.
- **Integration role:** Tests upgrade/normalization behavior, not pure byte-preserving round-trip.
- **Risks/study notes:** Behavioral distinction is important: this fixture allows deterministic normalization.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/upgrade-in.xml`
- **Purpose:** Legacy/older status input used to test upgrade logic into newer internal/output schema.
- **Important symbols/config:** Missing many runtime/privateData details initially; includes encrypted disks, network storage auth, hostdev SCSI/PASSTHROUGH forms.
- **Dependencies:** Status upgrader that injects missing runtime defaults and generated secret/TLS object aliases.
- **Integration role:** Baseline for compatibility migration of historical qemu status XML.
- **Risks/study notes:** Upgrade rules are complex and stateful (auto-generated alias naming patterns must remain stable to keep tests deterministic).

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/upgrade-out.xml`
- **Purpose:** Expected upgraded form of `upgrade-in`.
- **Important symbols/config:** Adds runtime fields (`memoryBackingDir`, `nodename`, `fdset`, `agentTimeout`), inserts `audio`, adds `engine='qemu'` on LUKS encryption, injects `<privateData><objects>` auth/encryption/TLS aliases, enriches hostdev sources with nodenames/secret aliases, and vxhs host port normalization.
- **Dependencies:** Upgrade pass + block/hostdev secret object generation + TLS object handling.
- **Integration role:** Primary assertion file for backward-compat upgrade semantics.
- **Risks/study notes:** This is a high-value regression target: any alias-generation or defaulting policy change will cascade across many nodes.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/vcpus-multi-in.xml`
- **Purpose:** Input fixture for very large vCPU thread lists (288 entries).
- **Important symbols/config:** Dense `<vcpus><vcpu id='0'...id='287'/>`; large SMP domain (`<vcpu>288</vcpu>`) on `q35`; also contains duplicated `<qemuCaps>` sections in the same document.
- **Dependencies:** Parser scalability for large repeated elements and tolerance for duplicate sections.
- **Integration role:** Stress/regression case for high-vCPU status parsing and serialization stability.
- **Risks/study notes:** Duplicate `<qemuCaps>` is a notable edge case; potential ambiguity if parser assumes uniqueness.

### `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/vcpus-multi-out.xml`
- **Purpose:** Expected output for high-vCPU fixture.
- **Important symbols/config:** Preserves all 288 vCPU PID mappings and duplicated qemuCaps layout.
- **Dependencies:** Same high-volume XML handling path.
- **Integration role:** Confirms serializer does not truncate/reorder large vCPU arrays.
- **Risks/study notes:** Any iteration limits, memory optimizations, or dedupe logic in status handling could silently corrupt this case.

