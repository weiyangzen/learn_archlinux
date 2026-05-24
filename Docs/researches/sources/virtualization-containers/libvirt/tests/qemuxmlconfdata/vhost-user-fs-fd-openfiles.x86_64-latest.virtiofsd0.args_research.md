# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/vhost-user-fs-fd-openfiles.x86_64-latest.virtiofsd0.args

Source group: `group-029819-c2e22c67eced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `vcpu-placement-static.xml`
Purpose: baseline CPU-topology/cputune parse case (`vcpu placement='static' current='2' total 6`, iothreads, emulator/iothread pinning, NUMA auto memory placement); integrates with q35 + custom CPU expansion; risk is pinning/current-vcpu mismatches or scheduler assumptions.

### `vhost-user-fs-ccw-bootindex.s390x-latest.err`
Purpose: negative validation output proving virtiofs boot order is rejected on non-PCI transport; key rule is “bootindex requires PCI”; integration guard for s390x/ccw code path; risk is cross-bus boot-order regression.

### `vhost-user-fs-ccw-bootindex.xml`
Purpose: input that triggers the above error (`filesystem driver=virtiofs` + `boot order='2'` on ccw); dependencies are shared memory backing and s390-ccw machine; risk is user expecting bootable virtiofs on ccw.

### `vhost-user-fs-ccw.s390x-latest.args`
Purpose: expected QEMU CLI for valid s390x virtiofs over vhost-user socket; key symbols are `vhost-user-fs-ccw`, `virtio-blk-ccw`, shared memory-backend-file, bootindex only on disk; integration verifies XML→argv mapping.

### `vhost-user-fs-ccw.s390x-latest.virtiofsd0.args`
Purpose: expected spawned `virtiofsd` command (`--fd`, `--shared-dir /tmp`); dependency is libvirt-managed daemon mode; risk is fd/path contract breakage.

### `vhost-user-fs-ccw.s390x-latest.xml`
Purpose: normalized domain with ccw addresses assigned for disk/fs/balloon; key config is virtiofs with managed `binary path`; integration confirms address allocation and no bootorder on fs.

### `vhost-user-fs-ccw.xml`
Purpose: source XML before normalization (no explicit ccw addresses on fs/balloon); used to test auto address assignment and defaulting; risk is unstable deterministic addressing.

### `vhost-user-fs-fd-memory.x86_64-latest.args`
Purpose: argv check for virtiofs with fd-based daemon plus shared file-backed guest memory/NUMA; key flags: `queue-size=1024`, idmap, cache/sandbox/thread-pool options; integration ensures memory-sharing prerequisites are emitted.

### `vhost-user-fs-fd-memory.x86_64-latest.virtiofsd0.args`
Purpose: virtiofsd invocation including uid/gid maps and caching/sandbox knobs; dependencies are external test virtiofsd binary + passed fd; risk is option ordering/format drift.

### `vhost-user-fs-fd-memory.x86_64-latest.xml`
Purpose: normalized XML for managed virtiofsd with idmap and queue depth; key symbols: `<memoryBacking source=file access=shared>`, `<binary xattr/cache/sandbox/thread_pool>`; integration validates XML↔daemon argv translation.

### `vhost-user-fs-fd-memory.xml`
Purpose: source fixture equivalent to latest form; role is regression anchor for stable parse/format path; low risk beyond schema default churn.

### `vhost-user-fs-fd-openfiles.x86_64-latest.args`
Purpose: argv test adding non-default queue (`1027`) and open-files limit propagation; key symbol is `queue-size=1027`; integration ensures qemu device config and daemon limits stay in sync.

### `vhost-user-fs-fd-openfiles.x86_64-latest.virtiofsd0.args`
Purpose: daemon CLI validates `--rlimit-nofile=122333`; dependency is libvirt->virtiofsd option mapping; risk is host ulimit incompatibility.

### `vhost-user-fs-fd-openfiles.x86_64-latest.xml`
Purpose: normalized XML carrying `<openfiles max='122333'/>`; integration role is schema-to-daemon option coverage; risk is invalid large values not range-checked elsewhere.

### `vhost-user-fs-fd-openfiles.xml`
Purpose: source form for openfiles fixture; confirms round-trip stability of `<binary><openfiles/>`; study note: compare with memory/openfiles variants for option matrix.

### `vhost-user-fs-hugepages.x86_64-latest.args`
Purpose: complex argv for q35 + hugepages + two bootindexed virtiofs devices; key flags include hugepage-backed memdev, multiple pcie root ports, two vhost-user-fs-pci devices, virtiofsd sockets; integration stresses boot ordering + PCI topology.

### `vhost-user-fs-hugepages.x86_64-latest.virtiofsd0.args`
Purpose: first virtiofsd process command; dependency is per-filesystem daemon spawning; risk is fd/socket mismatch under multi-fs.

### `vhost-user-fs-hugepages.x86_64-latest.virtiofsd1.args`
Purpose: second virtiofsd process command for `mount_tag2`; integration validates one-daemon-per-filesystem behavior.

### `vhost-user-fs-hugepages.x86_64-latest.xml`
Purpose: normalized output where both virtiofs filesystems have explicit PCI addresses and boot orders; key config: hugepages + shared NUMA cell; risk is bootindex/address ordering regressions.

### `vhost-user-fs-hugepages.xml`
Purpose: source with second virtiofs intentionally missing address despite boot order; integration role is validation/auto-assignment behavior probe; risk: ambiguous bootindex without deterministic bus placement.

### `vhost-user-fs-locking.x86_64-7.2.0.args`
Purpose: version-pinned argv (`pc-i440fx-7.2`) verifying lock options mapping with legacy virtiofsd arg style; key symbols: queue=1024, shared memory file backend; integration checks compat path for older machine/QEMU.

### `vhost-user-fs-locking.x86_64-7.2.0.virtiofsd0.args`
Purpose: daemon options include `flock` and `posix_lock`; integration ensures `<lock posix/flock>` XML maps correctly; risk is backend lock semantic mismatch.

### `vhost-user-fs-locking.x86_64-7.2.0.xml`
Purpose: normalized XML with `<sandbox mode='namespace'/>` and `<lock posix='on' flock='on'/>`; study note: compare with `latest` style to track compatibility abstractions.

### `vhost-user-fs-locking.xml`
Purpose: generic-source equivalent of locking fixture; role is parser baseline without fixed machine version; risk minimal.

### `vhost-user-fs-readonly.x86_64-latest.args`
Purpose: argv for managed virtiofsd readonly mount path; key config emits standard fs device and relies on daemon `--readonly`; integration validates readonly contract split across XML and daemon CLI.

### `vhost-user-fs-readonly.x86_64-latest.virtiofsd0.args`
Purpose: daemon command includes `--readonly`; dependency is managed-daemon mode; risk is silent write-enable if flag dropped.

### `vhost-user-fs-readonly.x86_64-latest.xml`
Purpose: normalized XML with `<readonly/>` in filesystem and managed daemon settings; integration verifies readonly attribute handling.

### `vhost-user-fs-readonly.xml`
Purpose: source fixture for readonly virtiofs; study note: pair with sock-readonly negative case.

### `vhost-user-fs-sock-readonly.x86_64-latest.err`
Purpose: negative output asserting readonly cannot be requested when virtiofsd is externally started (`source socket=` mode); safeguards ownership boundary.

### `vhost-user-fs-sock-readonly.xml`
Purpose: invalid input with `<source socket='/tmp/sock'/>` plus `<readonly/>`; integration checks validation gate before argv generation.

### `vhost-user-fs-sock.x86_64-latest.args`
Purpose: valid external-socket virtiofs argv (`-chardev socket path=/tmp/sock` + `vhost-user-fs-pci`); dependency is pre-launched daemon/socket availability; risk is runtime connect failure outside libvirt control.

### `vhost-user-fs-sock.x86_64-latest.xml`
Purpose: normalized XML for external socket virtiofs mount; integration confirms no managed `<binary>` stanza is needed.

### `vhost-user-fs-sock.xml`
Purpose: source variant for external-socket mode; role is round-trip baseline.

### `vhost-user-gpu-secondary.x86_64-latest.args`
Purpose: argv for primary `vhost-user-vga` plus secondary `vhost-user-gpu-pci`; key symbols are two chardev-backed vhost-user video devices and shared memfd RAM; integration tests multi-video primary election.

### `vhost-user-gpu-secondary.x86_64-latest.xml`
Purpose: normalized XML with two `<video driver='vhostuser'>`, first primary yes; risk is primary/slot inversion.

### `vhost-user-gpu-secondary.xml`
Purpose: source with minimal video declarations; integration role is default primary assignment + address injection.

### `vhost-user-vga.x86_64-latest.args`
Purpose: single vhost-user-vga device argv path; dependency is chardev fd for backend; integration confirms translation from vhostuser video model.

### `vhost-user-vga.x86_64-latest.xml`
Purpose: normalized single-vhostuser video domain; study note: compare with secondary variant for primary defaults.

### `vhost-user-vga.xml`
Purpose: source baseline for vhost-user VGA conversion.

### `vhost-vsock-auto.x86_64-latest.args`
Purpose: argv for virtio vsock with auto CID resolved to concrete `guest-cid:42`; key symbol `vhost-vsock-pci` + `vhostfd`; integration tests auto CID allocator.

### `vhost-vsock-auto.x86_64-latest.xml`
Purpose: normalized XML preserves `<cid auto='yes'/>` while argv uses numeric CID; risk is allocator collision/state drift.

### `vhost-vsock-auto.xml`
Purpose: source fixture for auto CID behavior on PCI virtio-vsock.

### `vhost-vsock-ccw-auto.s390x-latest.args`
Purpose: s390x ccw argv for auto CID vsock (`vhost-vsock-ccw`); dependency on ccw devno assignment; integration covers non-PCI transport mapping.

### `vhost-vsock-ccw-auto.s390x-latest.xml`
Purpose: normalized XML with `<cid auto='yes'/>` and ccw address; risk is devno conflict with other virtio devices.

### `vhost-vsock-ccw-auto.xml`
Purpose: source minimal ccw vsock fixture; role is auto-address/auto-cid normalization test.

### `vhost-vsock-ccw-iommu.s390x-latest.args`
Purpose: argv validates `iommu_platform=true` mapping for ccw vsock and fixed CID=4; integration checks `<driver iommu='on'/>` support.

### `vhost-vsock-ccw-iommu.s390x-latest.xml`
Purpose: normalized XML with explicit CID and iommu driver flag; risk is unsupported iommu on backend/QEMU versions.

### `vhost-vsock-ccw-iommu.xml`
Purpose: source fixture for ccw vsock iommu flag; study note: compare against non-iommu ccw case.

### `vhost-vsock-ccw.s390x-latest.args`
Purpose: baseline fixed-CID ccw vsock argv; key symbol `guest-cid:4`; integration ensures explicit CID propagation.

### `vhost-vsock-ccw.s390x-latest.xml`
Purpose: normalized XML for fixed CID + ccw devno; risk is manual CID collision with other guests.

### `vhost-vsock-ccw.xml`
Purpose: source equivalent of fixed-CID ccw vsock.

### `vhost-vsock.x86_64-latest.args`
Purpose: PCI vsock fixed-CID argv (`slot 0x7`); integration validates basic vhost-vsock device emission.

### `vhost-vsock.x86_64-latest.xml`
Purpose: normalized fixed-CID vsock XML with PCI address; study note: compare with auto-CID sibling.

### `vhost-vsock.xml`
Purpose: source fixture matching fixed-CID PCI case.

### `vhost_queues-invalid.x86_64-latest.err`
Purpose: XML schema validation error for negative `driver queues='-5'`; protects virtnet/vhost queue count constraints.

### `vhost_queues-invalid.xml`
Purpose: invalid input fixture with `interface driver name='vhost' queues='-5'`; integration ensures parser rejects before command generation.

### `video-bochs-display-device.x86_64-latest.args`
Purpose: argv mapping for bochs display (`bochs-display`, `vgamem=16MiB`); dependencies include PCI sloting and default audio none; integration tests bochs backend selection.

### `video-bochs-display-device.x86_64-latest.xml`
Purpose: normalized bochs video XML (`vram=16384`, primary yes); risk is vram unit conversion errors.

### `video-bochs-display-device.xml`
Purpose: source minimal bochs model fixture; role is default expansion (controllers, primary flag, addresses).

### `video-bochs-edid-none.x86_64-latest.args`
Purpose: bochs EDID-omitted path; argv intentionally lacks `edid=` property; integration ensures “none” means default behavior.

### `video-bochs-edid-none.x86_64-latest.xml`
Purpose: normalized XML without `edid` attribute; study note: contrast with explicit on/off fixtures.

### `video-bochs-edid-none.xml`
Purpose: source bochs model with no EDID setting.

### `video-bochs-edid-off.x86_64-latest.args`
Purpose: bochs EDID disabled mapping (`edid:false`); integration verifies explicit off conversion.

### `video-bochs-edid-off.x86_64-latest.xml`
Purpose: normalized bochs XML with `edid='off'`; risk is backend feature availability assumptions.

### `video-bochs-edid-off.xml`
Purpose: source bochs EDID-off fixture.

### `video-bochs-edid-on.x86_64-latest.args`
Purpose: bochs EDID enabled mapping (`edid:true`); integration tests positive EDID flag path.

### `video-bochs-edid-on.x86_64-latest.xml`
Purpose: normalized bochs XML with `edid='on'`.

### `video-bochs-edid-on.xml`
Purpose: source bochs EDID-on input.

### `video-device-pciaddr-default.x86_64-latest.args`
Purpose: multi-QXL argv with deterministic default PCI placement; key symbols: qxl-vga + two qxl secondaries at slots 0x3/0x4/0x5; integration checks address allocator ordering.

### `video-device-pciaddr-default.x86_64-latest.xml`
Purpose: normalized XML reflecting allocated addresses and primary selection; risk is default slot drift causing migration/test churn.

### `video-device-pciaddr-default.xml`
Purpose: source where primary is on second listed video and VNC has fixed port; role is canonicalization of primary and graphics autoport.

### `video-invalid-multiple-devices.x86_64-latest.err`
Purpose: validation error enforcing `video type='none'` must be sole video device.

### `video-invalid-multiple-devices.xml`
Purpose: invalid input mixing `qxl` and `none`; integration ensures exclusivity rule is enforced early.

### `video-multiple-primaries.x86_64-latest.err`
Purpose: validation error for multiple `primary='yes'` video models; protects single-primary contract.

### `video-multiple-primaries.xml`
Purpose: invalid fixture with VGA and QXL both primary; study note: checks precedence is not auto-resolved.

### `video-none-device.x86_64-latest.args`
Purpose: argv case with no video device emitted (only VNC + other devices), because model type none suppresses display adapter creation; integration tests explicit headless semantics.

### `video-none-device.x86_64-latest.xml`
Purpose: normalized XML preserves `<model type='none'/>` with alias; risk is accidental fallback video injection.

### `video-none-device.xml`
Purpose: source fixture for headless video-none model.

### `video-qxl-device-vgamem.x86_64-latest.args`
Purpose: QXL primary device with explicit VGA memory mapping (`vgamem_mb=16`); integration validates unit conversion from KiB-style XML fields.

### `video-qxl-device-vgamem.x86_64-latest.xml`
Purpose: normalized XML with qxl `ram/vram/vgamem` populated and primary yes.

### `video-qxl-device-vgamem.xml`
Purpose: source minimal qxl model expanded to full defaults in latest form.

### `video-qxl-device-vram64.x86_64-latest.args`
Purpose: QXL primary with 64-bit VRAM aperture (`vram64_size_mb=128`); integration tests qxl vram64 support.

### `video-qxl-device-vram64.x86_64-latest.xml`
Purpose: normalized qxl XML includes `vram64='131072'`; risk is host/QEMU support mismatch for vram64.

### `video-qxl-device-vram64.xml`
Purpose: source fixture for qxl vram64 field round-trip.

### `video-qxl-device.x86_64-latest.args`
Purpose: baseline single qxl primary argv generation; integration anchor for qxl defaults.

### `video-qxl-device.x86_64-latest.xml`
Purpose: normalized single qxl primary XML with full memory fields.

### `video-qxl-device.xml`
Purpose: source minimal qxl fixture.

### `video-qxl-edid-off-fail.x86_64-latest.err`
Purpose: validation error documenting QXL does not support EDID flags.

### `video-qxl-edid-off-fail.xml`
Purpose: invalid qxl input with `edid='off'`; integration ensures capability checks.

### `video-qxl-edid-on-fail.x86_64-latest.err`
Purpose: same unsupported-feature error for `edid='on'`.

### `video-qxl-edid-on-fail.xml`
Purpose: invalid positive EDID case for qxl.

### `video-qxl-heads.x86_64-latest.args`
Purpose: multi-QXL argv with varying `max_outputs` and per-device vram/vgamem; integration tests heads-to-max_outputs mapping across primary/secondary cards.

### `video-qxl-heads.x86_64-latest.xml`
Purpose: normalized XML for three qxl devices with heads 1/3/7 and explicit addresses.

### `video-qxl-heads.xml`
Purpose: source with reordered video entries; role is canonical ordering/primary placement normalization.

### `video-qxl-noheads.x86_64-latest.args`
Purpose: qxl device without explicit heads defaults to 1 (`max_outputs=1`); integration checks defaulting behavior.

### `video-qxl-noheads.x86_64-latest.xml`
Purpose: normalized XML adds `heads='1'` and primary flag.

### `video-qxl-noheads.xml`
Purpose: source missing heads field for default-value test.

### `video-qxl-resolution.x86_64-latest.args`
Purpose: qxl resolution mapping to device `xres/yres`; integration validates nested `<resolution>` translation.

### `video-qxl-resolution.x86_64-latest.xml`
Purpose: normalized XML includes `<resolution x='1280' y='720'/>`.

### `video-qxl-resolution.xml`
Purpose: source equivalent for qxl resolution test.

### `video-qxl-sec-device-vgamem.x86_64-latest.args`
Purpose: primary+secondary qxl with explicit vgamem on both; integration verifies secondary qxl memory params are emitted.

### `video-qxl-sec-device-vgamem.x86_64-latest.xml`
Purpose: normalized dual-qxl XML with per-device `vgamem=16384`.

### `video-qxl-sec-device-vgamem.xml`
Purpose: source minimal dual-qxl fixture expanded with defaults.

### `video-qxl-sec-device-vram64.x86_64-latest.args`
Purpose: dual-qxl argv where secondary includes `vram64_size_mb=128`; integration checks per-device vram64, not just primary.

### `video-qxl-sec-device-vram64.x86_64-latest.xml`
Purpose: normalized XML carries secondary `vram64='131072'`.

### `video-qxl-sec-device-vram64.xml`
Purpose: source for secondary-only vram64 coverage.

### `video-qxl-sec-device.x86_64-latest.args`
Purpose: baseline dual-qxl (primary + secondary) mapping.

### `video-qxl-sec-device.x86_64-latest.xml`
Purpose: normalized dual-qxl XML with addresses and primary selection.

### `video-qxl-sec-device.xml`
Purpose: source minimal dual-qxl fixture.

### `video-ramfb-display-device-pci-address.x86_64-latest.err`
Purpose: validation error proving ramfb does not accept explicit PCI address.

### `video-ramfb-display-device-pci-address.xml`
Purpose: invalid input combining `model type='ramfb'` with `<address type='pci'>`; integration enforces model-specific address rules.

### `video-ramfb-display-device.x86_64-latest.args`
Purpose: valid ramfb argv (`-device ramfb`) with no address; integration checks headless/simple framebuffer mapping.

### `video-ramfb-display-device.x86_64-latest.xml`
Purpose: normalized XML sets ramfb as primary/heads=1 and omits address.

### `video-ramfb-display-device.xml`
Purpose: source minimal ramfb fixture.

### `video-vga-device-vgamem.x86_64-latest.args`
Purpose: VGA device with explicit video RAM (`vgamem_mb=16`) mapping.

### `video-vga-device-vgamem.x86_64-latest.xml`
Purpose: normalized VGA XML with `vram='16384'` and primary yes.

### `video-vga-device-vgamem.xml`
Purpose: source VGA vram fixture.

### `video-vga-device.x86_64-latest.args`
Purpose: baseline VGA device argv generation; same functional path as vgamem fixture.

### `video-vga-device.x86_64-latest.xml`
Purpose: normalized VGA primary device with explicit PCI address.

### `video-vga-device.xml`
Purpose: source minimal VGA fixture.

### `video-vga-edid-none.x86_64-latest.args`
Purpose: VGA default-EDID path (no `edid=` emitted); integration ensures unset means backend default.

### `video-vga-edid-none.x86_64-latest.xml`
Purpose: normalized XML keeps no EDID attribute.

### `video-vga-edid-none.xml`
Purpose: source VGA without EDID explicitness.

### `video-vga-edid-off.x86_64-latest.args`
Purpose: VGA EDID disabled mapping (`edid:false`).

### `video-vga-edid-off.x86_64-latest.xml`
Purpose: normalized VGA XML with `edid='off'`.

### `video-vga-edid-off.xml`
Purpose: source VGA EDID-off fixture.

### `video-vga-edid-on.x86_64-latest.args`
Purpose: VGA EDID enabled mapping (`edid:true`).

### `video-vga-edid-on.x86_64-latest.xml`
Purpose: normalized VGA XML with `edid='on'`.

### `video-vga-edid-on.xml`
Purpose: source VGA EDID-on fixture.

### `video-vga-qxl-heads.x86_64-latest.args`
Purpose: mixed naming fixture that still emits qxl-vga + qxl devices with multiple heads; integration checks multi-qxl topology and heads mapping.

### `video-vga-qxl-heads.x86_64-latest.xml`
Purpose: normalized output mirrors qxl-heads scenario with explicit addresses.

### `video-vga-qxl-heads.xml`
Purpose: source ordering variant for same multi-qxl-heads behavior.

### `video-virtio-blob-off.x86_64-latest.args`
Purpose: virtio-vga + virtio-gpu secondary with blob resources disabled (`blob:false`).

### `video-virtio-blob-off.x86_64-latest.xml`
Purpose: normalized XML includes `blob='off'` on both virtio video models.

### `video-virtio-blob-off.xml`
Purpose: source fixture for blob-off semantics and primary/secondary handling.

### `video-virtio-blob-on.x86_64-latest.args`
Purpose: same as above but blob enabled (`blob:true`) and memfd-backed RAM; integration covers feature flag toggle.

### `video-virtio-blob-on.x86_64-latest.xml`
Purpose: normalized XML includes `blob='on'` for both virtio video devices.

### `video-virtio-blob-on.xml`
Purpose: source blob-on fixture.

### `video-virtio-edid-none.x86_64-latest.args`
Purpose: virtio-vga default EDID behavior (no explicit flag); integration baseline for virtio EDID support.

### `video-virtio-edid-none.x86_64-latest.xml`
Purpose: normalized XML omits EDID attribute for virtio model.

### `video-virtio-edid-none.xml`
Purpose: source no-EDID virtio fixture.

### `video-virtio-edid-off.x86_64-latest.args`
Purpose: virtio-vga with EDID disabled (`edid:false`).

### `video-virtio-edid-off.x86_64-latest.xml`
Purpose: normalized virtio XML with `edid='off'`.

### `video-virtio-edid-off.xml`
Purpose: source EDID-off virtio fixture.

### `video-virtio-edid-on.x86_64-latest.args`
Purpose: virtio-vga with EDID enabled (`edid:true`).

### `video-virtio-edid-on.x86_64-latest.xml`
Purpose: normalized virtio XML with `edid='on'`.

### `video-virtio-edid-on.xml`
Purpose: source EDID-on virtio fixture.

### `video-virtio-gpu-ccw-auto.s390x-latest.args`
Purpose: s390x ccw virtio-gpu auto-address case (`virtio-gpu-ccw`), with VNC and balloon on ccw; integration validates transport-specific addressing.

### `video-virtio-gpu-ccw-auto.s390x-latest.xml`
Purpose: normalized XML shows assigned devnos for disk/video/balloon and primary virtio video.

### `video-virtio-gpu-ccw-auto.xml`
Purpose: minimal source proving automatic ccw device numbering and controller insertion.

### `video-virtio-gpu-ccw.s390x-latest.args`
Purpose: explicit dual virtio-gpu-ccw argv with fixed devnos and secondary video.

### `video-virtio-gpu-ccw.s390x-latest.xml`
Purpose: normalized XML representing two virtio videos on ccw, one primary.

### `video-virtio-gpu-ccw.xml`
Purpose: source for explicit multi-video ccw mapping; risk is devno collisions across devices.

### `video-virtio-gpu-device.x86_64-latest.args`
Purpose: baseline single virtio-vga device argv on x86_64.

### `video-virtio-gpu-device.x86_64-latest.xml`
Purpose: normalized XML with one primary virtio video and PCI address.

### `video-virtio-gpu-device.xml`
Purpose: source minimal virtio-gpu device fixture.

### `video-virtio-gpu-sdl-gl.x86_64-latest.args`
Purpose: SDL graphics with GL enabled and virtio-vga-gl backend (`virtio-vga-gl`); integration checks graphics backend + 3D accel coupling.

### `video-virtio-gpu-sdl-gl.x86_64-latest.xml`
Purpose: normalized XML with `<graphics type='sdl'><gl enable='yes'/>` and `<acceleration accel3d='yes'/>`.

### `video-virtio-gpu-sdl-gl.xml`
Purpose: source for SDL+GL virtio-gpu path.

### `video-virtio-gpu-secondary.x86_64-latest.args`
Purpose: dual virtio video argv (`virtio-vga` primary + `virtio-gpu-pci` secondary); integration tests mixed primary/secondary virtio model emission.

### `video-virtio-gpu-secondary.x86_64-latest.xml`
Purpose: normalized XML with two virtio videos and explicit addresses.

### `video-virtio-gpu-secondary.xml`
Purpose: source minimal secondary-video fixture.

### `video-virtio-gpu-spice-gl.x86_64-latest.args`
Purpose: SPICE+GL virtio-vga-gl path with rendernode and spice audio backend; integration validates cross-subsystem options (`-spice gl=on`, `audiodev spice`).

### `video-virtio-gpu-spice-gl.x86_64-latest.xml`
Purpose: normalized XML with `<graphics type='spice'><gl .../></graphics>` and 3D acceleration on virtio video.

### `video-virtio-gpu-spice-gl.xml`
Purpose: source fixture for SPICE GL rendering pipeline.

### `video-virtio-gpu-virgl.x86_64-latest.args`
Purpose: virgl-enabled virtio-vga-gl in headless/no-graphics mode; integration checks that model acceleration alone selects GL-capable device.

### `video-virtio-gpu-virgl.x86_64-latest.xml`
Purpose: normalized XML expresses virgl via `<acceleration accel3d='yes'/>` on virtio model.

### `video-virtio-gpu-virgl.xml`
Purpose: source virgl fixture baseline.

### `video-virtio-vga-gpu-gl.x86_64-latest.args`
Purpose: mixed dual 3D virtio devices (`virtio-vga-gl` + `virtio-gpu-gl-pci`); integration checks secondary GL variant mapping.

### `video-virtio-vga-gpu-gl.x86_64-latest.xml`
Purpose: normalized XML with two virtio video models, both accel3d enabled.

### `video-virtio-vga-gpu-gl.xml`
Purpose: source equivalent for dual GL virtio video devices.

### `video-virtio-vga.x86_64-latest.args`
Purpose: baseline single `virtio-vga` mapping without GL/blob/EDID extras.

### `video-virtio-vga.x86_64-latest.xml`
Purpose: normalized XML with primary virtio video at PCI slot 0x02.

### `video-virtio-vga.xml`
Purpose: source minimal virtio-vga fixture.

### `virtio-9p-createmode.x86_64-latest.args`
Purpose: argv coverage for 9p fsdev mode bits (`fmode`/`dmode`) across four mounts; key symbols are `-fsdev local ...` variants and `virtio-9p-pci` devices; integration validates mode formatting and omission defaults.

### `virtio-9p-createmode.x86_64-latest.xml`
Purpose: normalized XML canonicalizes mode strings (`0644`, `0755`, etc.) and device addresses.

### `virtio-9p-createmode.xml`
Purpose: source fixture with mixed mode literal styles (`644` vs `0644`) to test normalization; risk is octal parsing ambiguity.

### `virtio-9p-multidevs.x86_64-latest.args`
Purpose: argv test for 9p `multidevs` policy mapping (`remap`, `forbid`, `warn`).

### `virtio-9p-multidevs.x86_64-latest.xml`
Purpose: normalized XML preserving each mount’s multidevs strategy; integration ensures policy-specific fsdev emission.

### `virtio-9p-multidevs.xml`
Purpose: source fixture equivalent for multidevs options.

### `virtio-input-passthrough.x86_64-latest.args`
Purpose: virtio input passthrough argv using `virtio-input-host-pci` with evdev source; integration verifies host device passthrough mapping.

### `virtio-input-passthrough.x86_64-latest.xml`
Purpose: normalized XML with `<input type='passthrough' bus='virtio'><source evdev=.../>`; risk is host path validity/security.

### `virtio-input-passthrough.xml`
Purpose: source passthrough input fixture without explicit address.

### `virtio-input.x86_64-latest.args`
Purpose: argv for regular virtio mouse/keyboard/tablet devices; key symbols are three virtio input PCI devices plus PS/2 defaults.

### `virtio-input.x86_64-latest.xml`
Purpose: normalized XML showing explicit addresses for virtio inputs and retained legacy PS/2 inputs.

### `virtio-input.xml`
Purpose: source fixture for mixed virtio + PS/2 input handling and partial manual addressing.

### `virtio-iommu-aarch64.aarch64-latest.args`
Purpose: aarch64 `virt` machine argv validating virtio-iommu device emission (`aw-bits=48`, `granule=64k`) with UEFI pflash setup; dependencies are ACPI-enabled virt machine and firmware images; integration role is architecture-specific IOMMU command-line synthesis with risk around machine/firmware version coupling.

