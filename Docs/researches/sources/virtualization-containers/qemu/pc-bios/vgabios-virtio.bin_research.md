# Research: sources/virtualization-containers/qemu/pc-bios/vgabios-virtio.bin

Source group: `group-036544-71a1fa931e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/pc-bios/vgabios-ramfb.bin`
- **Purpose:** SeaVGABIOS option ROM variant with RAM framebuffer (`ramfb`) support, used to expose a firmware-provided framebuffer early in boot.
- **Important symbols/config:** Strings show `ramfb: init`, `etc/ramfb`, fw_cfg lookup, framebuffer allocation logs, INT10 handlers (`handle_10XX`, `handle_1010XX`, `vga_post`), VBE calls (`vbe_104fXX`), and mode tables.
- **Dependencies:** SeaBIOS/SeaVGABIOS runtime, QEMU fw_cfg channel (`etc/ramfb`), legacy BIOS INT10 path, VBE structures.
- **Integration role:** Loaded as VGA option ROM by QEMU for machines/devices that rely on `ramfb`; provides text/graphics mode services and linear framebuffer handoff.
- **Risks:** Binary-only artifact (hard to audit), tight coupling to fw_cfg contract, silent fallback if fw_cfg entry missing, potential regression if ROM/device pairing is wrong.
- **Study notes:** Use `strings`, `ndisasm`/`objdump` (16-bit x86), and compare against SeaBIOS `vgasrc` to map handler names and mode-table layout.

## `sources/virtualization-containers/qemu/pc-bios/vgabios-stdvga.bin`
- **Purpose:** Standard VGA BIOS ROM for QEMU `stdvga`/Bochs-VBE style devices.
- **Important symbols/config:** `stdvga_set_mode`, `No VBE DISPI interface detected, falling back to stdvga`, `VBE DISPI: bdf ... bar ...`, mode-removal logs, INT10 handler family, VBE mode tables.
- **Dependencies:** PCI VGA device exposing VBE DISPI/Bochs interface, BIOS INT10 chain, SeaBIOS option ROM loader.
- **Integration role:** Default graphics firmware path for `stdvga`; initializes VGA hardware and serves OS/bootloader video INT calls.
- **Risks:** Device-interface mismatch (DISPI absent/changed), limited observability beyond debug strings, fragile with nonstandard guest firmware expectations.
- **Study notes:** Diff against `vgabios.bin` and `vgabios-virtio.bin` to isolate stdvga-specific code/data and PCI ROM header behavior.

## `sources/virtualization-containers/qemu/pc-bios/vgabios-virtio.bin`
- **Purpose:** VGA BIOS ROM tailored for virtio-vga style devices but still using SeaVGABIOS/VBE flow.
- **Important symbols/config:** Very similar string surface to `stdvga` (`stdvga_set_mode`, VBE DISPI logs, INT10 handler names, VBE tables), plus PCI ROM metadata (`PCIR`).
- **Dependencies:** Virtio-vga device exposing compatible VGA/VBE programming model, PCI option ROM execution by firmware.
- **Integration role:** Device-specific ROM chosen by QEMU for virtio VGA setups; provides boot-time display path before native OS driver takeover.
- **Risks:** High similarity to stdvga can hide subtle device assumptions; wrong ROM mapping can break boot display despite successful VM start.
- **Study notes:** Validate with runtime matrix (SeaBIOS + OVMF CSM paths) and compare ROM behavior under `-vga virtio` vs `-vga std`.

## `sources/virtualization-containers/qemu/pc-bios/vgabios-vmware.bin`
- **Purpose:** VMware-compatible VGA BIOS ROM variant for QEMU VMware SVGA-compatible devices.
- **Important symbols/config:** Same SeaVGABIOS core signatures (INT10 handlers, VBE mode APIs, DISPI fallback/logging), VMware-specific ROM identity implied by filename and distinct binary payload.
- **Dependencies:** VMware SVGA-compatible virtual hardware path in QEMU, PCI ROM execution, BIOS interrupt routing.
- **Integration role:** Selected for VMware-vga device emulation to provide compatibility during pre-OS display initialization.
- **Risks:** Binary divergence from stdvga/virtio variants may carry device quirks not obvious from strings; harder to troubleshoot than source-level firmware.
- **Study notes:** Correlate with QEMU device selection code and test mode-setting behavior in guests that rely on legacy VBE instead of native drivers.

## `sources/virtualization-containers/qemu/pc-bios/vgabios.bin`
- **Purpose:** Generic/default SeaVGABIOS image used when no specialized variant is selected.
- **Important symbols/config:** SeaVGABIOS banners, VBE/INT10 handler names, DISPI fallback message, extensive built-in mode tables and font/glyph data.
- **Dependencies:** SeaBIOS-compatible option ROM environment, VGA-compatible virtual device, INT10 consumers (bootloaders/legacy OS paths).
- **Integration role:** Baseline VGA firmware fallback in QEMU PC BIOS boot flow.
- **Risks:** Using generic ROM with specialized devices can cause degraded or missing accelerated mode support; version drift vs other ROM variants.
- **Study notes:** Treat as reference baseline when investigating regressions across `vgabios-*` variants.

## `sources/virtualization-containers/qemu/pc-bios/vof-nvram.bin`
- **Purpose:** Pre-seeded NVRAM store for VOF (Virtual Open Firmware) environments, including defaults and logs.
- **Important symbols/config:** Keys like `auto-boot?`, `boot-command`, `boot-device`, `use-nvramrc?`, `fcode-debug?`, screen geometry, `ibm,os-restart-policy`, plus `ibm,CPU0log`, `ibm,CPU1log`, `ibm,rtas-log`.
- **Dependencies:** VOF runtime on pseries-style machines, RTAS/Open Firmware property model, persistent NVRAM handling.
- **Integration role:** Supplies firmware variables and persistent state at boot; influences boot target selection and debug/console behavior.
- **Risks:** Mis-set defaults can cause non-booting guests or confusing console behavior; persistent logs/settings can mask reproducibility issues.
- **Study notes:** Decode as structured NVRAM blob and map each key to VOF behavior in QEMU pseries docs/code.

## `sources/virtualization-containers/qemu/pc-bios/vof.bin`
- **Purpose:** Virtual Open Firmware binary used by QEMU (not x86 BIOS ROM), likely for pseries/Open Firmware boot and RTAS plumbing.
- **Important symbols/config:** Strings include `*** No boot target ***`, `call-method`, `finddevice`, `getprop`, `/chosen`, `/rtas`, `instantiate-rtas`, `qemu,boot-kernel`, `exit`.
- **Dependencies:** QEMU pseries firmware path, RTAS interface, Open Firmware client interface consumers (guest bootloaders/kernels).
- **Integration role:** Firmware execution environment that discovers boot targets, exposes OF device tree/services, and boots kernel/initrd paths.
- **Risks:** Binary-only, architecture-specific behavior difficult to inspect; boot failures often surface only as minimal firmware strings.
- **Study notes:** Analyze with PowerPC disassembly tools and cross-reference QEMU VOF loader/device-tree setup to understand boot decision flow.

