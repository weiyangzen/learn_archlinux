# Research: sources/virtualization-containers/qemu/hw/m68k/next-cube.c

Source group: `group-036270-8532f9feaa2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/m68k/Kconfig`
- **Purpose:** Declares build-time machine options for M68K boards (`AN5206`, `MCF5208`, `NEXTCUBE`, `Q800`, `M68K_VIRT`).
- **Important symbols/config:** Each option `depends on M68K`, defaults `y`, and `select`s required subsystem/device configs (for example `Q800` pulls `MAC_VIA`, `NUBUS`, `ESP`, `ASC`; `M68K_VIRT` pulls `M68K_IRQC`, Goldfish devices, `VIRTIO_MMIO`).
- **Dependencies:** Directly couples machine enablement to lower-level device models via `select`.
- **Integration role:** Drives which source sets are compiled and which machines are available in QEMU binaries.
- **Risks:** `select` can force-enable dependencies even if partially broken; broad defaults (`y`) may increase build surface and regression exposure.
- **Study notes:** Cross-check with `meson.build` to see exact file inclusion path for each config flag.

## `sources/virtualization-containers/qemu/hw/m68k/an5206.c`
- **Purpose:** Defines `an5206` machine initialization for Arnewsh 5206 (ColdFire).
- **Important symbols/config:** `AN5206_MBAR_ADDR`, `AN5206_RAMBAR_ADDR`, `KERNEL_LOAD_ADDR`; `mcf5206_init()` realizes `TYPE_MCF5206_MBAR`; default CPU `m5206`.
- **Dependencies:** Uses M68K CPU core, board/memory APIs, ELF/uImage/raw loaders, and `mcf5206` peripheral model.
- **Integration role:** Creates CPU, maps DRAM+internal SRAM, installs MBAR device, loads guest kernel, sets initial `env->pc`.
- **Risks:** Hardcoded BAR addresses/clock assumptions and minimal boot fallback; exits process on missing/bad kernel; no firmware path.
- **Study notes:** Compare load flow with `mcf5208.c` and `q800.c` for different boot conventions.

## `sources/virtualization-containers/qemu/hw/m68k/bootinfo.h`
- **Purpose:** Local helper macros to serialize m68k Linux bootinfo records into guest memory.
- **Important symbols/config:** `BOOTINFO0/1/2`, `BOOTINFOSTR`, `BOOTINFODATA`; all emit big-endian fields and 4-byte alignment.
- **Dependencies:** Requires endian store helpers (`stw_be_p`, `stl_be_p`, `stb_p`) and `struct bi_record` layout from kernel headers.
- **Integration role:** Shared utility used by m68k machine code (`q800.c`, `virt.c`) to build boot parameter blobs.
- **Risks:** Macro side effects on `base` pointer; correctness depends on caller-provided buffer sizing and tag ordering.
- **Study notes:** Verify generated layout against Linux `bootinfo.h` expectations when debugging early boot failures.

## `sources/virtualization-containers/qemu/hw/m68k/mcf5206.c`
- **Purpose:** Emulates MCF5206 system integration module (timers, UARTs, interrupt logic, MBAR register block).
- **Important symbols/config:** `m5206_timer_state`; timer bits (`TMR_*`, `TER_*`); `m5206_mbar_state`; register width table `m5206_mbar_width`; device type `TYPE_MCF5206_MBAR`.
- **Dependencies:** `ptimer`, m68k IRQ delivery (`m68k_set_irq_level`), ColdFire UART helpers (`mcf_uart_*`), sysbus/qdev/QOM.
- **Integration role:** Provides MMIO at MBAR for on-chip peripherals, multiplexes interrupt sources to CPU vector/level, and instantiates UART/timers used by `an5206`.
- **Risks:** Several unimplemented modes (timer modes/watchdog/vectors); hardcoded DRAM mask behavior; complex width-adapter read/write paths are error-prone.
- **Study notes:** Focus on interrupt path (`ipr/imr/icr` -> `m68k_set_irq_level`) and mixed-width MMIO access translation.

## `sources/virtualization-containers/qemu/hw/m68k/mcf5208.c`
- **Purpose:** Emulates MCF5208 SoC + EVB board machine (`mcf5208evb`).
- **Important symbols/config:** `SYS_FREQ`, `ROM_SIZE`, timer control bits (`PCSR_*`), reset bit `RCR_SOFTRST`; machine default CPU `m5208`.
- **Dependencies:** `mcf_intc`, UART mappings, FEC NIC (`TYPE_MCF_FEC_NET`), ptimer, kernel/firmware loaders.
- **Integration role:** Builds full memory map (ROM/DRAM/SRAM/peripherals), wires interrupt controller and devices, supports firmware-first or kernel boot.
- **Risks:** Many blocks are stubs/minimal (`m5208_sys_write`, limited RCM/sys registers); hardcoded address map assumptions; exits on load errors.
- **Study notes:** Useful reference for ColdFire board-level composition and mixed firmware+kernel boot handling.

## `sources/virtualization-containers/qemu/hw/m68k/mcf_intc.c`
- **Purpose:** Implements ColdFire interrupt controller device (`mcf-intc`).
- **Important symbols/config:** 64-source bitmap model (`ipr/imr/ifr/enabled`), per-source priority `icr[64]`, `active_vector` via SWIACK.
- **Dependencies:** M68K CPU IRQ API, sysbus/qdev/QOM property link (`m68k-cpu`).
- **Integration role:** Central IRQ arbiter used by MCF5208 platform; exports GPIO inputs for device IRQ lines and MMIO config space for guest.
- **Risks:** LnIACK unimplemented; write behavior is partial (some offsets ignored); priority tie handling is simple “last >= best”.
- **Study notes:** Track active computation: `(ipr|ifr) & enabled & ~imr` and resulting vector `best+64` (or spurious 24).

