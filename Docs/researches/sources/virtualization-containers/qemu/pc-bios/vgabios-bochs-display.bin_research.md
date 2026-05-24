# Research: sources/virtualization-containers/qemu/pc-bios/vgabios-bochs-display.bin

Source group: `group-036543-4916b3125912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/s390-ccw.img`
- **Purpose:** ELF s390 boot firmware used by QEMU’s `s390-ccw-virtio` machine to perform IPL and hand off to guest OS loaders.
- **Important symbols/config seen in blob:** `_start`, `qipl`, `lowcore`, `ebc2asc`, `send_ip`, `have_iplb`, `ip6_state`, `net_schid`; ELF sections include `.text/.rodata/.dynamic/.bss`.
- **Boot paths implemented (from strings):** CCW/DASD (ECKD/LDL/CDL), SCSI, ISO-9660/El Torito, zIPL program table/menu, and network (DHCP/DNS/TFTP/pxelinux.cfg).
- **Dependencies:** s390 channel I/O primitives (`ssch/tsch`, Sense/Read IPL flows), virtio-ccw + virtio-pci paths, virtio-net/virtio-scsi/virtio-blk, DHCP/TFTP parser logic.
- **Integration role:** first-stage guest boot component in `pc-bios`; central for device discovery + boot-source selection on s390x.
- **Risks:** large binary parser surface (zIPL metadata, ISO, pxelinux, network packets) with many failure branches; hard to audit/regress-test without matching source+ELF symbols.
- **Study notes:** map strings/errors back to `pc-bios/s390-ccw` sources and compare against matching `s390-ccw.elf` for function-level tracing.

### `sources/virtualization-containers/qemu/pc-bios/vgabios-ati.bin`
- **Purpose:** SeaVGABIOS option ROM variant for ATI/Radeon-style emulated VGA.
- **Important symbols/config:** `ati_setup`, `ati_ext_mode`, `ati_list_modes`, `stdvga_set_mode`, `vbe_104fXX`, `handle_10XX`, `vga_post`.
- **Device-specific behavior (from strings):** PCI BDF/IO/MMIO reporting, EDID read attempts (`rage128`, `radeon vga`, `radeon dvi`), VBE mode listing/setting.
- **Dependencies:** x86 INT 10h + VBE interface, PCI config space/BARs, EDID/DDC-style monitor probing.
- **Integration role:** GPU firmware path when QEMU attaches ATI-compatible VGA; provides guest-visible legacy VGA + VBE services.
- **Risks:** binary-only mode logic and EDID handling can be fragile for uncommon guest mode probes.
- **Study notes:** correlate INT10 handlers to SeaVGABIOS `vgasrc` ATI code paths when debugging boot-display issues.

### `sources/virtualization-containers/qemu/pc-bios/vgabios-bochs-display.bin`
- **Purpose:** SeaVGABIOS ROM for Bochs display adapter emulation.
- **Important symbols/config:** VBE/INT10 handlers (`vbe_104fXX`, `handle_10XX`, `vga_post`) plus bochs-display setup strings.
- **Device-specific behavior:** detects PCI BDF and BAR0/BAR1, validates adapter ID, configures resolution/bpp/stride, can hook timer IRQ.
- **Dependencies:** Bochs/VBE DISPI register model, PCI BAR MMIO/PIO access, BIOS video interrupt ABI.
- **Integration role:** guest boot graphics initialization for bochs-display backend.
- **Risks:** init failure path explicitly exits; framebuffer geometry assumptions (stride/bpp) can break odd guest expectations.
- **Study notes:** focus on adapter-ID negotiation and stride calculations when display appears blank/corrupted early in boot.

### `sources/virtualization-containers/qemu/pc-bios/vgabios-cirrus.bin`
- **Purpose:** SeaVGABIOS ROM for Cirrus VGA emulation.
- **Important symbols/config:** `clext_1012XX`, `stdvga_set_mode`, `vbe_104fXX`, INT10 handler family, `vga_post`.
- **Device-specific behavior:** explicit “cirrus init” / “cirrus mode switch regular” paths indicate Cirrus extended-register programming.
- **Dependencies:** legacy VGA register model + Cirrus-specific extensions + VBE mode services.
- **Integration role:** firmware path for Cirrus display device, especially for legacy OS/installers expecting classic VGA behavior.
- **Risks:** old extended-register programming paths are compatibility-sensitive and hard to validate from blob alone.
- **Study notes:** when mode changes fail, inspect Cirrus extension handlers (`1012xx`) first, then standard VBE path fallback.

### `sources/virtualization-containers/qemu/pc-bios/vgabios-qxl.bin`
- **Purpose:** SeaVGABIOS ROM for QXL virtual GPU.
- **Important symbols/config:** `stdvga_set_mode`, `vbe_104fXX`, INT10 handlers, `vga_post`; QXL-specific DISPI probe strings.
- **Device-specific behavior:** probes VBE DISPI interface, logs PCI BDF/BAR + LFB size, may remove unsupported modes, and falls back to stdvga if DISPI absent.
- **Dependencies:** PCI BAR mapping, VBE DISPI protocol, legacy VGA compatibility layer.
- **Integration role:** early boot graphics firmware for QXL guests before native qxl/virtio-gpu drivers load.
- **Risks:** mode filtering/removal can cause unexpected guest mode availability differences across machine/device configs.
- **Study notes:** verify DISPI detection and LFB sizing first when guest firmware screen mode list is incomplete.

### External references used for context
- SeaVGABIOS overview: https://seabios.org/SeaVGABIOS.html  
- QEMU s390x target docs (`s390-ccw-virtio` context): https://qemu-project.gitlab.io/qemu/system/target-s390x.html

