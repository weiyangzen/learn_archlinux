# Research: sources/security/openssl/crypto/md5/asm/md5-loongarch64.pl

Source group: `group-026886-e9a19f12886d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/md5/asm/md5-586.pl`

- **Purpose**: Perl code generator for 32-bit x86 MD5 block transform, emitting `ossl_md5_block_asm_data_order`.
- **Important symbols/configuration**:
  - `$normal=0` selects multi-block variant (`MD5_CTX *c, ULONG *X, int blocks`) behavior; comments note alternative single-block form.
  - Register mapping: `A/B/C/D -> eax/ebx/ecx/edx`, temporaries `edi/ebp`, input pointer `esi`.
  - Round helpers: `R0`, `R1`, `R2`, `R3`; `@xo` defines MD5 message schedule indices by round.
  - `md5_block()` emits full 64-step transform with MD5 constants and rotation counts.
- **Dependencies**:
  - Requires `x86asm.pl` from local/perlasm include paths.
  - Uses assembler DSL ops (`mov`, `lea`, `rotl`, `DWP`, `wparam`, labels).
- **Integration role**:
  - Produces one architecture-specific backend implementation consumed by OpenSSL MD5 dispatch/build for x86 32-bit.
- **Risks/maintenance concerns**:
  - Hand-scheduled instruction dependencies (`pos`/pipeline-sensitive temp reuse) are fragile.
  - Dual behavior via `$normal` complicates safe edits.
  - Cryptographic code is correctness-critical; one register/order bug breaks digest outputs.
- **Study notes**:
  - Trace `R0..R3` against MD5 F/G/H/I definitions first, then validate `@xo` against RFC index schedules.
  - Focus on transition points (`R0->R1`, `R2` odd/even path, final `R3` state/writeback loop control).

## `sources/security/openssl/crypto/md5/asm/md5-aarch64.pl`

- **Purpose**: Generates AArch64 assembly for `ossl_md5_block_asm_data_order`, heavily unrolled for throughput.
- **Important symbols/configuration**:
  - Uses `arm-xlate.pl` translator pipeline; optional `$flavour` controls emitted syntax.
  - Emits explicit prologue saving `x19-x28`, processes `w10..w13` as MD5 state words.
  - Full 64 MD5 steps inline with immediate loads (`movz/movk`), rotates via `ror` on 32-bit regs.
  - `__AARCH64EB__` blocks reverse input words for big-endian targets.
- **Dependencies**:
  - `arch/arm_arch.h` and `arm-xlate.pl`.
- **Integration role**:
  - Primary optimized MD5 compression path on AArch64 builds.
- **Risks/maintenance concerns**:
  - Very large monolithic unrolled sequence is hard to audit for off-by-one/message-index errors.
  - Manual constant/materialization duplication invites transcription mistakes.
  - Register pressure and reuse make local edits high-risk.
- **Study notes**:
  - Validate by mapping each step tuple `(func, k, s, T[i])` to canonical MD5 sequence.
  - Check loop tail (`subs w2,#1; b.ne`) and state accumulation/store correctness.

## `sources/security/openssl/crypto/md5/asm/md5-loongarch64.pl`

- **Purpose**: Perl generator for optimized LoongArch64 MD5 block transform.
- **Important symbols/configuration**:
  - Helper emitters: `round1_step`, `round2_step`, `round3_step`, `round4_step`.
  - Handles LoongArch immediate loading constraints (`lu12i.w` + `ori`) and sign-extension edge cases via `$T_i_h` fixup.
  - Uses `$a4..$a7` as A/B/C/D working state, `$t*` temporaries for staged next-step data.
  - Full transform emitted by explicit round helper calls in MD5 order.
- **Dependencies**:
  - Pure Perl emitter; no external perlasm module shown in this file.
- **Integration role**:
  - Supplies LoongArch64-specific MD5 compression backend (`ossl_md5_block_asm_data_order`).
- **Risks/maintenance concerns**:
  - Immediate-splitting/sign logic is architecture-subtle and easy to break.
  - Round helpers intentionally carry forward “next step” values; reordering can silently corrupt state.
