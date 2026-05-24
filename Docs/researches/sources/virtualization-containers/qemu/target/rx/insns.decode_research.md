# Research: sources/virtualization-containers/qemu/target/rx/insns.decode

Source group: `group-036762-ca105b5360fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/rx/Kconfig`
- **Purpose:** Declares the RX target config symbol.
- **Important symbols/configuration:** `config RX` as a plain `bool` (no defaults/deps shown here).
- **Dependencies:** Consumed by QEMU’s build/config system.
- **Integration role:** Feature gate enabling RX target sources elsewhere.
- **Risks:** Minimal file; real constraints likely live outside this snippet.
- **Study notes:** Trace where `CONFIG_RX` is referenced in top-level target selection.

### `sources/virtualization-containers/qemu/target/rx/cpu-param.h`
- **Purpose:** Defines RX architectural memory/address-space constants.
- **Important symbols/configuration:** `TARGET_PAGE_BITS=12` (4 KiB page), `TARGET_VIRT_ADDR_SPACE_BITS=32`.
- **Dependencies:** Used by target-page/MMU/TLB infrastructure.
- **Integration role:** Sets global assumptions for translation, page masking, address width.
- **Risks:** Hard-coded 32-bit VA and 4 KiB page; incorrect for RX variants with different assumptions.
- **Study notes:** Cross-check with `TARGET_PAGE_MASK` use in `cpu.c` TLB fill.

### `sources/virtualization-containers/qemu/target/rx/cpu-qom.h`
- **Purpose:** QOM type declarations for RX CPUs.
- **Important symbols/configuration:** `TYPE_RX_CPU`, `TYPE_RX62N_CPU`, `RX_CPU_TYPE_NAME(model)`, `OBJECT_DECLARE_CPU_TYPE`.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Connects model names (`rx62n`) to runtime class/object creation.
- **Risks:** Naming macro contract must match `cpu.c` registration and `-cpu` lookup behavior.
- **Study notes:** Follow `rx_cpu_class_by_name()` in `cpu.c` for model resolution path.

### `sources/virtualization-containers/qemu/target/rx/cpu.c`
- **Purpose:** RX CPU class implementation, reset/realize flow, IRQ wiring, TCG CPU ops.
- **Important symbols/configuration:** `rx_tcg_ops`, `rx_sysemu_ops`, `rx_cpu_reset_hold`, `rx_cpu_set_irq`, `rx_cpu_tlb_fill`, type registration for `rx-cpu` and `rx62n-rx-cpu`.
- **Dependencies:** CPU exec core, TCG, softfloat setup, loader/ROM, interrupt framework, disassembler glue.
- **Integration role:** Central runtime bridge between QOM CPU object and execution/translation/disassembly/migration hooks.
- **Risks:** MMU is effectively identity-mapped (`mmu_index=0`, linear `tlb_fill` RWX); MTTCG disabled; reset PC depends on ROM vector at `0xfffffffc`; TODO comments indicate known floating-point behavior mismatches.
- **Study notes:** Pair with `helper.c` interrupt path and `translate.c` TB flag usage for full execution model.

### `sources/virtualization-containers/qemu/target/rx/cpu.h`
- **Purpose:** RX architectural state and target interface declarations.
- **Important symbols/configuration:** `CPURXState`, PSW/FPSW bitfields (`REG32/FIELD`), IRQ constants (`CPU_INTERRUPT_FIR`, `RX_CPU_IRQ/FIR`), `rx_cpu_pack_psw`.
- **Dependencies:** QEMU registerfield macros, CPU common/interrupt headers, float status types.
- **Integration role:** Shared contract for translator, helpers, gdbstub, and CPU core.
- **Risks:** Status flags are split/encoded non-trivially (`psw_z` inverted semantics, sign bits stored expanded), easy source of subtle logic bugs.
- **Study notes:** Track `rx_cpu_pack_psw`/`rx_cpu_unpack_psw` as canonical mapping for PSW state.

### `sources/virtualization-containers/qemu/target/rx/disas.c`
- **Purpose:** RX disassembler printer using decodetree-generated decode logic.
- **Important symbols/configuration:** `DisasContext`, `decode_load_bytes/li/bdsp_s`, many `trans_*` pretty-printers, `print_insn_rx`.
- **Dependencies:** binutils disassembler interface (`disassemble_info`), generated `decode-insns.c.inc`, CPU control-register naming (`rx_crname`).
- **Integration role:** Human-readable instruction output for monitor/debug/disassembly paths.
- **Risks:** Printer and translator can drift; visible formatting typos/oddities exist (e.g., `trans_ROLC` prints `rorc`, `trans_FCMP_ir` prints `fadd`, `trans_MOVU_ar` mnemonic text uses `mov`), which can mislead debugging.
- **Study notes:** Treat disassembly text as diagnostic, not ground truth for execution semantics.

### `sources/virtualization-containers/qemu/target/rx/gdbstub.c`
- **Purpose:** GDB register read/write mapping for RX target.
- **Important symbols/configuration:** `rx_cpu_gdb_read_register`, `rx_cpu_gdb_write_register`, special handling for banked SP (`USP/ISP` via `R0` and `PSW.U`).
- **Dependencies:** generic gdbstub helpers, `rx_cpu_pack_psw`/`rx_cpu_unpack_psw`.
- **Integration role:** Enables debugger register inspection/modification consistent with RX mode/banked stack semantics.
- **Risks:** Register 25 is stubbed (`read` returns 0 bytes, `write` returns 8), implying incomplete/placeholder register layout handling.
- **Study notes:** Validate against `rx-core.xml` declared in `cpu.c` for exact remote protocol register order.

