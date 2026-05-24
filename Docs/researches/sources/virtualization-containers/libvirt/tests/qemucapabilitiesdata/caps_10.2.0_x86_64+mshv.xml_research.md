# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.xml

Source group: `group-029756-1aeafcee67db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.xml`

### Purpose
Static libvirt test fixture capturing **QEMU 10.2.0 x86_64 capability discovery output** for an `mshv` environment (plus `tcg` fallback), used to validate libvirt’s QEMU capability parsing and compatibility logic.

### Important Symbols / Configuration
- Top-level identity: `package=v10.2.0`, `version=10002000`, `arch=x86_64`, emulator path.
- Large `<flag name='...'>` set: device, migration, memory backend, IOMMU, crypto, display, block/network, confidential guest, stats/query features.
- Dual accelerator capability blocks:
  - `<hostCPU type='mshv' ...>` with extensive CPU feature properties (many `migratable='yes'`).
  - `<hostCPU type='tcg' ...>` with reduced feature set and many disabled booleans.
- CPU model catalog per accelerator:
  - `usable='yes'`/`usable='no'` with explicit `<blocker>` features for unsupported models.
  - Includes legacy, Intel server/client generations, AMD EPYC families, and synthetic models (`host`, `base`, `max`).
- Machine types per accelerator:
  - `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, with `maxCpus`, deprecation flags, default aliases (`pc`, `q35`).
- Hyper-V section: `<hypervCapabilities supported='yes'>` with selected caps and direct modes off.

### Dependencies
- Depends on QEMU’s capability/QMP schema and naming at 10.2.0.
- Consumed by libvirt test code under `tests/qemucapabilities*` (parser/normalization/compat checks).
- Tightly coupled to accelerator-specific behavior (`mshv` vs `tcg`).

### Integration Role
Acts as a regression baseline so libvirt can:
- detect newly added/removed flags,
- validate CPU model usability/blocker reasoning,
- verify machine-type defaults/deprecations,
- ensure Hyper-V and accelerator feature handling remains stable.

### Risks
- **Brittleness to QEMU renames/additions**: any flag/property string drift can break tests.
- **Synthetic/non-physical combinations** (e.g., broad VMX/SVM-style feature mix, `model-id` string) may be intentionally artificial; unsafe to treat as real hardware truth.
- Large surface area increases maintenance cost when upstream QEMU expands CPU/machine matrices.

### Study Notes
- Read in layers: global flags -> hostCPU properties -> CPU model usability/blockers -> machine tables.
- Compare `mshv` vs `tcg` to understand acceleration-sensitive gating.
- Blocker lists are the key artifact for why a CPU model is rejected in emulated mode.


