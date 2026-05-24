# Research: sources/virtualization-containers/qemu/hw/or1k/meson.build

Source group: `group-036297-c5fc25d2dea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/or1k/Kconfig`

- **Purpose**: Build-time feature wiring for OpenRISC machine variants in QEMU (`or1k-sim` and `virt`).
- **Key config symbols**:
  - `OR1K_SIM`: enabled by default when `OR1K`; selects `DEVICE_TREE`, `SERIAL_MM`, `OPENCORES_ETH`, `OMPIC`, `SPLIT_IRQ`.
  - `OR1K_VIRT`: enabled by default when `OR1K`; selects core infra (`DEVICE_TREE`, `PCI`, `PCI_EXPRESS_GENERIC_BRIDGE`, `GOLDFISH_RTC`, `SERIAL_MM`, `SIFIVE_TEST`, `VIRTIO_MMIO`) and *implies* optional ecosystems (`PCI_DEVICES`, `VIRTIO_VGA`, `TEST_DEVICES`).
- **Dependencies**: hard depends on target arch symbol `OR1K`; downstream availability controlled through selected/implied subsystems.
- **Integration role**: governs which source files in `hw/or1k` can be compiled and which device models are expected present at runtime.
- **Risks**: `imply` does not force-enable symbols; `virt` can compile with reduced peripheral coverage if implied options are disabled elsewhere.
- **Study notes**: use this file as the first map for understanding why `virt.c` expects PCI/VirtIO/RTC/Test devices and why `or1k-sim.c` expects ETH+OMPIC+split IRQ.

---

## `sources/virtualization-containers/qemu/hw/or1k/boot.c`

- **Purpose**: Common OpenRISC boot loaders for kernel, initrd, and DTB placement into guest RAM.
- **Important symbols/flow**:
  - `KERNEL_LOAD_ADDR = 0x100` fallback raw-image load address.
  - `openrisc_load_kernel()`: tries ELF (`EM_OPENRISC`, big-endian), then uImage, then raw image; sets `*bootstrap_pc`; returns highest used address.
  - `openrisc_load_initrd()`: page-aligns after kernel region; updates `/chosen` with `linux,initrd-start/end`.
  - `openrisc_load_fdt()`: validates/`fdt_pack()`s tree, stores pointer on `MachineState`, maps blob into ROM, registers reset-time random seed refresh.
- **Dependencies**: loader helpers (`load_elf`, `load_uimage`, `load_image_targphys`, `load_ramdisk`), libfdt, QEMU DT and reset infrastructure.
- **Integration role**: shared by both machine types (`or1k-sim.c`, `virt.c`) to produce a Linux-compatible boot contract (PC + r3=FDT handled in machine reset code).
- **Risks**:
  - Hard `exit(1)` on load failures; no recoverable error path.
  - Address arithmetic uses `mem_size - start`; invalid memory sizing/ordering could underflow if callers pass bad `load_start`.
  - If no kernel is loaded, caller must tolerate unset/zero boot info.
- **Study notes**: key interface is “return next free load address”; both initrd and DTB loaders depend on caller passing that cursor forward.

---

## `sources/virtualization-containers/qemu/hw/or1k/cputimer.c`

- **Purpose**: OpenRISC tick timer emulation plus migration/reset support.
- **Important symbols/behavior**:
  - `TIMER_PERIOD = 50` ns models 20 MHz tick.
  - Global `OR1KTimerState` (`ttcr`, `ttcr_offset`, `clk_offset`) is shared across cores to keep counters synchronized.
  - `cpu_openrisc_count_update()` computes elapsed ticks from `QEMU_CLOCK_VIRTUAL`.
  - `cpu_openrisc_timer_update()` schedules next timer expiry from `TTMR_TP` and current count.
  - `openrisc_timer_cb()` sets `TTMR_IP`, raises `CPU_INTERRUPT_TIMER`, applies mode behavior (`TIMER_INTR` offset wrap, `TIMER_SHOT` stop, `TIMER_CONT` keep running).
  - `vmstate_or1k_timer` migrates global timer fields (`version_id=2`).
- **Dependencies**: OpenRISC CPU env flags/register bits (`TTMR_*`), QEMU timer API, reset hooks, migration VMState.
- **Integration role**: central timing source for all OpenRISC CPUs; booted machine code relies on this for timer interrupts and OS timekeeping.
- **Risks**:
  - Global singleton means all CPUs share counter state by design; changing SMP semantics requires careful audit.
  - Uses integer rounding (`DIV_ROUND_UP`) and periodic rescheduling; drift/jitter sensitivity should be validated against guest expectations.
  - Reset ordering matters: per-CPU reset and global timer reset are separate callbacks.
