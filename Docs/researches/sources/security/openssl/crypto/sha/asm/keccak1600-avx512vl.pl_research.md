# Research: sources/security/openssl/crypto/sha/asm/keccak1600-avx512vl.pl

Source group: `group-026918-3df2dab7540e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/sha/asm/keccak1600-armv4.pl`
- Purpose: Perl generator for ARMv4/Thumb-2/NEON Keccak-1600 assembly, including `KeccakF1600`, `SHA3_absorb`, `SHA3_squeeze`, plus NEON variants.
- Important symbols/configuration: `iotas32`/`iotas64`, stack layouts for `A/D/T`, `Round` codegen helper, `__thumb2__` split paths, `__ARM_MAX_ARCH__>=7` NEON block, and post-processing rewrites (`ldr.l/.h`, `ret` to `bx lr`, ARMv4 compatibility encoding).
- Dependencies: `arm-xlate.pl`, `arch/arm_arch.h`, assembler support for ARM and optionally NEON.
- Integration role: Primary ARM SHA-3 backend; absorbs/squeezes and permutation core used by OpenSSL SHA3/SHAKE codepaths.
- Risks: Very high register/stack complexity; dual codepaths (Thumb/non-Thumb, NEON/non-NEON) increase regression surface; endian/bit-interleave handling is easy to break.
- Study notes: Compare non-NEON `KECCAK_2X` scheduling and merged rotates against `sha/keccak1600.c`; separately trace NEON `KeccakF1600_neon` for lane mapping.

## `sources/security/openssl/crypto/sha/asm/keccak1600-armv8.pl`
- Purpose: Generator for AArch64 Keccak-1600 with scalar path and ARMv8.2 SHA3 crypto-extension path.
- Important symbols/configuration: `KeccakF1600_int`, `KeccakF1600`, `SHA3_absorb`, `SHA3_squeeze`, plus `KeccakF1600_ce/cext` and `*_cext` absorb/squeeze; `iotas` table; `@rhotates`; manual opcode emission for `eor3/rax1/bcax/xar`.
- Dependencies: `arm-xlate.pl`, `arch/arm_arch.h`, AArch64 assembler, optional SHA3 extension support.
- Integration role: AArch64 SHA-3 backend, with fast-path when crypto extension instructions are available.
- Risks: Feature gating must match runtime CPU capabilities; handcrafted instruction encoding path is brittle; endianness branches (`__AARCH64EB__`) must stay correct.
- Study notes: Scalar path mirrors classic Theta/Rho/Pi/Chi/Iota; extension path is instruction-dense but maps directly to SHA3 primitive ops.

## `sources/security/openssl/crypto/sha/asm/keccak1600-avx2.pl`
- Purpose: x86_64 AVX2 generator using a “magic” lane layout to reduce Pi to in-register shuffles.
- Important symbols/configuration: register layout (`$A00/$A01/...`), `@A_jagged` state-memory mapping, `__KeccakF1600`, `SHA3_absorb`, `SHA3_squeeze`, `rhotates_left/right`, broadcasted `iotas`.
- Dependencies: perlasm x86_64 backend via emitted assembly conventions, AVX2-capable assembler/CPU.
- Integration role: High-performance SHA3 backend on AVX2 systems.
- Risks: Layout is non-intuitive and hard to modify safely; stack transfer area alignment assumptions are strict; architecture note warns Ryzen may underperform.
- Study notes: First understand jagged memory mapping and Pi/Chi shuffle strategy before reading round body.

## `sources/security/openssl/crypto/sha/asm/keccak1600-avx512.pl`
- Purpose: AVX-512F Keccak-1600 generator with alternating layout strategy across even/odd rounds.
- Important symbols/configuration: zmm-based state (`$A00..$A40`), mask regs (`k00001..`), `theta_perm/rhotates/pi0_perm`, `__KeccakF1600`, absorb/squeeze with transfer staging.
- Dependencies: AVX-512F ISA, mask operations (`vpblendmq` etc.), x86_64 assembler support.
- Integration role: Very high-throughput SHA3 backend for AVX-512F-capable hosts.
- Risks: Heavy dependence on specific permutations/masks; correctness tightly coupled to lane-order comments; portability only to AVX-512F environments.
- Study notes: Track “harmonize rounds” block carefully; it is key to alternating layout correctness and performance.

## `sources/security/openssl/crypto/sha/asm/keccak1600-avx512vl.pl`
- Purpose: AVX512VL (256-bit) adaptation of the AVX2 design using newer AVX-512VL instructions.
- Important symbols/configuration: same AVX2-style jagged layout, plus vector rotate indices (`$R20...$R11`), `vpternlogq` substitutions, `__KeccakF1600` and absorb/squeeze wrappers.
- Dependencies: AVX512VL support and compatible assembler.
- Integration role: Midpoint backend between AVX2 and full AVX-512F, improving throughput on AVX512VL CPUs.
- Risks: Similar complexity to AVX2 with additional instruction-set assumptions; correctness depends on many blend/permute constants.
- Study notes: Compare side-by-side with AVX2 to see which logical steps were replaced by `vpternlogq`/`vprolvq`.

