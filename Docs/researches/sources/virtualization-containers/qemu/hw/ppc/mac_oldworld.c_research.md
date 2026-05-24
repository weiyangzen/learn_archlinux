# Research: sources/virtualization-containers/qemu/hw/ppc/mac_oldworld.c

Source group: `group-036304-c83a879b1d60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/ppc/Kconfig`
- **Purpose:** Declares PPC machine/feature config switches and their dependency graph.
- **Important symbols/config:** `PSERIES`, `POWERNV`, `PPC405/440/4XX`, `SAM460EX`, `AMIGAONE`, `PEGASOS`, `PREP`, `MAC_*`, `E500/E500PLAT/MPC8544DS`, `VIRTEX`, plus helper toggles `FW_CFG_PPC`, `FDT_PPC`, `VOF`.
- **Dependency style:** Uses both `select` (hard-enable) and `imply` (soft-enable); `default y` on many boards means broad default build coverage.
- **Integration role:** Drives which PPC machine sources compile and which subsystem symbols are pulled in (PCI, interrupt controllers, firmware interfaces, etc.).
- **Risks:** `select` can force features without full runtime validation; hidden coupling (example comment on `VFIO_PCI` for pseries VFIO path).
- **Study notes:** Map each symbol to `hw/ppc/meson.build` `CONFIG_*` guards to understand compile-time surface area.

### `sources/virtualization-containers/qemu/hw/ppc/amigaone.c`
- **Purpose:** Implements Eyetech AmigaOne/Teron machine model, including CPU/RAM map, chipset wiring, firmware loading, and Linux direct boot path.
- **Important symbols/config:** Memory map constants (`PROM_ADDR`, PCI windows, `NVRAM_ADDR`), custom `TYPE_A1_NVRAM`, `default_env`, CRC constants, `boot_info`/`bd_info`.
- **Dependencies:** Articia northbridge, VT82C686 southbridge, PCI IDE/VGA, SMBus EEPROM SPD helpers, ELF/uImage loaders, block backend for persistent NVRAM.
- **Integration role:** Registered via `DEFINE_MACHINE("amigaone", ...)`; provides both firmware-based boot and emulated U-Boot handoff for `-kernel/-initrd/-append`.
- **Risks:** Hard exits on incompatible CPU/RAM/firmware errors; SPD tweak logic is heuristic; NVRAM checksum mismatch only warns; several fixed addresses/size assumptions.
- **Study notes:** Follow interaction between `nvram_realize()` and block backend semantics; compare boot register setup with Pegasos/mac machines for PPC conventions.

### `sources/virtualization-containers/qemu/hw/ppc/e500-ccsr.h`
- **Purpose:** Declares minimal CCSR sysbus device state/type for e500 SoC register space container.
- **Important symbols/config:** `PPCE500CCSRState`, `ccsr_space` `MemoryRegion`, `TYPE_CCSR`.
- **Dependencies:** QOM/sysbus core headers.
- **Integration role:** Backing type used by `e500.c` to host subordinate MMIO blocks at board-specific `ccsrbar`.
- **Risks:** Very thin abstraction; correctness depends entirely on external subregion mapping.
- **Study notes:** Read with `e500_ccsr_initfn()` in `e500.c`.

### `sources/virtualization-containers/qemu/hw/ppc/e500.c`
- **Purpose:** Core implementation for e500-family machines (shared init path for `ppce500` derivatives).
- **Important symbols/config:** DT generation pipeline (`ppce500_load_device_tree`), boot/reset flows, MPIC init (KVM vs emulated), platform bus DT export, flash integration, TLB bootstrap helpers.
- **Dependencies:** Broad: KVM PPC hooks, OpenPIC/KVM OpenPIC, ppce500 PCI host, ETSEC, I2C/RTC, eSDHC, pflash, platform bus, loader/fdt subsystems.
- **Integration role:** Central board bring-up called by `e500plat.c` and `mpc8544ds.c`; registers `TYPE_PPCE500_MACHINE` and `TYPE_CCSR`.
- **Risks:** Many fixed offsets/IRQs and board assumptions; DT content generated ad hoc (possible drift vs guest expectations); frequent `exit(1)` on setup issues; dynamic sysbus DT only supports known device classes.
- **Study notes:** Key path is `ppce500_init()` plus `ppce500_prep_device_tree()`; track class-provided fields in `PPCE500MachineClass` to see board variability points.

