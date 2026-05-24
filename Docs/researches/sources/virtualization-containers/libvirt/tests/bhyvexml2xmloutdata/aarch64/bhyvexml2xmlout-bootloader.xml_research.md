# Research: sources/virtualization-containers/libvirt/tests/bhyvexml2xmloutdata/aarch64/bhyvexml2xmlout-bootloader.xml

Source group: `group-029685-b169821dc965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `bhyvexml2xmlout-base.xml`

**Purpose**
- Baseline expected libvirt domain XML output for `bhyve` on `aarch64` in `bhyvexml2xmlout` tests.
- Encodes a minimal bootable VM with one disk + one virtio NIC, no explicit console devices.

**Important symbols/configuration**
- `<domain type='bhyve'>`, `<type arch='aarch64'>hvm</type>`: target hypervisor + architecture.
- Boot firmware: `<loader readonly='yes' type='pflash'>fakeubootpath/u-boot.bin</loader>`.
- Fixed resources: `memory/currentMemory=219136 KiB`, `vcpu=1`.
- Deterministic PCI layout for disk (`slot 0x02`) and NIC (`slot 0x03`).
- Lifecycle policy: `on_poweroff=destroy`, `on_reboot=restart`, `on_crash=destroy`.

**Dependencies**
- libvirt bhyve XML formatter/parser test harness.
- U-Boot firmware path placeholder (`fakeubootpath/...`).
- Virtio disk image path (`/tmp/freebsd.img`) and bridge `virbr0`.

**Integration role**
- Serves as a golden output fixture for regression checks of default aarch64 bhyve XML normalization.

**Risks**
- Hardcoded file/bridge paths are environment-sensitive if used outside fixture comparison.
- Exact PCI addresses can make tests brittle if device ordering logic changes.

**Study notes**
- Compare against other fixtures to isolate behavior deltas (bootloader type/path, console device injection).


## `bhyvexml2xmlout-bootloader.xml`

**Purpose**
- Expected output variant validating explicit bootloader handling for aarch64 bhyve.

**Important symbols/configuration**
- Key delta from base: `<loader readonly='yes' type='rom'>/usr/local/share/u-boot/u-boot-bhyve-arm64/u-boot.bin</loader>`.
- Same VM topology/resources/lifecycle/network/storage as baseline.

**Dependencies**
- Host-provided U-Boot ROM path under `/usr/local/share/...`.
- Same libvirt bhyve test machinery and virtio/bridge assumptions as base.

**Integration role**
- Verifies that bootloader configuration is serialized as ROM with canonical path in this scenario.

**Risks**
- Absolute firmware path may differ across platforms/packaging layouts.
- Semantics difference between `type='pflash'` and `type='rom'` is a likely regression point.

**Study notes**
- This fixture is primarily a loader-type/path assertion; other XML parts are control variables.


## `bhyvexml2xmlout-console.xml`

**Purpose**
- Expected output variant validating bhyve serial/console device emission on aarch64.

**Important symbols/configuration**
- Adds:
- `<serial type='nmdm'>` with `master='/dev/nmdm0A' slave='/dev/nmdm0B'`, `target port='0'`.
- `<console type='nmdm'>` with same endpoints, `target type='serial' port='0'`.
- Retains baseline loader (`pflash` fake path), disk, NIC, and lifecycle behavior.

**Dependencies**
- FreeBSD `nmdm` pseudo-terminal device model and expected device node naming.
- libvirt bhyve console/serial mapping logic.

**Integration role**
- Golden fixture for round-trip/output correctness when console plumbing is requested.

**Risks**
- Device node naming (`/dev/nmdm0A/B`) is host-specific and easy to mismatch in non-fixture use.
- Serial/console port coupling (`port='0'`) can regress if target indexing logic changes.

**Study notes**
- The important assertion is dual emission of both `serial` and `console` bound to the same nmdm pair, not just presence of one node.