### `sources/virtualization-containers/qemu/target/rx/helper.c`
- **Purpose:** Core runtime helpers for PSW unpacking, interrupt dispatch/ack, and debug physical address mapping.
- **Important symbols/configuration:** `rx_cpu_unpack_psw`, `rx_cpu_do_interrupt`, `rx_cpu_exec_interrupt`, vector selection via fixed table and `INTB`.
- **Dependencies:** IRQ APIs, load/store data helpers, plugin callbacks, CPU logging.
- **Integration role:** Handles asynchronous control-flow transitions not directly modeled in per-instruction TCG.
- **Risks:** Prioritization and gating logic are architecture-critical; any PSW field handling mismatch affects privilege/interrupt behavior globally.
- **Study notes:** Fast interrupt (FIR) path bypasses stack push and uses `BPC/BPSW`; normal interrupt path pushes `PSW/PC` to `ISP`.

### `sources/virtualization-containers/qemu/target/rx/helper.h`
- **Purpose:** Declares TCG-callable helper ABI for RX translator.
- **Important symbols/configuration:** exception helpers, FP helpers, PSW/FPSW helpers, div/divu, string/accumulator ops.
- **Dependencies:** `exec/helper-proto.h` generation flow.
- **Integration role:** Contract between `translate.c` generated calls (`gen_helper_*`) and `op_helper.c` implementations.
- **Risks:** Signature drift between this header and implementation will break translation/runtime.
- **Study notes:** Use this as quick inventory of instructions delegated to C helpers vs inlined TCG ops.

### `sources/virtualization-containers/qemu/target/rx/insns.decode`
- **Purpose:** Decodetree specification of RX instruction encodings and argument extraction.
- **Important symbols/configuration:** argument templates (`&rr`, `&rri`, etc.), field extractors (`%b*_...`), decode patterns for each mnemonic family.
- **Dependencies:** `decodetree.process(...)` in Meson generates `decode-insns.c.inc` consumed by translator/disassembler.
- **Integration role:** Single source of truth for instruction bit patterns feeding both execution translation and disassembly dispatch.
- **Risks:** Pattern overlap/ordering mistakes can silently misdecode opcodes; comments indicate special constraints (e.g., some ops only with specific `mi`).
- **Study notes:** When instruction behavior looks wrong, verify decode class/arguments here before checking semantic code.

### `sources/virtualization-containers/qemu/target/rx/meson.build`
- **Purpose:** Build wiring for RX target sources and generated decode file.
- **Important symbols/configuration:** `decodetree.process('insns.decode', '--varinsnwidth', '32')`, `rx_ss`, `rx_common_system_ss`, `target_arch += {'rx': ...}`.
- **Dependencies:** Meson source-set framework, decodetree generator.
- **Integration role:** Ensures RX target compiles with translator, helpers, CPU core, disassembler; gdbstub linked for system mode.
- **Risks:** Missing source entry or wrong generation args breaks target build or decode availability.
- **Study notes:** `gdbstub.c` is separated into common-system source set, matching no user-mode support.

### `sources/virtualization-containers/qemu/target/rx/op_helper.c`
- **Purpose:** Implements helper routines invoked from translated RX code (exceptions, FP, string ops, arithmetic edge cases).
- **Important symbols/configuration:** `_set_psw`, `helper_set_fpsw`, `update_fpsw`, `helper_*` FP ops, string ops (`scmpu/smov*/s*`), accumulator ops (`rmpa/racw/satr`), exception raisers.
- **Dependencies:** softfloat, CPU load/store helpers, TCG exception exit APIs.
- **Integration role:** Handles complex/side-effect-heavy semantics that are awkward to inline in TCG IR.
- **Risks:** Several high-risk correctness points visible: strict-aliasing style float bit reinterpretation (`*(uint32_t *)&ret`), `helper_swhile/suntil` flag semantics need ISA verification, and `helper_rmpa` loop as shown does not decrement `regs[3]` (potential non-terminating loop if not handled elsewhere).
- **Study notes:** Reconcile helper flag updates with PSW conventions in `cpu.h`; helper behavior is crucial for guest-ABI-visible correctness.

### `sources/virtualization-containers/qemu/target/rx/translate.c`
- **Purpose:** Main RX TCG translator: decode, per-instruction lowering, TB control-flow handling, and register binding.
- **Important symbols/configuration:** `DisasContext`, global `cpu_*` TCG vars, `rx_tr_ops`, many `trans_*` instruction handlers, privilege checks, branch/TB chaining (`gen_goto_tb`), helper callouts.
- **Dependencies:** translator core, decodetree-generated decoder, helper ABI (`helper.h`), TCG ops.
- **Integration role:** Core execution engine for RX guest code; maps opcodes to IR and updates architectural state.
- **Risks:** Large semantic surface with many instruction-specific corner cases; privileged-mode gating and PSW updates are fragile; code review target for potential operand mixups in complex paths (notably `trans_MOV_mm`’s register/address usage appears internally inconsistent with its comment/disassembler form).
- **Study notes:** Best study flow: `insns.decode` pattern -> corresponding `trans_*` -> helper (if called) -> state fields in `cpu.h`; then validate TB stop behavior (`DISAS_*`) for control-flow instructions.

