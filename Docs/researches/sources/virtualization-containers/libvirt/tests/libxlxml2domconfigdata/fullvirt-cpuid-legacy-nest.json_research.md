# Research: sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-cpuid-legacy-nest.json

Source group: `group-029726-d63606d71004`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-hvm.json`
- **Purpose:** Baseline Xen HVM libxl domain config fixture (JSON side of conversion test).
- **Important symbols/config:** `c_info.type=hvm`, `b_info.type.hvm` (`pae`, VNC on, SDL off, boot `c`), `device_model=/bin/true`, one `qdisk` `hda`, bridged NIC (`vif_ioemu`), `on_reboot=restart`.
- **Dependencies/integration:** Depends on Xen/libxl schema fields and qemu device model semantics; paired with `basic-hvm.xml` to validate mapping.
- **Risks/study notes:** Booleans are stringified (`"True"/"False"`), easy source of parser mismatch.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-hvm.xml`
- **Purpose:** Expected libvirt Xen HVM XML for baseline config.
- **Important symbols/config:** `<os><type>hvm</type><loader>...hvmloader</loader>`, `<features><apic/><acpi/><pae/>`, `<graphics type='vnc' autoport='yes' listen='0.0.0.0'/>`.
- **Dependencies/integration:** Exercises libxl->libvirt XML translation for core VM, disk, NIC, graphics.
- **Risks/study notes:** Uses default-ish values (no explicit disk bus/driver type attrs beyond name), useful as canonical “minimal fullvirt” reference.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-pv.json`
- **Purpose:** Baseline Xen PV libxl JSON fixture.
- **Important symbols/config:** `c_info.type=pv`, `type.pv.bootloader=pygrub`, disk `xvda`, NIC `nictype=vif`.
- **Dependencies/integration:** Tests PV path (no HVM device model/graphics reliance).
- **Risks/study notes:** Includes `vfbs/vkbs` in JSON but PV XML fixture does not model extra input devices beyond graphics.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-pv.xml`
- **Purpose:** Expected libvirt XML for basic PV guest.
- **Important symbols/config:** `<bootloader>pygrub</bootloader>`, `<type ... machine='xenpv'>linux</type>`, `xvda` disk, bridge NIC, VNC graphics.
- **Dependencies/integration:** Verifies PV-specific OS typing and bootloader serialization.
- **Risks/study notes:** Confirms conversion keeps PV while still allowing graphics stanza.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-pvh.json`
- **Purpose:** Baseline PVH libxl JSON fixture.
- **Important symbols/config:** `c_info.type=pvh`, explicit `kernel` and `ramdisk`, single disk/NIC, no vfb/vkb.
- **Dependencies/integration:** Covers PVH-specific boot path.
- **Risks/study notes:** Shares UUID with PV fixture; safe for isolated tests but confusing if reused globally.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/basic-pvh.xml`
- **Purpose:** Expected libvirt XML for PVH guest.
- **Important symbols/config:** `<type ... machine='xenpvh'>xenpvh</type>`, `<kernel>`, `<initrd>`, no graphics block.
- **Dependencies/integration:** Validates kernel/initrd mapping from libxl PVH fields.
- **Risks/study notes:** Distinguishes PVH from PV by machine/type string, critical for launch mode.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/cpu-shares-hvm.json`
- **Purpose:** HVM fixture adding scheduler weight.
- **Important symbols/config:** `sched_params.weight=1500` on otherwise basic HVM shape.
- **Dependencies/integration:** Tests libxl scheduler field translation to libvirt cputune.
- **Risks/study notes:** Weight semantics backend-specific; this fixture asserts direct numeric pass-through.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/cpu-shares-hvm.xml`
- **Purpose:** Expected XML for CPU shares mapping.
- **Important symbols/config:** `<cputune><shares>1500</shares></cputune>`.
- **Dependencies/integration:** Confirms scheduler weight lands in libvirt CPU tuning section.
- **Risks/study notes:** Useful regression guard for scheduler parsing changes.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/efi-hvm.json`
- **Purpose:** HVM fixture for OVMF/UEFI boot.
- **Important symbols/config:** `type.hvm.bios=ovmf`, `system_firmware=/usr/share/qemu/ovmf-x86_64-xen.bin`.
- **Dependencies/integration:** Tests firmware-aware loader conversion.
- **Risks/study notes:** Firmware path is host-specific; fixture assumes known Xen/QEMU layout.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/efi-hvm.xml`
- **Purpose:** Expected XML for EFI HVM guest.
- **Important symbols/config:** `<loader readonly='yes' type='pflash'>...ovmf...</loader>`.
- **Dependencies/integration:** Verifies BIOS/firmware fields convert into pflash loader semantics.
- **Risks/study notes:** Loader attributes (`readonly`, `type`) are easy to regress if parser normalizes loosely.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-acpi-slic.json`
- **Purpose:** Fullvirt HVM fixture with ACPI SLIC table injection.
- **Important symbols/config:** `type.hvm.acpi_firmware=/path/to/slic.dat`, `nographic=True`, `vga.kind=none`, block backend `phy`.
- **Dependencies/integration:** Targets advanced ACPI table serialization.
- **Risks/study notes:** Missing NIC/graphics intentionally; verifies headless fullvirt behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-acpi-slic.xml`
- **Purpose:** Expected XML for ACPI SLIC-enabled fullvirt guest.
- **Important symbols/config:** `<os><acpi><table type='slic'>...</table></acpi></os>`, block disk with `<driver name='phy' type='raw'/>`, PS/2 input devices.
- **Dependencies/integration:** Validates ACPI table emission and fullvirt device defaults.
- **Risks/study notes:** Clock uses variable/utc basis form, not plain `offset='utc'`; important variant.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-cpuid-legacy-nest.json`
- **Purpose:** HVM cpuid policy fixture with legacy nested HVM placement (`type.hvm.nested_hvm`).
- **Important symbols/config:** `cpuid` mask on leaf 1 (`ecx`, `edx`), `nested_hvm=False`, headless settings.
- **Dependencies/integration:** Exercises cpuid-mask parsing plus legacy nesting key.
- **Risks/study notes:** `x` wildcard bitmask format is fragile; parser must preserve bit positions exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-cpuid-legacy-nest.xml`
- **Purpose:** Expected XML for cpuid feature policy mapping.
- **Important symbols/config:** `<cpu mode='host-passthrough'>` with `forbid pni`, `forbid vmx`, `require tsc`.
- **Dependencies/integration:** Confirms cpuid bitmasks convert to named CPU feature policies.
- **Risks/study notes:** Feature-name resolution is architecture-dependent; this fixture anchors x86 behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-cpuid.json`
- **Purpose:** Same cpuid scenario using newer top-level `nested_hvm`.
- **Important symbols/config:** `nested_hvm=False` at `b_info` level, same cpuid masks and headless fullvirt.
- **Dependencies/integration:** Regression check for schema evolution (legacy vs current nesting key).
- **Risks/study notes:** Ensures both key locations map to same XML outcome.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/fullvirt-cpuid.xml`
- **Purpose:** Expected XML counterpart for current-schema cpuid fixture.
- **Important symbols/config:** Same `<cpu>` feature policy set as legacy case.
- **Dependencies/integration:** Demonstrates schema-alias compatibility at translator boundary.
- **Risks/study notes:** Duplicate expected output is deliberate and useful for backward compatibility tests.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/max-eventchannels-hvm.json`
- **Purpose:** HVM fixture for Xen event channel limit.
- **Important symbols/config:** `event_channels=2047`.
- **Dependencies/integration:** Tests xenbus controller limit mapping.
- **Risks/study notes:** Large integer boundary behavior matters for validation constraints.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/max-eventchannels-hvm.xml`
- **Purpose:** Expected XML for event channel cap.
- **Important symbols/config:** `<controller type='xenbus' maxEventChannels='2047'/>`.
- **Dependencies/integration:** Confirms value lands on xenbus controller attribute.
- **Risks/study notes:** Attribute naming camel-case (`maxEventChannels`) is specific and easy to mistype.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/max-gntframes-hvm.json`
- **Purpose:** HVM fixture for grant table frame limit.
- **Important symbols/config:** `max_grant_frames=64`.
- **Dependencies/integration:** Tests grant-frame option wiring.
- **Risks/study notes:** Field names differ (`max_grant_frames` vs XML `maxGrantFrames`), conversion must normalize.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/max-gntframes-hvm.xml`
- **Purpose:** Expected XML for grant frame cap.
- **Important symbols/config:** `<controller type='xenbus' maxGrantFrames='64'/>`.
- **Dependencies/integration:** Validates xenbus controller attribute emission for grant frames.
- **Risks/study notes:** Shares structure with event-channels case; useful for paired parser coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/moredevs-hvm.json`
- **Purpose:** Broad HVM fixture stressing many device and timer options.
- **Important symbols/config:** `hap=True`, `tsc_mode=native`, `hpet=True`, extra CDROM disk, NIC model `netfront`, PCI devices (including `permissive`), serial `pty`, USB input list.
- **Dependencies/integration:** Integration-heavy case across storage, NIC, PCI passthrough, timers, console/input.
- **Risks/study notes:** Contains odd `rdm_policy=invalid` values, likely testing permissive parsing/ignoring behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/moredevs-hvm.xml`
- **Purpose:** Expected XML for multi-device fullvirt mapping.
- **Important symbols/config:** `<clock>` with `tsc`/`hpet` timers, `<hap/>`, disk+cdrom entries, bridge NIC plus hostdev interfaces, `<console type='pty'>`, USB and PS/2 inputs.
- **Dependencies/integration:** Acts as dense end-to-end fixture for device translation logic.
- **Risks/study notes:** Includes both `<interface type='hostdev'>` and `<hostdev ... type='pci'>` patterns; converters must keep both forms distinct.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/multiple-ip.json`
- **Purpose:** PV NIC fixture with multiple IPs embedded in single string.
- **Important symbols/config:** `nics[0].ip="10.0.0.1 2000:abcd::1"`, NIC type `vif`.
- **Dependencies/integration:** Tests tokenization of mixed IPv4/IPv6 addresses.
- **Risks/study notes:** Space-separated IP list parsing is brittle if whitespace normalization changes.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/multiple-ip.xml`
- **Purpose:** Expected XML for dual-stack interface.
- **Important symbols/config:** `<interface type='ethernet'>` with two `<ip>` elements (`family='ipv4'` and `family='ipv6'`).
- **Dependencies/integration:** Validates multi-IP expansion on a single NIC.
- **Risks/study notes:** Interface type changes to `ethernet` (not bridge) because no bridge provided in JSON.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/multiple-serial.json`
- **Purpose:** HVM fixture covering `serial_list` parsing matrix.
- **Important symbols/config:** Serial endpoints: `null`, `stdio`, `vc`, `pty`, `pipe:`, `file:`, device path, UDP, TCP, UNIX server.
- **Dependencies/integration:** Exercises serial URI/parser logic across transport variants.
- **Risks/study notes:** Network serial syntaxes are subtle (`udp::9999@:0`, `unix:...,server,nowait`), high regression risk.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/multiple-serial.xml`
- **Purpose:** Expected XML expansion of all serial backends.
- **Important symbols/config:** Ten `<serial>` entries with backend-specific `<source>` attrs and TCP `<protocol type='raw'/>`.
- **Dependencies/integration:** Validates mapping of textual serial specs to structured XML.
- **Risks/study notes:** UDP entry only carries source service; destination semantics are implicit from input shorthand.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/single-serial.json`
- **Purpose:** Minimal HVM serial fixture using singular `serial` field.
- **Important symbols/config:** `type.hvm.serial="pty"` with headless graphics off.
- **Dependencies/integration:** Tests single-value path separate from `serial_list`.
- **Risks/study notes:** Important to avoid generating duplicate serial when both forms exist (not shown here).

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/single-serial.xml`
- **Purpose:** Expected XML for one PTY serial port.
- **Important symbols/config:** `<serial type='pty'/>` only in devices.
- **Dependencies/integration:** Sanity fixture for simplest serial mapping.
- **Risks/study notes:** No emulator/disk/NIC here; confirms serializer tolerates sparse device sets.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/variable-clock-hvm.json`
- **Purpose:** HVM fixture for non-UTC/localtime clock with offset.
- **Important symbols/config:** `localtime=True`, `rtc_timeoffset=3600`.
- **Dependencies/integration:** Tests timekeeping option translation.
- **Risks/study notes:** Clock interpretation affects guest time drift; offset sign/units must be preserved.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/variable-clock-hvm.xml`
- **Purpose:** Expected XML for adjusted localtime clock.
- **Important symbols/config:** `<clock offset='localtime' adjustment='3600'/>`.
- **Dependencies/integration:** Verifies localtime+offset serialization.
- **Risks/study notes:** Distinct from `offset='variable' basis='utc'` form used in other fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-hvm-full.json`
- **Purpose:** HVM fixture enabling broad Viridian/Hyper-V feature set.
- **Important symbols/config:** `viridian_enable` indices `0..9`.
- **Dependencies/integration:** Tests libxl viridian bitmap to libvirt `<hyperv>` feature mapping.
- **Risks/study notes:** Numeric flag list is opaque without mapping table; translator correctness depends on stable index map.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-hvm-full.xml`
- **Purpose:** Expected XML for full custom Hyper-V feature enablement.
- **Important symbols/config:** `<hyperv>` with `vapic/vpindex/synic/stimer/frequencies/tlbflush/ipi` all `on`.
- **Dependencies/integration:** Validates rich hyperv feature expansion.
- **Risks/study notes:** Feature superset should differ from partial viridian case; good differential fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-hvm.json`
- **Purpose:** HVM fixture with partial Viridian feature indices.
- **Important symbols/config:** `viridian_enable` includes subset (`0,2,3,4,6,7,8,9`).
- **Dependencies/integration:** Tests selective hyperv custom mode generation.
- **Risks/study notes:** Missing indices should result in absent/off XML features, not default-on behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-hvm.xml`
- **Purpose:** Expected XML for selective Hyper-V exposure.
- **Important symbols/config:** `<hyperv mode="custom">` with `synic/stimer/tlbflush/ipi` only.
- **Dependencies/integration:** Confirms partial feature mapping chooses custom mode.
- **Risks/study notes:** Attribute uses double quotes here (`mode="custom"`), parser should not depend on quote style.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-passthrough.json`
- **Purpose:** HVM fixture with maximal Viridian bitmap (0..63).
- **Important symbols/config:** Large `viridian_enable` array indicates “all bits” intent.
- **Dependencies/integration:** Tests threshold logic that switches to passthrough mode.
- **Risks/study notes:** Large arrays can hide off-by-one bugs in feature bit handling.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/viridian-passthrough.xml`
- **Purpose:** Expected XML for Hyper-V passthrough mode.
- **Important symbols/config:** `<hyperv mode="passthrough"/>`.
- **Dependencies/integration:** Verifies converter collapses full feature set into passthrough shorthand.
- **Risks/study notes:** Important behavior distinction versus `mode='custom'` fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/vnuma-hvm-legacy-nest.json`
- **Purpose:** HVM vNUMA fixture plus legacy nested HVM key.
- **Important symbols/config:** `max_vcpus=6`, six `vnuma_nodes` each with `memkb`, `vcpus`, distance matrix; `type.hvm.nested_hvm=True`.
- **Dependencies/integration:** Tests NUMA cell and distance conversion with legacy nesting field.
- **Risks/study notes:** Node memory (`2097152`) exceeds overall `max_memkb` (`1048576`) in fixture; likely intentional synthetic data for structural testing.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/vnuma-hvm-legacy-nest.xml`
- **Purpose:** Expected XML for vNUMA topology emission.
- **Important symbols/config:** `<cpu mode='host-passthrough'><numa><cell ...><distances>...`.
- **Dependencies/integration:** Validates per-cell CPU pin list and sibling distance mapping.
- **Risks/study notes:** No explicit `<cache>`/CPU model detail; fixture focuses strictly on NUMA topology.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/vnuma-hvm.json`
- **Purpose:** vNUMA fixture using newer top-level `nested_hvm` and `pnode` hints.
- **Important symbols/config:** Same six-node topology, `nested_hvm=True`, `pnode` on nodes 1..5.
- **Dependencies/integration:** Exercises schema-evolved NUMA+nesting parsing.
- **Risks/study notes:** `pnode` is present in JSON but not surfaced in XML, implying ignored/unmapped field in this path.

### FILE: `sources/virtualization-containers/libvirt/tests/libxlxml2domconfigdata/vnuma-hvm.xml`
- **Purpose:** Expected XML for current-schema vNUMA case.
- **Important symbols/config:** Same six-cell `<numa>` layout and distances as legacy fixture.
- **Dependencies/integration:** Confirms output parity between legacy and current nesting keys for NUMA configs.
- **Risks/study notes:** Identical XML to legacy case is a compatibility contract; useful for regression diffing.

