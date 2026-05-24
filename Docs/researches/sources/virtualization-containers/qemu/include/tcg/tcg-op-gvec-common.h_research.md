# Research: sources/virtualization-containers/qemu/include/tcg/tcg-op-gvec-common.h

Source group: `group-036464-41b15e964e75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/tcg/debug-assert.h`
- **Purpose:** Defines `tcg_debug_assert(X)` behavior for TCG-internal invariants.
- **Important symbols/config:** Uses `CONFIG_DEBUG_TCG` or `QEMU_STATIC_ANALYSIS` to choose `assert(X)` vs `__builtin_unreachable()` fast-path assumption.
- **Dependencies:** C `assert`; compiler support for `__builtin_unreachable`.
- **Integration role:** Used by inline helpers in other TCG headers (notably `tcg.h`) to keep debug checks cheap in non-debug builds.
- **Risks:** In release mode, violated assumptions become UB via `__builtin_unreachable()`, so misuse can hide real bugs.
- **Study notes:** Track where `tcg_debug_assert` guards type/layout assumptions; these are correctness-critical even if compiled out.

## `sources/virtualization-containers/qemu/include/tcg/debuginfo.h`
- **Purpose:** Public interface for guest-address-to-symbol/line lookup.
- **Important symbols/config:** `struct debuginfo_query`; flags `DEBUGINFO_SYMBOL`, `DEBUGINFO_LINE`; APIs `debuginfo_report_elf`, `debuginfo_lock/query/unlock`.
- **Dependencies:** `qemu/bitops.h`; enabled only with `CONFIG_TCG && CONFIG_LIBDW`.
- **Integration role:** Lets TCG/JIT code reporting enrich profiling/debug output with ELF symbol/line metadata.
- **Risks:** Query results are valid only under lock; stubbed no-op implementation when libdw/TCG unavailable can silently drop metadata.
- **Study notes:** Check callsites for proper lock pairing and fallback behavior when debuginfo is disabled.

## `sources/virtualization-containers/qemu/include/tcg/helper-info.h`
- **Purpose:** Describes helper-call ABI metadata used by TCG helper invocation paths.
- **Important symbols/config:** `TCGCallReturnKind`, `TCGCallArgumentKind`, `TCGCallArgumentLoc`, `struct TCGHelperInfo`, `MAX_CALL_IARGS`.
- **Dependencies:** `tcg/target-reg-bits.h`; optional `ffi.h` when `CONFIG_TCG_INTERPRETER`.
- **Integration role:** Bridges frontend helper signatures to backend/interpreter call marshaling.
- **Risks:** Bitfield packing/slot bookkeeping must match backend ABI expectations; MacOS libffi warning suppression indicates platform fragility.
- **Study notes:** Correlate `typemask/nr_in/nr_out/out_kind` with helper generation macros and interpreter call setup.

## `sources/virtualization-containers/qemu/include/tcg/insn-start-words.h`
- **Purpose:** Single source of truth for `INSN_START_WORDS` (currently `3`).
- **Important symbols/config:** `#define INSN_START_WORDS 3`.
- **Dependencies:** None.
- **Integration role:** Consumed by `insn_start` op emission/validation (`tcg-op-common.h`, `tcg-op.h`, `tcg-opc.h`, `tcg.h`).
- **Risks:** Any mismatch with opcode metadata causes compile-time errors and/or incorrect instruction boundary metadata.
- **Study notes:** Follow uses of `tcg_set_insn_start_param` to understand meaning of the 3 words (`pc`, aux1, aux2).

## `sources/virtualization-containers/qemu/include/tcg/perf.h`
- **Purpose:** API for Linux perf map and jitdump reporting from TCG JIT.
- **Important symbols/config:** `perf_enable_perfmap`, `perf_enable_jitdump`, `perf_report_prologue`, `perf_report_code`, `perf_exit`.
- **Dependencies:** Active only with `CONFIG_TCG && CONFIG_LINUX`; uses `TranslationBlock`.
- **Integration role:** Exports JIT symbol ranges so host profilers can attribute time to guest/TB code.
- **Risks:** Non-Linux or non-TCG builds compile to no-op stubs; callers may assume profiling is active when it is not.
- **Study notes:** Inspect init/teardown paths to verify `perf_exit` ordering and prologue-vs-TB symbol coverage.

## `sources/virtualization-containers/qemu/include/tcg/startup.h`
- **Purpose:** Declares TCG runtime startup/thread-registration/prologue initialization.
- **Important symbols/config:** `tcg_init(tb_size, splitwx, max_threads)`, `tcg_register_thread`, `tcg_prologue_init`.
- **Dependencies:** Runtime TCG core and accelerator init flow.
- **Integration role:** Defines lifecycle hooks between accelerator startup and translation execution.
- **Risks:** Missing `tcg_register_thread` in non-parent threads or late `tcg_prologue_init` (user-mode) can break translation/execution.
- **Study notes:** Map system-mode vs user-mode call order; especially split W^X and guest_base timing.

