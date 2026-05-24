# Research: sources/virtualization-containers/libvirt/tests/bhyvexml2xmloutdata/x86_64/bhyvexml2xmlout-virtio-console-multiple-controllers.xml

Source group: `group-029686-dcb8500f2100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `bhyvexml2xmlout-2-nvme-2-controllers.xml`
- **Purpose / integration role:** Golden output fixture for bhyve XML round-trip with two NVMe disks mapped to separate NVMe controllers.
- **Important config + dependencies:** `bus='nvme'` targets (`nvme0n1`,`nvme1n1`), two `<controller type='nvme'>` at PCI slots `0x02/0x03`, raw file-backed disks.
- **Risks / study notes:** Validates controller-index-to-disk-address mapping; regressions likely in PCI slot allocation or multi-controller serialization.

### `bhyvexml2xmlout-2-virtio-console-mixed-addr.xml`
- **Purpose / integration role:** Fixture for virtio-console with explicit PCI controller addresses and multiple channel endpoints.
- **Important config + dependencies:** `virtio-serial` controller (`ports='16'`), SATA disk, two unix channels at ports `1`/`2`, paths under `/var/run/libvirt/bhyve/`.
- **Risks / study notes:** Mixed address spaces (PCI + virtio-serial port addressing) can break if port bookkeeping changes.

### `bhyvexml2xmlout-4-consoles.xml`
- **Purpose / integration role:** Validates multiple serial definitions with one canonical console attachment.
- **Important config + dependencies:** ISA + SATA controllers, 4 serial devices (`nmdm` and `tcp`), single `<console>` bound to serial port `0`.
- **Risks / study notes:** Confirms console/serial pairing logic and deterministic handling of extra serial ports.

### `bhyvexml2xmlout-acpiapic.xml`
- **Purpose / integration role:** Fixture for feature pass-through of `<acpi/>` and `<apic/>`.
- **Important config + dependencies:** Explicit `<features>` section, otherwise base SATA+virtio-net layout.
- **Risks / study notes:** Guards feature-node preservation; easy regression if unsupported-feature filtering is tightened.

### `bhyvexml2xmlout-addr-isa-controller-on-slot-1.xml`
- **Purpose / integration role:** Verifies ISA controller fixed to PCI slot `0x01`.
- **Important config + dependencies:** `<controller type='isa'>` with explicit PCI address plus standard SATA/network.
- **Risks / study notes:** Ensures driver accepts low-slot ISA placement and preserves explicit user addresses.

### `bhyvexml2xmlout-addr-isa-controller-on-slot-31.xml`
- **Purpose / integration role:** Boundary-address fixture for ISA at slot `0x1f` (31).
- **Important config + dependencies:** Explicit ISA PCI address at top slot of 5-bit PCI slot range.
- **Risks / study notes:** Catches off-by-one/validation bugs in slot-range checks.

### `bhyvexml2xmlout-addr-more-than-32-sata-disks.xml`
- **Purpose / integration role:** Stress fixture for >32 SATA disks and controller spillover.
- **Important config + dependencies:** 35 file-backed SATA disks; units `0..31` on controller `0`, continuation on controller `1`; two SATA controllers on separate PCI slots.
- **Risks / study notes:** High-value for device-indexing logic; subtle target/unit naming collisions or controller rollover regressions are likely.

### `bhyvexml2xmlout-addr-multiple-sata-disks.xml`
- **Purpose / integration role:** Multi-disk SATA addressing baseline (single controller).
- **Important config + dependencies:** Three SATA disks on controller `0`, units `0/1/2`.
- **Risks / study notes:** Confirms predictable drive-unit sequencing within one controller.

### `bhyvexml2xmlout-addr-multiple-virtio-disks.xml`
- **Purpose / integration role:** Verifies explicit PCI placement for multiple virtio-blk disks.
- **Important config + dependencies:** `vda/vdb/vdc` on PCI slots `0x02/0x04/0x05`, plus virtio NIC at `0x03`.
- **Risks / study notes:** Protects against PCI slot auto-reassignment and disk/net ordering drift.

### `bhyvexml2xmlout-addr-no32devs-multiple-sata-disks.xml`
- **Purpose / integration role:** Tests distribution of SATA disks across multiple controllers without packing 32 on one.
- **Important config + dependencies:** 3 disks each assigned controller `0/1/2`; matching three SATA controllers (`0x02/0x03/0x04`).
- **Risks / study notes:** Ensures explicit controller IDs are honored over compaction heuristics.

### `bhyvexml2xmlout-addr-no32devs-single-sata-disk.xml`
- **Purpose / integration role:** Single SATA disk addressing fixture in no-32devs scenario.
- **Important config + dependencies:** Disk on controller `0`, target `0`, unit `0`; one SATA controller.
- **Risks / study notes:** Reference case for more complex no32dev layouts.

### `bhyvexml2xmlout-addr-single-sata-disk.xml`
- **Purpose / integration role:** Canonical single SATA disk mapping fixture.
- **Important config + dependencies:** Standard SATA controller at PCI `0x02`, disk drive address `controller=0,target=0,unit=0`.
- **Risks / study notes:** Useful sanity baseline for address normalization changes.

### `bhyvexml2xmlout-addr-single-virtio-disk.xml`
- **Purpose / integration role:** Canonical single virtio-blk disk PCI address fixture.
- **Important config + dependencies:** `vda` on PCI slot `0x02`, virtio NIC on `0x03`.
- **Risks / study notes:** Protects simplest virtio disk PCI mapping path.

### `bhyvexml2xmlout-base.xml`
- **Purpose / integration role:** Core bhyve domain baseline fixture used for broad comparison.
- **Important config + dependencies:** SATA root disk (`target=2`), PCI root + SATA controller + bridge interface.
- **Risks / study notes:** Any global serializer change will surface here first; treat as anchor fixture.

### `bhyvexml2xmlout-bhyveload-bootorder.xml`
- **Purpose / integration role:** Tests bhyveload-style `<os><boot dev='cdrom'/>` with disk+cdrom present.
- **Important config + dependencies:** SATA disk and readonly cdrom, boot device set at OS level.
- **Risks / study notes:** Distinguishes OS boot-dev behavior from per-device `<boot order>` handling.

### `bhyvexml2xmlout-bhyveload-bootorder1.xml`
- **Purpose / integration role:** Same topology as above but OS boot dev set to `hd`.
- **Important config + dependencies:** Disk+cdrom defined; boot preference via `<boot dev='hd'/>`.
- **Risks / study notes:** Confirms default disk-first boot serialization.

### `bhyvexml2xmlout-bhyveload-bootorder2.xml`
- **Purpose / integration role:** bhyveload boot dev `cdrom` without explicit cdrom device in output.
- **Important config + dependencies:** Only disk device present; still has `<boot dev='cdrom'/>`.
- **Risks / study notes:** Edge case for disconnected boot intent vs available devices.

### `bhyvexml2xmlout-bhyveload-bootorder3.xml`
- **Purpose / integration role:** Tests per-device boot order for cdrom when `<os><boot>` is omitted.
- **Important config + dependencies:** CDROM with `<boot order='1'/>`; disk has no boot order.
- **Risks / study notes:** Verifies precedence and persistence of device-level boot ranking.

### `bhyvexml2xmlout-bhyveload-bootorder4.xml`
- **Purpose / integration role:** Multi-device boot ordering fixture.
- **Important config + dependencies:** CDROM order `1`, disk order `2`; no `<os><boot>`.
- **Risks / study notes:** Checks sort stability and integer-order preservation across devices.

### `bhyvexml2xmlout-bhyveload-explicitargs.xml`
- **Purpose / integration role:** Baseline for bhyveload path where explicit loader args are expected elsewhere in pipeline.
- **Important config + dependencies:** Structurally close to base domain; standard SATA+virtio-net.
- **Risks / study notes:** Useful control sample when comparing loader-argument transforms.

### `bhyvexml2xmlout-blkiotune.xml`
- **Purpose / integration role:** Verifies `blkiotune` block-throttling serialization in bhyve domain XML.
- **Important config + dependencies:** Global wildcard path `*` with read/write IOPS and bytes/sec limits.
- **Risks / study notes:** Wildcard device path handling is easy to regress in schema validation.

### `bhyvexml2xmlout-commandline.xml`
- **Purpose / integration role:** Tests bhyve extension namespace and passthrough commandline args.
- **Important config + dependencies:** `xmlns:bhyve` plus `<bhyve:commandline><bhyve:arg .../>`.
- **Risks / study notes:** Namespace retention is critical; loss/canonicalization bugs can strip extension nodes.

### `bhyvexml2xmlout-console-master-slave-not-specified.xml`
- **Purpose / integration role:** Validates auto-generated nmdm master/slave paths for console/serial when unspecified.
- **Important config + dependencies:** ISA controller present; serial and console share generated UUID-based nmdm endpoints.
- **Risks / study notes:** Tests deterministic path generation and serial-console linkage.

### `bhyvexml2xmlout-console.xml`
- **Purpose / integration role:** Explicit nmdm console fixture.
- **Important config + dependencies:** Serial + console bound to `/dev/nmdm0A/B`, ISA+SATA controllers.
- **Risks / study notes:** Guards explicit endpoint preservation (no auto-rewrite).

### `bhyvexml2xmlout-custom-loader.xml`
- **Purpose / integration role:** Verifies custom non-default bootloader and bootloader args.
- **Important config + dependencies:** `<bootloader>/fizz_buzz_bazz</bootloader>` and `-X -Y -Z`; no OS boot device.
- **Risks / study notes:** Loader path/args must serialize exactly; quoting/escaping issues are common.

### `bhyvexml2xmlout-disk-cdrom-grub.xml`
- **Purpose / integration role:** GRUB-booted cdrom-only media fixture.
- **Important config + dependencies:** `bootloader=/usr/local/sbin/grub-bhyve`, single readonly cdrom on SATA.
- **Risks / study notes:** Distinguishes grub-loader flow from bhyveload `boot dev` semantics.

### `bhyvexml2xmlout-disk-cdrom.xml`
- **Purpose / integration role:** Non-GRUB cdrom boot fixture.
- **Important config + dependencies:** `<boot dev='cdrom'/>`, readonly cdrom device only.
- **Risks / study notes:** Useful contrast with grub variant for loader-selection behavior.

### `bhyvexml2xmlout-disk-virtio.xml`
- **Purpose / integration role:** Minimal virtio disk topology fixture.
- **Important config + dependencies:** File-backed `vda` on PCI slot `0x02`, virtio NIC at `0x03`.
- **Risks / study notes:** Baseline for virtio storage enablement in bhyve backend.

### `bhyvexml2xmlout-fs-9p.xml`
- **Purpose / integration role:** Tests 9p filesystem passthrough device on bhyve.
- **Important config + dependencies:** `<filesystem type='mount' accessmode='passthrough'>` with host dir `/shared/dir`, guest tag `shared_dir`, PCI address.
- **Risks / study notes:** Path/tag mapping and PCI placement for FS device are key regression points.

### `bhyvexml2xmlout-grub-bootorder.xml`
- **Purpose / integration role:** GRUB boot ordering with one prioritized disk among multiple disks.
- **Important config + dependencies:** Three SATA disks; only `hdc` has `<boot order='1'/>`; grub bootloader in use.
- **Risks / study notes:** Checks boot-order extraction under grub mode and sparse order assignment.

### `bhyvexml2xmlout-grub-bootorder2.xml`
- **Purpose / integration role:** GRUB fixture with non-consecutive/non-small boot orders.
- **Important config + dependencies:** Disk orders `111`, `22`, `3`.
- **Risks / study notes:** Ensures serializer preserves numeric values exactly, not normalized/re-ranked.

### `bhyvexml2xmlout-grub-defaults.xml`
- **Purpose / integration role:** GRUB default-layout baseline without explicit boot orders.
- **Important config + dependencies:** Single SATA disk + grub bootloader.
- **Risks / study notes:** Control case for boot-order tests.

### `bhyvexml2xmlout-input-xhci-tablet.xml`
- **Purpose / integration role:** Validates USB tablet input via XHCI controller.
- **Important config + dependencies:** `controller type='usb' model='nec-xhci'` and `<input type='tablet' bus='usb'/>`.
- **Risks / study notes:** Input device requires matching USB controller; ordering/slot conflicts may break attach logic.

### `bhyvexml2xmlout-isa-controller.xml`
- **Purpose / integration role:** Baseline explicit ISA controller fixture.
- **Important config + dependencies:** ISA on PCI slot `0x01` plus standard SATA/net.
- **Risks / study notes:** Confirms ISA node survives round-trip when explicitly present.

### `bhyvexml2xmlout-localtime.xml`
- **Purpose / integration role:** Clock offset variant fixture.
- **Important config + dependencies:** `<clock offset='localtime'/>` instead of default UTC.
- **Risks / study notes:** Timebase setting can be silently normalized; this test guards that.

### `bhyvexml2xmlout-macaddr.xml`
- **Purpose / integration role:** NIC MAC-address preservation fixture.
- **Important config + dependencies:** Explicit bridge interface MAC `52:54:00:22:ee:11`.
- **Risks / study notes:** Prevents accidental MAC regeneration during XML transformations.

### `bhyvexml2xmlout-metadata.xml`
- **Purpose / integration role:** Tests arbitrary metadata namespace passthrough.
- **Important config + dependencies:** `<metadata>` contains `app1:` and `app2:` elements with custom attrs/text.
- **Risks / study notes:** Namespace/attribute retention is critical; easy to lose in canonicalizers.

### `bhyvexml2xmlout-msrs.xml`
- **Purpose / integration role:** Feature flag fixture for unknown MSR handling.
- **Important config + dependencies:** `<features><msrs unknown='ignore'/></features>`.
- **Risks / study notes:** Protects compatibility knob serialization for CPU feature handling.

### `bhyvexml2xmlout-numa.xml`
- **Purpose / integration role:** NUMA topology fixture for bhyve with EFI firmware.
- **Important config + dependencies:** `vcpu=8`, two NUMA cells splitting CPUs/memory evenly, `os firmware='efi'`, ISA+SATA.
- **Risks / study notes:** Cross-field consistency (vcpu ranges vs NUMA cells) is key validation target.

### `bhyvexml2xmlout-nvme.xml`
- **Purpose / integration role:** Single-NVMe device fixture with queue tuning.
- **Important config + dependencies:** Disk driver includes `queues='2'` and `queue_size='256'`; dedicated NVMe controller.
- **Risks / study notes:** Queue parameters may be dropped by generic disk serializers.

### `bhyvexml2xmlout-passthru-multiple-devs.xml`
- **Purpose / integration role:** PCI passthrough stress fixture with multiple hostdevs.
- **Important config + dependencies:** `memoryBacking/locked`, `managed='no'`, three hostdev source BDFs and guest PCI addresses, localtime clock, reboot policy `destroy`.
- **Risks / study notes:** High-risk area for security/isolation; address collisions and policy defaults must remain intact.

### `bhyvexml2xmlout-serial-grub-nocons.xml`
- **Purpose / integration role:** GRUB + serial/console fixture (name suggests no console, but console exists in output).
- **Important config + dependencies:** grub bootloader, ISA controller, nmdm serial + console pair.
- **Risks / study notes:** Filename/content mismatch is noteworthy; avoid overfitting test selection by filename alone.

### `bhyvexml2xmlout-serial-grub.xml`
- **Purpose / integration role:** Standard GRUB serial-console fixture.
- **Important config + dependencies:** Same main pattern as above with nmdm serial/console.
- **Risks / study notes:** Regression detector for serial console support under grub boot path.

### `bhyvexml2xmlout-serial-tcp.xml`
- **Purpose / integration role:** TCP-backed serial console fixture.
- **Important config + dependencies:** Serial and console both bound to `127.0.0.1:12345`, protocol `raw`, ISA required.
- **Risks / study notes:** Confirms endpoint duplication semantics between serial and console nodes.

### `bhyvexml2xmlout-serial.xml`
- **Purpose / integration role:** Non-GRUB baseline for nmdm serial+console.
- **Important config + dependencies:** ISA + SATA + bridge NIC; serial/console on `/dev/nmdm0A/B`.
- **Risks / study notes:** Anchor for comparing GRUB and TCP serial variants.

### `bhyvexml2xmlout-slirp.xml`
- **Purpose / integration role:** User-mode networking (slirp) fixture.
- **Important config + dependencies:** `<interface type='user'>` with `model='e1000'` and explicit MAC.
- **Risks / study notes:** NIC model differs from usual virtio; tests backend-specific defaults for user networking.

### `bhyvexml2xmlout-sound.xml`
- **Purpose / integration role:** Audio-device serialization fixture.
- **Important config + dependencies:** `<sound model='ich7'><audio id='1'/>` plus `<audio id='1' type='oss'>` with `/dev/dsp0` IO paths.
- **Risks / study notes:** ID linkage between sound and audio backend must remain consistent.

### `bhyvexml2xmlout-virtio-console-addr.xml`
- **Purpose / integration role:** Virtio-console fixture emphasizing controller address ordering.
- **Important config + dependencies:** SATA controller at slot `0x01`, virtio-serial at `0x02`, channel on port `1`.
- **Risks / study notes:** Ensures stable placement when controller declaration order differs from base fixtures.

### `bhyvexml2xmlout-virtio-console-controllers.xml`
- **Purpose / integration role:** Multi-controller virtio-serial fixture with channels on different controllers.
- **Important config + dependencies:** Controller `0` with `ports=4`, controller `1` with `ports=16`; channels mapped to `controller=0` and `1`.
- **Risks / study notes:** Validates controller selection logic per channel, not just port index.

### `bhyvexml2xmlout-virtio-console-multiple-controllers.xml`
- **Purpose / integration role:** Capacity/overflow fixture for many virtio channels across two controllers.
- **Important config + dependencies:** 18 channels; ports `1..15` on controller `0`, overflow to controller `1` ports `1..3`.
- **Risks / study notes:** High-value for port-limit enforcement and spillover allocation behavior.

### `bhyvexml2xmlout-virtio-console.xml`
- **Purpose / integration role:** Minimal virtio-serial channel fixture.
- **Important config + dependencies:** One virtio-serial controller (`ports=16`) and one unix channel at port `1`.
- **Risks / study notes:** Baseline for all virtio-console variants.

### `bhyvexml2xmlout-virtio-rnd.xml`
- **Purpose / integration role:** Virtio RNG device fixture.
- **Important config + dependencies:** `<rng model='virtio'>` backend `/dev/random` on PCI `0x04`.
- **Risks / study notes:** Entropy backend path and PCI addressing are potential normalization loss points.

### `bhyvexml2xmlout-virtio-scsi.xml`
- **Purpose / integration role:** SCSI controller + ctl-backed disk fixture.
- **Important config + dependencies:** Disk `type='ctl'` source `/dev/cam/ctl`, `target bus='scsi'`, explicit SCSI controller at PCI `0x02`.
- **Risks / study notes:** Non-file disk source path exercises special-case device serialization.

### `bhyvexml2xmlout-vnc-autoport.xml`
- **Purpose / integration role:** VNC graphics fixture with dynamic port allocation.
- **Important config + dependencies:** EFI pflash loader, ISA + video `model='gop'`, `graphics` with `port='-1' autoport='yes'`.
- **Risks / study notes:** Autoport semantics can conflict with static-port validators.

### `bhyvexml2xmlout-vnc-password.xml`
- **Purpose / integration role:** VNC fixture with static port and auth password.
- **Important config + dependencies:** `port='5904' autoport='no' passwd='s3cr3t'`, listen on `127.0.0.1`.
- **Risks / study notes:** Sensitive-field handling; ensure no redaction/omission in expected XML fixtures.

### `bhyvexml2xmlout-vnc-resolution.xml`
- **Purpose / integration role:** Video resolution override fixture for GOP model.
- **Important config + dependencies:** No disks/network here; VNC + `<resolution x='1920' y='1080'/>`.
- **Risks / study notes:** Minimal topology isolates graphics path; good for focused regression triage.

### `bhyvexml2xmlout-vnc-vgaconf-io.xml`
- **Purpose / integration role:** VNC baseline where `vgaconf` is implicit/default.
- **Important config + dependencies:** Standard disk/net + graphics + GOP video, no `<driver vgaconf=...>`.
- **Risks / study notes:** Comparison baseline against explicit `on/off` variants.

### `bhyvexml2xmlout-vnc-vgaconf-off.xml`
- **Purpose / integration role:** Explicitly disables VGA config behavior.
- **Important config + dependencies:** `<video><driver vgaconf='off'/>...`.
- **Risks / study notes:** Boolean-like tri-state (`implicit/on/off`) handling is a common serializer edge.

### `bhyvexml2xmlout-vnc-vgaconf-on.xml`
- **Purpose / integration role:** Explicitly enables VGA config behavior.
- **Important config + dependencies:** `<driver vgaconf='on'/>` with same VNC/GOP stack.
- **Risks / study notes:** Pairs with `off` and implicit cases to verify exact attribute round-trip.

### `bhyvexml2xmlout-vnc-wait-no.xml`
- **Purpose / integration role:** VNC startup behavior fixture with non-blocking wait.
- **Important config + dependencies:** `graphics ... wait='no'`.
- **Risks / study notes:** Wait flag may be silently defaulted; this fixture catches that.

### `bhyvexml2xmlout-vnc-wait.xml`
- **Purpose / integration role:** VNC startup behavior fixture with blocking wait.
- **Important config + dependencies:** `graphics ... wait='yes'`.
- **Risks / study notes:** Complements wait-no fixture; validates explicit yes/no persistence.

### `bhyvexml2xmlout-vnc.xml`
- **Purpose / integration role:** Canonical static-port VNC fixture.
- **Important config + dependencies:** EFI loader, VNC `5904`, GOP video at PCI `0x04`.
- **Risks / study notes:** Core baseline for the entire VNC test family.

### `bhyvexml2xmlout-wired.xml`
- **Purpose / integration role:** Tests memory locking (`wired`) behavior in bhyve domain.
- **Important config + dependencies:** `<memoryBacking><locked/></memoryBacking>` with standard SATA + virtio-net stack.
- **Risks / study notes:** Critical for passthrough/real-time scenarios; loss of `locked` can cause runtime failures or degraded determinism.

