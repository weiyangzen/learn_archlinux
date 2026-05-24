## CHUNK Notes: `caps_9.2.0_aarch64+hvf.replies` (part 1/3)

### Purpose
This chunk is a recorded QMP conversation fixture for libvirt capability detection tests.  
It captures early handshake plus a very large `query-qmp-schema` response for a QEMU `9.2.2` target with `arch: aarch64` (HVF variant per filename).

### Important Symbols / Configuration
- Initial protocol flow:
  - `qmp_capabilities` (`id: libvirt-1`) → empty success return.
  - `query-version` (`id: libvirt-2`) → `qemu.major=9, minor=2, micro=2`.
  - `query-target` (`id: libvirt-3`) → `arch: aarch64`.
  - `query-qmp-schema` (`id: libvirt-4`) → full command/event/type graph.
- Schema structure is dense and typed by numeric string IDs (`"1"`, `"58"`, etc.), with:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature flags like `deprecated`, `unstable`, and command-level `allow-oob`.
- Capability-relevant surfaces visible in this chunk include:
  - Block layer/job APIs (`blockdev-*`, `query-block*`, bitmap ops).
  - Migration stack (`migrate*`, migration params/caps/events).
  - Device/object model (`device_add/del`, `object-add/del`, `qom-*`).
  - Arch/platform probes (`query-gic-capabilities`, CPU/model/machine queries).

### Dependencies
- Depends on QEMU’s exact QMP schema output format for 9.2.0/9.2.2 line.
- Consumed by libvirt test code under `tests/qemucapabilitiesdata` and related parsers that infer supported capabilities from schema presence/flags.
- Implicit dependency on stable fixture ordering/IDs in this replies file format.

### Integration Role
- Acts as deterministic input for offline capability parsing tests (no live QEMU needed).
- Helps libvirt map QMP schema presence/feature annotations to internal capability bits for the `aarch64+hvf` matrix entry.

### Risks / Fragility
- Numeric type IDs are schema-internal and version-specific; parser logic must not over-assume ID stability across QEMU versions.
- `deprecated`/`unstable` tags can cause regressions if tests treat mere presence as production-safe support.
- This is only chunk 1/3; conclusions about full capability set are incomplete until remaining chunks (and any trailing command replies) are reviewed.
- Fixture drift risk: minor QEMU updates can change schema members/order and break strict comparisons.

### Study Notes
- In remaining chunks, verify:
  - Tail of `query-qmp-schema` and any post-schema commands/responses.
  - Whether accelerator-specific behavior (HVF vs KVM) is encoded only indirectly via command availability or via later concrete query returns.
  - Which capabilities libvirt actually derives from schema presence vs explicit runtime values.