## `sources/virtualization-containers/qemu/hw/m68k/meson.build`
- **Purpose:** Build wiring for m68k hardware source set.
- **Important symbols/config:** Conditional inclusion by `CONFIG_*` flags; maps machines to source files.
- **Dependencies:** Consumes Kconfig-generated config symbols.
- **Integration role:** Ensures only selected machine/device implementations are compiled into target.
- **Risks:** Missing pairing between Kconfig and source list can silently drop machine support at build time.
- **Study notes:** Fast place to verify “why machine type not present” issues.

## `sources/virtualization-containers/qemu/hw/m68k/next-cube.c`
- **Purpose:** Full NeXT Cube machine model plus major peripherals (peripheral controller, SCSI wrapper, RTC, DMA, partial floppy/timer/dummy Ethernet hooks).
- **Important symbols/config:** Types `NeXTState`, `NeXTPC`, `NeXTSCSI`, `NeXTRTC`; ROM defaults `Rev_2.5_v66.bin`; large MMIO/DMA register map; IRQ router `next_irq`.
- **Dependencies:** ESP SCSI core, ESCC serial, framebuffer, keyboard device, empty-slot helpers, QOM/sysbus/vmstate/migration.
- **Integration role:** Orchestrates CPU + memory map + on-board devices; implements device-specific protocols (RTC serial bit protocol, DMA descriptors) needed for NeXT firmware/OS boot.
- **Risks:** Multiple explicit TODO/hacks/aborts (for example `nextscsi_read` aborts); partial emulation and guessed behavior; interrupt masking comments indicate known uncertainty.
- **Study notes:** Highest-complexity file here; prioritize reading `next_cube_init()`, `next_irq()`, DMA paths, and RTC command phases for boot/debug work.

## `sources/virtualization-containers/qemu/hw/m68k/next-kbd.c`
- **Purpose:** NeXT keyboard input emulation with queue-backed keycode delivery.
- **Important symbols/config:** `KBDQueue`, `qcode_to_nextkbd_keycode`, `nextkbd_event`, MMIO handlers (`kbd_read_*`).
- **Dependencies:** QEMU input subsystem (`QemuInputHandler`), sysbus memory region APIs, NeXT machine header types.
- **Integration role:** Bridges host key events into NeXT keycodes consumed via MMIO by guest OS/firmware.
- **Risks:** Marked hackish/incomplete; many “magic numbers”; no explicit IRQ generation for key availability; unmigratable VMState.
- **Study notes:** Good candidate for cleanup: formalize register semantics and add IRQ behavior matching real hardware.

## `sources/virtualization-containers/qemu/hw/m68k/q800-glue.c`
- **Purpose:** Emulates Quadra 800 GLUE interrupt routing chip, including Classic vs A/UX routing modes and NMI handling.
- **Important symbols/config:** `GLUE_set_irq`, `auxmode`, `ipr`, NMI timer (`nmi_release`), GPIO outputs for rerouted lines.
- **Dependencies:** M68K IRQ API, VIA/SONIC/ESCC/ASC interrupt sources, NMI interface, vmstate.
- **Integration role:** Critical IRQ priority/routing mediator between many Q800 peripherals and CPU.
- **Risks:** Mode-dependent remapping is subtle; incorrect auxmode timing can break OS-specific interrupt expectations.
- **Study notes:** Correlate with `q800.c` wiring, especially GLUE outputs connected back into VIA2 for Classic mode quirks.

## `sources/virtualization-containers/qemu/hw/m68k/q800.c`
- **Purpose:** Main Macintosh Quadra 800 machine model with Linux boot path and Mac ROM boot path.
- **Important symbols/config:** IO map constants, `Q800_MACHINE_ID`, fake ROM stub (`fake_mac_rom`) for Linux boot, bootinfo generation, `easc` property.
- **Dependencies:** Large device graph: GLUE, VIA1/2, ADB, dp8393x, ESCC (+OR-IRQ), ESP SCSI, ASC/EASC, SWIM, NuBus bridge/macfb; bootinfo headers; RNG reseeding.
- **Integration role:** Assembles complete classic Mac hardware topology, IRQ wiring, ROM/NuBus aliases, and guest boot parameters.
- **Risks:** Very high integration complexity; legacy compatibility properties and alias mappings can hide subtle regressions; boot differs significantly between Linux and Mac ROM modes.
- **Study notes:** Start with `q800_machine_init()` in phases: memory map, IRQ fabric, devices, then boot path split (`linux_boot` vs firmware).

## `sources/virtualization-containers/qemu/hw/m68k/virt.c`
- **Purpose:** Generic virtualized M68K machine (`virt`) with modern paravirtual devices and versioned machine types.
- **Important symbols/config:** Goldfish PIC/RTC/TTY MMIO+IRQ layout, `virt_ctrl`, 128 `virtio-mmio` slots, `ResetInfo`, bootinfo tags for `MACH_VIRT`.
- **Dependencies:** `m68k_irqc`, Goldfish devices, `virtio-mmio`, loader/bootinfo utilities, machine compat props chain (`hw_compat_*`).
- **Integration role:** Provides stable virtual platform for Linux m68k with scalable virtio and versioned migration/compat behavior.
- **Risks:** Hard memory limit due to known kernel crash threshold; large fixed virtio window may expose unused devices to guests; correctness depends on exact IRQ mapping macros.
- **Study notes:** Key for upstream-style virtual platform evolution: inspect versioned `DEFINE_VIRT_MACHINE*` chain for compatibility behavior over releases.

