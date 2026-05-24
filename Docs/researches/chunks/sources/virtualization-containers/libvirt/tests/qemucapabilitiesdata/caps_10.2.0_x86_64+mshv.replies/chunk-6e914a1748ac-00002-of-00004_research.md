## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (chunk `00002/00004`)

- **Purpose in this chunk:** Captures QMP reply fixtures for libvirt capability probing against QEMU 10.2.0 on `x86_64` with Hyper-V (`mshv`) available. This slice is mostly schema/type introspection plus selected capability queries.
- **Key data blocks observed:**
  - Large **QAPI type catalog** (numeric type IDs like `438..816`, arrays like `[674]`, variants via `tag`/`case`, and `meta-type` values `enum|object|array|alternate|builtin`), likely from `query-qmp-schema`.
  - `query-accelerators` result: `enabled: "mshv"`, `present: ["kvm","mshv","qtest","tcg"]`.
  - `qom-list-types` result: extensive list of machine, CPU model, bus, and device QOM types (notably `mshv-accel`, `kvm-accel`, `sev-*`, `tdx-guest`, many `pc-q35-*`/`pc-i440fx-*` machine types).
  - `device-list-properties` for `virtio-blk-pci`, `virtio-net-pci`, and start of `virtio-scsi-pci`.
- **Important symbols/configuration surfaced:**
  - Migration and block-job related enums/objects (`postcopy-*`, `dirty-bitmaps`, `multifd`, `completion-mode`, block create/options trees).
  - Confidential computing objects (`sev-guest`, `sev-snp-guest`, `tdx-guest`) and crypto/tls objects (`tls-creds-*`, `secret`, `luks` option trees).
  - Virtio PCI feature toggles in property lists (`disable-legacy`, `disable-modern`, `iommu_platform`, `packed`, `mq`, offload/hash/RSS toggles for net).
- **Dependencies implied:**
  - Depends on QEMU QMP/QOM surface and exact per-build feature set.
  - Consumed by libvirt test code that parses `.replies` fixtures to derive and validate qemu capability detection logic.
- **Integration role:** This fixture anchors regression coverage for how libvirt interprets a modern QEMU+MSHV environment, including accelerator selection, available QOM classes, and per-device property matrices.
- **Risks / fragility points:**
  - Numeric QAPI type IDs and long enum/object sets are version-specific and churn frequently across QEMU releases.
  - Presence of `unstable`/`deprecated` features can cause parser drift if libvirt assumptions are too strict.
  - Chunk is truncated mid-`virtio-scsi-pci` properties, so full property set cannot be validated from this slice alone.
- **Study notes:**
  - Cross-reference this chunk with adjacent chunks to resolve numeric type references (`type: "7xx"`) into full semantic names.
  - When auditing capability regressions, compare `query-accelerators` and `device-list-properties` deltas first; they directly affect libvirt domain XML feature mapping.

