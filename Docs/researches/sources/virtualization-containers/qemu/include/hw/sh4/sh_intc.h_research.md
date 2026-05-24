# Research: sources/virtualization-containers/qemu/include/hw/sh4/sh_intc.h

Source group: `group-036420-b1c5dc3c7cbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/sh4/sh.h`

### Purpose
Top-level SH board/emulation header for QEMU SH4 targets. It exposes board-facing address helpers plus the SH7750 initialization and IRQ-line API used by machine code and peripherals.

### Important symbols / configuration
- `A7ADDR(x)`: masks to `0x1fffffff` (address normalization into A7-like physical window).
- `P4ADDR(x)`: ORs with `0xe0000000` (maps into P4 segment-style address space).
- Forward-declared `struct SH7750State`.
- `sh7750_init(SuperHCPU *cpu, MemoryRegion *sysmem)`: creates/initializes SH7750 SoC state.
- `TYPE_SH_SERIAL` (`"sh-serial"`): QOM type name for SH serial device.
- `SH_SERIAL_FEAT_SCIF`: serial feature bit flag (`1 << 0`), likely selecting SCIF behavior.
- `sh7750_irl(struct SH7750State *s)`: returns `qemu_irq` for IRL input wiring.

### Dependencies
- `hw/sh4/sh_intc.h` for interrupt controller types/APIs.
- `target/sh4/cpu-qom.h` for `SuperHCPU`.
- QEMU memory/IRQ types via transitive includes (`MemoryRegion`, `qemu_irq`).

### Integration role
Acts as the public include boundary between SH board/machine code and SH7750 internals (`sh7750.c`), especially for:
- SoC construction (`sh7750_init`)
- Interrupt line routing (`sh7750_irl`)
- Serial device type/feature selection

### Risks / caveats
- Address macros are raw bitwise transforms; incorrect use can silently route MMIO/RAM accesses into wrong segments.
- Feature flags (`SH_SERIAL_FEAT_SCIF`) rely on consistent interpretation across device implementations.
- Forward declarations hide internals; callers must avoid assuming layout/lifecycle of `SH7750State`.

### Study notes
Trace call sites of `sh7750_init` and `sh7750_irl` in SH machine files to understand full IRQ topology and memory map setup. Compare uses of `A7ADDR`/`P4ADDR` with SH4 architecture docs to verify intended segment semantics.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/sh4/sh_intc.h`

### Purpose
Public interface and core data model for SH interrupt controller emulation (`intc`) in QEMU: source registration, mask/priority register modeling, pending-vector resolution, and IRL input handling.

### Important symbols / configuration
- `typedef unsigned char intc_enum`: compact identifier space for interrupt sources/groups.
- Mapping/registration structs:
  - `struct intc_vect { enum_id, vect }`
  - `struct intc_group { enum_id, enum_ids[32] }`
  - Macros: `INTC_VECT(...)`, `INTC_GROUP(...)`
- Register-model structs:
  - `struct intc_mask_reg`: set/clear register addresses, width, bound `enum_ids[32]`, cached `value`
  - `struct intc_prio_reg`: set/clear addresses, register/field widths, `enum_ids[16]`, cached `value`
- Runtime state:
  - `struct intc_source`: vector, chaining (`next_enum_id`), asserted/pending states, enable counters, back-pointer to parent descriptor
  - `struct intc_desc`: MMIO region(s), IRQ outputs, arrays of sources/mask/priority regs, global pending count
- Helper macro: `_INTC_ARRAY(a)` expands to pointer + `ARRAY_SIZE(a)` (for API call convenience).
- API:
  - `sh_intc_get_pending_vector(desc, imask)`
  - `sh_intc_toggle_source(source, enable_adj, assert_adj)`
  - `sh_intc_register_sources(desc, vectors, nr_vectors, groups, nr_groups)`
  - `sh_intc_init(sysmem, desc, nr_sources, mask_regs, nr_mask_regs, prio_regs, nr_prio_regs)`
  - `sh_intc_set_irl(opaque, n, level)`

### Dependencies
- Direct: `system/memory.h` (`MemoryRegion`).
- Indirect: QEMU IRQ infrastructure (`qemu_irq` in `intc_desc`), plus common macros like `ARRAY_SIZE`.

### Integration role
Defines the shared contract between SH SoC/device code and the interrupt-controller backend:
- Devices toggle/assert interrupt sources via `sh_intc_toggle_source`.
- Board/SoC code registers vector/group topology and MMIO registers.
- CPU-facing logic queries highest pending vector with current interrupt mask (`imask`).
- External IRL pins are bridged through `sh_intc_set_irl`.

### Risks / caveats
- Fixed-size arrays (`32`, `16`) require careful bounds discipline by callers; overflow/misaligned enum tables would corrupt mapping.
- `intc_enum` is 8-bit; large source spaces must fit this limit.
- Correct behavior depends on coherent `enable_count/enable_max` and `pending` transitions; subtle bugs can produce lost or stuck interrupts.
- Register width/field-width mismatches can skew priority/mask interpretation.

### Study notes
Follow implementation of `sh_intc_get_pending_vector` and `sh_intc_toggle_source` to confirm arbitration order and masking semantics. Validate how `next_enum_id` is used (likely group chaining) and how `imask` maps to SH CPU interrupt levels.

