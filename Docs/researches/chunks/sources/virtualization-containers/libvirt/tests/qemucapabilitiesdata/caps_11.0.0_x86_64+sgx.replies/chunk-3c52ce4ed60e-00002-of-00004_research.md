### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk `00002/00004`)

**Purpose**  
This chunk is a recorded QMP transcript used by libvirt tests to emulate a QEMU 11.0.0 x86_64 host (with SGX-related capability coverage). It feeds deterministic capability parsing in `qemucapabilities` tests without running live QEMU.

**Important symbols / configuration observed**  
- Massive `query-qmp-schema` payload (IDs/types ~`426`–`817`) defining enums, objects, alternates, variants, feature flags (`deprecated`, `unstable`, `confidential-guest-reset`), and block/network/audio/chardev/migration/confidential-guest structures.
- `query-accelerators` result:
  - `enabled: "kvm"`
  - `present: ["kvm","mshv","qtest","tcg"]`
- `qom-list-types` result includes a broad device/type inventory:
  - machine types (`pc-i440fx-*`, `pc-q35-*`, `microvm-machine`, `none-machine`, etc.)
  - CPU models (many Intel/AMD generations)
  - confidential guest objects (`sev-guest`, `sev-snp-guest`, `tdx-guest`)
  - SGX-relevant presence: `sgx-epc`
  - storage/network/virtio/vhost/tls/authz/chardev object families.
- `device-list-properties` for `virtio-blk-pci` and start of `virtio-net-pci` show property defaults and tunables (PCIe flags, modern/legacy toggles, queue settings, iothread mapping, discard/write-zeroes, error policy, etc.).

**Dependencies and integration role**  
- Depends on libvirt test harness that replays `.replies` files as fake monitor responses.  
- Closely coupled to libvirt’s QMP schema parsing and capability detection logic: accelerator support, QOM type discovery, per-device property probing, feature gating.

**Risks / maintenance concerns**  
- Very version-sensitive: QEMU schema/type/property drift can break tests if fixtures are stale.
- Numeric schema type IDs are opaque and hard to diff/review semantically.
- Truncated/partial chunk context means cross-references to earlier/later IDs are unresolved here.
- Unstable/deprecated markers require careful handling to avoid false positives in capability checks.

**Study notes**  
- Treat this file as a golden capture, not hand-authored spec.
- For understanding libvirt behavior, correlate:
  1. QMP command IDs (`libvirt-4`..`libvirt-8`)  
  2. parsed capability flags in libvirt test expectations  
  3. specific device/property probes (`virtio-blk-pci`, `virtio-net-pci`) that drive XML/QEMU command-line decisions.