- **Study notes**:
  - Re-derive one step per round from comments to verify helper semantics.
  - Pay special attention to round transition state prep (`pos == 1` branches).

## `sources/security/openssl/crypto/md5/asm/md5-riscv64-zbb.pl`

- **Purpose**: Generates RV64 MD5 assembly with optional Zbb bit-manip acceleration.
- **Important symbols/configuration**:
  - `$use_zbb` from `$flavour =~ /zbb/i`; function symbol suffix becomes `_zbb` or `_riscv64`.
  - Round generators `ROUND0..ROUND3` emit MD5 F/G/H/I bodies, constant add, rotate, and accumulate.
  - Uses `riscv` Perl module helpers for portable fallbacks: `roriw`/`orn` vs emulated `*_rv64i`.
  - Loads 8x64-bit chunks (`ld`) and extracts high 32-bit halves for odd-word MD5 message words.
- **Dependencies**:
  - `riscv` Perl helper module from local/perlasm include paths.
- **Integration role**:
  - Provides architecture+ISA-extension-specific MD5 symbol variants for runtime/build-time selection.
- **Risks/maintenance concerns**:
  - Dual-path instruction emission (Zbb vs RV64I fallback) must stay behavior-identical.
  - 64-bit load + 32-bit extraction scheme is sensitive to endianness/word-lane assumptions.
- **Study notes**:
  - Compare emitted `_zbb` and `_riscv64` outputs for semantic parity.
  - Verify odd/even `is_odd` handling aligns with MD5 message word indices.

## `sources/security/openssl/crypto/md5/asm/md5-sparcv9.pl`

- **Purpose**: SPARCv9 MD5 generator with both hardware-accelerated (SPARC T4 MD5 instruction) and software fallback paths.
- **Important symbols/configuration**:
  - Runtime capability check via `OPENSSL_sparcv9cap_P` and `CFR_MD5` flag.
  - Hardware path uses FP regs + `.word 0x81b02800` MD5 op; has aligned and unaligned-input subpaths.
  - Software path sets little-endian ASI (`0x88`), aligns input manually, executes unrolled rounds via `R0..R3`.
  - Helper encoders `unvis`/`unalignaddr` emit raw VIS opcodes for portability without compiler VIS flags.
- **Dependencies**:
  - Includes `arch/sparc_arch.h`; expects platform macros/feature bits.
- **Integration role**:
  - High-performance SPARC backend with dynamic dispatch between silicon MD5 and software implementation.
- **Risks/maintenance concerns**:
  - Mixed ASI handling, VIS opcode encoding, and dual execution paths increase complexity.
  - Platform-specific assumptions (endianness/ASI availability/cap bits) are easy integration failure points.
- **Study notes**:
  - Study hardware-path context load/store and alignment flow first, then software-loop round macros.
  - Confirm ASI save/restore correctness and loop termination in both paths.

## `sources/security/openssl/crypto/md5/asm/md5-x86_64.pl`

- **Purpose**: Generates optimized AMD64 MD5 assembly function `ossl_md5_block_asm_data_order` (plus Win64 SEH metadata/handler when needed).
- **Important symbols/configuration**:
  - Round emitters `round1_step..round4_step` model F/G/H/I with staged temporaries `%r10d/%r11d/%r12d`.
  - Translator selection via `x86_64-xlate.pl`; `$flavour` and output extension detect Win64 (`$win64`).
  - Full unrolled 64-step transform; loop iterates per 64-byte block, accumulates old state, writes back.
  - Win64 path emits `se_handler`, `.pdata`, `.xdata` unwind records.
- **Dependencies**:
  - `x86_64-xlate.pl` from local/perlasm.
- **Integration role**:
  - Core x86_64 MD5 compression backend used across Unix/Windows toolchains.
- **Risks/maintenance concerns**:
  - Tight register choreography and partial-register (`*d`) arithmetic are performance- and correctness-sensitive.
  - Win64 unwind/SEH data must match prologue/epilogue exactly or exception unwinding breaks.
- **Study notes**:
  - Validate each round helper against canonical MD5 equations and message index order.
  - If modifying prologue/stack/register saves, re-check SEH metadata and handler assumptions.