- **Study notes**: migration correctness hinges on restoring both counter value and clock offset; inspect resume behavior if timer anomalies appear post-migrate.

---

## `sources/virtualization-containers/qemu/hw/or1k/meson.build`

- **Purpose**: Build graph entry for OpenRISC hardware sources.
- **Important entries**:
  - Always includes `cputimer.c`, `boot.c`.
  - Conditionally includes `or1k-sim.c` when `CONFIG_OR1K_SIM`.
  - Conditionally includes `virt.c` when `CONFIG_OR1K_VIRT`.
  - Registers source set into `hw_arch` under key `or1k`.
- **Dependencies**: Meson source-set mechanism and Kconfig-generated config symbols.
- **Integration role**: compile-time bridge from Kconfig feature selection to concrete machine/model compilation.
- **Risks**: symbol/file mismatch would silently drop machine types from build; this file is the quick place to verify target presence.
- **Study notes**: useful checkpoint when investigating “machine type not found” issues.

---

## `sources/virtualization-containers/qemu/hw/or1k/or1k-sim.c`

- **Purpose**: Implements `or1k-sim` machine model (default OpenRISC machine), including CPU/RAM/devices/FDT/boot handoff.
- **Important symbols/configuration**:
  - Machine type: `TYPE_OR1KSIM_MACHINE` (`"or1k-sim"`), `mc->is_default = true`.
  - Limits/constants: `OR1KSIM_CPUS_MAX=4`, `OR1KSIM_CLK_MHZ=20000000`.
  - Memory map: DRAM at `0x0`, UART block at `0x90000000`, ETH at `0x92000000`, OMPIC at `0x98000000`.
  - IRQ assignments: OMPIC=1, UART=2, ETH=4.
  - `boot_info` provides reset-time PC and FDT pointer in `r3`.
- **Dependencies**: OpenRISC CPU type, serial-mm, OpenCores ETH NIC (`open_eth`), OMPIC device, split-irq helper, DT construction API, shared boot helpers in `boot.c`.
- **Integration role**:
  - Creates CPUs and RAM.
  - Builds DT root (`/memory`, `/cpus`, `/pic`, `/chosen`, `/aliases`).
  - Instantiates NIC/UART(s), conditionally OMPIC for SMP.
  - Loads kernel/initrd/FDT via shared boot helpers.
- **Risks**:
  - Device-tree node creation order workaround for UART ordering is subtle and easy to regress.
  - Hard exits on CPU/device-tree creation failure.
  - `OR1KSIM_CLK_MHZ` name suggests MHz but value is in Hz-scale; naming can mislead maintainers.
- **Study notes**: the comments on DT node ordering explain guest compatibility behavior beyond strict spec compliance.

---

## `sources/virtualization-containers/qemu/hw/or1k/virt.c`

- **Purpose**: Implements richer `virt` machine for OpenRISC with PCIe, VirtIO-MMIO, RTC, test/reset device, and SMP-capable interrupt fanout.
- **Important symbols/configuration**:
  - Machine type: `TYPE_VIRT_MACHINE` (`"virt"`), non-default.
  - Limits/constants: `VIRT_CPUS_MAX=4`, `VIRT_CLK_MHZ=20000000`, `VIRTIO_COUNT=8`.
  - Memory map includes ECAM (`0x9e000000`), PIO (`0x9f000000`), PCI MMIO window (`0xa0000000`), plus UART/RTC/Test/VirtIO/OMPIC regions.
  - IRQ layout: UART=2, RTC=3, VirtIO=4..12, PCI INTx base=13.
- **Dependencies**: GPEX PCI host bridge, VirtIO-MMIO transport, Goldfish RTC, SiFive test device, split-irq, DT helpers, guest-random for `/chosen/rng-seed`, shared boot helpers.
- **Integration role**:
  - Builds `/soc` bus-centric DT plus CPU/memory/PIC nodes.
  - Creates serial/test/rtc/pcie/virtio devices and wires interrupts (including per-CPU split fanout).
  - Programs PCI interrupt-map swizzle in DT and host IRQ numbers in GPEX.
  - Performs same kernel/initrd/FDT load flow as `or1k-sim`.
- **Risks**:
  - DT `compatible` root is set to `"opencores,or1ksim"` even for `virt`; may be intentional for guest compatibility but is semantically surprising.
  - Multiple dynamic `MemoryRegion` aliases are heap-allocated; lifecycle assumptions rely on QEMU object model ownership.
  - IRQ numbering is dense and hand-managed; adding devices can cause overlap if not audited.
- **Study notes**: `create_pcie_irq_map()` encodes standard PCI swizzle logic; this is the key area to inspect for guest PCI interrupt-routing bugs.