## `sources/virtualization-containers/qemu/include/tcg/target-reg-bits.h`
- **Purpose:** Defines host TCG register width abstraction.
- **Important symbols/config:** `TCG_TARGET_REG_BITS 64` with comment that only 64-bit hosts are supported.
- **Dependencies:** Included by helper ABI and type/layout logic.
- **Integration role:** Governs argument array sizing and register-width assumptions across TCG.
- **Risks:** Code retaining 32-bit-host assumptions may now be stale/dead.
- **Study notes:** Use as anchor when auditing legacy multi-host-width code paths.

## `sources/virtualization-containers/qemu/include/tcg/tcg-cond.h`
- **Purpose:** Encodes comparison conditions and provides bitwise transforms.
- **Important symbols/config:** `TCGCond` enum layout; helpers like `tcg_invert_cond`, `tcg_swap_cond`, `is_signed_cond`, `tcg_high_cond`.
- **Dependencies:** Relies on deliberate bit encoding (invert/swap/signedness/test).
- **Integration role:** Shared condition algebra for IR generation and optimization.
- **Risks:** Changing enum bit patterns breaks all inline transforms; misuse of signed/unsigned conversion can alter guest semantics.
- **Study notes:** Treat enum values as ABI for helper functions; understand `tst*` conversions for sign-bit tests.

## `sources/virtualization-containers/qemu/include/tcg/tcg-gvec-desc.h`
- **Purpose:** Defines packed descriptor format for generic vector helper operations.
- **Important symbols/config:** `SIMD_MAXSZ_*`, `SIMD_OPRSZ_*`, `SIMD_DATA_*`; APIs `simd_desc`, `simd_maxsz`, `simd_oprsz`, `simd_data`.
- **Dependencies:** `extract32/sextract32` utilities (from common bit helpers).
- **Integration role:** Compactly transports vector width + op-specific immediate data to out-of-line helpers.
- **Risks:** Non-obvious encoding (`oprsz` value `2` means “use maxsz”) can cause decode bugs.
- **Study notes:** Validate descriptors at producer sites (`tcg-op-gvec-common`) and consumer helper decode paths.

## `sources/virtualization-containers/qemu/include/tcg/tcg-ldst.h`
- **Purpose:** Declares MMU-aware load/store helpers invoked by generated TCG code.
- **Important symbols/config:** `helper_ld*_*mmu` and `helper_st*_*mmu` families, including 128-bit (`Int128`) variants.
- **Dependencies:** `CPUArchState`, `MemOpIdx`, `retaddr` exception return plumbing.
- **Integration role:** Core runtime memory access fallback path behind generated `qemu_ld/st` operations.
- **Risks:** Width/sign-extension mismatches or incorrect `MemOpIdx` propagation can break architectural semantics.
- **Study notes:** Pair these prototypes with helper implementations and `tcg_gen_qemu_ld/st_*` emitters.

## `sources/virtualization-containers/qemu/include/tcg/tcg-mo.h`
- **Purpose:** Defines memory-order/barrier flags used in TCG IR.
- **Important symbols/config:** `TCG_MO_*` access-order mask and `TCG_BAR_*` barrier-strength bits in `TCGBar`.
- **Dependencies:** Consumed by `tcg_gen_mb` and backend lowering.
- **Integration role:** Abstract memory ordering semantics from frontend to host-specific barrier codegen.
- **Risks:** Semantics are architecture-inspired (not C11); wrong mapping can under/over-serialize.
- **Study notes:** Cross-check backend implementations of `mb` for each host target.

## `sources/virtualization-containers/qemu/include/tcg/tcg-op-common.h`
- **Purpose:** Massive target-independent TCG IR emission API surface.
- **Important symbols/config:** temp/constant constructors, control-flow ops (`exit_tb/goto_tb`), scalar ops (i32/i64/i128), memory ops, atomics, vectors, pointer-width glue macros.
- **Dependencies:** `tcg/tcg.h`, helper proto/gen headers, `INSN_START_WORDS`.
- **Integration role:** Primary frontend-facing API used by target translators to emit IR.
- **Risks:** Extremely broad surface; API misuse (wrong type/width/memop/cond) can produce silent semantic errors.
- **Study notes:** Learn by category: control flow, integer ALU, memory, atomics, vector; then inspect how `*_chk` variants enforce address-type correctness.

## `sources/virtualization-containers/qemu/include/tcg/tcg-op-gvec-common.h`
- **Purpose:** Generic vector operation expansion framework (inline vs out-of-line helper).
- **Important symbols/config:** helper typedefs (`gen_helper_gvec_*`), strategy structs (`GVecGen2/3/4...`), high-level emitters (`tcg_gen_gvec_*`).
- **Dependencies:** descriptor packing (`tcg-gvec-desc.h` semantics), `TCGOpcode` capability checks.
- **Integration role:** Central abstraction for target-independent SIMD translation over ENV offsets.
- **Risks:** Strict overlap/alignment/size constraints; incorrect `load_dest/write_aofs/scalar_first` flags can corrupt operands.
- **Study notes:** Start from `GVecGen*` structs to understand expansion policy, then map to concrete `tcg_gen_gvec_*` helpers.

