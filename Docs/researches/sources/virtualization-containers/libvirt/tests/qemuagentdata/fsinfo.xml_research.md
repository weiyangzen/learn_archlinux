# Research: sources/virtualization-containers/libvirt/tests/qemuagentdata/fsinfo.xml

Source group: `group-029741-dc1be3739c47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemuagentdata/fsinfo.xml`

**Purpose**
- Static libvirt domain XML fixture for tests under `qemuagentdata`, likely used to validate guest-agent filesystem info handling against a known VM hardware layout.

**Important symbols / configuration**
- Domain identity: `<name>QEMUGuest1</name>`, fixed `<uuid>c7a5fdbd-edaf-9455-926a-d65c16db1809</uuid>`.
- Runtime profile: `type='qemu'`, `arch='x86_64'`, `machine='pc'`, single vCPU, ~214 MiB RAM (`219136 KiB`).
- Boot/lifecycle: boots from `hd`; `on_poweroff=destroy`, `on_reboot=restart`, `on_crash=destroy`.
- Emulator path: `/usr/bin/qemu-system-x86_64`.
- Storage topology (key for fs mapping tests):
  - IDE disk at `/tmp/idedisk.img` as `hdc` (explicit drive address).
  - Two virtio-blk qcow2 disks: `/tmp/virtio-blk1.qcow2` → `vda`, `/tmp/virtio-blk2.qcow2` → `vdb` (explicit PCI slots `0x06`, `0x07`).
- Includes IDE controller and virtio memory balloon device.

**Dependencies**
- Consumed by libvirt test harness parsing domain XML.
- Assumes QEMU/libvirt domain schema compatibility for listed elements/attributes.
- References host file paths under `/tmp` (fixture data expectations in test environment).

**Integration role**
- Provides deterministic VM device graph so tests can correlate guest-visible filesystem/block info with domain-defined disk buses, targets, and addresses.
- Mixed IDE + virtio layout helps cover multi-bus/device-name resolution cases.

**Risks / fragility**
- Hardcoded absolute paths (`/tmp/...`) may be brittle if tests expect real files or different staging.
- Fixed PCI/drive addressing can break if test logic or schema handling changes.
- Minimal VM config may not represent newer machine types or additional controller layers.

**Study notes**
- For related tests, track how `hdc`, `vda`, `vdb` are matched to guest-agent fsinfo output.
- Compare with sibling fixtures to see if this is the “mixed bus” baseline versus single-bus variants.
- If debugging failures, verify whether tests require actual disk images versus parse-only fixtures.

