# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies/chunk-79462a84389f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies/chunk-79462a84389f-00002-of-00003_research.md` |
| 3 | 524288-670892 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies/chunk-79462a84389f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-79462a84389f-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies` (chunk 1/3)

### Purpose
This is a libvirt test fixture capturing QMP request/response traffic for a QEMU `8.1.0` `s390x` target.  
In this chunk, libvirt negotiates `qmp_capabilities`, queries version/arch, then receives a very large `query-qmp-schema` payload.

### Important symbols and configuration seen
- Handshake/query sequence with stable IDs:
  - `libvirt-1`: `qmp_capabilities`
  - `libvirt-2`: `query-version` → `major=8, minor=1, micro=0`, `package=v8.1.0`
  - `libvirt-3`: `query-target` → `arch=s390x`
  - `libvirt-4`: `query-qmp-schema`
- Schema content includes:
  - `meta-type` categories: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature flags on members/commands: `deprecated`, `unstable`.
  - Capability-sensitive fields such as `allow-oob` (e.g., `migrate-recover`, `migrate-pause`, `yank`, `query-yank`).
- Large command families present in this chunk:
  - Block layer (`blockdev-*`, `block-job-*`, `query-block*`, bitmap APIs)
  - Migration (`migrate*`, `query-migrate*`, dirty-rate/dirty-limit)
  - Device/object model (`device_add/del`, `object-add/del`, `qom-*`)
  - Networking/chardev/display/input/TPM/VNC

### Dependencies and integration role
- Depends on QEMU QMP schema shape and libvirt’s schema parser behavior.
- Serves as a golden input for libvirt capability-detection tests (`qemucapabilitiesdata`), especially for version+arch-specific behavior (`8.1.0` + `s390x`).
- Numeric schema type IDs (`"1"`, `"176"`, etc.) imply libvirt code must resolve by name/reference, not by semantic labels alone.

### Risks and gotchas
- Fixture drift risk: any QEMU schema change (new/removed commands or feature flags) can break expectations.
- Arch-specific skew risk: `s390x`-specific capabilities may differ from x86 fixtures; cross-arch assumptions in tests can cause false failures.
- Compatibility risk around `deprecated`/`unstable` items if tests treat them as hard requirements.
- This is only chunk 1/3; type/object definitions are incomplete here, so full schema conclusions must wait for remaining chunks.

### Study notes
- Continue with chunks 2/3 and 3/3 to confirm full schema closure and any trailing responses.
- When mapping to libvirt capability bits, prioritize:
  - command presence/absence,
  - `features` flags,
  - arch-specific enum/object variants (not just top-level command names).
- Useful follow-up comparison: same-version non-`s390x` fixture to isolate arch-specific deltas.

### Chunk 2: `chunk-79462a84389f-00002-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies` (chunk `00002/00003`)

**Purpose**
- This chunk is a captured QMP/QOM capability transcript for `qemu 8.1.0` on `s390x`, used by libvirt tests to emulate host capability probing without launching real QEMU.
- It mixes large QAPI type-schema fragments (numbered type IDs) with command/reply samples like `query-kvm`, `qom-list-types`, `device-list-properties`, `qom-list-properties`, and `query-machines`.

**Important symbols/configuration observed**
- Massive anonymous/numbered QAPI type map (`457`..`752` in this chunk), including:
  - Memory backend/NUMA-related objects and enums (`HostMemPolicy`-like values, memory device info, HMAT/cache descriptors).
  - Block/image/encryption schema (`qcow2`, `vmdk`, `luks`, `rbd`, preallocation, cipher/hash/iv enums).
  - Chardev/net/socket/address enums and object unions.
  - Input/audio/keycode enums and event payload types.
- `query-kvm` reply shows virtualization accel availability: `enabled: true`, `present: true`.
- `qom-list-types` reply enumerates many `s390-ccw-virtio-*` machines, `s390x-cpu` models, virtio/vhost/vfio devices, and backend objects.
- `device-list-properties` captures per-device tunables for both PCI and CCW variants:
  - `virtio-blk-*`, `virtio-net-*`, `virtio-scsi-*`, `virtio-gpu-*`, `virtio-balloon-*`, `virtio-iommu-pci`, `vhost-user-fs-device`, `vfio-pci`, `usb-storage`, `scsi-hd`.
  - Frequent feature flags: `packed`, `event_idx`, `indirect_desc`, `queue_reset`, `iommu_platform`, `disable-modern`, `disable-legacy`, plus `x-*` internal/unstable knobs.
- Some probes intentionally fail with `DeviceNotFound` (`ide-hd`, `PIIX4_PM`, `kvm-pit`, `usb-host`) and some are marked as not collected for this tuple (`scsi-block`, `scsi-generic`).

**Dependencies**
- Depends on libvirt test harness/parsers that consume `.replies` fixtures under `qemucapabilitiesdata`.
- Semantically depends on QEMU QMP/QOM command contracts and type system behavior for 8.1.0/s390x.
- Device-property sections depend on specific machine/arch support (`ccw` on s390x vs common PCI types).

**Integration role in libvirt**
- Acts as a golden capability snapshot for regression tests in capability detection and domain XML feature translation.
- Helps libvirt validate:
  - Which machines/devices are exposed on s390x.
  - Which properties should be accepted/rejected for each device model.
  - Handling of missing/unsupported probes without hard failure.

**Risks / gotchas**
- Numbered type IDs are opaque and brittle for human maintenance; cross-reference errors are easy.
- `x-*`, `unstable`, and `deprecated` fields are version-sensitive; tests can break on QEMU minor changes.
- “Not collected” vs true absence can blur semantics if test expectations are too strict.
- This is a partial chunk; global conclusions about full file ordering/completeness should wait for chunks 1 and 3.

**Study notes**
- Map capabilities by command family:
  - Schema (`query-qmp-schema`-style block) → type universe.
  - `qom-list-types` → available object/device classes.
  - `device-list-properties` → per-class knobs/defaults.
  - `query-machines` → machine-version matrix.
- For s390x, prioritize CCW variants and `s390-ccw-virtio-*` machine lineage when interpreting libvirt behavior.
- Treat explicit probe errors as meaningful capability signals, not noise.

### Chunk 3: `chunk-79462a84389f-00003-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.replies` (chunk 3/3)

### Purpose
This chunk is a captured QMP reply fixture for s390x in libvirt tests, recording capability discovery output (`query-machines`, `query-cpu-definitions`, `query-command-line-options`, `qom-list-properties`, `query-cpu-model-expansion`).

### Important symbols / configuration
- **Machine inventory**:
  - Many `s390-ccw-virtio-*` versions listed; `s390-ccw-virtio-8.1` is default and aliased as `s390-ccw-virtio`.
  - Repeated invariants: `cpu-max: 248`, `acpi: false`, `numa-mem-supported: false`, `default-ram-id: s390.ram`.
  - Special machines: `none` and `x-remote` (`cpu-max: 1`, non-hotpluggable).
- **Machine property schema** (`qom-list-properties` for `none-machine`):
  - Core knobs: `kernel`, `initrd`, `dtb`, `append`, `memory`, `smp`, `memory-backend`, `dump-guest-core`, `confidential-guest-support`.
- **CPU definitions**:
  - Large catalog (`z*`, `gen15*`, `gen16*`, `host`, `max`, `qemu`) with:
    - `static` vs non-static variants,
    - `migration-safe` flags,
    - long `unavailable-features` lists.
  - `host` and `max` are marked `migration-safe: false`.
- **CPU model expansion**:
  - Static expansion of both `host` and `max` resolves to `gen15a-base` with explicit feature props (`true/false`).
- **CLI option schema** (`query-command-line-options`):
  - Broad options captured (`machine`, `drive`, `chardev`, `vnc`, `smp-opts`, `memory`, etc.), including s390x-relevant machine params like `loadparm`, `aes-key-wrap`, `dea-key-wrap`.

### Dependencies
- Depends on QEMU’s QMP command set and s390x target feature naming.
- Depends on exact QEMU version/build-time feature exposure (output content/order/feature lists).

### Integration role in libvirt
- Acts as a golden input for libvirt capability parsers/tests.
- Validates handling of:
  - machine default/alias selection,
  - CPU model safety/static metadata,
  - feature blacklist parsing (`unavailable-features`),
  - option/property schema extraction.

### Risks / fragility
- Highly version-sensitive: upstream QEMU can change model lists, feature names, ordering, defaults.
- Very large `unavailable-features` arrays increase maintenance burden and can hide subtle parser regressions.
- Mixed captures show different `default-cpu-type` values (`host-s390x-cpu` vs `qemu-s390x-cpu`) across sections, which is easy to mis-assume as uniform.
- Duplicate-looking fields in options (for example repeated `werror` in `drive`) can cause parser edge cases if dedup logic is weak.

### Study notes
- Treat this as a **snapshot contract**, not normative architecture semantics.
- When reviewing failures, diff these high-churn areas first:
  1. default machine and alias fields,
  2. CPU model `migration-safe/static` flags,
  3. `unavailable-features` content,
  4. command-line option parameter sets/types.
