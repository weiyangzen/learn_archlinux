### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-00-01.0.config`
- **Purpose:** Raw PCI config-space fixture for BDF `0000:00:01.0`, copied into mocked sysfs by `virpcimock.c` when present.
- **Important config:** 4096 bytes; header decodes as `vendor=0x8086`, `device=0x4238`, class `0x028000` (network controller, other), `hdr=0x00`, capability pointer `0xc8`.
- **Dependencies:** Consumed via `pci_device_new_from_stub()` (`virpcimock.c`, config file lookup/copy path).
- **Integration role:** Stub entry is `MAKE_PCI_DEVICE("0000:00:01.0", 0x8086, 0x0044, ...)` with `netName="wlan1"`; this file provides realistic config bytes while mock metadata comes from stub fields.
- **Risks:** Config `device` (`0x4238`) differs from stub `device` (`0x0044`), so tests reading `/config` vs `/device` may intentionally diverge.
- **Study notes:** Use `xxd -g1` for header/caps and compare with `/sys/.../vendor|device|class` values emitted by the mock.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-00-02.0.config`
- **Purpose:** PCI config fixture for `0000:00:02.0`.
- **Important config:** 256 bytes; `vendor=0x8086`, `device=0x0046`, class `0x030000` (VGA), `hdr=0x00`, cap ptr `0x90`; nontrivial capability data in `0x40+`.
- **Dependencies:** Loaded by `virpcimock` config copy path.
- **Integration role:** Matches stub `MAKE_PCI_DEVICE("0000:00:02.0", 0x8086, 0x0046, ...)`; this BDF is also reused in node device/mdev test data.
- **Risks:** 256-byte image only (no extended config space); any logic expecting PCIe extended capabilities cannot be exercised here.
- **Study notes:** Good sample for “valid endpoint with capabilities, short config length”.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-00-03.0.config`
- **Purpose:** PCI config fixture for `0000:00:03.0`.
- **Important config:** 4096 bytes; `vendor=0x1180`, `device=0xe822`, class `0x080500` (system peripheral / SD host style), `hdr=0x80` (multifunction bit set), cap ptr `0x50`.
- **Dependencies:** Same `virpcimock` load path.
- **Integration role:** Stub uses `MAKE_PCI_DEVICE("0000:00:03.0", 0x8086, 0x0048, ...)`; fixture likely provides richer “real hardware” config layout than stub metadata alone.
- **Risks:** Vendor/device and class mismatch vs stub metadata can create split behavior across code paths.
- **Study notes:** Useful for testing multifunction/header parsing with extended (4KB) space.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-01-00.0.config`
- **Purpose:** NVMe-oriented PCI config fixture for `0000:01:00.0`.
- **Important config:** 4096 bytes; `vendor=0x1cc1`, `device=0x8201`, class `0x010802` (NVM controller), `hdr=0x00`, cap ptr `0x40`.
- **Dependencies:** Loaded by `virpcimock`; paired with `MAKE_PCI_DRIVER("nvme", 0x1cc1, 0x8201)`.
- **Integration role:** Backing data for NVMe tests (`disk-nvme*`, storage/qemu block JSON paths reference this BDF).
- **Risks:** Very similar to `0000-02-00.0.config`; subtle byte deltas can be overlooked in regressions.
- **Study notes:** `cmp -l 0000-01-00.0.config 0000-02-00.0.config` shows targeted differences (not wholesale copy).

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-02-00.0.config`
- **Purpose:** Second NVMe fixture for `0000:02:00.0`.
- **Important config:** 4096 bytes; same top-level IDs/class as `0000:01:00.0` (`1cc1:8201`, class `010802`), cap ptr `0x40`.
- **Dependencies:** Same loader and NVMe mock driver mapping.
- **Integration role:** Enables multi-device NVMe scenarios (multiple namespaces/controllers/paths in qemu tests).
- **Risks:** Near-duplicate content can mask accidental device conflation in tests if BDF identity isn’t asserted.
- **Study notes:** Track per-file hash/byte diffs when validating updates; do not assume exact identity.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-06-12.0.config`
- **Purpose:** PCI config fixture for SR-IOV PF-side address `0000:06:12.0` in mock topology.
- **Important config:** 256 bytes; `vendor=0x1033`, `device=0x0035`, class `0x0c0310` (USB OHCI), `hdr=0x00`, cap ptr `0x40`.
- **Dependencies:** Loaded by `virpcimock`; SR-IOV relationships are modeled mainly via stub fields (`sriovTotalvfs`, `physfn`) and sysfs links.
- **Integration role:** Works with PF/VF hostdev test flows (`0000:06:12.[1,2]` as VFs in stubs).
- **Risks:** Config bytes are USB-like while stub uses Intel NIC-style IDs; strongly indicates deliberate decoupling of mock metadata vs raw config.
- **Study notes:** For SR-IOV behavior in this mock, prioritize `physfn/virtfn` symlink logic over interpreting this config blob semantically.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-06-12.1.config`
- **Purpose:** Fixture for `0000:06:12.1` (VF in stub topology).
- **Important config:** 256 bytes; byte-identical to `0000-06-12.0.config` (same SHA-256).
- **Dependencies:** Same loader and SR-IOV mock wiring.
- **Integration role:** Distinct function/BDF behavior is driven by stub (`physfn="0000:06:12.0"`) rather than unique config bytes.
- **Risks:** Identical PF/VF config content can hide per-function parsing bugs.
- **Study notes:** Validate VF semantics via sysfs links and IOMMU group behavior, not by expecting config deltas.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0000-06-12.2.config`
- **Purpose:** Fixture for `0000:06:12.2` (second VF in stubs).
- **Important config:** 256 bytes; also byte-identical to `0000-06-12.0/.1`.
- **Dependencies:** Same as above.
- **Integration role:** Supports multi-VF attach/detach/multifunction-oriented hostdev coverage.
- **Risks:** Same-content VFs reduce ability to detect function-specific parsing defects.
- **Study notes:** Regression checks should include BDF/function identity assertions.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0001-00-00.0.config`
- **Purpose:** Bridge-domain fixture for `0001:00:00.0`.
- **Important config:** 4096 bytes; `vendor=0x1014`, `device=0x03b9`, class `0x060000` (host bridge), `hdr=0x01` (bridge header), cap ptr `0x40`.
- **Dependencies:** Loaded by `virpcimock`.
- **Integration role:** Used in multi-domain PCI hostdev scenarios (`0001:*` appears in vfio/zPCI and multifunction test args).
- **Risks:** Stub sets `.klass = 0x060400` for this BDF while config header class is `060000`; class source dependency matters.
- **Study notes:** Good file for testing domain≠0 behavior plus bridge header parsing.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0001-01-00.0.config`
- **Purpose:** First function of multifunction NIC-like device at `0001:01:00.x`.
- **Important config:** 4096 bytes; `vendor=0x8086`, `device=0x105e`, class `0x020000` (Ethernet), `hdr=0x80` (multifunction), cap ptr `0xc8`.
- **Dependencies:** Loaded by `virpcimock`; paired with `.1` sibling file.
- **Integration role:** Referenced by hostdev multifunction and pseries hostdev test args.
- **Risks:** Another metadata split: stub doesn’t set `.klass`, so `/class` file may be `0x0000` even though config class is Ethernet.
- **Study notes:** Compare with `.1` to understand per-function differences (BAR/command-region bytes and function marker bytes differ).

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0001-01-00.1.config`
- **Purpose:** Second function for `0001:01:00.1` in multifunction tests.
- **Important config:** 4096 bytes; same IDs/class family as `.0`, `hdr=0x80`, cap ptr `0xc8`; differs at selected offsets from `.0`.
- **Dependencies:** Same loader path.
- **Integration role:** Exercises pairing/ordering logic of multifunction hostdev assignment.
- **Risks:** If tests only validate one function’s bytes, `.1`-specific regressions can slip.
- **Study notes:** `cmp -l 0001-01-00.0.config 0001-01-00.1.config` highlights small but meaningful deltas.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0005-80-00.0.config`
- **Purpose:** Upstream bridge/switch fixture for `0005:80:00.0`.
- **Important config:** 4096 bytes; `vendor=0x10b5`, `device=0x8112` (PLX PCIe-to-PCI bridge family), class `0x060400`, `hdr=0x01`, cap ptr `0x40`.
- **Dependencies:** Loaded by `virpcimock`.
- **Integration role:** Forms parent side of `0005:90:01.*` topology used in multifunction hostdev addressing tests.
- **Risks:** Mostly sparse beyond early region; tests expecting deep extended-cap content won’t get it.
- **Study notes:** Combine with `0005:90:01.*` files to study bridge endpoint relationships in test topology.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0005-90-01.0.config`
- **Purpose:** Function 0 fixture for `0005:90:01.x`.
- **Important config:** 256 bytes; `vendor=0x1033`, `device=0x0035`, class `0x0c0310` (USB OHCI), `hdr=0x80` (multifunction), cap ptr `0x40`.
- **Dependencies:** Loaded by `virpcimock`.
- **Integration role:** Used in hostdev-pci-multifunction and pseries hostdev argument test sets.
- **Risks:** Function 0 has multifunction bit set, while sibling function headers differ; parser assumptions about uniform header bits may break.
- **Study notes:** Compare to `.1` and `.2` for function-level shape differences.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0005-90-01.1.config`
- **Purpose:** Function 1 fixture for same device slot.
- **Important config:** 256 bytes; `vendor=0x1033`, `device=0x0035`, class `0x0c0310`, `hdr=0x00`, cap ptr `0x40`.
- **Dependencies:** Same loader.
- **Integration role:** Distinct function in multifunction test matrix.
- **Risks:** Byte-identical to `0000-06-12.[0-2].config`; accidental coupling across unrelated BDF families is possible during fixture edits.
- **Study notes:** Hash equality check is useful here when auditing fixture churn.

### `sources/virtualization-containers/libvirt/tests/virpcitestdata/0005-90-01.2.config`
- **Purpose:** Function 2 fixture for `0005:90:01.2`.
- **Important config:** 256 bytes; `vendor=0x1033`, `device=0x00e0`, class `0x0c0320` (USB EHCI), `hdr=0x00`, cap ptr `0x40`.
- **Dependencies:** Same loader.
- **Integration role:** Completes mixed-function multifunction tuple (`.0/.1` OHCI + `.2` EHCI-like) used in hostdev address/function tests.
- **Risks:** Class/prog-if change vs `.0/.1` can expose ordering or compatibility assumptions; easy to miss if only vendor/device asserted.
- **Study notes:** This is the best file in this group for checking function-specific class/prog-if handling.
