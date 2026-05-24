### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00001/00004`, bytes `0-262144`)

**Purpose**
- Captured QMP conversation fixture for libvirt capability probing against **QEMU 11.0.0** on **x86_64**.
- Early handshake (`qmp_capabilities`) plus a very large `query-qmp-schema` dump used to validate libvirt’s capability parser and feature gating logic.

**Important symbols / configuration in this chunk**
- Session bootstrap:
  - `query-version` => `major:11, minor:0, micro:0`, `package:"v11.0.0"`.
  - `query-target` => `arch:"x86_64"`.
- Core schema mechanism:
  - `query-qmp-schema` returns mixed `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Type references are numeric/indirect (`arg-type: "62"`, `ret-type: "182"`), so semantic meaning comes from later object/enum definitions.
- Feature markers present in schema entries:
  - `features: ["unstable"]`, `["deprecated"]`, `["allow-write-only-overlay"]`, `["json-cli"]`, `["json-cli-hotplug"]`, etc.
- Broad command families represented (partial list from this chunk):
  - Block layer (`blockdev-*`, `block-job-*`, dirty bitmaps, exports)
  - Migration (`migrate*`, capabilities/parameters, dirty-rate controls)
  - Device/QOM (`device_add/del`, `qom-*`, `object-add/del`)
  - CPU/memory/machine queries
  - Netdev/chardev/display (VNC/SPICE)
  - Security/attestation (`sev*`, `sgx*`)
  - Newer subsystems (`cxl-*`, `vfio migration`, virtio debug `x-query-*`)

**Dependencies**
- Depends on QEMU QMP schema shape and naming for v11.0.0 x86_64.
- Consumed by libvirt test code that parses recorded replies (not shown in this chunk).
- Implicit dependency on stable interpretation of `features` annotations and enum/object definitions.

**Integration role**
- Acts as a golden input for regression tests in `qemucapabilitiesdata`.
- Lets libvirt validate:
  - command/event availability detection,
  - deprecation/unstable filtering,
  - type resolution across nested schema objects.

**Risks / fragility**
- Highly version- and arch-specific; schema churn in QEMU can invalidate expectations.
- Numeric type IDs are opaque and easy to mis-handle if parser assumptions drift.
- Presence of many `unstable`/`deprecated` APIs increases maintenance burden.
- This chunk is truncated mid-schema (ends inside enum `425`), so full type graph validation requires chunks `00002-00004`.

**Study notes**
- For analysis, first map command names -> feature flags -> type definitions.
- Track deprecated vs replacement APIs (`drive-backup` vs `blockdev-backup`, old `block-job-*` vs job APIs).
- In follow-up chunks, complete enum/object closures and confirm whether any command availability differs from prior capability snapshots.
