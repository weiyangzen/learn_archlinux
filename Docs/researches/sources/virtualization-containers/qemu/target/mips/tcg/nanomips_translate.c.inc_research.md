# Research: sources/virtualization-containers/qemu/target/mips/tcg/nanomips_translate.c.inc

Source group: `group-036739-12630dec6a9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/nanomips_translate.c.inc`
- **Purpose:** Core nanoMIPS decoder/translator for TCG, covering 16/32/48-bit encodings, pools/subpools, branch forms, CP0/CP1 ops, DSP ops, and memory/addressing forms.
- **Important symbols/config:** Large `NM_*` enum hierarchy defines opcode space; `decode_isa_nanomips()` and `decode_nanomips_32_48_opc()` are top-level decode paths; helpers like `gen_compute_branch_nm`, `gen_compute_compact_branch_nm`, `gen_compute_imm_branch`, `gen_llwp`, `gen_scwp`, `gen_save`, `gen_restore`.
- **Dependencies:** Uses translator utilities from `translate.h` (`gen_ld/st`, `gen_*arith/logic`, CP checks, branch flags), TCG ops, and runtime helper calls (`gen_helper_*`) for DSP/MT/CP0/CP1.
- **Integration role:** Implements most nanoMIPS ISA lowering into TCG IR and sets control-flow metadata (`ctx->hflags`, `ctx->btarget`, `ctx->base.is_jmp`) consumed by the main translation loop.
- **Risks:** Dense switch trees and pool nesting are error-prone; branch-delay vs compact-branch handling is subtle; LL/SCWP atomic semantics, EVA mode, and endianness splitting/combining paths are correctness hot spots.
- **Study notes:** Trace one instruction family end-to-end (decode bits -> `gen_*` call -> helper/runtime effect). Pay special attention to gating checks (`check_nms`, `check_dsp*`, `check_cp0_enabled`, `check_eva`, `check_xnp`) since they define legality and exception behavior.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/octeon.decode`
- **Purpose:** Decodetree spec for Octeon extension instructions.
- **Important symbols/config:** Pattern groups (`@r3`, `@bitfield`, `@lx`, etc.), argument packs (`&cmpi`, `&la`, `&laa`), and opcode declarations (`BBIT`, `BADDU`, `DMUL`, `QMAC`, `LA*`, `ZCB`, `L*X`).
- **Dependencies:** Input to decodetree code generation; produces `decode-octeon.c.inc`.
- **Integration role:** Defines bitfield extraction and typed argument structs consumed by `octeon_translate.c`.
- **Risks:** Pattern overlap/bit mistakes can silently misdecode; semantic variants are often encoded by tiny field differences (`lane`, `dw`, bitfield position/length).
- **Study notes:** Keep this side-by-side with `octeon_translate.c`; verify each pattern has a matching `trans_*` handler.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/octeon_translate.c`
- **Purpose:** TCG translation of Octeon-specific instructions.
- **Important symbols/config:** `trans_BBIT`, arithmetic/bitfield ops (`trans_BADDU`, `trans_DMUL`, `trans_EXTS`, `trans_CINS`, `trans_POP`), atomic families (`trans_saa`, `do_atomic_la/laa` with `LA*`), cache-line zero (`trans_ZCB`), multiplier lane state (`oct_mpl`, `oct_p`) and vector-multiply flows (`VMULU`, `V3MULU`, `QMAC`, `QMACS`).
- **Dependencies:** Auto-decoder include `decode-octeon.c.inc`, TCG ops, common translator helpers (`gen_load_gpr`, `gen_base_offset_addr`, `gen_lx`, branch flags).
- **Integration role:** Extends generic MIPS translation with Octeon semantics and specialized stateful arithmetic pipelines.
- **Risks:** Stateful multiplier lanes and partial-product registers can desynchronize if instruction ordering assumptions are wrong; atomic memops rely on correct width/endian/alignment flags; `ZCB` is modeled behavior (line zeroing) that may diverge from hardware microdetails.
- **Study notes:** Validate state transitions across sequences (`MTM/MTP` -> `VMULU/V3MULU`), not just single instructions.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/op_helper.c`
- **Purpose:** Runtime helper implementations used by translated MIPS code.
- **Important symbols/config:** Bit ops (`helper_bitswap`, `helper_dbitswap`, `helper_rotx`), CRC helpers (`helper_crc32`, `helper_crc32c`), MT helpers (`helper_yield`, stub `helper_fork`), RDHWR accessors with `check_hwrena`, system exception paths (`mips_cpu_do_unaligned_access`, transaction-failure handling).
- **Dependencies:** `cpu.h`/CPU state fields, exception infrastructure (`do_raise_exception*`), zlib `crc32`, QEMU `crc32c`.
- **Integration role:** Executes semantics that are too complex/privileged for pure inline TCG IR.
- **Risks:** Helper correctness directly affects architectural behavior; partial/stubbed behavior (`fork`, incomplete scheduling logic) means intentionally limited emulation fidelity in some MT paths.
- **Study notes:** Map each helper caller from translation code; verify sign/zero extension contracts at helper boundaries.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/rel6.decode`
- **Purpose:** Decodetree spec for MIPS Release 6 core additions/removals.
- **Important symbols/config:** `LSA`, `DLSA`, `CRC32` patterns; extensive `REMOVED` opcode entries to force RI behavior for deprecated instructions.
- **Dependencies:** Generates `decode-rel6.c.inc`.
- **Integration role:** Centralizes R6 decode policy, including explicit de-support of legacy opcodes.
- **Risks:** Incorrect `REMOVED` coverage can allow forbidden instructions or reject legal ones.
- **Study notes:** Cross-check `CRC32` field decode (`c`, `sz`) with translator-side legality checks.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/rel6_translate.c`
- **Purpose:** Translator handlers for R6 decodetree output.
- **Important symbols/config:** `trans_REMOVED` -> `gen_reserved_instruction`; `trans_LSA`/`trans_DLSA`; `trans_CRC32` feature and mode gating (`ctx->crcp`, 64-bit checks, `a->c < 2`).
- **Dependencies:** `decode-rel6.c.inc`, shared generators `gen_lsa`, `gen_dlsa`, `gen_crc32`.
- **Integration role:** Thin validation layer mapping R6 decode nodes to shared codegen helpers.
- **Risks:** Small file but high-impact gating logic; wrong condition means architectural noncompliance.
- **Study notes:** Good entry point for understanding decodetree-driven translators due to compactness.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/system_helper.h.inc`
- **Purpose:** Declarations (`DEF_HELPER_*`) for system/privileged MIPS TCG helpers.
- **Important symbols/config:** CP0 read/write helpers, MT helpers, R6 MT (`dvp/evp`), TLB ops, DI/EI/ERET helpers, cache helpers, 64-bit conditional helpers.
- **Dependencies:** Included into helper-gen pipeline to produce callable `gen_helper_*` stubs.
- **Integration role:** Contract layer between translation code and C helper implementations.
- **Risks:** Prototype drift (type/order mismatch) can cause subtle runtime breakage.
- **Study notes:** When adding/changing helper semantics, update this list first and keep it synchronized with implementation files.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/tcg-internal.h`
- **Purpose:** Internal TCG-side interfaces for MIPS target.
- **Important symbols/config:** Translation entry points, exception raisers, MMU/TLB hooks, interrupt hooks, semihosting, compile-time system/user splits.
- **Dependencies:** CPU core headers, memory attributes, translation block machinery.
- **Integration role:** Bridge between generic QEMU execution core and MIPS TCG backend.
- **Risks:** Function signatures here are cross-module ABI; careless changes ripple widely.
- **Study notes:** Use as map for control flow outside per-instruction translation (exceptions, TB sync, MMU faults).

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/trace-events`
- **Purpose:** Tracepoint definitions for MIPS TCG translation diagnostics.
- **Important symbols/config:** `mips_translate_c0`, `mips_translate_tr`.
- **Dependencies:** QEMU trace code generation.
- **Integration role:** Optional observability hooks for CP0/TR translation paths.
- **Risks:** Limited coverage; if debugging decode issues, additional tracepoints may be needed.
- **Study notes:** Pair with call sites in translator sources and build with tracing enabled.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/trace.h`
- **Purpose:** Local include wrapper for generated trace header.
- **Important symbols/config:** Includes `trace/trace-target_mips_tcg.h`.
- **Dependencies:** QEMU trace generation outputs.
- **Integration role:** Single include point used by MIPS TCG files needing trace macros.
- **Risks:** Minimal; mostly build-system coupling.
- **Study notes:** No logic here; inspect generated header for available trace APIs.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/translate.h`
- **Purpose:** Central translator interface/state for MIPS TCG.
- **Important symbols/config:** `DisasContext` (feature flags, CP0 config mirrors, hflags, branch target, memop mask), opcode constants/enums, helper macros (`TRANS`, `MIPS_INVAL`, `LOG_DISAS`), major `gen_*` function declarations and extern TCG globals (`cpu_gpr`, `cpu_HI/LO`, `bcond`, Octeon regs).
- **Dependencies:** CPU model headers, TCG APIs, helper-gen, translator base.
- **Integration role:** Shared contract used by all MIPS translate units and decode handlers.
- **Risks:** Any semantic change to context fields/hflags handling can break multiple ISA extensions.
- **Study notes:** Learn this file first before touching extension translators; it defines most translator idioms.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/translate_addr_const.c`
- **Purpose:** Shared implementations for address-computation ops `LSA`/`DLSA`.
- **Important symbols/config:** `gen_lsa` (32-bit sign-extended result), `gen_dlsa` (64-bit variant with `check_mips_64`).
- **Dependencies:** Translator helpers (`gen_load_gpr`, `check_mips_64`) and TCG arithmetic ops.
- **Integration role:** Reused by R6 and nanoMIPS decode paths to avoid duplicate code.
- **Risks:** Width/sign-extension behavior differences are intentional; misuse can produce wrong arithmetic on mixed-width targets.
- **Study notes:** Compare call sites to ensure `sa` already adjusted to architectural definition.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/tx79.decode`
- **Purpose:** Decodetree patterns for Toshiba TX79 (R5900/C790-like) extension set.
- **Important symbols/config:** 128-bit/MMI-related ops (`PSUB*`, `PAND/PXOR/POR/PNOR`, `PC*` compares, pack/extend ops), HI1/LO1 moves, and quadword `LQ/SQ`.
- **Dependencies:** Generates `decode-tx79.c.inc`.
- **Integration role:** Front-end decode definition for TX79 translator.
- **Risks:** Many closely spaced function codes; decode collisions are easy if patterns are edited carelessly.
- **Study notes:** Map each pattern against implemented `trans_*`; some declared ISA categories may still be partially implemented.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/tx79_translate.c`
- **Purpose:** Translation routines for TX79-specific instructions, including 128-bit GPR-high behavior.
- **Important symbols/config:** `decode_ext_tx79` gate (`TARGET_LONG_BITS == 64`), HI1/LO1 moves, parallel arithmetic/logical/compare helpers operating on low/high halves, `LQ/SQ` aligned quadword memory ops, pack/extend/copy/rotate primitives.
- **Dependencies:** `decode-tx79.c.inc`, `translate.h` high-half APIs (`gen_load_gpr_hi`, `gen_store_gpr_hi`), gvec/TCG vector ops.
- **Integration role:** Implements MMIs and 128-bit data-path behavior absent in baseline MIPS translation.
- **Risks:** Correctness depends on consistent low/high-half semantics and alignment masking in `LQ/SQ`; compare ops use per-lane extraction/deposit loops where off-by-width bugs are easy.
- **Study notes:** Validate with lane-wise test vectors and register aliasing cases (`rd==rs/rt`, `rd==0`).

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/txx9_translate.c`
- **Purpose:** Dispatch wrapper for TXx9 extension decode.
- **Important symbols/config:** `decode_ext_txx9` forwarding to `decode_ext_tx79` under `TARGET_MIPS64`.
- **Dependencies:** `decode_ext_tx79` implementation.
- **Integration role:** Top-level extension hook used by generic translator to try TXx9 family decode.
- **Risks:** Minimal logic but architecture gating is critical.
- **Study notes:** If adding non-TX79 TXx9 subsets, this is the expansion point.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/vr54xx.decode`
- **Purpose:** Decodetree spec for NEC VR54xx multiply/accumulate extensions.
- **Important symbols/config:** `MULS/MULSU`, `MACC*`, `MSAC*`, `MULHI*`, `MULSHI*` patterns using `@rs_rt_rd`.
- **Dependencies:** Generates `decode-vr54xx.c.inc`.
- **Integration role:** Declarative decode source for vr54xx translator.
- **Risks:** Function-bit encodings are dense; wrong bit literal flips signed/unsigned variant.
- **Study notes:** Keep synchronized with helper naming in `vr54xx_helper.*`.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/vr54xx_helper.c`
- **Purpose:** Runtime helpers implementing VR54xx multiply-accumulate arithmetic and HI/LO writeback variants.
- **Important symbols/config:** `get_HILO`, `set_HIT0_LO`, `set_HI_LOT0`; helper families (`helper_macc*`, `helper_msac*`, `helper_mul*`) with signed/unsigned and HI-vs-LO return behavior.
- **Dependencies:** `CPUMIPSState` HI/LO state, helper ABI.
- **Integration role:** Provides exact arithmetic side effects used by vr54xx translator wrappers.
- **Risks:** Signedness and return-value conventions are subtle; mistakes affect both destination GPR and accumulator state.
- **Study notes:** Build a truth table per opcode: operation formula, HI/LO update, returned value register target.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/vr54xx_helper.h.inc`
- **Purpose:** Helper prototype declarations for VR54xx operations.
- **Important symbols/config:** `DEF_HELPER_3(...)` entries for all multiply/accumulate helper variants.
- **Dependencies:** Consumed by helper-gen and translator `gen_helper_*` calls.
- **Integration role:** ABI contract between `vr54xx_translate.c` and `vr54xx_helper.c`.
- **Risks:** Prototype mismatch with implementation is catastrophic and hard to debug.
- **Study notes:** Verify one-to-one coverage between decode patterns, translator `TRANS(...)`, and helper declarations.

### FILE: `sources/virtualization-containers/qemu/target/mips/tcg/vr54xx_translate.c`
- **Purpose:** Translator for VR5432 extension instructions.
- **Important symbols/config:** `trans_mult_acc` generic wrapper loading `rs/rt`, invoking helper, storing returned result to `rd`; `TRANS(...)` lines bind each opcode to a specific helper.
- **Dependencies:** `decode-vr54xx.c.inc`, vr54xx helper declarations/generated helper stubs.
- **Integration role:** Thin glue from decodetree decode to helper-based execution semantics.
- **Risks:** Relies entirely on helper correctness; little inline validation means decode or helper ABI errors propagate directly.
- **Study notes:** Good example of “decode + helper dispatch” style translator; compare with heavier inline-TCG files (nanoMIPS/TX79) for design contrast.

