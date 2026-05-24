## CHUNK Notes: [`caps_11.0.0_aarch64.replies`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies)

### Purpose
This chunk is a captured QMP conversation fixture used by libvirt tests for QEMU capability detection on `aarch64`, specifically QEMU `11.0.0` (`package: v11.0.0`).  
It includes:
1. QMP handshake (`qmp_capabilities`)
2. Version/target probes (`query-version`, `query-target`)
3. A very large `query-qmp-schema` response (commands/events/types)

### Important Symbols / Configuration
- Version identity:
  - `qemu.major=11`, `minor=0`, `micro=0`
  - `arch="aarch64"`
- Schema structure:
  - Top-level command/event entries with `name`, `meta-type`, `arg-type`, `ret-type`
  - Type graph includes builtins (`str`, `int`, `bool`, `any`) plus many numeric type IDs (`"0"`, `"1"`, …)
- Feature annotations to track:
  - `"deprecated"` (e.g., some block job and NBD commands)
  - `"unstable"` (many `x-*` commands/features)
  - Command flags like `allow-oob`, and features like `json-cli`, `json-cli-hotplug`
- Capability-heavy domains visible in this chunk:
  - Block layer (`blockdev-*`, snapshot/backup/mirror/bitmap)
  - Migration (`migrate*`, `query-migrate*`, dirty-rate controls)
  - Device/QOM/object management (`device_add`, `object-add`, `qom-*`)
  - Network/display/input/TPM/SEV/SGX/CXL/virtio debug query families

### Dependencies
- Depends on QEMU’s QMP schema output format and naming.
- Consumed by libvirt test logic that parses replies under `tests/qemucapabilitiesdata`.
- Implicit dependency on deterministic fixture content (ordering and exact fields matter for tests).

### Integration Role
Acts as a golden test dataset for validating libvirt’s understanding of QEMU 11.0.0 capabilities on `aarch64`.  
When libvirt capability parsing changes, this fixture helps catch regressions in:
- Feature detection
- Command availability handling
- Deprecated/unstable feature treatment

### Risks
- Fixture staleness vs upstream QEMU schema changes can cause false test failures or missed new capabilities.
- Numeric type IDs are dense/opaque; parser assumptions on ID mapping or ordering can be brittle.
- Presence of unstable/deprecated features requires careful filtering logic in tests.
- This is only chunk `1/3`; conclusions about full schema coverage should be deferred until remaining chunks are reviewed.

### Study Notes
- Prioritize tracing how libvirt maps:
  - `query-version` + `query-target` identity
  - `query-qmp-schema` entries into internal capability flags
- Pay attention to architecture-relevant commands (`query-gic-capabilities`, `aarch64` branches in typed unions).
- In later chunks, verify schema completion and look for:
  - Tail of enum/type definitions
  - Any machine-type or accelerator-specific details not present yet.
