# Research: sources/virtualization-containers/qemu/include/hw/mips/bootloader.h

Source group: `group-036398-d412db308b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/mips/bootloader.h`

**Purpose**
- Declares helper APIs for generating a minimal MIPS bootloader payload in memory (likely machine code/data emission via a moving buffer pointer).

**Important symbols / configuration**
- `bl_gen_jump_to(void **ptr, target_ulong jump_addr)`: emit jump stub to an address.
- `bl_gen_jump_kernel(...)`: emit kernel-entry jump with optional register setup (`sp`, `a0`..`a3`) before jumping to `kernel_addr`.
- `bl_gen_write_ulong/u32/u64(...)`: emit code/data to write values to guest physical/virtual addresses.
- Uses `target_ulong` from `exec/cpu-defs.h`, so width follows target ABI (32/64-bit MIPS).

**Dependencies**
- `exec/cpu-defs.h` for target-sized integer semantics.
- Callers must provide writable emission buffer via `void **ptr` and manage bounds/alignment.

**Integration role**
- Sits at board/boot path boundary: board code can build early boot trampolines without duplicating instruction-encoding logic.
- Likely used during machine reset/init to prepare boot ROM or RAM boot stubs.

**Risks**
- `void **ptr` API is low-level; buffer overflow/misalignment risks depend on caller discipline.
- Subtle 32/64-bit and endianness correctness issues if implementation/caller assumptions diverge.
- Register setup booleans (`set_*`) can produce invalid boot state if misconfigured.

**Study notes**
- Next file to inspect: implementation source for these declarations (likely under `hw/mips/`) to confirm emitted instruction sequences and endianness handling.
- Track all call sites of `bl_gen_jump_kernel` to map per-board boot argument conventions.

---

### `sources/virtualization-containers/qemu/include/hw/mips/cps.h`

**Purpose**
- Defines the top-level QOM/sysbus device model for MIPS Coherent Processing System (CPS), aggregating cluster control and interrupt/timer-related subcomponents.

**Important symbols / configuration**
- `TYPE_MIPS_CPS` / `OBJECT_DECLARE_SIMPLE_TYPE(..., MIPS_CPS)`: QOM type registration hooks.
- `struct MIPSCPSState` key fields:
  - Topology/config: `num_vp`, `num_irq`, `cpu_type`, `cpu_is_bigendian`.
  - Composition: `MemoryRegion container`, `gcr`, `gic`, `cpc`, `itu`, `Clock *clock`.
- `qemu_irq get_cps_irq(MIPSCPSState *cps, int pin_number)`: exported IRQ line accessor.

**Dependencies**
- Core QEMU infra: `SysBusDevice`, `Clock`, `MemoryRegion`, QOM.
- MIPS CPS subdevices: `mips_cmgcr`, `mips_gic`, `mips_cpc`, `mips_itu`.
- CPU model coupling via `target/mips/cpu.h`.

**Integration role**
- Acts as a composite SoC block for MIPS multiprocessor systems, wiring coherence/control (`gcr/cpc`) and interrupt/timer delivery (`gic/itu`) to CPUs and board buses.
- Provides a single integration point for board code to instantiate/configure CPS and retrieve IRQ outputs.

**Risks**
- High coupling among subcomponents; incorrect init order or property wiring can break interrupt routing or SMP behavior.
- `cpu_type` string and `cpu_is_bigendian` must match actual CPU objects; mismatch risks hard-to-debug boot/runtime faults.
- `num_vp`/`num_irq` sizing errors may cause silent truncation or invalid IRQ mapping.

**Study notes**
- Follow object init/realize code to see how subregions and clocks are mapped.
- Verify `get_cps_irq` bounds handling for `pin_number`.
- Map how board machine classes set CPS properties (especially VP count and CPU type).

---

### `sources/virtualization-containers/qemu/include/hw/mips/mips.h`

**Purpose**
- Shared MIPS board-level header with constants and init/prototype declarations for legacy platform components.

**Important symbols / configuration**
- `INITRD_PAGE_SIZE (64 * KiB)`: explicit initrd alignment/page assumption for kernels configured with 64KB pages.
- `bonito_init(qemu_irq *pic)`: initializes Bonito PCI host-related component and returns `PCIBus *`.
- RC4030 DMA interface:
  - Opaque `rc4030DMAState` (`rc4030_dma` typedef).
  - `rc4030_dma_read/write(...)` transfer helpers.
  - `rc4030_init(...)` returns `DeviceState *`, outputs DMA channels and IOMMU memory region.

**Dependencies**
- `qemu/units.h` for `KiB`.
- `system/memory.h` for `IOMMUMemoryRegion` and memory APIs.
- PCI and device model types (`PCIBus`, `DeviceState`, `qemu_irq`) from broader QEMU headers included transitively.

**Integration role**
- Central include for MIPS machine code to initialize chipset/peripheral blocks and DMA plumbing.
- Bridges board setup with device models (`bonito`, `rc4030`) while hiding internal RC4030 state details.

**Risks**
- `INITRD_PAGE_SIZE` may be incorrect for some kernel/page-size configs if used as universal constant.
- DMA read/write APIs expose raw buffers and lengths; misuse can desync guest-visible DMA behavior.
- Multi-output `rc4030_init` (`dmas`, `dma_mr`) is pointer-heavy and error-prone if ownership/lifetime is unclear.

**Study notes**
- Inspect `bonito.c` and `rc4030.c` for ownership contracts, expected call order, and error handling.
- Identify all users of `INITRD_PAGE_SIZE` to confirm whether it is conditionalized elsewhere for non-64KB setups.

