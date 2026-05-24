# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_firmware.c

Source group: `group-029630-aaebea81ce7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_firmware.c`

- **Purpose:** Implements QEMU firmware descriptor handling end-to-end: parse/format JSON firmware metadata, match descriptors against a domain definition, select firmware (modern descriptors first, then legacy CODE:NVRAM pairs, then custom fallback), and fill missing loader/NVRAM/varstore fields.
- **Important symbols/configuration:**  
  - Enums: `qemuFirmwareOSInterface`, `qemuFirmwareFlashMode`, `qemuFirmwareDevice`, `qemuFirmwareFeature`.  
  - Core model: `struct _qemuFirmware` with interfaces, mapping (`flash`/`memory`), targets (arch+machine globs), features.  
  - Hard limit: `DOCUMENT_SIZE` = 1 MiB per JSON descriptor.
  - Selection entrypoints: `qemuFirmwareFillDomain()`, `qemuFirmwareGetSupported()`.
- **Key logic:**  
  - Parsing/formatting symmetry via `qemuFirmwareParse()` / `qemuFirmwareFormat()` plus per-section helpers.  
  - Matching pipeline in `qemuFirmwareMatchDomain()` checks interface, path constraints, machine+arch glob, PM states (S3/S4), Secure Boot/enrolled keys policy, SMM/loader secure behavior, flash-vs-memory loader constraints, and confidential-compute features (SEV/SEV-ES/SEV-SNP/TDX).  
  - Domain mutation via `qemuFirmwareEnableFeaturesModern()` and post-processing in `qemuFirmwareEnsureNVRAM()` / `qemuFirmwareEnsureVarstore()`.
- **Dependencies/integration role:**  
  - Heavy integration with domain model (`virDomainDef`, loader/varstore/security structs), QEMU caps (`virQEMUCapsArch*`), JSON and file helpers, storage format enums, and driver config paths (`nvramDir`, `varstoreDir`).  
  - Called during domain post-parse/start flows to make firmware config explicit and compatible with host descriptor inventory.
- **Risks/edge cases:**  
  - Strict matching can reject otherwise bootable configs when format/readonly/stateless flags are slightly mismatched.  
  - Unknown firmware features are ignored (forward-compatible, but may hide operator mistakes).  
  - Descriptor size cap (1 MiB) may silently skip oversized files.  
  - `qemuFirmwareMatchDomain()` returns `bool` but contains `return -1` on enum-range error; in C this is truthy, so correctness relies on that branch being unreachable.
- **Study notes:**  
  - Treat as three layers: descriptor I/O, match policy engine, domain autofill side effects.  
  - Best follow-up files are callers in QEMU domain/process startup and XML validation paths to see when `abiUpdate` flips and how legacy compatibility is preserved.

---

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_firmware.h`

- **Purpose:** Public interface for firmware-selection subsystem used by other QEMU driver modules.
- **Important symbols/configuration:**  
  - Opaque `qemuFirmware` type and lifecycle (`qemuFirmwareFree`, autoptr cleanup).  
  - APIs: parse/format descriptor, fetch descriptor paths, fill domain firmware config, report supported firmware/features.  
  - `G_STATIC_ASSERT(VIR_DOMAIN_OS_DEF_FIRMWARE_LAST <= 64)` protects bitmap packing assumptions in support reporting.
- **Dependencies/integration role:**  
  - Exposes only high-level operations; hides descriptor internals from callers.  
  - Couples to `domain_conf`, `qemu_conf`, `virarch`, `virfirmware`.
- **Risks/edge cases:**  
  - API consumers must respect ownership conventions (`virFirmware ***fws`, `size_t *nfws`) and free correctly.  
  - Bitmap-based feature signaling depends on enum stability.
- **Study notes:**  
  - Use this header as the contract map; implementation detail lives fully in `qemu_firmware.c`.

---

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_hostdev.c`

- **Purpose:** QEMU-specific orchestration wrappers for host device lifecycle around VM execution: mark active, prepare (detach/claim/setup), and reattach (release/restore).
- **Important symbols/configuration:**  
  - Main orchestration functions:  
    - Update: `qemuHostdevUpdateActiveDomainDevices()`  
    - Prepare: `qemuHostdevPrepareDomainDevices()`  
    - Reattach: `qemuHostdevReAttachDomainDevices()`  
  - Device classes covered: NVMe disks, PCI, USB, SCSI, SCSI vhost, mediated devices (mdev).  
  - Mediated-device gate: checks `QEMU_DEV_VFIO` exists before allowing mdev assignment.
- **Dependencies/integration role:**  
  - Thin adapter over shared hostdev manager (`virHostdev*` APIs), passing QEMU driver identity and domain name/UUID/device arrays.  
  - Integrates into domain start/stop/recovery flows so global hostdev state tracks per-domain assignment.
- **Risks/edge cases:**  
  - Sequential prepare/update means partial success is possible before a later failure; rollback responsibility is external.  
  - VFIO prerequisite check for mdev is binary and host-state dependent.  
  - Behavior depends on `def->nhostdevs`/`def->ndisks`; missing counts can skip necessary handling.
- **Study notes:**  
  - This file is intentionally policy-light; real complexity is in `virhostdev` manager internals and callers’ error-unwind paths.

---

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_hostdev.h`

- **Purpose:** Declares QEMU hostdev lifecycle API used by other QEMU driver code.
- **Important symbols/configuration:**  
  - Function families mirror implementation phases: `UpdateActive*`, `Prepare*`, `ReAttach*`, plus domain-level aggregators.
- **Dependencies/integration role:**  
  - Exposes only QEMU-facing wrapper signatures while centralizing device-type coverage in one header.
- **Risks/edge cases:**  
  - Consistency risk if new hostdev class is added in implementation but not reflected across all three phases/API declarations.
- **Study notes:**  
  - Read together with `qemu_hostdev.c`; header mainly serves call-site discoverability and compile-time contract.

