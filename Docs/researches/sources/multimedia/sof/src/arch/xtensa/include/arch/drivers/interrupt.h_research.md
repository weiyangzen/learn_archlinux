# Research: sources/multimedia/sof/src/arch/xtensa/include/arch/drivers/interrupt.h

Source group: `group-025727-95adb9d8fea0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/arch/xtensa/include/arch/drivers/interrupt.h`

### Purpose
Xtensa-arch interrupt backend used by the generic SOF interrupt layer. It provides thin inline wrappers around Xtensa HAL/RTOS primitives for IRQ handler registration, masking, status queries, software trigger/clear, and global IRQ save/restore.

### Important symbols / configuration
- `arch_interrupt_register(int irq, void (*handler)(void *), void *arg)`
  - Clears pending IRQ bit, then installs handler+arg via `_xtos_set_interrupt_handler_arg`.
- `arch_interrupt_unregister(int irq)`
  - Unbinds handler/arg (`NULL`).
- `arch_interrupt_enable_mask(mask)` / `arch_interrupt_disable_mask(mask)` (macros)
  - Call `_xtos_ints_on/off(mask)` and return previous mask.
- `arch_interrupt_get_level()`
  - Reads PS register (`rsr.ps`) and extracts low 4 bits (current interrupt level).
- `arch_interrupt_set(int irq)` / `arch_interrupt_clear(int irq)`
  - Software set/clear single IRQ bit via `xthal_set_intset/intclear(1 << irq)`.
- `arch_interrupt_get_enabled()`
  - Current enabled IRQ bitmask (`xthal_get_intenable()`).
- `arch_interrupt_get_status()`
  - Current pending/active interrupt bits (`xthal_get_interrupt()`).
- `arch_interrupt_global_disable()`
  - `rsil %0, 5`: raises interrupt level to 5 and returns previous PS flags.
- `arch_interrupt_global_enable(uint32_t flags)`
  - Restores PS (`wsr ... ps; rsync`) from saved flags.
- `#if CONFIG_WAKEUP_HOOK`
  - Optional arch wakeup callback declaration: `arch_interrupt_on_wakeup()`.

### Dependencies
- Xtensa-specific headers/APIs:
  - `<xtensa/hal.h>`
  - `<xtensa/xtruntime.h>`
  - intrinsics/functions: `xthal_*`, `_xtos_*`, inline Xtensa asm (`rsr`, `extui`, `rsil`, `wsr`, `rsync`).
- Inclusion contract:
  - Requires `__SOF_DRIVERS_INTERRUPT_H__` defined (intended inclusion only via common SOF interrupt header).

### Integration role
Acts as the architecture implementation behind SOF’s cross-platform interrupt interface, letting upper layers call uniform `arch_interrupt_*` helpers while keeping ISA/runtime details isolated in this header.

### Risks / caveats
- No bounds/validity checks on `irq`; `1 << irq` is unsafe if `irq` is out of range or large.
- Global disable level (`5`) is hardcoded and architecture/policy specific.
- Correctness depends on strict save/restore pairing of flags from `global_disable`/`global_enable`.
- Direct Xtensa runtime coupling (`_xtos_*`) limits portability.
- Tail comment guard name (`__SOF_INTERRUPT_H__`) differs from top macro name; likely comment inconsistency, but worth verifying.

### Study notes
- Trace where `__SOF_DRIVERS_INTERRUPT_H__` is defined to confirm include layering.
- Verify expected IRQ numbering/width on target Xtensa variant to assess `1 << irq` safety.
- Check call sites for nested critical sections and proper `flags` restore discipline.
- Inspect `CONFIG_WAKEUP_HOOK` users for wake-from-suspend interrupt reinit behavior.

