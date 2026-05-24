# Research: sources/virtualization-containers/qemu/target/s390x/tcg/misc_helper.c

Source group: `group-036767-082f2d30f6b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/s390x/tcg/misc_helper.c`

- **Purpose**: Implements many s390x TCG runtime helpers that translated code calls for privileged behavior, timing/TOD, interrupts, I/O channel ops, PER events, facility list reporting, and PCI/service instructions.
- **Important symbols/configuration**: `HELPER(exception)`, `HELPER(stpt/stck/sck/sckc/spt/stsi/sigp)`, `HELPER(spx)`, `HELPER(stfle)`, `HELPER(diag)`, `HELPER(tpi)`, `prepare_stfl()`, `update_ckc_timer()`. Heavy `#ifndef CONFIG_USER_ONLY` split between system emulation and user mode.
- **Dependencies**: CPU/core state (`CPUS390XState`, `CPUState`), TCG exception APIs (`tcg_s390_program_interrupt`), TOD class/state (`S390TODState/S390TODClass`), timer APIs, lowcore mapping helpers, SCLP/SIGP/IOINST/PCl service-call backends, FLIC interrupt queue.
- **Integration role**: This is the execution-side bridge for translator-generated `gen_helper_*` calls. It mutates architectural state (PSW prefix, clocks, CC return values, pending interrupts) and delegates complex machine interactions to subsystem handlers.
- **Risks**: Locking correctness around BQL regions is critical; wrong interrupt reinjection paths (`tpi`) or TLB flush behavior (`spx`) can cause subtle guest failures; TOD/timer conversion and sentinel values (`-1ULL`) are easy to mishandle; many paths inject program checks and must preserve restart semantics.
- **Study notes**: Track helper pairs with `translate.c` op emitters; follow `CONFIG_USER_ONLY` differences first; trace `stfl/stfle` facility publication and `stsi` emulation data shaping (EBCDIC conversion, VM naming, CPU counts).

## `sources/virtualization-containers/qemu/target/s390x/tcg/s390-tod.h`

- **Purpose**: Defines TOD epoch constant and inline conversions between nanoseconds and s390 TOD format.
- **Important symbols/configuration**: `TOD_UNIX_EPOCH`, `time2tod(uint64_t ns)`, `tod2time(uint64_t t)`.
- **Dependencies**: Pure arithmetic header used by timing helpers; no runtime state.
- **Integration role**: Shared conversion utility used in clock/timer helpers (`stck`, `stpt`, `spt`, clock comparator scheduling).
- **Risks**: Precision/overflow boundaries matter; bit-splitting logic in `time2tod` avoids high-bit overflow but must remain consistent with inverse conversion.
- **Study notes**: Verify conversion assumptions against PoP clock unit definition and all call sites that compare TOD values against virtual-clock nanoseconds.

## `sources/virtualization-containers/qemu/target/s390x/tcg/tcg_s390x.h`

- **Purpose**: Declares s390x-specific TCG-side runtime entry points used across translator/helpers.
- **Important symbols/configuration**: `tcg_s390_tod_updated`, `tcg_s390_program_interrupt`, `tcg_s390_data_exception`, `tcg_s390_vector_exception`, plus system-only debug/watchpoint hooks.
- **Dependencies**: `target/s390x/cpu.h`, `hw/core/cpu.h`; implementation is elsewhere (`misc_helper.c` and other tcg files).
- **Integration role**: Contract header between translation/emulation code and architecture-specific exception/timing machinery.
- **Risks**: Exception APIs are `G_NORETURN`; misuse in callers can corrupt control flow assumptions in generated TB logic.
- **Study notes**: Map each declaration to call sites in `translate.c` and helper files to understand when exceptions are emitted inline vs via helper.

## `sources/virtualization-containers/qemu/target/s390x/tcg/translate.c`

- **Purpose**: Main s390x TCG translator: decodes guest instructions, enforces privilege/facility/spec checks, emits TCG IR, manages TB control flow, and tracks deferred condition-code state.
- **Important symbols/configuration**: `DisasContext`, `DisasFields`, `DisasInsn`, `DisasOps`; decode tables from `insn-format.h.inc`/`insn-data.h.inc`; CC pipeline (`cc_op/cc_src/cc_dst/cc_vr`, `gen_op_calc_cc`, `disas_jcc`); memory mode selection via TB flags and `get_mem_index`; PER hooks (`per_branch/per_ifetch/per_check_exception`); translator ops (`s390x_tr_ops`).
- **Dependencies**: TCG core ops (`tcg-op-*`), helper prototypes/info includes, CPU/TB translator framework, many helper calls generated as `gen_helper_*`; system-only paths gated by `CONFIG_USER_ONLY`.
- **Integration role**: Central compile step from s390x opcodes to executable TBs; coordinates with helper implementations for complex/privileged operations and with runtime state restore (`s390x_restore_state_to_opc`).
- **Risks**: High complexity and table-driven dispatch make spec bugs easy (field extraction, opcode mapping, facility gating); deferred CC model can desync if `set_cc_static/update_cc_op` paths are missed; EXECUTE (`ex_value`) and branch/PER interactions are subtle; mixed atomic/non-atomic fallbacks depend on feature bits and can affect correctness under parallel execution.
- **Study notes**: Best reading path is decode pipeline (`extract_insn` -> `lookup_opc` -> in/prep/op/wout/cout), then CC machinery, then branch/TB exit logic. Keep a cross-reference of op emitters to runtime helpers in `misc_helper.c` for privileged and timing instructions.