## `sources/virtualization-containers/qemu/include/tcg/tcg-op-gvec.h`
- **Purpose:** Target-dependent shim over common gvec API.
- **Important symbols/config:** Includes common header and defines `tcg_gen_gvec_dup_tl` based on `TARGET_LONG_BITS`.
- **Dependencies:** Requires prior QEMU target headers (`TARGET_LONG_BITS` check).
- **Integration role:** Minimal adapter to select target-long-sized duplication helper.
- **Risks:** Include-order mistakes trigger compile errors.
- **Study notes:** Useful as a pattern for thin target-width adapters.

## `sources/virtualization-containers/qemu/include/tcg/tcg-op-mem.h`
- **Purpose:** Target-address-width wrappers for qemu load/store and atomic emitters.
- **Important symbols/config:** `TCGv_va`, `TCG_TYPE_VA`, inline `tcg_gen_qemu_ld/st_*`, macro-generated atomic wrappers via `DEF_ATOMIC2/3`.
- **Dependencies:** `TCG_ADDRESS_BITS` (must be defined), `tcg-op-common.h`.
- **Integration role:** Enforces VA type consistency and forwards to `_chk` primitives with explicit address type.
- **Risks:** Wrong `TCG_ADDRESS_BITS` definition causes type/API mismatch at compile time.
- **Study notes:** Good entry point for understanding how frontend address width is threaded into generic memory ops.

## `sources/virtualization-containers/qemu/include/tcg/tcg-op.h`
- **Purpose:** Target-dependent opcode-generation facade for `target_long` operations.
- **Important symbols/config:** Sets `TCG_ADDRESS_BITS`, includes `tcg-op-mem.h`; defines `TCGv` alias and large `tcg_gen_*_tl` macro map to i32/i64 forms.
- **Dependencies:** `TARGET_LONG_BITS`, `insn-start-words.h`, `exec/target_long.h`.
- **Integration role:** Main translator include for architecture code emitting `*_tl` operations without manually branching on width.
- **Risks:** Macro-heavy indirection can obscure actual called primitive; width-specific corner cases (`bswap`, trunc/ext) need care.
- **Study notes:** For any `*_tl` op, resolve macro to concrete i32/i64 function before debugging behavior.

## `sources/virtualization-containers/qemu/include/tcg/tcg-opc.h`
- **Purpose:** Canonical opcode list + metadata via `DEF(name,oargs,iargs,cargs,flags)` table.
- **Important symbols/config:** Enumerates generic scalar/vector/memory/control ops and includes target-specific extension list (`tcg-target-opc.h.inc`).
- **Dependencies:** `INSN_START_WORDS`, opcode flag definitions in `tcg.h`.
- **Integration role:** Drives opcode enum generation, op definition tables, argument counts, and backend support checks.
- **Risks:** Metadata mismatch (arg counts/flags) can break emit/opt/regalloc logic globally.
- **Study notes:** Treat as ISA schema for TCG IR; compare with `tcg_op_defs` construction and backend opcode handlers.

## `sources/virtualization-containers/qemu/include/tcg/tcg-temp-internal.h`
- **Purpose:** Internal temp lifetime/allocation API, especially EBB-scoped temps.
- **Important symbols/config:** `tcg_temp_free_*`, `tcg_temp_ebb_new_*`, `tcg_temp_ebb_reset_freed`.
- **Dependencies:** `TCGTemp`, `TCGContext`; uses `memset` on `free_temps`.
- **Integration role:** Supports allocator internals and temp reuse policy during TB construction.
- **Risks:** Incorrect free/reset sequencing can cause temp alias/reuse bugs that are hard to diagnose.
- **Study notes:** Pair with temp allocation logic in core TCG source to understand EBB vs TB vs global lifetimes.

## `sources/virtualization-containers/qemu/include/tcg/tcg.h`
- **Purpose:** Primary TCG core header: types, IR objects, context state, APIs, and inline utilities.
- **Important symbols/config:** `TCGOpcode`, `TCGType`, `TCGTemp`, `TCGOp`, `TCGLabel`, `TCGContext`, op flags, TB exit encoding, function prototypes (`tcg_emit_op`, optimize, codegen, TB management).
- **Dependencies:** Broad: memop, plugin, queues, target backend headers, condition/barrier/assert helpers.
- **Integration role:** Structural contract between frontend translators, optimizer/regalloc, and target backend code emitters.
- **Risks:** High coupling and many invariants (temp encoding as offsets, opcode flag semantics, buffer limits, splitwx pointer transforms); mistakes propagate widely.
- **Study notes:** Read in layers: core scalar types, temp/op representation, context lifecycle, emission APIs, TB execution/exit protocol. Focus early on temp encoding helpers and `TB_EXIT_*` semantics.

