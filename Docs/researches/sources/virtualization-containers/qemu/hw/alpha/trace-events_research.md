# Research: sources/virtualization-containers/qemu/hw/alpha/trace-events

Source group: `group-036211-db1f182955b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/alpha/Kconfig`

**Purpose**
- Defines `DP264` machine config gate for Alpha hardware emulation build.

**Important symbols/config**
- `config DP264`: boolean, `default y`, `depends on ALPHA`.
- `imply`: `PCI_DEVICES`, `TEST_DEVICES`, `E1000_PCI` (soft-enable related device families).
- `select`: hard-enables `I82378`, `IDE_CMD646`, `MC146818RTC`, `PCI`, `PCKBD`, `SMC37C669`.

**Dependencies**
- Build-time dependency on `ALPHA` target.
- Pulls in chipset/peripheral emulation pieces needed by the DP264/CLIPPER board model.

**Integration role**
- Central feature switch that ensures `hw/alpha` machine code has required PCI/ISA/RTC/IDE/superio support compiled in.

**Risks**
- Heavy use of `select` can force-enable components even if upstream assumptions change.
- `default y` may compile board support unexpectedly in minimal builds.

**Study notes**
- Compare `imply` vs `select` semantics in QEMU Kconfig for dependency hygiene.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/alpha_sys.h`

**Purpose**
- Shared Alpha hw interface header for board/chipset glue.

**Important symbols/config**
- `typhoon_init(...)`: initializes Typhoon chipset + PCI bus wiring.
- Extern `MemoryRegionOps`: `alpha_pci_ignore_ops`, `alpha_pci_conf1_ops`, `alpha_pci_iack_ops`.

**Dependencies**
- Includes Alpha CPU QOM type, PCI APIs, board core, and i8259 interrupt interface.

**Integration role**
- Contract boundary between board file (`dp264.c`) and chipset/helper implementations (`typhoon.c`, `pci.c`).

**Risks**
- API shape hardcodes max `AlphaCPU *[4]`; scaling beyond 4 CPUs needs interface changes.
- Cross-file coupling through global ops declarations.

**Study notes**
- Good entry point to map `hw/alpha` module architecture and call graph.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/dp264.c`

**Purpose**
- Implements the `clipper` machine (labeled “Alpha DP264/CLIPPER”), including CPU bring-up, chipset init, peripheral composition, PALcode/kernel/initrd loading.

**Important symbols/config**
- `cpu_alpha_superpage_to_phys()`: normalizes Alpha superpage addresses during ELF loading.
- `clipper_pci_map_irq()`: slot/pin to Typhoon DRIR line mapping.
- `clipper_init(MachineState *)`: main board initialization path.
- `clipper_machine_init(MachineClass *)`: machine metadata (`max_cpus=4`, default CPU `ev67`, default NIC `e1000`, default IDE block type).
- `DEFINE_MACHINE("clipper", ...)`.

**Dependencies**
- Depends on Typhoon chipset (`typhoon_init`), PCI/ISA bridge (`i82378`), RTC (`mc146818`), superio (`SMC37C669`), IDE (`cmd646`), VGA/NIC helpers, ELF loader and image loader paths.

**Integration role**
- Top-level board integrator that wires CPU state, PALcode boot contract (`trap_arg*`), buses, and devices into a runnable machine profile.

**Risks**
- Multiple `exit(1)` fatal paths on missing/invalid PALcode/kernel/initrd.
- Initrd placement is “highest possible in RAM”; edge cases depend on guest memory sizing.
- Hardware fidelity is intentionally approximate (e.g., i82378 choice not historically exact for Typhoon systems).
- IRQ viewpoint complexity is documented; mismatch risk across chipset/PAL/kernel interpretations.

**Study notes**
- Key boot contract details are in `trap_arg0/1/2` comments; cross-check with PALcode `init_hwrpb()`.
- This file is the fastest path to understand guest-visible machine behavior.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/meson.build`

**Purpose**
- Build wiring for Alpha hw source set.

**Important symbols/config**
- `alpha_ss.add(when: 'CONFIG_DP264', if_true: files('dp264.c','pci.c','typhoon.c'))`.
- `hw_arch += {'alpha': alpha_ss}` registers architecture source set.

**Dependencies**
- Controlled by generated config symbol `CONFIG_DP264` (from Kconfig).

**Integration role**
- Ensures board + chipset + PCI helper compile together as one feature bundle.

**Risks**
- If `CONFIG_DP264` toggles unexpectedly, all Alpha hw files here vanish from build.

**Study notes**
- Confirms there is a single machine family path in this directory fragment.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/pci.c`

