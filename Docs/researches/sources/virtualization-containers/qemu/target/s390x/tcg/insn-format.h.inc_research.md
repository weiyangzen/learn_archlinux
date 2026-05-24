# Research: sources/virtualization-containers/qemu/target/s390x/tcg/insn-format.h.inc

Source group: `group-036766-9d7872a556a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/s390x/tcg/cc_helper.c`
- **Purpose:** Central condition-code (CC) calculator for s390x TCG helpers; maps intermediate `cc_op` encodings to architected CC values (`0..3`), including integer, mask-test, shifts, vector-compare summary, and FP nonzero tests.
- **Important symbols/config:** `do_calc_cc()`, `calc_cc()`, `HELPER(calc_cc)`; many `cc_calc_*` primitives (signed/unsigned compare, overflow-aware add/sub, `ICM`, `TM`, `SLA`, `MULS`, `VC`). `#ifndef CONFIG_USER_ONLY` adds privileged helpers `load_psw` and `sacf`.
- **Dependencies:** `CPUS390XState`, `cc_name()`, `set_cc_nz_f{32,64,128}` from FP helper layer, interrupt helpers (`tcg_s390_program_interrupt`), PSW constants.
- **Integration role:** Used by translated instructions that defer CC materialization (`env->cc_op` pattern). Ensures consistent CC semantics across integer/FP/vector helper paths.
- **Risks:** Heavy switch-based dispatch means new `CC_OP_*` values must be wired correctly or abort; subtle signed-overflow/bit-edge behavior (`INT_MIN`, `SLA`, `TM_64`) is correctness-sensitive.
- **Study notes:** Track how translator emits `cc_op/src/dst/vr`; compare with PoP CC rules for each instruction family.

### `sources/virtualization-containers/qemu/target/s390x/tcg/crypto_helper.c`
- **Purpose:** Implements selected s390 CPACF/MSA subfunctions in TCG: SHA-512 digest (`KIMD/KLMD` subset) and PRNO TRNG buffer filling.
- **Important symbols/config:** SHA-512 core (`sha512_bda`, constants `K[80]`), state/block MMU read-write helpers, `cpacf_sha512()`, `fill_buf_random()`, dispatch `HELPER(msa)`.
- **Dependencies:** MMU load/store helpers (`cpu_ld/st*_mmu`), address wrapping, feature-query (`s390_get_feat_block`, `test_be_bit`), guest RNG (`qemu_guest_getrandom_nofail`), PSW mode bits (24/31/64 handling).
- **Integration role:** Backs `insn-data` MSA opcodes (`KIMD`, `KLMD`, etc.) via a single helper entrypoint with function-code gating.
- **Risks:** TODO notes partial-write failure hazards across page boundaries; partial-block/padding logic for KLMD is complex; unsupported subfunctions assert.
- **Study notes:** Validate exact register update contract (`message_reg`, `len_reg`, return CC `0/3`) against architecture docs.

### `sources/virtualization-containers/qemu/target/s390x/tcg/debug.c`
- **Purpose:** PER/watchpoint bridge for s390 debug semantics in system emulation.
- **Important symbols/config:** `s390_cpu_recompute_watchpoints()`, `s390x_cpu_debug_excp_handler()`, control-register checks (`CR9/10/11`), PSW PER bit.
- **Dependencies:** Generic QEMU breakpoint/watchpoint framework, s390 PER fields (`per_address`, `per_perc_atmid`, ASC bits).
- **Integration role:** Rebuilds memory watchpoints when PER settings change; converts watchpoint hits into PER program-interrupt state.
- **Risks:** Known FIXMEs: cannot precisely model storage-alteration-space control and triggering address-space attribution.
- **Study notes:** Follow call chain from control-register writes and PSW updates to this recomputation logic.

### `sources/virtualization-containers/qemu/target/s390x/tcg/excp_helper.c`
- **Purpose:** Core exception/interrupt injection path for s390 TCG (program, svc, external, I/O, machine-check, restart/stop; user and system variants).
- **Important symbols/config:** `tcg_s390_program_interrupt`, `tcg_s390_data_exception`, `s390_cpu_tlb_fill`, `s390_cpu_do_interrupt`, `s390_cpu_exec_interrupt`, plus lowcore-writing routines (`do_*_interrupt`).
- **Dependencies:** MMU translation (`mmu_translate*`), lowcore mapping, FLIC queues/services, plugin callbacks, PSW/interrupt masks, build split by `CONFIG_USER_ONLY`.
- **Integration role:** Single chokepoint translating helper faults and pending interrupt state into architected lowcore updates + PSW handoff.
- **Risks:** Ordering/advance rules (`ilen`, nullifying vs completing exceptions) are subtle; assertions tie MMU exception metadata to injected codes.
- **Study notes:** Map each `PGM_*` branch to whether PSW advances and which lowcore fields must be updated.

