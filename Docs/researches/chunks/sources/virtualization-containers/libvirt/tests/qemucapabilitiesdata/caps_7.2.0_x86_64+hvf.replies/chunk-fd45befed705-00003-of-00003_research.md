### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (chunk `fd45befed705-00003-of-00003`)

**Purpose**
- This chunk is a recorded QMP reply fixture used by libvirt capability tests.
- It captures late-stage capability probing outputs for a QEMU 7.2.0 x86_64 target (including machine models, CPU models, CPU expansion, and CLI option schema).

**Important symbols / configuration seen**
- Request/response IDs like `libvirt-41`…`libvirt-51`, then another sequence restarting at `libvirt-1`…`libvirt-5`.
- Large CPU property/type map (bool/int/string/enum-like types) including virtualization/security flags (`vmx-*`, `svm`, `spec-ctrl`, `ssbd`, `taa-no`, `arch-capabilities`, Hyper-V flags, etc.).
- `query-machines` output with many `pc-i440fx-*` and `pc-q35-*` variants, `microvm`, `none`, aliases (`pc`, `q35`), `is-default`, `cpu-max`, and NUMA support flags.
- `qom-list-properties` for `none-machine` and `generic-pc-machine`, exposing machine tunables (`acpi`, `smm`, `vmport`, `hpet`, firmware/memory/kernel params, SGX EPC field, etc.).
- `query-cpu-definitions` returns model catalog with `alias-of`, `migration-safe`, `deprecated`, and `unavailable-features`.
- `query-command-line-options` returns per-option parameter schema (`machine`, `drive`, `spice`, `vnc`, `chardev`, `fsdev`, etc.).
- Capability error paths are explicitly recorded:
  - `query-sev-capabilities` -> `/dev/sev` missing.
  - `query-sgx-capabilities` -> SGX not enabled in KVM.
- CPU expansion probes for `host`/`max` with detailed resolved `props`, including `migratable` toggles and `hv-passthrough`.

**Dependencies**
- Depends on QEMU QMP command set and its exact JSON shape for this version.
- Depends on libvirt test harness logic that replays/parses `.replies` files by command ID.
- Implicitly depends on accelerator/host context reflected in expansion and feature availability (e.g., many `vmx-*` false, AMD vendor string, KVM/SGX/SEV error outputs).

**Integration role in libvirt**
- Serves as deterministic input for qemu capability detection tests.
- Validates libvirt handling of:
  - machine-type enumeration and defaults,
  - CPU model aliasing and migration safety metadata,
  - CPU feature expansion semantics,
  - unsupported capability probing (SEV/SGX failures),
  - command-line option discovery surface.

**Risks / fragility**
- Highly version-sensitive: field names, option schemas, feature lists, and ordering can change across QEMU releases.
- Host-influenced CPU expansion snapshots can drift and cause fixture mismatch.
- Duplicate/variant feature naming (`sse4.2`, `sse4_2`, `sse4-2`, etc.) increases parser normalization risk.
- Error-string assertions are brittle if upstream wording changes.

**Study notes**
- Compare this chunk’s `query-cpu-definitions` blocks (`libvirt-45` vs later `libvirt-2`) to understand multi-pass probing differences.
- Track where libvirt normalizes feature aliases and filters `unavailable-features`.
- Verify how tests key responses when IDs restart (`libvirt-1`) within the same fixture file.

