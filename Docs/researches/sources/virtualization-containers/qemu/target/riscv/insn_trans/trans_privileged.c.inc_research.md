# Research: sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_privileged.c.inc

Source group: `group-036757-75ca68ccac59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_privileged.c.inc`
- **Purpose:** Translates privileged/system instructions (`ecall`, `ebreak`, returns from traps, `wfi`, `sfence.vma`) into TCG/helper calls.
- **Key symbols/config:** `REQUIRE_SMRNMI`, `CONFIG_USER_ONLY`, `has_ext(ctx, RVS)`, `ctx->cfg_ptr->{ext_smrnmi, ext_smctr, ext_ssctr}`.
- **Notable behavior:** `trans_ebreak` detects semihosting via the exact 3-instruction signature and same-page check; otherwise raises breakpoint and stores `badaddr`.
- **Dependencies:** Exception generators, `decode_save_opc`, `translator_io_start`, `gen_helper_*ret/*wfi/*tlb_flush`, `CPURISCVState` fields.
- **Integration role:** Ends TB on control-flow-returning privileged ops (`sret/mret/mnret`) to force re-dispatch with updated privilege/CSR state.
- **Risks/study notes:** Semihosting detection is pattern-sensitive; return-path instructions rely heavily on helper correctness and TB termination discipline.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rva.c.inc`
- **Purpose:** Implements RV atomic extension paths (LR/SC and AMOs for 32/64-bit forms).
- **Key symbols/config:** `REQUIRE_A_OR_ZAAMO`, `REQUIRE_A_OR_ZALRSC`, `ctx->cfg_ptr->{ext_zaamo, ext_zalrsc}`, `ctx->ztso`.
- **Notable behavior:** `gen_lr`/`gen_sc` model reservation using `load_res/load_val`; enforce AQ/RL/TSO barriers and clear reservation after SC.
- **Dependencies:** TCG atomic ops (`cmpxchg`, fetch-op primitives), memory-order barriers, helper `gen_helper_sc_probe_write`.
- **Integration role:** Provides atomic semantics used by generated decoder entries for `lr/sc` and all AMO opcodes.
- **Risks/study notes:** Memory-ordering correctness is subtle (AQ/RL/TSO paths split across success/fail branches); failed SC still probes write permission per spec.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvb.c.inc`
- **Purpose:** Translates bit-manip and bit-crypto subset instructions (Zba/Zbb/Zbc/Zbs/Zbkb/Zbkx).
- **Key symbols/config:** `REQUIRE_ZBA/ZBB/ZBC/ZBS/ZBKB/ZBKX`, plus `REQUIRE_EITHER_EXT(...)`.
- **Notable behavior:** Mix of direct TCG ops (rotates, popcount, bit set/clear/extract) and helpers (`clmul`, `brev8`, `zip/unzip`, `xperm*`); RV64 “w” ops force RV32 element semantics via `ctx->ol`.
- **Dependencies:** Generic generators (`gen_unary`, `gen_arith`, `gen_shift*`) and helper calls for nontrivial ops.
- **Integration role:** ISA-extension gatekeeper + opcode-to-TCG mapping for scalar bitmanip pipeline.
- **Risks/study notes:** Audit extension gating consistency (e.g., `clmul/clmulh/clmulr` conditions differ intentionally); watch RV64 word-op sign/zero extension behavior.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvbf16.c.inc`
- **Purpose:** BF16 scalar/vector conversion and BF16 widening MAC translation.
- **Key symbols/config:** `REQUIRE_ZFBFMIN`, `REQUIRE_ZVFBFMIN`, `REQUIRE_ZVFBFWMA`, `REQUIRE_FPU`.
- **Notable behavior:** Scalar `fcvt` ops set rounding mode then call helpers; vector ops validate RVV shape (`opfv_*check`, `sew==MO_16`), encode `VDATA` flags, dispatch via gvec helpers, then `finalize_rvv_inst`.
- **Dependencies:** RVV validation helpers, `tcg_gen_gvec_*_ptr`, FP rounding-mode helpers, BF16 helper functions.
- **Integration role:** Bridges BF16 extension decode paths into scalar FP and RVV execution backends.
- **Risks/study notes:** Strict dependence on RVV state checks; mixed use of `gen_set_rm` vs `gen_set_rm_chkfrm` is important for FRM legality paths.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvd.c.inc`
- **Purpose:** Double-precision FP load/store/arithmetic/convert/compare translations, including Zdinx compatibility.
- **Key symbols/config:** `REQUIRE_ZDINX_OR_D`, `REQUIRE_EVEN`, `REQUIRE_ZCD_OR_DC`, `ext_zama16b`.
- **Notable behavior:** `fld/fsd` select atomicity mode by XLEN and `zama16b`; compressed aliases delegate to base forms; most ops call FP helpers and mark FS dirty.
- **Dependencies:** FP register accessors (`get_fpr_d`, `dest_fpr`), helper ops (`fadd_d`, `fcvt_*`, etc.), CSR-like FP status handling.
- **Integration role:** Core D-extension execution mapping with careful handling for Zdinx register-pair constraints on RV32.
- **Risks/study notes:** `REQUIRE_EVEN` is critical for RV32+Zdinx correctness; `fmv_x_d/fmv_d_x` are RV64-target guarded and bypass many helper paths.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvf.c.inc`
- **Purpose:** Single-precision FP translation with dual support for classic `F` and `Zfinx`.
- **Key symbols/config:** `REQUIRE_FPU`, `REQUIRE_ZFINX_OR_F`, `REQUIRE_ZCF_OR_FC`, `ctx->mstatus_fs`.
- **Notable behavior:** Loads/stores handle endianness and optional atomic-within-16; arithmetic/comparisons go via helpers; sign-injection ops have separate nanboxing vs zfinx sign-extend paths.
- **Dependencies:** FP helpers (`fadd_s`, `fcvt_*`, comparisons), nanboxing checks (`gen_nanbox_s`, `gen_check_nanbox_s`), register access utilities.
- **Integration role:** Main scalar FP32 execution layer; also harmonizes behavior for integer-register FP encoding model (`zfinx`).
- **Risks/study notes:** Nanboxing and zfinx behavior divergence is a major correctness surface; FS-disabled path sets virtualization exception metadata.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvh.c.inc`
- **Purpose:** Hypervisor extension guest-memory load/store and hypervisor fence instruction translation.
- **Key symbols/config:** `REQUIRE_EXT(ctx, RVH)`, `CONFIG_USER_ONLY` stubs (`do_hlv/do_hsv -> false`).
- **Notable behavior:** Signed `hlv_*` forms wrap unsigned helpers then sign-extend; store/load wrappers decode opcode and invoke helper with guest VA.
- **Dependencies:** Hypervisor helpers (`gen_helper_hyp_hlv*`, `hsv*`, `hyp_*tlb_flush`), generic GPR accessors.
- **Integration role:** Connects RVH opcodes to two-stage translation aware helper paths.
- **Risks/study notes:** In user-only builds all RVH ops reject; privilege and address-translation correctness lives primarily in helper implementations.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvi.c.inc`
- **Purpose:** Large core of base integer ISA translation, including control flow, memory ops, ALU/shift variants, fences, and CSR operations (RV32/64/128 aware).
- **Key symbols/config:** `ctx->ol`, `get_xl`, `riscv_cpu_allow_16bit_insn`, `ctx->cfg_ptr->{ext_zama16b, ext_zifencei, ext_zihintpause, ext_smctr, ext_ssctr}`, FCFI fields.
- **Notable behavior:** `jalr` handles alignment, link register writeback, optional control-transfer recording, FCFI bookkeeping, and indirect TB dispatch; branch path handles taken/not-taken tracing and misalignment exceptions.
- **Dependencies:** Extensive: generic translation helpers, TCG i128 utilities, CSR helpers (`csrr/csrw/csrrw` incl i128), CPURISCVState fields (`elp`, `sw_check_code`, `retxh`).
- **Integration role:** Central dispatch layer for most non-extension integer instructions and CSR side-effect handling.
- **Risks/study notes:** Very high complexity area; RV128 compare/shift/load/store glue and CSR read/write side-effect rules are key audit targets.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvk.c.inc`
- **Purpose:** Scalar crypto extension translation for AES/SHA/SM3/SM4 subsets (`Zk*`).
- **Key symbols/config:** `REQUIRE_ZKND/ZKNE/ZKNH/ZKSED/ZKSH`, width requirements (`REQUIRE_32BIT/64BIT`), `REQUIRE_EITHER_EXT`.
- **Notable behavior:** AES/SM4 mostly helper-driven; SHA/SM3 partially synthesized with rotate/xor/shift primitives; validates `aes64ks1i` immediate (`<= 0xA`).
- **Dependencies:** Crypto helpers (`gen_helper_aes*`, `sm4*`) plus TCG bitwise/rotate ops.
- **Integration role:** Implements scalar cryptographic ISA semantics in translation layer with per-extension gating.
- **Risks/study notes:** Width-dependent SHA paths (RV32 split-word vs RV64 native) are easy to regress; immediate legality checks are instruction-specific and important.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvm.c.inc`
- **Purpose:** Multiply/divide/remainder translation for `M` and multiply-only `Zmmul`, including RV128 support.
- **Key symbols/config:** `REQUIRE_M_OR_ZMMUL`, `REQUIRE_EXT(ctx, RVM)` for div/rem, `ctx->ol` for `w/d` narrow variants.
- **Notable behavior:** Custom i128 multiply/high multiply routines in TCG; i128 div/rem delegated to helpers with high-half return via `retxh`; div/rem synthesize edge-case handling (div-by-zero, signed overflow) to avoid host traps while matching ISA results.
- **Dependencies:** TCG mul/div/rem ops, i128 helpers (`gen_helper_divs_i128`, etc.), arithmetic wrappers (`gen_arith*`).
- **Integration role:** Arithmetic backend for integer multiply/divide opcodes across XLEN modes.
- **Risks/study notes:** Edge-case logic is delicate and performance-sensitive; correctness hinges on exact trap-avoidance rewrites and i128 helper contract.

