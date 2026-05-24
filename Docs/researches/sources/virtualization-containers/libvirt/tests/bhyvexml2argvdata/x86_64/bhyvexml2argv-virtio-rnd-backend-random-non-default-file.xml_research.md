# Research: sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd-backend-random-non-default-file.xml

Source group: `group-029684-6ad2d5fcc8e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-2-controllers.args`
Golden bhyve argv for 2 NVMe disks; checks separate PCI slots (`-s 2:0`, `-s 3:0`); depends on bhyve NVMe backend; validates XML disk-to-argv mapping and slot allocation risk.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-2-controllers.ldargs`
Golden loader argv (`bhyveload -d /tmp/freebsd.img`); asserts first disk chosen for bootloader; dependency `bhyveload`; verifies boot source derivation for multi-NVMe layouts.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-2-controllers.xml`
Input domain with `bus='nvme'` disks (`nvme0n1`, `nvme1n1`); drives argv expectations above; risk area: naming/controller semantics vs actual slot assignment.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-same-controller.args`
Golden bhyve argv for two NVMe namespaces still emitted as separate `-s` devices; integration check that parser normalizes same-controller namespace naming into valid bhyve topology.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-same-controller.ldargs`
Bootloader remains first disk image; validates boot selection unaffected by namespace-style target names.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-nvme-same-controller.xml`
Two NVMe targets `nvme0n1` and `nvme0n2`; tests translation behavior when XML implies same logical controller; risk: incorrect collapsing or ordering.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-virtio-console-mixed-addr.args`
Expected `virtio-console` argument packs two channel name/path pairs in one PCI function; confirms mixed explicit/implicit channel addresses still coalesce correctly.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-virtio-console-mixed-addr.ldargs`
Standard `bhyveload` boot from SATA disk; confirms console channel presence does not alter bootloader args.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-2-virtio-console-mixed-addr.xml`
Domain combines SATA disk plus 2 unix channels (`org.qemu.guest_agent.*`), one with explicit virtio-serial address; validates channel aggregation and port assignment defaults.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-4-consoles.args`
Golden argv with LPC plus four serial endpoints (`com1..com4`) using nmdm/tcp variants; validates multi-console expansion and index mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-4-consoles.ldargs`
Normal loader args; console inventory should not affect loader command.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-4-consoles.xml`
Defines SATA disk, virtio-net, and four serial devices (auto nmdm, loopback tcp, wildcard tcp, explicit nmdm pair); integration stress for serial target selection.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-acpiapic.args`
Base bhyve argv unchanged by `<acpi/>/<apic/>`; ensures feature tags are accepted but do not emit extra bhyve CLI switches here.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-acpiapic.ldargs`
Default loader args; ACPI/APIC should not alter loader phase.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-acpiapic.xml`
Adds `<features><apic/><acpi/></features>` on base VM; compatibility/acceptance test for bhyve feature handling.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-1.args`
Expected LPC (`-s 1:0,lpc`) when ISA controller explicitly placed at PCI slot 1; validates direct address propagation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-1.ldargs`
Standard bootloader command; ISA placement should not impact load stage.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-1.xml`
Explicit ISA controller PCI address `slot='0x01'`; ensures bhyve emitter honors user slot for LPC device.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-31.args`
Expected LPC emitted at slot 31 (`-s 31:0,lpc`); boundary test for top conventional slot.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-31.ldargs`
No loader change; validates independence from PCI addressing edge.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-isa-controller-on-slot-31.xml`
ISA controller at `slot='0x1f'`; validates upper-bound accepted mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-more-than-32-sata-disks.args`
Golden argv splits 35 SATA disks across AHCI controllers (`-s 2:0` with 30 entries, `-s 3:0` with remaining); key scaling/inventory boundary test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-more-than-32-sata-disks.ldargs`
Bootloader uses first disk (`freebsd1.img`); asserts deterministic primary-disk selection in huge disk sets.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-more-than-32-sata-disks.xml`
Large disk matrix (`hda`..`hdak`) plus virtio-net; tests address planner, multi-controller fanout, and unusual naming progression risk (`hdad` absent in sample).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-sata-disks.args`
Single AHCI controller with 3 disks in one `-s` option; checks packing behavior for modest multi-disk SATA case.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-sata-disks.ldargs`
Boot disk expected `/tmp/freebsd1.img`; validates first-entry selection rule.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-sata-disks.xml`
Three SATA disks (two paths duplicate intentionally); checks that duplicate source paths are still emitted as distinct drive slots.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-virtio-disks.args`
Expected virtio-blk disks at slots 2/4/5 with net at slot 3; verifies deterministic slot ordering with mixed device classes.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-virtio-disks.ldargs`
Loader boots from first virtio disk; validates disk ordering policy.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-multiple-virtio-disks.xml`
Three virtio disks (`vda/vdb/vdc`) plus fixed net PCI address; integration test for multi-virtio address translation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-more-than-32-sata-disks.xml`
Input for alternative capability mode where >32 SATA disks likely unsupported/split differently; negative/compatibility probe for `no32devs` logic.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-multiple-sata-disks.args`
In `no32devs` mode each SATA disk emitted as separate `ahci-hd` device (`-s 2`, `-s 3`, `-s 4`); key fallback path test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-multiple-sata-disks.ldargs`
Bootloader unaffected; still first disk.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-multiple-sata-disks.xml`
Same 3-disk SATA XML as normal case; paired with different expected args to validate capability-conditional emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-single-sata-disk.args`
`no32devs` single disk becomes `-s 2:0,ahci-hd,/tmp/freebsd.img`; verifies per-disk form even without multiplicity.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-single-sata-disk.ldargs`
Standard loader expectation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-no32devs-single-sata-disk.xml`
Minimal SATA+virtio-net input backing the `ahci-hd` fallback emission path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-non-isa-controller-on-slot-1.args`
With UEFI bootrom occupying slot 1 semantics, net explicitly on slot 1 and LPC moved to slot 2; validates collision resolution/prioritization rules.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-non-isa-controller-on-slot-1.ldargs`
`dummy` loader indicates this test bypasses real loader generation (UEFI path); dependency is test harness mock/placeholder behavior.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-non-isa-controller-on-slot-1.xml`
UEFI loader plus interface pinned to PCI slot 1; checks non-ISA occupant at slot 1 forces LPC relocation and preserves explicit net address.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-sata-disk.args`
Baseline SATA args using packed AHCI form (`ahci,hd:...`); canonical reference for many variants.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-sata-disk.ldargs`
Baseline loader args (`bhyveload -d /tmp/freebsd.img`).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-sata-disk.xml`
Simplified baseline XML without explicit device PCI addresses; checks default assignment path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-virtio-disk.args`
Single virtio-blk disk expected on slot 2 plus net slot 3; validates standard virtio disk mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-virtio-disk.ldargs`
Default loader from virtio disk source file.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-addr-single-virtio-disk.xml`
Virtio disk (`vda`) with explicit net PCI address; confirms cross-device slot layout coherence.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-base.args`
Primary “golden base” bhyve runtime command; used as reference for regression comparisons.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-base.ldargs`
Primary base loader command; reference point for bootloader behavior.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-base.xml`
Canonical base domain (SATA disk + virtio-net with explicit addresses); foundation for feature-delta tests.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder.args`
Runtime includes disk+cdrom on same AHCI; tests order-preserving CLI packing.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder.ldargs`
Loader boots from cdrom (`-d /tmp/cdrom.iso`) due `<boot dev='cdrom'/>`; key boot-policy translation test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder.xml`
Defines HD + CDROM with global boot preference `cdrom`; ensures loader-source resolver honors OS-level boot dev.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder1.args`
Same hardware topology as bootorder case; runtime unaffected by boot choice changes.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder1.ldargs`
Boot source set to HDD (`/tmp/freebsd.img`) via `<boot dev='hd'/>`; verifies alternate branch.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder1.xml`
Explicit `boot dev='hd'` with disk+cdrom; tests loader selection precedence.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder2.xml`
Negative-style input: boot says cdrom but no cdrom device exists; likely validation/error path for inconsistent boot target.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder3.args`
Runtime with bootable cdrom carrying per-device `<boot order='1'/>`; same packed AHCI output as similar cases.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder3.ldargs`
Loader chooses cdrom by per-device boot order; checks order-attribute resolver when global `<boot>` absent.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder3.xml`
Device-level boot order on cdrom only; confirms per-device boot semantics for bhyveload path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder4.xml`
Both disk and cdrom set boot order (`1` for cdrom, `2` for disk); ranking resolution test for loader source.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-bootorder5.xml`
Invalid-ish topology: disk and cdrom both `target dev='hda'` with conflicting PCI addresses; stress validation for duplicate target names and boot fields.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-explicitargs.args`
Runtime base command unchanged; focus is loader argument override path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-explicitargs.ldargs`
Expected direct loader invocation with explicit custom args `-X -Y -Z`; tests passthrough from `<bootloader_args>`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-explicitargs.xml`
Sets `<bootloader_args>` only; ensures loader command assembly can override default `-m/-d/name` pattern.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-timeout.args`
Runtime uses `ahci-hd` variant (likely capability mode); checks consistency when timeout wrapper enabled for loader only.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-timeout.ldargs`
Loader wrapped by GNU `timeout --foreground --verbose -k 20s 300s`; integration dependency on `timeout` binary and timeout configuration wiring.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-bhyveload-timeout.xml`
Base domain used to test optional loader-timeout feature injection.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune-invalid-device.xml`
Negative case: blkiotune path `/dev/sda` device-specific limits on bhyve; validates unsupported/invalid device path handling.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune-multiple-devices.xml`
Negative/constraint case: multiple `<blkiotune><device>` entries (`*` and `/dev/hda`); tests bhyve backend limitation to simpler policy.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune-weight.xml`
Negative/unsupported field test: includes `<weight>` plus rates; ensures parser rejects/ignores unsupported weight for bhyve driver.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune.args`
Runtime unchanged versus base; confirms accepted blkiotune does not modify bhyve CLI.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune.ldargs`
Standard loader command; blkiotune has no loader impact.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-blkiotune.xml`
Allowed blkiotune wildcard device (`path='*'`) with rate limits; acceptance path test for non-emitted QoS metadata.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-commandline.args`
Expected additional runtime args `ARGUMENT1 ARGUMENT2` appended before VM name; validates bhyve namespace extension passthrough.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-commandline.ldargs`
Default loader; custom bhyve commandline extension should not leak into loader phase.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-commandline.xml`
Uses `xmlns:bhyve` and `<bhyve:commandline>` args; key symbol for extension namespace parsing and CLI injection order.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console-master-slave-not-specified.args`
Auto-generated nmdm path for console (`/dev/nmdm<uuid>A`); tests default console endpoint derivation when master/slave omitted.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console-master-slave-not-specified.ldargs`
Standard loader; console defaults do not alter boot stage.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console-master-slave-not-specified.xml`
`<console type='nmdm'/>` without source paths; validates automatic path synthesis and UUID usage.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console.args`
Explicit console mapping to `/dev/nmdm0A`; confirms direct source propagation to `-l com1`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console.ldargs`
Baseline loader command.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-console.xml`
Console source master/slave explicitly set; integration test for using provided device nodes.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-cputopology-nvcpu-mismatch.xml`
Negative validation: `<vcpu>4</vcpu>` conflicts with topology product `1*2*1=2`; checks consistency enforcement.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-cputopology.args`
Expected `-c cpus=2,sockets=1,cores=2,threads=1`; verifies topology expansion emitted in bhyve syntax.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-cputopology.ldargs`
Standard loader; CPU topology affects runtime only.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-cputopology.xml`
Valid vcpu/topology combo; tests normal cputopology translation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-custom-loader.args`
Runtime unchanged; focus is custom bootloader command.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-custom-loader.ldargs`
Custom loader executable (`fizz_buzz_bazz`) with passthrough args `-X -Y -Z`; tests non-default bootloader support.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-custom-loader.xml`
Defines `<bootloader>` and `<bootloader_args>`; integration role: loader command override path and argument tokenization.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom-grub.args`
Runtime with AHCI cdrom only; paired with grub loader path instead of bhyveload.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom-grub.devmap`
Expected generated `device.map`: `(cd) /tmp/cdrom.iso`; dependency `grub-bhyve` device-map generation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom-grub.ldargs`
Expected grub loader invocation with `--root cd --device-map <device.map> --memory 214`; verifies grub boot path assembly.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom-grub.xml`
Domain with grub bootloader and cdrom disk; checks mapping from libvirt disk type to grub root token.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom.args`
AHCI cdrom runtime path for bhyveload flow; no grub.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom.ldargs`
`bhyveload -d /tmp/cdrom.iso`; tests cdrom boot with default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-cdrom.xml`
Global `<boot dev='cdrom'/>` plus cdrom disk; ensures loader source and AHCI media token (`cd:`) both align.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-virtio-queue-opts.xml`
Virtio disk driver opts `queues='4' queue_size='512'`; feature/compat test for queue tuning acceptance (likely unsupported in CLI emission).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-virtio-rotation-rate.xml`
Virtio disk `rotation_rate='10000'`; backend capability test for rotational metadata handling on virtio.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-virtio.args`
Golden runtime for single virtio-blk disk; baseline for virtio disk variants.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-virtio.ldargs`
Default loader for virtio disk image.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-disk-virtio.xml`
Virtio disk baseline XML with explicit PCI addresses; integration anchor for virtio disk options.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-firmware-efi.args`
Expected bootrom auto-selection (`fakefirmwaredir/BHYVE_UEFI.fd` + vars), LPC insertion, and default net MAC; tests firmware='efi' automation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-firmware-efi.ldargs`
`dummy` indicates no external loader path for this UEFI case; runtime bootrom handles firmware boot.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-firmware-efi.xml`
Uses `<os firmware='efi'>`; key config triggers implicit firmware/NVRAM resolution.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-readonly.args`
Adds `-s 4:0,virtio-9p,shared_dir=/shared/dir,ro`; validates 9p readonly option emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-readonly.ldargs`
Standard loader command.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-readonly.xml`
Filesystem with `<readonly/>`; integration test for readonly flag mapping to `,ro`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-unsupported-accessmode.xml`
Negative test: `<filesystem accessmode='mapped'>` unsupported for bhyve 9p backend.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-unsupported-driver.xml`
Negative test: filesystem driver type `loop` unsupported; parser should reject.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p-unsupported-type.xml`
Negative test: filesystem `type='bind'` unsupported for this path; ensures strict type checking.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p.args`
Expected writable 9p mapping `virtio-9p,shared_dir=/shared/dir`; baseline for 9p support.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p.ldargs`
Default bootloader args; 9p does not affect boot stage.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-fs-9p.xml`
Filesystem source/target definition without extra flags; tests core virtio-9p device synthesis.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder.args`
Three AHCI disks in runtime command; boot choice delegated to grub devmap/root.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder.devmap`
`(hd0) /tmp/freebsd3.img`; asserts boot-order-selected disk becomes grub hd0 mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder.ldargs`
`grub-bhyve --root hd0,msdos1 ...`; integration of boot-order result into grub root expression.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder.xml`
Boot order only on third disk; checks grub device map generation from per-disk `<boot order='1'/>`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder2.args`
Runtime similar to prior; focus is unusual boot order values.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder2.devmap`
Again maps `freebsd3.img` as `(hd0)` despite non-consecutive order numbers; tests numeric sort semantics.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder2.ldargs`
Same grub args expected; confirms robustness to arbitrary order values.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-bootorder2.xml`
Orders `111`, `22`, `3`; ensures smallest numeric order wins and maps to grub root.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-defaults.args`
Single-disk grub runtime baseline.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-defaults.devmap`
Default mapping `(hd0) /tmp/freebsd.img`; baseline devmap behavior.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-defaults.ldargs`
Default grub loader args without explicit boot order input.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-grub-defaults.xml`
Basic grub bootloader domain; reference for grub-specific transformations.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-input-xhci-tablet.args`
Expected USB controller/input collapse to `-s 2:0,xhci,tablet`; tests USB tablet synthesis.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-input-xhci-tablet.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-input-xhci-tablet.xml`
Defines `nec-xhci` controller + USB tablet input; integration coverage for minimal bhyve USB stack.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-isa-controller.args`
Expected explicit LPC at slot 1 from ISA controller presence; canonical ISA controller case.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-isa-controller.ldargs`
Baseline loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-isa-controller.xml`
Includes `<controller type='isa' index='0'/>`; validates generated LPC device insertion.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-isa-multiple-controllers.xml`
Negative validation: multiple ISA controllers (`index 1`,`2`) should violate bhyve expectations of single LPC-equivalent device.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-localtime.args`
Absence of `-u` flag reflects `<clock offset='localtime'/>`; key timebase behavior test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-localtime.ldargs`
Loader unchanged; clock handling is runtime-only.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-localtime.xml`
Localtime clock in XML; integration role: toggles UTC/localtime runtime flags.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-macaddr.args`
Expected net argument includes specific MAC `52:54:00:22:ee:11`; checks MAC propagation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-macaddr.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-macaddr.xml`
MAC uses double-quoted attribute; parsing robustness/format tolerance test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune-unsupported-params.args`
Runtime equals base; unsupported memtune params should not produce CLI changes (likely warning/error behavior elsewhere).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune-unsupported-params.ldargs`
No loader impact.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune-unsupported-params.xml`
Contains `soft_limit`, `swap_hard_limit`, `min_guarantee`; tests unsupported memtune field handling for bhyve.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune.args`
Runtime unchanged with memtune hard limit; confirms acceptance without CLI side effects.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-memtune.xml`
`<memtune><hard_limit unit='M'>512</hard_limit>` accepted metadata; may be bookkeeping-only in bhyve driver.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-metadata.xml`
Parser resilience test for preserved/ignored `<metadata>` with intentional mis-indentation and custom namespaces; should not affect argv generation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-msrs.args`
Includes `-w` when `<msrs unknown='ignore'/>`; key CPU feature-to-flag mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-msrs.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-msrs.xml`
Feature toggle for MSR handling; integration coverage for bhyve `-w` emission path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-net-e1000.args`
Expected NIC model becomes `e1000` in `-s` net argument; model-selection mapping test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-net-e1000.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-net-e1000.xml`
Interface model e1000 without explicit MAC; confirms defaults and model translation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-numa-empty-cpuset.xml`
Negative NUMA case: second NUMA cell missing `cpus`; validates strict NUMA cell completeness checks.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-numa-too-many-domains.xml`
Negative NUMA case: 9 NUMA cells/vCPUs; tests bhyve domain-count limits and validation boundaries.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-numa.args`
Expected runtime NUMA flags `-n id=0... -n id=1...` plus UEFI bootrom/LPC; checks full NUMA + EFI combined emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-numa.ldargs`
`dummy` loader (UEFI runtime path); NUMA affects runtime args only.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-numa.xml`
Valid 2-cell NUMA split for 8 vCPUs on EFI VM; integration stress for memory unit conversion (`KiB` to `size` in MB-ish arg).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-nvme.args`
NVMe runtime includes queue tuning `maxq=2,qsz=256`; key symbol mapping from disk driver queues.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-nvme.ldargs`
Standard loader from NVMe-backed file.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-nvme.xml`
NVMe disk with `driver queues/queue_size`; integration role: NVMe-specific CLI option generation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru-multiple-devs.args`
Runtime includes `-S` (wired memory) and three `passthru` devices with explicit host BDFs and mixed guest placement; checks hostdev fanout + sloting.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru-multiple-devs.ldargs`
Standard loader despite passthrough use.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru-multiple-devs.xml`
Multiple unmanaged PCI hostdevs, one with explicit guest address; integration stress for BDF parsing and assignment defaults.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru.args`
Single passthrough device baseline; confirms `-S` + `passthru,3/0/0`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-passthru.xml`
Baseline hostdev passthrough XML with locked memory backing; reference for passthrough variants.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sata-rotation-rate.args`
AHCI packed args include per-disk `nmrr=` values (7200/5400/1); tests rotation-rate to bhyve token conversion.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sata-rotation-rate.ldargs`
Bootloader from first SATA disk.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sata-rotation-rate.xml`
Three SATA disks with `rotation_rate`; integration role: verify per-drive metadata ordering within packed AHCI arg list.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub-nocons.args`
Runtime has nmdm serial but grub loader expected without `--cons-dev`; verifies serial presence alone doesn’t force grub console binding.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub-nocons.devmap`
Standard `(hd0)` map for grub boot.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub-nocons.ldargs`
`grub-bhyve` args omit `--cons-dev`; key behavior distinction vs serial-grub case.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub-nocons.xml`
Grub loader + serial device with AHCI-HD style disk path; validates console option policy.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub.args`
Runtime similar but with packed AHCI; companion case where grub should include console device.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub.devmap`
Standard grub device map.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub.ldargs`
Includes `--cons-dev /dev/nmdm0A`; confirms serial-to-grub console forwarding.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-grub.xml`
Grub + serial config expected to trigger console binding in loader args.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-invalid-port.args`
Runtime still maps serial to `com1` despite XML target port=4; indicates sanitization/defaulting behavior under invalid port.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-invalid-port.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-invalid-port.xml`
Negative serial case: tcp serial with `mode='connect'` and invalid target port 4; validation/normalization risk.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-tcp.args`
Maps to `-l com1,tcp=127.0.0.1:12345`; tests TCP serial bind mode mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-tcp.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial-tcp.xml`
TCP serial source in bind mode; confirms conversion to bhyve tcp serial syntax.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial.args`
Baseline nmdm serial mapping to `com1`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-serial.xml`
Basic serial-over-nmdm domain; reference for serial feature tests.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp-ip.xml`
Negative/unsupported user-network case with explicit guest IPv4 config; checks bhyve slirp backend rejects/ignores IP subelement options.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp-mac-addr.args`
Expected slirp NIC with explicit MAC and `open` option; confirms user-net backend argument shape.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp-mac-addr.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp-mac-addr.xml`
User-mode e1000 interface with explicit MAC; integration test for slirp+MAC mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp.args`
Baseline slirp args with default generated MAC `52:54:00:00:00:00`; checks default MAC policy in user networking.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-slirp.xml`
Minimal user-network interface definition; verifies core slirp support path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sound.args`
Expected `-s 4:0,hda,play=/dev/dsp0,rec=/dev/dsp0`; tests audio device + OSS backend mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sound.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-sound.xml`
Sound model `ich7` tied to `<audio type='oss'>`; integration checks cross-reference via audio `id`.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-and-source-set.args`
UEFI bootrom with explicit vars file path from `<nvram>...</nvram>` source; validates template+source precedence and emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-and-source-set.ldargs`
`dummy` loader (UEFI runtime bootrom path).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-and-source-set.xml`
Loader pflash plus nvram with template and explicit destination file; key NVRAM path selection logic test.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-set.args`
UEFI bootrom with auto-generated vars path (`fakenvramdir/bhyve_VARS.fd`) from template-only nvram; tests default vars path derivation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-set.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram-template-set.xml`
`<nvram template='...'>` without content path; ensures backend synthesizes destination vars file.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram.args`
UEFI bootrom with default vars file from bare `<nvram/>`; baseline automatic NVRAM materialization.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi-nvram.xml`
Bare `<nvram/>` with explicit pflash loader; tests default nvram handling path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi.args`
UEFI bootrom only (no vars path), plus LPC insertion; tests minimal pflash invocation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi.ldargs`
`dummy` loader due UEFI mode.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-uefi.xml`
Pflash loader-only UEFI VM; baseline for firmware-specific display/VNC and NVRAM variants.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vcpupin.args`
Expected multiple `-p vcpu:pcpu` entries from cpusets (`1-4,^2` and `0,4`); checks cpuset expansion/dedup and order.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vcpupin.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vcpupin.xml`
`<cputune><vcpupin...>` with exclusion syntax; integration role: parser of ranged cpuset expressions.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-addr.args`
Console on slot 2 while SATA on slot 1 due explicit SATA controller address; validates cross-device slot conflict avoidance.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-addr.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-addr.xml`
Has explicit SATA controller PCI slot plus channel with virtio-serial address; tests address-aware placement logic.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-controllers.args`
Two separate `virtio-console` devices (`-s 2`, `-s 3`) for channels on controller 0 and 1; verifies multi-controller split.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-controllers.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-controllers.xml`
Defines two virtio-serial controllers and channels bound to each; integration test for channel grouping by controller index.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-invalid-name.xml`
Negative validation: channel target name contains comma (`guest_agent,0`); should be rejected due bhyve option parsing delimiter sensitivity.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-invalid-path.xml`
Negative validation: channel socket path contains comma (`bhyve,agent`); should be rejected/escaped to prevent malformed CLI.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-multiple-controllers.args`
Large channel set split across two `virtio-console` PCI devices due port limits; stress test for auto-controller expansion and ordering.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-multiple-controllers.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-multiple-controllers.xml`
18 channels without explicit controllers; validates automatic controller insertion/port packing rules and stable channel order.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console-too-many-ports.xml`
Negative limit test: controller declares `ports='17'` (over typical bhyve max 16); should trigger validation error.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console.args`
Baseline single virtio-console `-s` with one channel mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console.ldargs`
Default loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-console.xml`
Minimal channel definition for guest agent unix socket; reference for all virtio-console variants.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd-backend-builtin.xml`
RNG backend `builtin`; capability/validation test for allowed backend models and default CLI synthesis behavior.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd-backend-random-non-default-file.xml`
RNG backend random with non-default source path `/random/dev`; tests whether bhyve backend accepts custom entropy path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd-transitional.xml`
Negative/unsupported model test: `rng model='virtio-transitional'`; checks strict model support for bhyve.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd.args`
Expected `-s 4:0,virtio-rnd`; confirms RNG device emission in runtime command.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-rnd.xml`
Baseline virtio RNG with random backend; integration anchor for RNG feature tests.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-scsi.args`
Expected `-s 2:0,virtio-scsi,/dev/cam/ctl`; tests `type='ctl'` disk translation to virtio-scsi device path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-scsi.ldargs`
Loader boots from `/dev/cam/ctl`; verifies non-file boot source handling.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-virtio-scsi.xml`
CTL-backed SCSI disk domain; integration role: special source type mapping and boot arg derivation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-autoport.args`
Expected VNC framebuffer at `tcp=127.0.0.1:5900` when XML requests autoport `-1`; checks deterministic test-time port resolution.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-autoport.ldargs`
`dummy` loader in UEFI graphics path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-autoport.xml`
UEFI VM with VNC `autoport='yes'`; validates autoport behavior and listen address mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-password-comma.xml`
Negative validation: VNC password contains comma (`in,valid`), unsafe for bhyve option parsing; should reject.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-password.args`
Expected framebuffer option includes `password=s3cr3t`; tests secure option pass-through.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-password.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-password.xml`
VNC with fixed port and password; integration check for auth option emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-resolution.args`
Expected fbuf includes `w=1920,h=1080`; tests video model resolution mapping into bhyve framebuffer args.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-resolution.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-resolution.xml`
VNC + GOP video model with explicit resolution; integration role: graphics/video cross-feature synthesis.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-io.args`
Expected VNC arg includes `vga=io`; validates `<video><driver vgaconf='io'/>` mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-io.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-io.xml`
UEFI graphics with vgaconf=`io`; tests enum translation into fbuf CLI option.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-off.args`
Expected framebuffer option `vga=off`; disables VGA emulation.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-off.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-off.xml`
Video driver vgaconf off; integration test for no-VGA mode emission.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-on.args`
Expected framebuffer option `vga=on`; positive counterpart to io/off tests.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-on.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-vgaconf-on.xml`
Video driver vgaconf on; tests explicit default mapping path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait-no.args`
No `wait` token in fbuf args when `wait='no'`; verifies omission behavior.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait-no.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait-no.xml`
VNC with `wait='no'`; integration test for non-blocking framebuffer startup flag handling.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait.args`
Expected `,wait` token on fbuf when `wait='yes'`; checks blocking startup mode.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait.ldargs`
`dummy` loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc-wait.xml`
VNC wait enabled; maps to explicit runtime wait option.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc.args`
Baseline fixed-port VNC framebuffer runtime args.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc.ldargs`
`dummy` loader (UEFI graphics flow).

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-vnc.xml`
Baseline VNC-on-UEFI domain; reference for VNC option deltas.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-wired.args`
Includes `-S` due `<memoryBacking><locked/>`; validates wired-memory flag mapping.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-wired.ldargs`
Standard loader.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-wired.xml`
Memory backing locked setting; integration role: toggles runtime wired-memory requirement, useful for passthrough-like stability.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-xhci-multiple-controllers.xml`
Negative USB case: two `nec-xhci` controllers with one tablet; validates single-controller constraint for bhyve USB input path.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-xhci-multiple-devs.xml`
Negative USB case: one xHCI but two USB tablet inputs; tests maximum supported input-device count.

## `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/x86_64/bhyvexml2argv-xhci-no-devs.xml`
Negative/edge case: xHCI controller with no USB input devices; validates requirement linkage between controller and supported devices.

---

I stopped at the end of the provided manifest excerpt and kept manifest order. If you want, I can generate a second pass that tags each file as `positive`, `negative-validation`, or `capability-conditional` to speed triage.