**Purpose**
- Provides Alpha-specific PCI memory region behaviors and interrupt-ack read handling.

**Important symbols/config**
- `alpha_pci_ignore_ops`: benign fallback MMIO (read 0, ignore write) to avoid machine checks on unassigned I/O.
- `alpha_pci_conf1_ops`: bridges byte/word-addressed config accesses to `pci_data_read/write`.
- `alpha_pci_iack_ops`: 32-bit IACK cycle reads from `pic_read_irq(isa_pic)`; writes traced via `trace_alpha_pci_iack_write()`.

**Dependencies**
- PCI host APIs, Alpha shared header, QEMU trace/log infra, global ISA PIC state (`isa_pic` via i8259 stack).

**Integration role**
- Used by `typhoon.c` to expose PCI I/O/config/iack regions in system address map.

**Risks**
- Comment notes sparse memory access unimplemented.
- Reliance on global PIC state can be fragile if interrupt controller plumbing changes.
- IACK write side effects are trace-only (no functional behavior).

**Study notes**
- Good file for understanding how guest-visible Alpha PCI cycles are translated into generic QEMU PCI core calls.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/trace-events`

**Purpose**
- Declares tracepoints for this hw/alpha module.

**Important symbols/config**
- `alpha_pci_iack_write(void) ""`.

**Dependencies**
- Consumed by QEMU trace codegen; exposed through `trace.h`.

**Integration role**
- Enables observability for unexpected guest writes to IACK region.

**Risks**
- Minimal tracing coverage; most chipset state transitions are not instrumented here.

**Study notes**
- Low-noise place to add additional Alpha chipset tracepoints if debugging interrupt/IOMMU issues.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/trace.h`

**Purpose**
- Local include wrapper for generated Alpha trace header.

**Important symbols/config**
- `#include "trace/trace-hw_alpha.h"`.

**Dependencies**
- Build-generated trace artifacts.

**Integration role**
- Standardized include point for trace calls in this directory.

**Risks**
- Build break if trace generation path/naming changes.

**Study notes**
- Pure glue; no runtime logic.

---

## FILE: `sources/virtualization-containers/qemu/hw/alpha/typhoon.c`

**Purpose**
- Emulates DEC 21272 Typhoon/Tsunami host chipset: Cchip/Pchip/Dchip register spaces, PCI host bridge, interrupt routing, and DMA IOMMU translation.

**Important symbols/config**
- Core structs: `TyphoonCchip`, `TyphoonWindow`, `TyphoonPchip`, `TyphoonState`.
- Register handlers: `cchip_read/write`, `pchip_read/write`, `dchip_read/write` with 64-bit access constraints.
- IRQ path: `typhoon_set_irq`, `typhoon_set_isa_irq`, `typhoon_set_timer_irq`, `cpu_irq_change`.
- IOMMU path: `typhoon_translate_iommu`, `window_translate`, `pte_translate`, `make_iommu_tlbe`, `typhoon_iommu_ops`.
- Initialization: `typhoon_init(...)` maps system regions, creates root PCI bus, sets IOMMU, wires iack/conf/io/mem windows.
- Type registration: `TYPE_TYPHOON_PCI_HOST_BRIDGE`, `TYPE_TYPHOON_IOMMU_MEMORY_REGION`, `type_init(...)`.

**Dependencies**
- QEMU memory/PCI/IOMMU frameworks, Alpha CPU interrupt APIs, QOM/type system, and external PCI ops from `pci.c`.

**Integration role**
- Hardware backbone behind `clipper_init`: owns physical map, interrupt semantics, and DMA translation behavior seen by guest OS/drivers.

**Risks**
- Several registers intentionally stubbed/ignored (DRAM timing, error registers, many monitor/control regs), so fidelity is partial.
- TODO notes unimplemented machine-check/error signaling on translation failure.
- Timer/IIC semantics include explicit uncertainty in comments; behavior may differ from silicon.
- Only one Pchip modeled; second bus omitted by design via CSC reporting.
- Hardcoded assumptions around max 4 CPUs and specific IRQ lines (ISA on DRIR 55).

**Study notes**
- This is the highest-value file for debugging Alpha guest boot/IRQ/DMA issues.
- Follow memory map comments in `typhoon_init` to correlate guest physical addresses with emulated register blocks.


