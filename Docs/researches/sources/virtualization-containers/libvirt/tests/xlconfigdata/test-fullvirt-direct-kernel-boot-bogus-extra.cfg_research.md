# Research: sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot-bogus-extra.cfg

Source group: `group-032283-26dfab5256d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-channel-pty.cfg`
Purpose: xl input fixture for Xen PV guest with a PTY channel.  
Symbols/config: `channel=connection=pty,name=org.qemu.guest_agent.0`, `bootloader=pygrub`, PV disk/vif basics.  
Dependencies/integration: consumed by libvirt xl config parser; paired with expected XML fixture.  
Risks/study notes: validates PTY channel mapping and guest-agent channel naming; watch regressions in `connection=pty` handling.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-channel-pty.xml`
Purpose: expected libvirt domain XML output for PTY channel case.  
Symbols/config: `<channel type='pty'><target type='xen' name='org.qemu.guest_agent.0'/>`.  
Dependencies/integration: checked by test harness against parser output from the cfg fixture.  
Risks/study notes: ensure PTY maps to Xen target and coexists with Xen PV console.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-channel-unix.cfg`
Purpose: xl input fixture for Xen PV guest using socket-backed channel.  
Symbols/config: `channel=connection=socket,path=/path/to/socket,name=org.qemu.guest_agent.0`.  
Dependencies/integration: source for cfg->XML conversion test path.  
Risks/study notes: confirms socket channel parsing including path extraction.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-channel-unix.xml`
Purpose: expected XML for Unix socket channel translation.  
Symbols/config: `<channel type='unix'>`, `<source mode='bind' path='/path/to/socket'/>`.  
Dependencies/integration: parser output comparator fixture.  
Risks/study notes: checks socket mode defaults (`bind`) and target name preservation.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-positional-parms-full.cfg`
Purpose: fixture for legacy positional disk syntax with all fields populated (HVM).  
Symbols/config: positional tuples for raw block disk, qcow2 file disk, raw cdrom.  
Dependencies/integration: exercises positional parser branch vs key/value disk syntax.  
Risks/study notes: critical for compatibility with older xl formats and mixed backend types.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-positional-parms-full.xml`
Purpose: expected XML for fully specified positional disk entries.  
Symbols/config: correct `type`/`driver`/`device`, IDE targets `hda/hdb/hdc`, readonly cdrom.  
Dependencies/integration: validates normalized disk model in libvirt XML.  
Risks/study notes: ensures bus/unit addressing and backend (`phy` vs `qemu`) are preserved.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-positional-parms-partial.cfg`
Purpose: fixture for partially specified positional disk params + one key/value entry.  
Symbols/config: empty positional fields (`""`) and trailing cdrom entry with no target path.  
Dependencies/integration: tests default inference for omitted format/access/backend.  
Risks/study notes: high regression risk around defaults (`raw`, readonly cdrom, qemu backend).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-positional-parms-partial.xml`
Purpose: expected XML showing fallback behavior for partial disk definitions.  
Symbols/config: `hdb` inferred as raw file disk; `hdd` cdrom without `<source>`, readonly set.  
Dependencies/integration: reference for parser defaulting logic.  
Risks/study notes: verifies missing-source cdrom handling and stable drive address allocation.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-qed.cfg`
Purpose: fixture for QED disk format support in xl->XML conversion.  
Symbols/config: `format=qed`, `backendtype=qdisk`, `target=/var/lib/libvirt/images/XenGuest2`.  
Dependencies/integration: exercises non-default disk driver type path.  
Risks/study notes: catches format mapping regressions for less-common image types.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-disk-qed.xml`
Purpose: expected XML for QED disk.  
Symbols/config: `<driver name='qemu' type='qed'/>`, file-backed IDE `hda`.  
Dependencies/integration: comparison target for QED parser output.  
Risks/study notes: confirms no fallback to raw/qcow2.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-acpi-slic.cfg`
Purpose: HVM fixture for ACPI SLIC table passthrough.  
Symbols/config: `acpi_firmware=/sys/firmware/acpi/tables/SLIC`.  
Dependencies/integration: tests advanced firmware option mapping into `<os><acpi>`.  
Risks/study notes: validates host-path passthrough semantics for ACPI table injection.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-acpi-slic.xml`
Purpose: expected XML for SLIC ACPI table configuration.  
Symbols/config: `<os><acpi><table type='rawset'>...</table></acpi></os>`.  
Dependencies/integration: ensures firmware option lands in `os`, not `features`.  
Risks/study notes: good reference for ACPI-table placement semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-cpuid.cfg`
Purpose: HVM fixture covering `cpuid` and `nestedhvm` translation.  
Symbols/config: `cpuid="host,tm=0,sse3=1,page1gb=x"`, `nestedhvm=1`.  
Dependencies/integration: exercises CPU feature policy conversion logic.  
Risks/study notes: cpuid token mapping is brittle (`sse3->pni`, `x->optional`).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-cpuid.xml`
Purpose: expected XML CPU model/features from cpuid string.  
Symbols/config: `<cpu mode='host-passthrough'>` with disable/force/optional feature policies.  
Dependencies/integration: comparator for feature-name normalization and policy mapping.  
Risks/study notes: confirms selective features are emitted without unrelated defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot-bogus-extra.cfg`
Purpose: HVM direct-kernel boot fixture where `cmdline` exists and bogus `extra` must be ignored.  
Symbols/config: `kernel`, `ramdisk`, `cmdline`, plus `extra="SHOULD BE IGNORED"`.  
Dependencies/integration: tests precedence of `cmdline` over `extra`.  
Risks/study notes: guards against duplicate/overridden kernel args.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot-bogus-extra.xml`
Purpose: expected XML confirming only `cmdline` survives.  
Symbols/config: `<kernel>`, `<initrd>`, `<cmdline>ignore_loglvl</cmdline>`.  
Dependencies/integration: verifies parser ignores bogus `extra` in this mode.  
Risks/study notes: important for deterministic boot argument behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot-extra.cfg`
Purpose: HVM direct-kernel fixture using `extra` as command line source.  
Symbols/config: `kernel`, `ramdisk`, `extra="ignore_loglvl"` (no `cmdline`).  
Dependencies/integration: tests fallback path from xl `extra` to libvirt `<cmdline>`.  
Risks/study notes: ensures legacy xl style still works.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot-extra.xml`
Purpose: expected XML for `extra`->`cmdline` conversion.  
Symbols/config: `<cmdline>ignore_loglvl</cmdline>`.  
Dependencies/integration: paired expected output for fallback semantics.  
Risks/study notes: prevents dropped boot args when `cmdline` key absent.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot.cfg`
Purpose: canonical HVM direct-kernel boot fixture with explicit `cmdline`.  
Symbols/config: direct kernel/initrd, vnc password, raw disk + cdrom.  
Dependencies/integration: baseline for direct kernel boot translation behavior.  
Risks/study notes: validates coexistence of HVM firmware loader with direct kernel paths.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-direct-kernel-boot.xml`
Purpose: expected XML for canonical direct-kernel boot case.  
Symbols/config: `<kernel>/<initrd>/<cmdline>`, VNC with `passwd`, IDE disks.  
Dependencies/integration: core regression target for direct boot path.  
Risks/study notes: sensitive to security-relevant graphics password emission.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-hpet-timer.cfg`
Purpose: HVM fixture for HPET timer and disabled HAP.  
Symbols/config: `hpet=1`, `hap=0`, `rate=10240KB/s` on vif.  
Dependencies/integration: touches clock/timer and network-bandwidth conversion logic.  
Risks/study notes: checks multi-subsystem mapping from one cfg (clock/features/net).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-hpet-timer.xml`
Purpose: expected XML with HPET timer and HAP off.  
Symbols/config: `<clock ...><timer name='hpet' present='yes'/>`; `<hap state='off'/>`; outbound bandwidth average.  
Dependencies/integration: verifies timer feature emission and vif rate parsing.  
Risks/study notes: regression-prone around unit parsing (`KB/s` to integer average).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-hypervisor-features.cfg`
Purpose: HVM fixture for Xen passthrough hypervisor feature.  
Symbols/config: `passthrough="share_pt"`, boot from disk (`boot="c"`).  
Dependencies/integration: exercises Xen-specific feature subtree generation.  
Risks/study notes: verifies modeful passthrough, not just boolean enable.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-hypervisor-features.xml`
Purpose: expected XML for Xen passthrough feature mapping.  
Symbols/config: `<features><xen><passthrough state='on' mode='share_pt'/>`.  
Dependencies/integration: comparator for Xen feature namespacing and mode value retention.  
Risks/study notes: detects incorrect placement in generic feature set.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multi-timer.cfg`
Purpose: HVM fixture with multiple timers (`tsc` + `hpet`) and HAP off.  
Symbols/config: `tsc_mode="native"`, `hpet=1`, `hap=0`.  
Dependencies/integration: tests multiple timer node emission ordering and coexistence.  
Risks/study notes: useful for validating non-overwriting timer conversion.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multi-timer.xml`
Purpose: expected XML for multi-timer clock config.  
Symbols/config: `<timer name='tsc' ... mode='native'/>` + `<timer name='hpet' .../>`.  
Dependencies/integration: ensures both timers appear under same `<clock>`.  
Risks/study notes: catches loss of one timer in serialization.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multiserial.cfg`
Purpose: HVM fixture for multiple serial devices.  
Symbols/config: `serial = [ "pty", "pty", "pty" ]`.  
Dependencies/integration: drives parser path for list-valued serials.  
Risks/study notes: validates stable port numbering and console binding expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multiserial.xml`
Purpose: expected XML with three serial PTYs plus console on port 0.  
Symbols/config: `<serial ... port='0/1/2'>`, `<console target type='serial' port='0'/>`.  
Dependencies/integration: checks serial list expansion and console default attachment.  
Risks/study notes: important for management tooling expecting first serial console.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multiusb.cfg`
Purpose: HVM fixture for multiple USB input devices.  
Symbols/config: `usb=1`, `usbdevice=[ "mouse", "tablet" ]`.  
Dependencies/integration: tests xl USB device list to libvirt `<input bus='usb'>`.  
Risks/study notes: ensures USB inputs are added in addition to default PS/2 inputs.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-multiusb.xml`
Purpose: expected XML containing USB mouse and tablet inputs.  
Symbols/config: two `<input ... bus='usb'/>` plus existing PS/2 inputs.  
Dependencies/integration: confirms device augmentation behavior for HVM graphics guests.  
Risks/study notes: catches accidental replacement/removal of PS/2 defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nestedhvm-disabled.cfg`
Purpose: HVM fixture disabling nested virtualization.  
Symbols/config: `nestedhvm=0`.  
Dependencies/integration: tests nestedhvm-off to CPU feature mask translation.  
Risks/study notes: critical for controlled guest capability exposure.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nestedhvm-disabled.xml`
Purpose: expected XML for nested virtualization disabled path.  
Symbols/config: `<cpu mode='host-passthrough'><feature policy='disable' name='vmx'/>`.  
Dependencies/integration: comparator for explicit VMX disabling.  
Risks/study notes: architecture-specific (Intel VMX) assumption worth remembering.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nestedhvm.cfg`
Purpose: HVM fixture enabling nested virtualization.  
Symbols/config: `nestedhvm=1`.  
Dependencies/integration: tests minimal CPU stanza emission for nested enabled case.  
Risks/study notes: verifies no unnecessary feature disabling occurs.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nestedhvm.xml`
Purpose: expected XML for nestedhvm enabled.  
Symbols/config: `<cpu mode='host-passthrough'/>` without vmx disable.  
Dependencies/integration: comparison target for enabled nested path.  
Risks/study notes: easy to regress if parser always emits explicit feature list.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nohap.cfg`
Purpose: HVM fixture turning off hardware assisted paging.  
Symbols/config: `hap=0`, plus network `rate=10240KB/s`.  
Dependencies/integration: validates feature mapping and bandwidth conversion together.  
Risks/study notes: checks HAP state independently from timer-specific cases.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-nohap.xml`
Purpose: expected XML with HAP disabled.  
Symbols/config: `<hap state='off'/>`, vif outbound average set to `10240`.  
Dependencies/integration: ensures `hap` affects `<features>`, not CPU stanza.  
Risks/study notes: confirms unchanged clock when only HAP toggled.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovmf.cfg`
Purpose: HVM fixture for OVMF firmware loader override.  
Symbols/config: `bios="ovmf"`, `bios_path_override=/usr/share/qemu/ovmf-x86_64-xen.bin`.  
Dependencies/integration: tests BIOS mode conversion to pflash loader in XML.  
Risks/study notes: validates readonly pflash semantics and path propagation.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovmf.xml`
Purpose: expected XML for OVMF loader case.  
Symbols/config: `<loader readonly='yes' type='pflash' format='raw'>...ovmf...</loader>`.  
Dependencies/integration: comparator for firmware type conversion.  
Risks/study notes: catches fallback to legacy ROM loader.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovswitch-tagged.cfg`
Purpose: HVM network fixture for OVS bridge with single VLAN tag embedded in bridge name.  
Symbols/config: `bridge=ovsbr0.42`, `script=vif-openvswitch`.  
Dependencies/integration: exercises OVS parsing and VLAN extraction logic.  
Risks/study notes: parsing dotted bridge notation is error-prone.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovswitch-tagged.xml`
Purpose: expected XML for OVS single-tag interface.  
Symbols/config: `<source bridge='ovsbr0'/>`, `<vlan><tag id='42'/></vlan>`, `<virtualport type='openvswitch'/>`.  
Dependencies/integration: verifies OVS metadata generation and bridge normalization.  
Risks/study notes: distinguishes tagged access VLAN from trunk mode.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovswitch-trunked.cfg`
Purpose: HVM OVS fixture for trunk VLAN syntax.  
Symbols/config: `bridge=ovsbr0:42:43`, OVS script/model.  
Dependencies/integration: tests colon-separated trunk tag list parsing.  
Risks/study notes: sensitive to delimiter parsing and first token as bridge name.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-ovswitch-trunked.xml`
Purpose: expected XML for OVS trunk interface.  
Symbols/config: `<vlan trunk='yes'><tag id='42'/><tag id='43'/></vlan>`.  
Dependencies/integration: validates trunk flag and multi-tag emission.  
Risks/study notes: catches incorrect conversion to single-tag mode.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-pci.cfg`
Purpose: HVM fixture for PCI passthrough, including permissive mode.  
Symbols/config: `pci=["0000:01:1a.1","0000:02:00.0,permissive=1"]`.  
Dependencies/integration: exercises hostdev address parsing and permissive/writeFiltering mapping.  
Risks/study notes: PCI parsing and policy flags are safety-critical.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-pci.xml`
Purpose: expected XML for PCI hostdev mapping.  
Symbols/config: two `<hostdev type='pci' managed='no'>`; second uses `<source writeFiltering='no'>`.  
Dependencies/integration: comparator for permissive flag conversion.  
Risks/study notes: ensures numeric BDF split is exact and hex-formatted.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-tsc-timer.cfg`
Purpose: HVM fixture for TSC timer + localtime basis and RTC adjustment.  
Symbols/config: `tsc_mode=native`, `localtime=1`, `rtc_timeoffset=3600`, `hap=0`.  
Dependencies/integration: validates clock basis/offset conversion and timer mapping.  
Risks/study notes: timezone/offset semantics are easy to invert.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-tsc-timer.xml`
Purpose: expected XML for TSC timer with localtime clock basis.  
Symbols/config: `<clock offset='variable' adjustment='3600' basis='localtime'>`, `<timer name='tsc' ... mode='native'/>`.  
Dependencies/integration: comparator for combined clock+timer conversion.  
Risks/study notes: confirms `localtime` flips basis from `utc`.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-type.cfg`
Purpose: HVM type selection fixture using `type="hvm"` and minimal devices.  
Symbols/config: `vnc=0`, no disk/net entries.  
Dependencies/integration: tests explicit type key equivalent to builder behavior.  
Risks/study notes: validates sparse HVM config still yields valid minimal XML.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-type.xml`
Purpose: expected minimal HVM XML from explicit type fixture.  
Symbols/config: `<type ... machine='xenfv'>hvm</type>`, emulator, xenbus, ps2 inputs.  
Dependencies/integration: baseline for type-only HVM translation.  
Risks/study notes: useful sanity case for non-network/non-disk guests.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-autocomplete.cfg`
Purpose: HVM fixture for vNUMA with 6 cells / 12 vCPUs and full distance vectors.  
Symbols/config: `vnuma` entries with `pnode`, `size`, `vcpus`, `vdistances`.  
Dependencies/integration: exercises distance normalization/autocomplete behavior.  
Risks/study notes: complex matrix handling; checks parser can reduce redundant sibling output.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-autocomplete.xml`
Purpose: expected XML for 6-cell vNUMA with compressed sibling distance emission.  
Symbols/config: `<cpu><numa><cell ...><distances><sibling .../>...`.  
Dependencies/integration: comparator for derived/distilled distance topology output.  
Risks/study notes: confirms asymmetry handling and omission of default/self entries where expected.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-nodistances.cfg`
Purpose: HVM fixture where vNUMA distances are uniform/non-informative.  
Symbols/config: per-cell `vdistances` mostly 20 off-diagonal, 10 diagonal.  
Dependencies/integration: tests omission optimization when distances add no custom topology value.  
Risks/study notes: ensures parser suppresses unnecessary `<distances>` blocks.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-nodistances.xml`
Purpose: expected XML with NUMA cells but no `<distances>`.  
Symbols/config: four `<cell>` entries only.  
Dependencies/integration: validates pruning rule for default-like distance matrices.  
Risks/study notes: helps detect noisy XML regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-partialdist.cfg`
Purpose: HVM fixture where only first vNUMA cell has non-default distances.  
Symbols/config: cell0 distances `10,21,31,41`; others near-default.  
Dependencies/integration: tests selective distance emission.  
Risks/study notes: verifies parser does not over-emit unchanged cells.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma-partialdist.xml`
Purpose: expected XML with `<distances>` only on cell 0.  
Symbols/config: cell 0 includes sibling entries; cells 1-3 omit distances.  
Dependencies/integration: comparator for sparse distance serialization logic.  
Risks/study notes: subtle case for per-cell conditional output.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma.cfg`
Purpose: canonical HVM vNUMA fixture with full explicit distances for all cells.  
Symbols/config: 4 cells, 2 vCPUs each, full distance vectors.  
Dependencies/integration: primary regression case for vNUMA translation completeness.  
Risks/study notes: validates matrix-to-XML one-to-one mapping without pruning.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-fullvirt-vnuma.xml`
Purpose: expected full vNUMA XML including all cell distance blocks.  
Symbols/config: each cell has `<distances>` with sibling IDs 0-3 values.  
Dependencies/integration: ensures complete topology retention.  
Risks/study notes: catches distance index misalignment across cells.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-max-eventchannels.cfg`
Purpose: PV fixture for Xen event channel limit setting.  
Symbols/config: `max_event_channels=2047`.  
Dependencies/integration: tests xenbus controller attribute conversion.  
Risks/study notes: confirms PV-specific controller metadata path.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-max-eventchannels.xml`
Purpose: expected XML for max event channels.  
Symbols/config: `<controller type='xenbus' ... maxEventChannels='2047'/>`.  
Dependencies/integration: comparator for numeric attribute emission/casing.  
Risks/study notes: attribute naming (`maxEventChannels`) must stay stable.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-max-gntframes.cfg`
Purpose: PV fixture for grant frame maximum configuration.  
Symbols/config: `max_grant_frames=64`.  
Dependencies/integration: validates grant frame option mapping to xenbus controller.  
Risks/study notes: adjacent to event-channel logic; easy to confuse keys.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-max-gntframes.xml`
Purpose: expected XML for grant frame limit.  
Symbols/config: `<controller ... maxGrantFrames='64'/>`.  
Dependencies/integration: regression target for grant frame attribute conversion.  
Risks/study notes: checks camelCase attribute naming consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-net-fakemodel.cfg`
Purpose: HVM network fixture with unknown/fake NIC model.  
Symbols/config: `model=fakemodel`.  
Dependencies/integration: tests parser pass-through vs model validation behavior.  
Risks/study notes: may reveal missing sanitization of unsupported models.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-net-fakemodel.xml`
Purpose: expected XML preserving fake model string.  
Symbols/config: `<model type='fakemodel'/>` on bridge interface.  
Dependencies/integration: comparator for permissive model handling.  
Risks/study notes: documents current behavior (accept unknown model text).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-new-disk.cfg`
Purpose: canonical key/value disk syntax fixture for mixed disk/cdrom HVM guest.  
Symbols/config: raw phy disk + qcow2 file disk + raw cdrom.  
Dependencies/integration: baseline for modern disk parser path.  
Risks/study notes: used as reference against positional syntax cases.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-new-disk.xml`
Purpose: expected XML for canonical key/value disk definitions.  
Symbols/config: proper block/file/cdrom mapping and IDE addresses.  
Dependencies/integration: core disk translation regression fixture.  
Risks/study notes: ensures new syntax matches established XML layout.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline-bogus-extra-root.cfg`
Purpose: PV direct-kernel fixture where `cmdline` should override bogus `extra`/`root`.  
Symbols/config: `cmdline` valid; `extra` and `root` intentionally garbage.  
Dependencies/integration: tests PV command-line precedence rules.  
Risks/study notes: guards against unsafe concatenation of unintended args.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline-bogus-extra-root.xml`
Purpose: expected XML preserving only explicit `cmdline`.  
Symbols/config: `<cmdline>root=/dev/xvda1 console=hvc0</cmdline>`.  
Dependencies/integration: comparator for ignore rules on conflicting keys.  
Risks/study notes: confirms robust precedence handling in PV path.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline-extra-root.cfg`
Purpose: PV fixture where `root` + `extra` must compose effective cmdline.  
Symbols/config: `root=/dev/xvda1`, `extra=console=hvc0`, no `cmdline`.  
Dependencies/integration: tests command-line synthesis logic.  
Risks/study notes: ordering matters (`root` first, then `extra`).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline-extra-root.xml`
Purpose: expected composed PV cmdline output.  
Symbols/config: `<cmdline>root=/dev/xvda1 console=hvc0</cmdline>`.  
Dependencies/integration: comparator for root+extra merge behavior.  
Risks/study notes: catches spacing/duplication bugs in cmdline building.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline.cfg`
Purpose: canonical PV fixture with explicit cmdline and qdisk backend hint.  
Symbols/config: `cmdline=root=/dev/xvda1 console=hvc0`, disk target `/dev/HostVG/XenGuest2`.  
Dependencies/integration: baseline PV kernel/initrd/cmdline conversion case.  
Risks/study notes: useful control sample against synthesized cmdline variants.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-cmdline.xml`
Purpose: expected XML for canonical PV cmdline case.  
Symbols/config: xenpv OS type, kernel/initrd/cmdline, xen bus devices.  
Dependencies/integration: primary PV direct-kernel regression fixture.  
Risks/study notes: validates console/input defaults for PV guests.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-e820_host.cfg`
Purpose: PV fixture enabling Xen `e820_host` and passthrough features.  
Symbols/config: `e820_host=1`, `passthrough="enabled"`, `vcpus=4`.  
Dependencies/integration: tests Xen feature flags under PV mode.  
Risks/study notes: feature toggles may affect guest memory map behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-e820_host.xml`
Purpose: expected XML for PV Xen-specific feature flags.  
Symbols/config: `<features><xen><e820_host state='on'/><passthrough state='on'/>`.  
Dependencies/integration: comparator for Xen feature namespace emission.  
Risks/study notes: ensures both flags survive together.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-maxvcpus.cfg`
Purpose: PV fixture for max/current vCPU split.  
Symbols/config: `maxvcpus=8`, `vcpus=4`.  
Dependencies/integration: exercises vCPU current vs maximum mapping.  
Risks/study notes: verifies scaling metadata, not just current count.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-maxvcpus.xml`
Purpose: expected XML with max and current vCPU values.  
Symbols/config: `<vcpu ... current='4'>8</vcpu>`.  
Dependencies/integration: comparator for dual-value vCPU translation.  
Risks/study notes: catches swapped or collapsed values.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-type.cfg`
Purpose: minimal PV type fixture (`type=pv`) with kernel boot params.  
Symbols/config: `type="pv"`, kernel/initrd/cmdline, no devices.  
Dependencies/integration: tests explicit PV type recognition.  
Risks/study notes: validates minimal PV domain assembly path.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-paravirt-type.xml`
Purpose: expected XML for explicit PV type fixture.  
Symbols/config: `<type ... machine='xenpv'>linux</type>`, PV console/input defaults.  
Dependencies/integration: comparator for type->OS mapping in PV.  
Risks/study notes: confirms no implicit HVM artifacts leak in.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-pvh-type.cfg`
Purpose: fixture for PVH guest type selection.  
Symbols/config: `type="pvh"` with kernel/initrd/cmdline.  
Dependencies/integration: tests pvh-specific OS machine mapping path.  
Risks/study notes: important for newer Xen mode support.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-pvh-type.xml`
Purpose: expected XML for PVH type.  
Symbols/config: `<type ... machine='xenpvh'>xenpvh</type>`.  
Dependencies/integration: comparator ensuring correct Xen PVH identification.  
Risks/study notes: catches fallback to PV (`xenpv`) by mistake.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-qemu-passthrough.cfg`
Purpose: HVM fixture for raw `device_model_args` passthrough to qemu cmdline.  
Symbols/config: `device_model_args=[ "-debugcon", "file:/tmp/debug.log", ... ]`.  
Dependencies/integration: tests xen namespace extension generation in XML.  
Risks/study notes: sensitive area; passthrough args can affect security/debug behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-qemu-passthrough.xml`
Purpose: expected XML containing Xen commandline extension.  
Symbols/config: `xmlns:xen=...` and `<xen:commandline><xen:arg value='...'>`.  
Dependencies/integration: comparator for argument ordering/preservation.  
Risks/study notes: order stability matters for qemu startup semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-rbd-multihost-noauth.cfg`
Purpose: HVM fixture for Ceph RBD network disk with multiple monitors and no auth.  
Symbols/config: RBD URI in `target=...mon_host=mon1...;mon2...;mon3...`, escaped separators.  
Dependencies/integration: tests network disk URI parser and host list expansion.  
Risks/study notes: delimiter/escaping bugs are likely here.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-rbd-multihost-noauth.xml`
Purpose: expected XML for multi-host RBD disk source.  
Symbols/config: `<disk type='network'>`, `<source protocol='rbd' name='pool/image'><host .../>*3`.  
Dependencies/integration: comparator for URI decomposition into structured XML nodes.  
Risks/study notes: confirms auth-less mapping (no auth block present).

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-spice-features.cfg`
Purpose: HVM fixture for SPICE graphics with agent mouse + clipboard enabled.  
Symbols/config: `spice=1`, ports/host/password, `spiceagent_mouse=1`, `spice_clipboard_sharing=1`.  
Dependencies/integration: tests SPICE graphics conversion and feature toggles.  
Risks/study notes: validates nuanced `mouse`/`clipboard` policy mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-spice-features.xml`
Purpose: expected XML for enhanced SPICE feature set.  
Symbols/config: `<graphics type='spice' ...><mouse mode='client'/><clipboard copypaste='yes'/>`.  
Dependencies/integration: comparator for SPICE option translation.  
Risks/study notes: ensures feature toggles differ from baseline SPICE case.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-spice.cfg`
Purpose: baseline HVM SPICE fixture with conservative agent settings.  
Symbols/config: SPICE ports/password; `spiceagent_mouse=0`, no clipboard sharing flag.  
Dependencies/integration: control case for SPICE conversion defaults.  
Risks/study notes: helps verify default clipboard/mouse policies.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-spice.xml`
Purpose: expected XML baseline for SPICE config.  
Symbols/config: `<mouse mode='server'/>`, `<clipboard copypaste='no'/>`.  
Dependencies/integration: comparator against `test-spice-features` delta.  
Risks/study notes: catches unintended default shifts in graphics policy.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-usb.cfg`
Purpose: PV fixture for USB host device passthrough.  
Symbols/config: `usbdev=[ "hostbus=1,hostaddr=3" ]`.  
Dependencies/integration: tests usbdev parsing into libvirt hostdev USB nodes.  
Risks/study notes: bus/device extraction must be exact.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-usb.xml`
Purpose: expected XML for USB hostdev passthrough.  
Symbols/config: `<hostdev type='usb' managed='no'><address bus='1' device='3'/>`.  
Dependencies/integration: comparator for USB hostdev mapping.  
Risks/study notes: validates PV guest can carry host USB passthrough entries.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-usbctrl.cfg`
Purpose: PV fixture for explicit USB controller definition.  
Symbols/config: `usbctrl=[ "type=qusb,version=2,ports=6" ]`.  
Dependencies/integration: tests controller-model name synthesis (`qusb2`).  
Risks/study notes: parser must combine type+version correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-usbctrl.xml`
Purpose: expected XML for USB controller config.  
Symbols/config: `<controller type='usb' model='qusb2' ports='6'/>`.  
Dependencies/integration: comparator for USB controller normalization.  
Risks/study notes: checks attribute coercion to numeric ports.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-multi-ip.cfg`
Purpose: HVM network fixture with multiple IPv4/IPv6 addresses and `type=vif`.  
Symbols/config: `ip=10.0.0.1 10.1.1.1 2000::1`, `type=vif`, bridge/script set.  
Dependencies/integration: tests multi-IP tokenization and model mapping for `type=vif`.  
Risks/study notes: mixed-family IP parsing and whitespace splitting can regress.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-multi-ip.xml`
Purpose: expected XML with multiple `<ip>` nodes and netfront model.  
Symbols/config: three `<ip>` elements (two ipv4, one ipv6), `<model type='netfront'/>`.  
Dependencies/integration: comparator for address-family inference and vif->netfront conversion.  
Risks/study notes: validates multi-IP preservation order.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-rate.cfg`
Purpose: HVM fixture for vif bandwidth rate parsing.  
Symbols/config: `rate=10240KB/s` on NIC plus mixed disks.  
Dependencies/integration: tests conversion of textual rate to libvirt bandwidth average.  
Risks/study notes: unit parsing must avoid off-by-factor errors.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-rate.xml`
Purpose: expected XML for network rate limiting.  
Symbols/config: `<bandwidth><outbound average='10240'/></bandwidth>`.  
Dependencies/integration: comparator for vif rate translation.  
Risks/study notes: confirms outbound-only mapping for this xl syntax.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-typename.cfg`
Purpose: HVM fixture verifying `type=vif` interface semantics.  
Symbols/config: NIC with bridge/script and `type=vif`, no explicit model.  
Dependencies/integration: tests mapping from xl `type=vif` to libvirt netfront model.  
Risks/study notes: distinguishes `type` semantic from `model` semantic.

### FILE: `sources/virtualization-containers/libvirt/tests/xlconfigdata/test-vif-typename.xml`
Purpose: expected XML for `type=vif` mapping.  
Symbols/config: `<model type='netfront'/>` on bridge interface.  
Dependencies/integration: comparator for interface type-name translation behavior.  
Risks/study notes: regression here would break expected paravirtual NIC model selection.