### `sources/virtualization-containers/qemu/hw/ppc/e500.h`
- **Purpose:** Defines shared state/class contract for e500 machine variants.
- **Important symbols/config:** `PPCE500MachineState`, `PPCE500MachineClass` fields (PCI slots, IRQ ranges, MMIO bases, frequencies, DT fixup callback).
- **Dependencies:** Machine core, platform bus, QOM.
- **Integration role:** Configuration interface consumed by `e500.c` and filled by concrete machines (`e500plat`, `mpc8544ds`).
- **Risks:** Large parameter surface; inconsistent class initialization can silently miswire machine behavior.
- **Study notes:** Treat as the ABI between generic e500 logic and per-board personality.

### `sources/virtualization-containers/qemu/hw/ppc/e500plat.c`
- **Purpose:** Concrete “generic paravirt e500” machine (`ppce500`) built atop shared e500 core.
- **Important symbols/config:** `e500plat_fixup_devtree()`, hotplug hooks for dynamic sysbus, class defaults (address map, IRQ windows, MPIC model, NIC/cpu defaults).
- **Dependencies:** `e500.h`, ETSEC type allowlist, KVM EPR capability check.
- **Integration role:** Supplies class parameters then calls `ppce500_init()`.
- **Risks:** Runtime mutation of `pmc->mpic_version` in `init` depends on KVM capabilities; hotplug only links devices recognized as dynamic sysbus.
- **Study notes:** Compare with `mpc8544ds.c` to see how same core is specialized.

### `sources/virtualization-containers/qemu/hw/ppc/fdt.c`
- **Purpose:** PPC64 helper to synthesize device-tree `ibm,segment-page-sizes`-style payload data.
- **Important symbols/config:** `ppc_create_page_sizes_prop()`, loops over `hash64_opts->sps`.
- **Dependencies:** PPC CPU/hash64 MMU internals; compiled only with `TARGET_PPC64` and `CONFIG_FDT_PPC`.
- **Integration role:** Shared utility for PPC64 DT construction elsewhere.
- **Risks:** Truncates output if `maxsize` is too small; relies on CPU hash64 options being initialized.
- **Study notes:** Verify caller buffer sizing and expected property format in firmware/guest side code.

### `sources/virtualization-containers/qemu/hw/ppc/fw_cfg.c`
- **Purpose:** PPC-specific fw_cfg key-name resolver for diagnostics/introspection.
- **Important symbols/config:** `fw_cfg_arch_key_name()` mapping table (`FW_CFG_PPC_*` keys).
- **Dependencies:** generic fw_cfg and PPC key definitions.
- **Integration role:** Converts architecture key IDs to readable names where fw_cfg tooling/logging uses it.
- **Risks:** Unknown keys return `NULL`; needs maintenance when new PPC fw_cfg keys are added.
- **Study notes:** Cross-check producers in mac/amiga/prep code paths that populate these keys.

### `sources/virtualization-containers/qemu/hw/ppc/mac_newworld.c`
- **Purpose:** Implements NewWorld PowerMac (`mac99`) machine emulation.
- **Important symbols/config:** Firmware/ROM layout, UniNorth/U3 host bridge setup, MacIO composition, ADB/PMU/CUDA via property, fw_cfg payload for boot/kernel/video/KVM metadata.
- **Dependencies:** OpenBIOS loading, MacIO family devices, OpenPIC wiring, PCI/USB/VGA/NIC, NVRAM, KVM hooks, FW path provider.
- **Integration role:** Complete board init + reset + boot parameter plumb; exposes machine type and firmware-path mapping for bootindex.
- **Risks:** SMP effectively disabled (`max_cpus=1`), many legacy assumptions, board-specific boot device parsing, KVM page-size workaround relocates NVRAM.
- **Study notes:** Compare fw_cfg population with oldworld for compatibility differences; inspect `via` property behavior for guest OS input stack.

### `sources/virtualization-containers/qemu/hw/ppc/mac_oldworld.c`
- **Purpose:** Implements OldWorld PowerMac (`g3beige`/Heathrow) machine emulation.
- **Important symbols/config:** Grackle host bridge mapping, MacIO oldworld wiring, firmware loading, kernel/initrd direct boot, fw_cfg metadata.
- **Dependencies:** Grackle PCI host, MacIO/cuda/ADB, OHCI optional USB, VGA/NIC, KVM hooks.
- **Integration role:** Legacy PPC Mac machine registration, including FW path provider for bootindex handling.
- **Risks:** Tight hardware limits (RAM cap, limited boot device handling), mostly single-CPU model, legacy firmware assumptions.
- **Study notes:** Diff against `mac_newworld.c` to isolate architectural generation changes (bridge topology, interrupt model, NVRAM handling).