## `sources/security/openssl/crypto/sha/asm/keccak1600-c64x.pl`
- Purpose: TI C64x DSP Keccak-1600 generator, ABI/endian-neutral, with split 64-bit lanes across A/B register files.
- Important symbols/configuration: `ROL64` helper macro, custom stack frame diagrams, `_KeccakF1600_int/_KeccakF1600/_SHA3_absorb/_SHA3_squeeze`, TI EABI symbol aliasing, `iotas` in `.const`.
- Dependencies: TI assembler semantics (`.asmfunc`, parallel issue syntax), C64x ISA, ABI mode checks.
- Integration role: Specialized DSP backend for SHA3 absorb/squeeze and permutation.
- Risks: Very architecture-specific scheduling and dual-file register assumptions; difficult to validate without target hardware/toolchain.
- Study notes: Start with frame/register conventions and `ROL64` macro expansion; then follow Theta→Rho/Pi→Chi/Iota pipeline.

## `sources/security/openssl/crypto/sha/asm/keccak1600-mmx.pl`
- Purpose: 32-bit x86 MMX backend generator for Keccak-1600 (`KECCAK_2X` style pointer-flip rounds).
- Important symbols/configuration: uses `x86asm.pl` macros, MMX register sets `@C/@T`, `KeccakF1600` + `SHA3_absorb/squeeze`, PIC `iotas`, and `emms` cleanup.
- Dependencies: perlasm `x86asm.pl`, MMX-capable x86 CPU/assembler.
- Integration role: Legacy 32-bit x86 optimized path where MMX is available.
- Risks: Legacy ISA and calling-convention complexity; MMX state handling (`emms`) must stay correct; maintainability is low.
- Study notes: The round alternation via source/destination pointer flipping is central to understanding this file.

## `sources/security/openssl/crypto/sha/asm/keccak1600-ppc64.pl`
- Purpose: Scalar PPC64 Keccak-1600 generator (`KECCAK_1X_ALT`) with endian handling and PPC64 ABI frame management.
- Important symbols/configuration: flavour-derived config (`$SIZE_T`, `$LITTLE_ENDIAN`, load helpers), `KeccakF1600_int`, wrapper `KeccakF1600`, `SHA3_absorb/squeeze`, `PICmeup`, `iotas`.
- Dependencies: `ppc-xlate.pl`, PPC64 assembler, endian-specific dword-load routine for big-endian.
- Integration role: Baseline PPC64 SHA3 backend across PPC64 variants.
- Risks: ABI/flavour branching and endian conversion logic are error-prone; deep manual register mapping increases change risk.
- Study notes: Validate endian path first (`dword_le_load` vs direct load) before performance-oriented instruction flow.

## `sources/security/openssl/crypto/sha/asm/keccak1600-s390x.pl`
- Purpose: s390x generator implementing lane-complemented `KECCAK_2X` with register-held `C/D` and pointer-flip rounds.
- Important symbols/configuration: flavour-dependent word size (`$SIZE_T`, `$g`), `__KeccakF1600`, wrappers `KeccakF1600`, `SHA3_absorb/squeeze`, `iotas`, and final `srlg` syntax fixup pass.
- Dependencies: s390x assembler and calling conventions for 31/32/64-like modes.
- Integration role: Mainframe backend for SHA3 state permutation and streaming absorb/squeeze.
- Risks: Post-generation textual rewrites can hide subtle bugs; lane-complement toggling must match wrapper transforms exactly.
- Study notes: Read wrapper pre/post complement operations first, then the core round math.

## `sources/security/openssl/crypto/sha/asm/keccak1600-x86_64.pl`
- Purpose: Scalar x86_64 Keccak-1600 generator (`KECCAK_2X` lane-complemented, pointer-flip rounds), plus absorb/squeeze exports.
- Important symbols/configuration: perlasm translation via `x86_64-xlate.pl`, win64 detection, core `__KeccakF1600`, wrappers that complement selected lanes, `iotas` table, extensive CFI/unwind metadata.
- Dependencies: x86_64 assembler/perlasm backend; ABI differences handled in generated code.
- Integration role: Baseline high-performance x86_64 SHA3 backend and fallback for non-AVX specialized paths.
- Risks: Complex register choreography with many live temporaries; complement-on-entry/exit invariants must remain paired; unwind correctness matters for platform tooling.
- Study notes: Map the lane-complement scheme to `keccak1600.c` first; then follow one full round’s Theta→Chi to verify equivalence.

## `sources/security/openssl/crypto/sha/asm/keccak1600p8-ppc.pl`
- Purpose: PowerISA 2.07 SIMD Keccak-1600 generator (Altivec/VSX-style vectorized `KECCAK_1X_ALT`).
- Important symbols/configuration: vector register layout docs (`v0..v31` roles), `KeccakF1600_int`, wrappers for `KeccakF1600`, `SHA3_absorb`, `SHA3_squeeze`, flavour-dependent 32/64-bit ABI settings, endian-conditional byte-permute handling.
- Dependencies: `ppc-xlate.pl`, PowerISA 2.07 vector instructions, ABI-specific prologue/epilogue and `vrsave` management.
- Integration role: PPC optimized SHA3 backend for POWER8-class vector capability.
- Risks: Bitness + endian neutrality increases branching complexity; volatile vector-save protocol must stay ABI-correct; performance may regress on newer CPUs with faster scalar issue.
- Study notes: Verify vector lane layout assumptions against load/store order, then inspect Theta and Chi vector composition patterns.

