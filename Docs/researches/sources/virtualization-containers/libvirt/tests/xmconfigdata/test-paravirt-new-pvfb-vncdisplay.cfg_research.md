# Research: sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-new-pvfb-vncdisplay.cfg

Source group: `group-032284-edf0f8c717f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/sexpr2xml-pv-bootloader.cfg`
- **Purpose/role:** PV Xen `xm` input fixture for bootloader-based boot (no kernel path), used to test `sexpr2xml` conversion.
- **Key config:** `bootloader=/usr/bin/pypxeboot`, `bootargs=mac=...`, `disk=file:/root/some.img,xvda,w`, `localtime=0`, destroy policies.
- **Deps/risks/study:** Depends on Xen `xm` syntax parser and bootloader/bootargs mapping; risk is incorrect cmdline/bootloader arg mapping or memory unit conversion.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/sexpr2xml-pv-bootloader.xml`
- **Purpose/role:** Expected libvirt XML output for the PV bootloader fixture.
- **Key config:** `<bootloader>`, `<bootloader_args>`, PV `<type>linux</type>`, Xen disk target `xvda`, xen console.
- **Deps/risks/study:** Asserts defaults added by converter (console, driver name `file`, UTC clock); useful to verify implicit device insertion behavior.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-disk-drv-blktap-raw.cfg`
- **Purpose/role:** Input fixture testing Xen disk driver prefix `tap:aio:`.
- **Key config:** `disk="tap:aio:/root/some.img,xvda,w"`, PV guest with pygrub and bridge VIF.
- **Deps/risks/study:** Parser must split transport (`tap`), backend (`aio`), and path; risk is misclassifying disk type/file source.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-disk-drv-blktap-raw.xml`
- **Purpose/role:** Expected XML for `tap` raw disk conversion.
- **Key config:** `<driver name='tap' type='raw'/>`, `<source file='/root/some.img'/>`, Xen PV baseline devices.
- **Deps/risks/study:** Validates driver-name preservation and raw-type inference from `aio` path form.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-disk-drv-blktap2-raw.cfg`
- **Purpose/role:** Input fixture for `tap2:aio:` disk syntax handling.
- **Key config:** `disk="tap2:aio:/root/some.img,xvda,w"` plus standard PV network/bootloader config.
- **Deps/risks/study:** Ensures parser distinguishes `tap2` from `tap`; easy regression point if driver enum is hardcoded.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-disk-drv-blktap2-raw.xml`
- **Purpose/role:** Expected conversion result for `tap2` disk driver.
- **Key config:** `<driver name='tap2' type='raw'/>` and Xen PV device model defaults.
- **Deps/risks/study:** Confirms name-level fidelity of disk backend mapping.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-escape-paths.cfg`
- **Purpose/role:** Stress fixture for escaping special characters in names/paths (`&`, quotes).
- **Key config:** `name` and `kernel` contain `&`; disk path includes embedded `'`; mixed block/file disks; HVM graphics/audio.
- **Deps/risks/study:** High-risk parser/serializer edge case: escaping, quote parsing, and preserving intended literal path strings.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-escape-paths.xml`
- **Purpose/role:** Expected escaped XML output for special-character fixture.
- **Key config:** XML entities (`&amp;`, `&apos;`, `&quot;`), HVM loader/emulator paths escaped, multiple sound devices.
- **Deps/risks/study:** Verifies XML escaping correctness and that escaping does not alter semantic device mapping.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-default-feature.cfg`
- **Purpose/role:** HVM baseline fixture where defaults (including HPET) are expected.
- **Key config:** `builder=hvm`, `hpet=1`, VNC enabled, IDE disk+cdrom, e1000 NIC.
- **Deps/risks/study:** Checks default feature synthesis path; ambiguity can arise between explicit vs implicit feature states.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-default-feature.xml`
- **Purpose/role:** Expected HVM XML baseline with default feature expansion.
- **Key config:** `<features><acpi/><apic/><pae/></features>`, `<timer name='hpet' present='yes'/>`.
- **Deps/risks/study:** Useful anchor for comparing later HPET/noHPET variants.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-force-hpet.cfg`
- **Purpose/role:** Explicit HPET-on fixture.
- **Key config:** `hpet=1` with explicit feature flags and standard HVM IO devices.
- **Deps/risks/study:** Confirms explicit flag path, not just default behavior.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-force-hpet.xml`
- **Purpose/role:** Expected XML showing forced HPET present.
- **Key config:** `<timer name='hpet' present='yes'/>`.
- **Deps/risks/study:** Should match default-feature XML for HPET field; any divergence indicates precedence bug.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-force-nohpet.cfg`
- **Purpose/role:** Explicit HPET-off fixture.
- **Key config:** `hpet=0` with otherwise normal HVM setup.
- **Deps/risks/study:** Critical negative test for boolean inversion handling.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-force-nohpet.xml`
- **Purpose/role:** Expected XML for HPET disabled state.
- **Key config:** `<timer name='hpet' present='no'/>`.
- **Deps/risks/study:** Guards against converter that always emits HPET `yes`.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-localtime.cfg`
- **Purpose/role:** HVM clock-basis localtime fixture.
- **Key config:** `localtime=1`, `rtc_timeoffset=0`, otherwise baseline HVM config.
- **Deps/risks/study:** Tests clock basis mapping independent of offset value.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-localtime.xml`
- **Purpose/role:** Expected localtime clock XML.
- **Key config:** `<clock offset='variable' adjustment='0' basis='localtime'/>`.
- **Deps/risks/study:** Distinguishes `basis` from `offset`; both must be preserved correctly.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-net-netfront.cfg`
- **Purpose/role:** HVM network model override to `netfront`.
- **Key config:** `vif ... type=netfront`.
- **Deps/risks/study:** Ensures Xen-specific virtual NIC model strings are propagated to libvirt NIC model type.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-net-netfront.xml`
- **Purpose/role:** Expected XML for netfront model.
- **Key config:** `<model type='netfront'/>` under bridge interface.
- **Deps/risks/study:** Catches model normalization code that only accepts common e1000/rtl8139 values.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-new-cdrom.cfg`
- **Purpose/role:** Baseline HVM cdrom mapping fixture (`hdc:cdrom,r`).
- **Key config:** File-backed read-only cdrom and block disk mix.
- **Deps/risks/study:** Checks modern-style cdrom parsing and readonly propagation.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-new-cdrom.xml`
- **Purpose/role:** Expected XML for HVM cdrom mapping.
- **Key config:** `<disk type='file' device='cdrom'>` + `<readonly/>` + IDE bus/addressing.
- **Deps/risks/study:** Verifies IDE address assignment for secondary controller/bus slot.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-nohap.cfg`
- **Purpose/role:** HVM fixture with hardware-assisted paging disabled.
- **Key config:** `hap=0`.
- **Deps/risks/study:** Tests less-common Xen feature mapping path.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-nohap.xml`
- **Purpose/role:** Expected XML with HAP explicitly off.
- **Key config:** `<hap state='off'/>` in `<features>`.
- **Deps/risks/study:** Protects against feature omission when state is negative.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-parallel-tcp.cfg`
- **Purpose/role:** HVM parallel port over TCP client mode fixture.
- **Key config:** `parallel="tcp:127.0.0.1:7777"`.
- **Deps/risks/study:** Parser must decode protocol/host/service and default to connect mode.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-parallel-tcp.xml`
- **Purpose/role:** Expected XML for parallel TCP device.
- **Key config:** `<parallel type='tcp'><source mode='connect' .../><protocol type='raw'/>`.
- **Deps/risks/study:** Validates that parallel and serial parsing share but don’t conflate code paths.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-file.cfg`
- **Purpose/role:** Serial backend fixture using file sink.
- **Key config:** `serial="file:/tmp/serial.log"`.
- **Deps/risks/study:** Ensures dual emission of serial+console to same backend in Xen HVM mapping.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-file.xml`
- **Purpose/role:** Expected XML for file-backed serial/console.
- **Key config:** `<serial type='file'>` and `<console type='file'>` with same path.
- **Deps/risks/study:** Regression risk: only one of serial/console generated or path mismatch.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-null.cfg`
- **Purpose/role:** Serial disabled sink (`null`) fixture.
- **Key config:** `serial="null"`.
- **Deps/risks/study:** Confirms parser recognizes keyword backend, not pathname.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-null.xml`
- **Purpose/role:** Expected XML for null serial backend.
- **Key config:** `<serial type='null'>` and `<console type='null'>`.
- **Deps/risks/study:** Ensures console mirrors serial backend type.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-pipe.cfg`
- **Purpose/role:** Named-pipe serial backend fixture.
- **Key config:** `serial="pipe:/tmp/serial.pipe"`.
- **Deps/risks/study:** Tests path extraction with `pipe:` prefix.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-pipe.xml`
- **Purpose/role:** Expected XML for pipe serial backend.
- **Key config:** `<serial type='pipe'><source path='...'/></serial>` mirrored on console.
- **Deps/risks/study:** Useful for verifying backend-specific source element schema.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-pty.cfg`
- **Purpose/role:** PTY-backed serial fixture.
- **Key config:** `serial="pty"`.
- **Deps/risks/study:** Tests keyword-only serial backend parsing.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-pty.xml`
- **Purpose/role:** Expected PTY serial/console XML.
- **Key config:** `<serial type='pty'>`, `<console type='pty'>`.
- **Deps/risks/study:** Baseline for comparing other serial backend variants.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-stdio.cfg`
- **Purpose/role:** stdio-backed serial fixture.
- **Key config:** `serial="stdio"`.
- **Deps/risks/study:** Ensures non-file stream backend maps cleanly.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-stdio.xml`
- **Purpose/role:** Expected stdio serial/console XML.
- **Key config:** `<serial type='stdio'>` + `<console type='stdio'>`.
- **Deps/risks/study:** Detects backend whitelist bugs.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-tcp-telnet.cfg`
- **Purpose/role:** Telnet-over-TCP server serial fixture.
- **Key config:** `serial="telnet:127.0.0.1:9999,server,nowait"`.
- **Deps/risks/study:** Parsing involves transport + mode flags; error-prone token handling.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-tcp-telnet.xml`
- **Purpose/role:** Expected XML for TCP+telnet serial server.
- **Key config:** `<source mode='bind' .../>`, `<protocol type='telnet'/>`.
- **Deps/risks/study:** Verifies that `server` flips connect->bind and protocol switches to telnet.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-tcp.cfg`
- **Purpose/role:** Raw TCP client serial fixture.
- **Key config:** `serial="tcp:127.0.0.1:7777"`.
- **Deps/risks/study:** Companion to telnet variant; isolates protocol default behavior.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-tcp.xml`
- **Purpose/role:** Expected XML for TCP raw serial client.
- **Key config:** `<source mode='connect' .../>`, `<protocol type='raw'/>`.
- **Deps/risks/study:** Confirms default protocol and mode assumptions.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-udp.cfg`
- **Purpose/role:** UDP serial with connect+bind endpoints.
- **Key config:** `serial="udp:127.0.0.1:9999@0.0.0.0:99998"`.
- **Deps/risks/study:** Complex parser path for dual endpoint grammar.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-udp.xml`
- **Purpose/role:** Expected XML for UDP serial/console with two `<source>` entries.
- **Key config:** one `bind` source + one `connect` source.
- **Deps/risks/study:** Good test for ordering-sensitive source emission.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-unix.cfg`
- **Purpose/role:** Unix socket serial server fixture.
- **Key config:** `serial="unix:/tmp/serial.sock,server,nowait"`.
- **Deps/risks/study:** Parser must map unix socket + server semantics.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-serial-unix.xml`
- **Purpose/role:** Expected XML for unix serial bind mode.
- **Key config:** `<serial type='unix'><source mode='bind' path='...'/></serial>`.
- **Deps/risks/study:** Confirms mode flag survives for unix endpoints.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-sound.cfg`
- **Purpose/role:** HVM audio device list fixture.
- **Key config:** `soundhw="sb16,es1370"`.
- **Deps/risks/study:** Tests comma-list tokenization and multiple `<sound>` generation.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-sound.xml`
- **Purpose/role:** Expected XML with two sound devices.
- **Key config:** `<sound model='sb16'/>` and `<sound model='es1370'/>`.
- **Deps/risks/study:** Ensures order/presence preserved for multi-device lists.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-usbmouse.cfg`
- **Purpose/role:** HVM USB mouse enablement fixture.
- **Key config:** `usb=1`, `usbdevice="mouse"`.
- **Deps/risks/study:** Tests additive USB input generation without removing default PS/2 inputs.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-usbmouse.xml`
- **Purpose/role:** Expected XML for USB mouse request.
- **Key config:** extra `<input type='mouse' bus='usb'/>` plus existing PS/2 mouse/keyboard.
- **Deps/risks/study:** Validates coexistence behavior (USB + legacy input).

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-usbtablet-no-bus.xml`
- **Purpose/role:** Standalone XML fixture for tablet input lacking explicit bus.
- **Key config:** `<input type='tablet'/>` (no `bus` attribute), older/minimal XML style.
- **Deps/risks/study:** Likely parse/roundtrip coverage for tolerant defaults; risk is schema strictness rejecting legacy input form.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-usbtablet.cfg`
- **Purpose/role:** HVM USB tablet request fixture.
- **Key config:** `usb=1`, `usbdevice="tablet"`.
- **Deps/risks/study:** Companion to usbmouse; tests absolute pointer device mapping.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-usbtablet.xml`
- **Purpose/role:** Expected XML with USB tablet device.
- **Key config:** `<input type='tablet' bus='usb'/>` plus PS/2 fallback devices.
- **Deps/risks/study:** Ensures tablet maps to USB bus explicitly in generated XML.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-utc.cfg`
- **Purpose/role:** Baseline HVM clock UTC fixture.
- **Key config:** `localtime=0`, `rtc_timeoffset=0`.
- **Deps/risks/study:** Serves as control case against localtime variant.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-fullvirt-utc.xml`
- **Purpose/role:** Expected UTC clock XML.
- **Key config:** `<clock offset='variable' adjustment='0' basis='utc'/>`.
- **Deps/risks/study:** Useful reference for time-basis normalization behavior.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-no-source-cdrom.cfg`
- **Purpose/role:** Edge fixture for cdrom entry without source path.
- **Key config:** disk list contains `",hdc:cdrom,r"` and boot from `c` (hd).
- **Deps/risks/study:** Tests parser resilience to empty source while still creating valid cdrom target.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-no-source-cdrom.xml`
- **Purpose/role:** Expected XML with source-less cdrom device.
- **Key config:** `<disk type='block' device='cdrom'>` lacks `<source .../>`, has `<readonly/>`.
- **Deps/risks/study:** Critical for not crashing or fabricating bogus source paths.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-extra-root.cfg`
- **Purpose/role:** PV kernel cmdline composition fixture (`root` + `extra`).
- **Key config:** `root=/dev/xvda2`, `extra="console=hvc0"`, pygrub bootloader.
- **Deps/risks/study:** Parser must concatenate cmdline fragments in stable order.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-extra-root.xml`
- **Purpose/role:** Expected PV XML with merged cmdline.
- **Key config:** `<cmdline>root=/dev/xvda2 console=hvc0</cmdline>`.
- **Deps/risks/study:** Detects dropped tokens or wrong whitespace joining.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-maxvcpus.cfg`
- **Purpose/role:** PV vCPU topology fixture with max/current split.
- **Key config:** `maxvcpus=4`, `vcpus=2`.
- **Deps/risks/study:** Tests conversion to libvirt `vcpu` value + `current` attribute.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-maxvcpus.xml`
- **Purpose/role:** Expected XML for PV max/current vCPU mapping.
- **Key config:** `<vcpu ... current='2'>4</vcpu>`.
- **Deps/risks/study:** Important for hotplug-capable domain definitions; easy off-by-one/field swap risk.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-e1000.cfg`
- **Purpose/role:** PV network model explicit `e1000` plus VNC framebuffer config.
- **Key config:** `vif model=e1000`, `vfb` VNC settings.
- **Deps/risks/study:** Covers coexistence of PV graphics and explicit NIC model.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-e1000.xml`
- **Purpose/role:** Expected PV XML with e1000 model and VNC graphics/video.
- **Key config:** `<model type='e1000'/>`, Xen video model, VNC autoport/listen/passwd.
- **Deps/risks/study:** Verifies vfb -> graphics mapping path for PV guests.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-fakemodel.cfg`
- **Purpose/role:** PV fixture using nonstandard NIC model string.
- **Key config:** `model=fakemodel`.
- **Deps/risks/study:** Checks pass-through behavior vs strict model validation.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-fakemodel.xml`
- **Purpose/role:** Expected XML preserving unknown model token.
- **Key config:** `<model type='fakemodel'/>`.
- **Deps/risks/study:** Ensures converter does not silently coerce/drop unknown models.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-modelstr.cfg`
- **Purpose/role:** Additional cfg-only network-model fixture (same visible content as fakemodel case).
- **Key config:** `vif ... model=fakemodel`.
- **Deps/risks/study:** Without paired XML here, likely consumed by a separate negative/roundtrip test; note potential duplicate-intent maintenance risk.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-vifname.cfg`
- **Purpose/role:** PV interface target-name mapping fixture.
- **Key config:** `vifname=net0` in VIF definition.
- **Deps/risks/study:** Tests optional VIF key extraction into libvirt target device.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-net-vifname.xml`
- **Purpose/role:** Expected XML including interface target name.
- **Key config:** `<target dev='net0'/>` in `<interface>`.
- **Deps/risks/study:** Confirms field lands in target, not source/script/model blocks.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-new-pvfb-vncdisplay.cfg`
- **Purpose/role:** PV framebuffer fixture with explicit VNC display index.
- **Key config:** `vncunused=0`, `vncdisplay=25`.
- **Deps/risks/study:** Tests conversion of display index to fixed TCP port.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-new-pvfb-vncdisplay.xml`
- **Purpose/role:** Expected XML with fixed VNC port.
- **Key config:** `<graphics ... port='5925' autoport='no' .../>`.
- **Deps/risks/study:** Validates `5900 + display` rule and autoport override.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-new-pvfb.cfg`
- **Purpose/role:** PV framebuffer autoport baseline fixture.
- **Key config:** `vncunused=1`, no explicit display index.
- **Deps/risks/study:** Companion control for vncdisplay-specific test.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-new-pvfb.xml`
- **Purpose/role:** Expected XML with VNC autoport behavior.
- **Key config:** `<graphics type='vnc' port='-1' autoport='yes' .../>`.
- **Deps/risks/study:** Ensures default auto allocation semantics for PV graphics.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-root.cfg`
- **Purpose/role:** PV root-only cmdline fixture.
- **Key config:** `root=/dev/xvda2` (no `extra`).
- **Deps/risks/study:** Baseline for root+extra composition comparison.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-root.xml`
- **Purpose/role:** Expected XML with root-only cmdline.
- **Key config:** `<cmdline>root=/dev/xvda2</cmdline>`.
- **Deps/risks/study:** Guards against inserting empty/stray cmdline tokens.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-vcpu.cfg`
- **Purpose/role:** PV vCPU mapping fixture (same structure as maxvcpus test).
- **Key config:** `maxvcpus=4`, `vcpus=2`, `extra="console=hvc0"`.
- **Deps/risks/study:** Reinforces vCPU current/max parsing in another scenario name.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-paravirt-vcpu.xml`
- **Purpose/role:** Expected XML with `vcpu current` and cmdline.
- **Key config:** `<vcpu ... current='2'>4</vcpu>`, `<cmdline>console=hvc0</cmdline>`.
- **Deps/risks/study:** Confirms vCPU mapping and cmdline extraction coexist correctly.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-pci-dev-syntax.cfg`
- **Purpose/role:** HVM PCI passthrough syntax-variation fixture.
- **Key config:** `pci=[ "0001:0c:1b.2", "01:13.0" ]` (second omits domain).
- **Deps/risks/study:** Parser must normalize short PCI BDF syntax with default domain.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-pci-dev-syntax.xml`
- **Purpose/role:** Expected XML with normalized PCI hostdev addresses.
- **Key config:** first hostdev domain `0x0001`; second normalized to `0x0000`.
- **Deps/risks/study:** High-value coverage for address parsing and hex normalization.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-pci-devs.cfg`
- **Purpose/role:** HVM PCI passthrough fixture using fully qualified domains.
- **Key config:** `pci=[ "0001:0c:1b.2", "0000:01:13.0" ]`.
- **Deps/risks/study:** Control case for explicit-domain syntax.

### `sources/virtualization-containers/libvirt/tests/xmconfigdata/test-pci-devs.xml`
- **Purpose/role:** Expected XML for explicit PCI passthrough list.
- **Key config:** two `<hostdev type='pci' managed='no'>` entries with parsed address fields.
- **Deps/risks/study:** Integration point for Xen->libvirt hostdev translation; risk is mis-ordered or malformed address fields.