### `sources/virtualization-containers/qemu/target/s390x/tcg/fpu_helper.c`
- **Purpose:** Large softfloat-backed implementation of s390 BFP helpers: arithmetic, conversions, comparisons, rounding-mode control, FPC exception/trap behavior.
- **Important symbols/config:** `handle_exceptions()`, `s390_softfloat_exc_to_ieee()`, `s390_get_bfp_rounding_mode()`, many `HELPER(...)` ops (`aeb/adb/...`, conversions, `dib`, `sfpc/sfas/srnm`), CC helpers for FP (`set_cc_nz_*`, `set_cc_conv_*`).
- **Dependencies:** `fpu/softfloat.h`, `env->fpc`, `env->fpu_status`, program/data exception helpers, feature checks (`S390_FEAT_FLOATING_POINT_EXT`).
- **Integration role:** Backend for FP entries in `insn-data.h.inc`; also exports FP CC helpers used by `cc_helper.c`.
- **Risks:** Trap-vs-complete semantics are tricky (noted FIXME around suppression/completion); DXC handling and inexact/underflow masking are architecture-sensitive.
- **Study notes:** Start from `handle_exceptions` and `m34` decoding (`round_from_m34`, `xxc_from_m34`) to understand most FP instruction side effects.

### `sources/virtualization-containers/qemu/target/s390x/tcg/insn-data.h.inc`
- **Purpose:** Table-driven instruction metadata for translator generation/dispatch: opcode to decode format, facility gating, operand extractors, op/cout helpers, and flags.
- **Important symbols/config:** Macro rows `C/D/E/F(...)`; fields include `FMT`, `FAC`, `I1/I2/P/W/OP/CC`, optional immediate `DATA` and `FLAGS` (e.g., `IF_BFP`, `IF_PRIV`, `IF_VEC`).
- **Dependencies:** Paired with `insn-format.h.inc` and translator/helper symbol naming conventions (`op_*`, `cout_*`, `in*_*`).
- **Integration role:** Declarative contract connecting decode layer to helper implementations in `*_helper.c`; central for facility-based enable/disable behavior.
- **Risks:** Data-driven typos misroute semantics silently (wrong helper, wrong CC function, wrong facility/flag); maintenance burden is high due to file size/density.
- **Study notes:** For any instruction, trace row fields into translate pipeline stages in documented order: `I1 -> I2 -> P -> OP -> W -> CC`.

### `sources/virtualization-containers/qemu/target/s390x/tcg/insn-format.h.inc`
- **Purpose:** Defines bitfield layouts for each s390 instruction format variant used by decoder macros.
- **Important symbols/config:** `F0..F6` declarations with field descriptors (`R`, `I`, `M`, `BD`, `BXD`, `BXDL`, `V*`, etc.) and subtype variants (`RR_a`, `RX_a`, `RIE_*`, `VRR_*`...).
- **Dependencies:** Consumed by decode-generation/macros referenced by `insn-data.h.inc`.
- **Integration role:** Canonical parse schema allowing translator to uniformly extract register/immediate/displacement fields.
- **Risks:** Format misdefinition corrupts decoding across many opcodes; comments note some intentional format compromises/oddities.
- **Study notes:** Keep a mapping of common legacy vs vector formats; this file is the decoder grammar.

### `sources/virtualization-containers/qemu/target/s390x/tcg/int_helper.c`
- **Purpose:** Integer arithmetic/conversion helpers not trivial in TCG IR: divide variants, packed-decimal/binary conversions, population count-by-byte.
- **Important symbols/config:** `HELPER(divs32/divu32/divs64/divu64)`, `cvb/cvbg/cvd/cvdg`, `popcnt`.
- **Dependencies:** program/data exception helpers for divide/data faults; int128 and host-utils division helpers.
- **Integration role:** Called by translated integer/decimal instructions from instruction table.
- **Risks:** Decimal conversion overflow/invalid-digit checks are exception-critical; divide helpers must preserve precise s390 fault conditions.
- **Study notes:** Compare quotient/remainder packing conventions (`deposit64`, `Int128` hi/lo) with architectural register pair semantics.

### `sources/virtualization-containers/qemu/target/s390x/tcg/mem_helper.c`
- **Purpose:** Major implementation file for string/memory/translation/move/compare instructions, access probing, and several privileged memory-management ops.
- **Important symbols/config:** `S390Access` abstraction (`access_prepare*`, `access_memmove`, `access_memset`), many helpers (`mvc/xc/nc/oc`, `mvcl*`, `clcl*`, `tr*/tre`, unicode `cu**`, `ex`, `mvcos`, plus system-only `lctl/stctl`, `idte/ipte`, storage-key ops).
- **Dependencies:** MMU/TLB/probe infrastructure, address wrapping, PSW mode handling, lowcore/interrupt paths, system-only storage-key and board services.
- **Integration role:** Executes complex side-effecting instructions that need page-crossing awareness, interruptibility, and architecture-accurate partial progress.
- **Risks:** High-complexity file with many corner cases (overlap semantics, 24/31/64 mode register writeback rules, partial progress/CC=3 behavior, privileged checks); concurrency-sensitive atomics in `csst`.
- **Study notes:** For each string instruction, first identify progress limit policy (often 0x2000 bytes) and register writeback contract on partial completion.

### `sources/virtualization-containers/qemu/target/s390x/tcg/meson.build`
- **Purpose:** Build wiring for s390x TCG helper sources.
- **Important symbols/config:** `s390x_ss`, `s390x_common_ss`, `s390x_common_system_ss` with `when: 'CONFIG_TCG'`; `debug.c` only in system build set.
- **Dependencies:** Meson target source sets and config toggles (`CONFIG_TCG`).
- **Integration role:** Controls which helper files are compiled for user vs system/common paths.
- **Risks:** Misplacement causes missing symbols in specific build modes; `debug.c` system-only split is intentional.
- **Study notes:** Use this file as quick map of helper ownership and build partitioning.

