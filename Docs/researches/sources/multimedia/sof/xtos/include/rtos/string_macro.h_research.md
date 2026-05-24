# Research: sources/multimedia/sof/xtos/include/rtos/string_macro.h

Source group: `group-026229-756aca6c1e08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/xtos/include/rtos/bit.h`

- **Purpose**: Provides low-level bit manipulation macros for register fields and flags, usable from both C and assembly contexts.
- **Important symbols/config**:
  - `BIT(b)`: single-bit mask (`1 << b` in assembly, `1UL << b` in C).
  - `MASK(b_hi, b_lo)`: contiguous mask between bit bounds (uses `1ULL` arithmetic).
  - `SET_BIT`, `SET_BITS`: place value(s) into target bit positions.
  - `GET_BIT`, `GET_BITS`: extract bit(s) from a value.
  - `ASSEMBLY` controls `BIT` type width behavior.
- **Dependencies**: None beyond preprocessor/integer literal semantics.
- **Integration role**: Foundational utility header likely used across drivers and HAL code for register programming, especially shared field encode/decode logic.
- **Risks/edge cases**:
  - Undefined behavior if shift count is out of range or negative.
  - `MASK/SET_BITS` assume `b_hi >= b_lo`; no compile-time guard.
  - Mixed-width inputs may truncate if callers pass narrow integer types without casting.
- **Study notes**:
  - Compare this with any platform-specific bit macros to avoid duplicate semantics.
  - Track where `ULL`-based masks interact with 32-bit hardware registers.

---

### `sources/multimedia/sof/xtos/include/rtos/interrupt.h`

- **Purpose**: Public RTOS interrupt abstraction for SOF, including direct IRQ management and cascading interrupt-controller support.
- **Important symbols/config**:
  - Core APIs: `interrupt_register/unregister/enable/disable`, plus `interrupt_init`.
  - Platform hooks: `platform_interrupt_*`, `interrupt_mask/unmask`, `platform_interrupt_init`.
  - Cascade types:
    - `struct irq_child`: per-child shared IRQ list + per-core enable counts.
    - `struct irq_desc`: virtual IRQ binding to handler/arg and CPU mask.
    - `struct irq_cascade_ops`: controller `mask/unmask` callbacks.
    - `struct irq_cascade_desc`: full controller descriptor (ops, lock, per-core counts, child table).
    - `struct irq_cascade_tmpl`: registration template.
    - `struct cascade_root`: global list root + lock + last assigned IRQ.
  - Cascade APIs: `interrupt_cascade_register`, `interrupt_get_parent`, `interrupt_get_irq`.
  - `interrupt_is_dsp_direct(irq)`: direct-vs-cascaded classifier using `PLATFORM_IRQ_CHILDREN` and `PLATFORM_IRQ_HW_NUM`.
  - Conditional behavior:
    - Zephyr/i.MX/AMD mux APIs (`mux_interrupt_*`) under `__ZEPHYR__` + `CONFIG_IMX || CONFIG_AMD`.
    - `irq_local_disable/enable` differ for `CONFIG_LIBRARY` (no-op stubs) vs normal builds (global IRQ disable/restore).
    - `arch_irq_lock()` compatibility macro for non-Zephyr.
- **Dependencies**:
  - Platform/arch headers: `<platform/drivers/interrupt.h>`, `<arch/drivers/interrupt.h>`.
  - SOF runtime structures: `<rtos/sof.h>`, `<sof/lib/cpu.h>`, `<sof/list.h>`, `<rtos/spinlock.h>`.
  - Tracing and base types: `<sof/trace/trace.h>`, `<user/trace.h>`, `<stdbool.h>`, `<stdint.h>`.
- **Integration role**:
  - Central contract between ISR clients, platform IRQ backend, and optional cascaded controllers.
  - Bridges architecture-level interrupt primitives to SOF-wide IRQ lifecycle and per-core enable accounting.
- **Risks/edge cases**:
  - Concurrency correctness depends on disciplined `k_spinlock` use around shared counters/lists.
  - Per-core `enable_count` and `cpu_mask` can drift if register/enable/disable paths are imbalanced.
  - `CONFIG_LIBRARY` no-op local IRQ macros can hide ordering/race bugs in testbench builds.
  - Cascaded/direct IRQ split via macros requires correct platform constants; misconfiguration can route IRQs incorrectly.
- **Study notes**:
  - Trace implementation of `interrupt_enable/disable` to confirm reference-count semantics and parent-child propagation.
  - Inspect how `last_irq` is allocated in cascade registration for collision/limit handling.
  - Verify Zephyr mux path parity with non-Zephyr behavior (especially unregister and mask/unmask semantics).

---

### `sources/multimedia/sof/xtos/include/rtos/string_macro.h`

- **Purpose**: Defines generic preprocessor helpers for stringification and token concatenation with proper macro expansion staging.
- **Important symbols/config**:
  - `Z_STRINGIFY(x)` and `STRINGIFY(s)` (two-step stringification).
  - `_DO_CONCAT(x, y)` and `_CONCAT(x, y)` (two-step token pasting).
- **Dependencies**: Preprocessor only; no includes.
- **Integration role**: Utility macros likely reused in config naming, symbol generation, compile-time diagnostics, and attribute/section naming patterns.
- **Risks/edge cases**:
  - Leading underscore macro names (`_CONCAT`) are internally common but can conflict stylistically with reserved-identifier guidance if reused in external/public contexts.
  - Token pasting can produce invalid tokens if inputs are not sanitized.
- **Study notes**:
  - Look for callers using these macros to generate IRQ/table symbols or config-driven identifiers.
  - Confirm whether there are duplicate stringify/concat utilities elsewhere to reduce macro sprawl.

