# Research: sources/virtualization-containers/qemu/hw/xtensa/xtensa_memory.h

Source group: `group-036357-2287d75aa698`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/xtensa/Kconfig`
- **Purpose:** Defines which Xtensa machine targets/features are build-enabled.
- **Important config:**  
  - `XTENSA_SIM` (default `y`, depends `XTENSA`)  
  - `XTENSA_VIRT` (default `y`, depends `XTENSA`, selects PCI bridge/devices + `XTENSA_SIM`)  
  - `XTENSA_XTFPGA` (default `y`, depends `XTENSA && FDT`, selects DT, OpenCores ETH, CFI flash, serial-mm)
- **Dependencies:** Ties machine code to global QEMU feature symbols (`FDT`, PCI, device models).
- **Integration role:** Controls compilation paths used in `meson.build` (`sim.c`, `virt.c`, `xtfpga.c`).
- **Risks:** `select` can force-enable subsystems unexpectedly; `XTENSA_VIRT` selecting `XTENSA_SIM` implies coupling between machine implementations.
- **Study notes:** Start from these flags when tracing why a board is present/absent in a build.

### `sources/virtualization-containers/qemu/hw/xtensa/bootparam.h`
- **Purpose:** Boot parameter tag ABI helpers for Xtensa firmware/kernel handoff.
- **Important symbols:** `BP_TAG_*` constants, `BpTag`, `BpMemInfo`, `MEMORY_TYPE_*`, `get_tag_size`, `put_tag`.
- **Dependencies:** `cpu_physical_memory_write`, endian helpers `tswap16/32`, `ram_addr_t`.
- **Integration role:** Used by board init (notably `xtfpga.c`) to build boot tag list in SRAM and pass pointer via register.
- **Risks:** Tag `size` is 4-byte aligned; callers must reserve enough space (`get_tag_size` does conservative sizing). Endianness conversion is mandatory for guest-visible data.
- **Study notes:** Confirm tag ordering (`FIRST ... LAST`) and guest register convention (`a2`/`regs[2]`) when debugging boot failures.

### `sources/virtualization-containers/qemu/hw/xtensa/meson.build`
- **Purpose:** Registers Xtensa hw sources into QEMU build graph.
- **Important config linkage:** Always builds `mx_pic.c`, `pic_cpu.c`, `xtensa_memory.c`; conditionally adds `sim.c`, `virt.c`, `xtfpga.c` per `CONFIG_XTENSA_*`.
- **Dependencies:** Meson `source_set`, Kconfig-generated `CONFIG_*`.
- **Integration role:** Build-time switchboard mapping Kconfig to compiled machine implementations.
- **Risks:** Mis-set config gives “machine missing” symptoms even if source exists.
- **Study notes:** Check here first for compile/link omissions.

### `sources/virtualization-containers/qemu/hw/xtensa/mx_pic.c`
- **Purpose:** Multi-core Xtensa MX programmable interrupt controller and runstall control.
- **Important symbols/config:**  
  - Limits: `MX_MAX_CPU=32`, `MX_MAX_IRQ=32`  
  - Registers: `MIROUT`, `MIPICAUSE`, `MIPISET`, `MIENG`, `MIASG`, `MIPIPART`, `MPSCORE`, `CCON`  
  - Core APIs: `xtensa_mx_pic_init`, `xtensa_mx_pic_register_cpu`, `xtensa_mx_pic_get_extints`, `xtensa_mx_pic_reset`
- **Dependencies:** QEMU IRQ framework, MMIO `MemoryRegionOps`, logging, Xtensa ERI mapping by board code.
- **Integration role:** Fan-in external IRQs + IPIs, route to per-CPU interrupt lines, provide SMP runstall semantics.
- **Risks:**  
  - Nonstandard register decode (byte offset semantics with 32-bit accesses) is easy to misuse.  
  - Hard 32 CPU/IRQ cap.  
  - `n_irq = requested + 1` and `get_extints()+1` pattern implies reserved line; wiring mistakes can shift interrupts.
- **Study notes:** Trace with `CPU_LOG_INT`; focus on `mirout_cache`, `mipicause`, `mipipart`, and `xtensa_mx_pic_update_cpu`.

### `sources/virtualization-containers/qemu/hw/xtensa/pic_cpu.c`
- **Purpose:** Per-CPU interrupt acceptance/dispatch logic and timer interrupt plumbing.
- **Important symbols:** `check_interrupts`, `xtensa_set_irq`, `xtensa_irq_init`, `xtensa_get_extints`, `xtensa_get_runstall`.
- **Dependencies:** Xtensa CPU config tables (`level_mask`, `inttype`, timer mappings), QEMU interrupt API, virtual clock timers, atomics.
- **Integration role:** Converts board/PIC signals into `INTSET` bits, computes pending interrupt level, raises/clears `CPU_INTERRUPT_HARD`.
- **Risks:**  
  - Level-triggered interrupts clear differently than edge/NMI types.  
  - Wrong config tables (`extint`, `timerint`) misroutes interrupts silently.
- **Study notes:** Debug path: external line -> `xtensa_set_irq` -> `INTSET/INTENABLE` mask -> `check_interrupts`.

### `sources/virtualization-containers/qemu/hw/xtensa/sim.c`
- **Purpose:** Minimal `sim` Xtensa machine definition and kernel loading path.
- **Important symbols:** `xtensa_sim_common_init`, `xtensa_sim_load_kernel`, `DEFINE_MACHINE("sim", ...)`.
- **Dependencies:** CPU creation/reset, ELF loader, memory-region creator (`xtensa_create_memory_regions`), optional sim console helper.
- **Integration role:** Shared baseline init reused by `virt.c`; default Xtensa machine (`mc->is_default = true`).
- **Risks:** Only ELF load path here; failure handling is soft (PC unchanged if load fails). Multi-CPU loop returns last created CPU pointer.
- **Study notes:** Use this file as reference for “pure” Xtensa bring-up without board peripherals.

### `sources/virtualization-containers/qemu/hw/xtensa/virt.c`
- **Purpose:** `virt` machine variant adding generic PCIe host and virtio-friendly platform wiring.
- **Important symbols:** `create_pcie`, `xtensa_virt_init`, `DEFINE_MACHINE("virt", ...)`.
- **Dependencies:** `gpex` host bridge, PCI IRQ pin count, Xtensa ext interrupt lines, NIC auto-init.
- **Integration role:** Builds on `xtensa_sim_common_init` and overlays ECAM/MMIO/PIO windows plus PCI IRQ routing.
- **Risks:** IRQ base/window constants are hard-coded; overlap/conflict with guest memory map would break device visibility.
- **Study notes:** For PCI issues, inspect region aliases (`ecam/mmio/pio`) and `gpex_set_irq_num` wiring.

### `sources/virtualization-containers/qemu/hw/xtensa/xtensa_memory.c`
- **Purpose:** Helper to instantiate configured Xtensa RAM/ROM banks into system memory map.
- **Important symbols:** `xtensa_create_memory_regions`.
- **Dependencies:** `XtensaMemory` layout from CPU config, QEMU `MemoryRegion` allocation/init APIs.
- **Integration role:** Shared by `sim.c`/`xtfpga.c` to realize instruction/data/sys memories.
- **Risks:** Allocates regions dynamically without explicit free (acceptable for VM lifetime); relies on valid `memory->num/location[]`.
- **Study notes:** Naming pattern `<base><index>` is useful when inspecting memory tree.

### `sources/virtualization-containers/qemu/hw/xtensa/xtensa_memory.h`
- **Purpose:** Public declaration of memory-region helper.
- **Important symbols:** `xtensa_create_memory_regions` prototype, include of Xtensa CPU types.
- **Dependencies:** `target/xtensa/cpu.h` for `XtensaMemory`.
- **Integration role:** Thin interface used by machine files.
- **Risks:** Minimal; compile coupling to Xtensa target header.
- **Study notes:** No policy here; behavior entirely in `.c`.

### `sources/virtualization-containers/qemu/hw/xtensa/xtensa_sim.h`
- **Purpose:** Shared init/load API between `sim` and `virt`.
- **Important symbols:** `xtensa_sim_common_init`, `xtensa_sim_load_kernel`.
- **Dependencies:** Implicit Xtensa/QEMU machine types (via includers).
- **Integration role:** Prevents duplication of baseline machine setup.
- **Risks:** Header omits direct includes; depends on including translation units already having needed type defs.
- **Study notes:** Good seam for future common-boot refactors.

### `sources/virtualization-containers/qemu/hw/xtensa/xtfpga.c`
- **Purpose:** Full Xtensa FPGA board-family emulation (multiple EVB variants, MMU/noMMU).
- **Important symbols/config:**  
  - Board descriptors: `XtfpgaFlashDesc`, `XtfpgaBoardDesc`  
  - Devices/helpers: `xtfpga_fpga_init`, `xtfpga_net_init`, `xtfpga_flash_init`  
  - Main bring-up: `xtfpga_init`  
  - Machine types: `lx60`, `lx200`, `ml605`, `kc705` plus `-nommu`
- **Dependencies:** Serial MM, OpenCores ETH NIC, CFI flash, DTB loader, initrd/image loaders, bootparam tags, MX PIC for SMP, Xtensa memory helpers.
- **Integration role:** Richest Xtensa platform path: CPU cluster creation, interrupt topology, IO map aliases, boot media selection (kernel vs flash), boot stub patching.
- **Risks:**  
  - Complex boot flow (ELF/uImage fallback + dynamic boot stub) is fragile under map/endianness changes.  
  - Bootparam placement at SRAM end requires careful size/alignment math.  
  - Hard-coded IO addresses and lowmem staging windows can collide with unexpected guest memory configs.
- **Study notes:**  
  - Read in phases: CPU/SMP setup -> memory map -> peripherals -> boot source decision.  
  - Key debug pivots: `env->regs[2]` tag pointer, `entry_point` override path, flash alias mapping for ROM boot.