### `sources/virtualization-containers/qemu/hw/ppc/meson.build`
- **Purpose:** Build manifest selecting PPC source files by `CONFIG_*` symbols and host conditions.
- **Important symbols/config:** `ppc_ss.add(when: 'CONFIG_*', if_true: files(...))`, Linux-only inclusion of `spapr_pci_vfio.c`.
- **Dependencies:** Directly tied to Kconfig outputs and Meson configuration.
- **Integration role:** Compile-time gatekeeper determining which machine/device implementations are part of the binary.
- **Risks:** Misaligned Kconfig↔Meson conditions cause dead code or missing features.
- **Study notes:** Use as index of PPC subsystem composition and feature ownership.

### `sources/virtualization-containers/qemu/hw/ppc/mpc8544_guts.c`
- **Purpose:** Emulates minimal MPC8544 “global utilities” MMIO block.
- **Important symbols/config:** Register offsets, PORPLLSR field helpers, readable PVR/SVR, writable `RSTCR` reset bit behavior.
- **Dependencies:** Sysbus/QOM, current CPU context, runstate reset API.
- **Integration role:** Mapped by e500 machines at `MPC8544_UTIL_OFFSET`; provides guest-visible SoC identification/reset control.
- **Risks:** Sparse register coverage (unknown accesses logged as guest errors); behavior is intentionally partial.
- **Study notes:** Good example of low-fidelity-but-sufficient device model focused on boot-critical registers.

### `sources/virtualization-containers/qemu/hw/ppc/mpc8544ds.c`
- **Purpose:** Concrete e500 board variant for `mpc8544ds`.
- **Important symbols/config:** DT model/compatible strings, strict RAM cap (3GB), class address/IRQ/frequency map, CPU/NIC defaults.
- **Dependencies:** `e500.h` shared core, OpenPIC model constants.
- **Integration role:** Supplies board personality to generic `ppce500_init()`.
- **Risks:** Very fixed topology (`pci_nr_slots=2`, static mappings) may not match broader guest expectations.
- **Study notes:** Serves as minimal reference board config contrasting with more virtualized `e500plat`.

### `sources/virtualization-containers/qemu/hw/ppc/pef.c`
- **Purpose:** Implements POWER PEF confidential guest support object (`pef-guest`) via KVM secure guest capability.
- **Important symbols/config:** `TYPE_PEF_GUEST`, `kvmppc_svm_init()`, migration blocker (“PEF: Migration is not implemented”), reset path via `KVM_PPC_SVM_OFF`.
- **Dependencies:** KVM capability/ioctl APIs, confidential guest framework, migration blocker infra.
- **Integration role:** User-creatable object attached to machine `confidential-guest-support=...`.
- **Risks:** Hard dependency on host ultravisor/KVM capability; migration explicitly blocked; reset ioctl compatibility handling is partial (`-ENOTTY` tolerated).
- **Study notes:** Important control-point for POWER confidential VM lifecycle and migration policy.

### `sources/virtualization-containers/qemu/hw/ppc/pegasos.c`
- **Purpose:** Emulates Pegasos I/II machines, including chipset differences, optional Virtual OpenFirmware workflow, hypercall/RTAS handling, and runtime DT construction.
- **Important symbols/config:** `PegasosMachineState`, machine type enum, firmware/ROM constants, chipset reset scripts, hypercall IDs (`KVMPPC_H_RTAS`, `KVMPPC_H_VOF_CLIENT`), FDT builders.
- **Dependencies:** Articia or MV64361 northbridge, VT8231 southbridge, VOF subsystem, libfdt, PPC virtual hypervisor interface, PCI/IDE/SPD helpers.
- **Integration role:** Registers base `pegasos` plus `pegasos1`/`pegasos2` variants; provides board reset that can self-bootstrap devices+DT when VOF is used.
- **Risks:** Many hardcoded chipset magic writes; RTAS implementation is selective and permissive for unknown tokens; `-kernel/-append` semantics differ depending on `-bios`/VOF state; frequent fatal exits.
- **Study notes:** Split analysis into three flows: base hardware init, reset-time firmware emulation path, and FDT generation (`add_pci_device`, `add_cpu_info`) for understanding guest-visible topology.

