# Research: sources/security/openssl/crypto/chacha/asm/chacha-riscv64-v-zbb.pl

Source group: `group-026840-c87e826a4640`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-armv4.pl`

- **Purpose**: Perl asm generator for ARM32 ChaCha20 (`ChaCha20_ctr32`), with scalar ARMv4+ path and optional ARMv7 NEON fast path.
- **Important symbols/config**:
  - Entry points: `ChaCha20_ctr32`, `ChaCha20_neon`.
  - Capability gate: `OPENSSL_armcap_P` / `ARMV7_NEON`.
  - Core generators: `ROUND`, `NEONROUND`, `AUTOLOAD`.
  - Build-time translation: `arm-xlate.pl`; Thumb2/clang conditionals; big-endian conditionals.
- **Dependencies**:
  - `arch/arm_arch.h`.
  - `arm-xlate.pl` perlasm translator.
  - Runtime CPU feature word (`OPENSSL_armcap_P`) for path selection.
- **Integration role**: ARM32 backend used by OpenSSL ChaCha20 dispatch for encryption/decryption stream blocks plus tails.
- **Risks**:
  - Very complex register/stack choreography (especially odd/even round state spilling).
  - Multiple alignment/tail paths (`.Lunaligned`, `.Ltail`, NEON frame harmonization) are fragile.
  - Endianness and Thumb/ARM mode conditionals increase maintenance risk.
- **Study notes**:
  - Read `ROUND` comments first; they explain why certain state words live in memory.
  - Then trace `ChaCha20_ctr32` scalar loop, and separately NEON loop/break-to-scalar transition.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-armv8-sve.pl`

- **Purpose**: AArch64 SVE/SVE2 ChaCha20 generator producing `ChaCha20_ctr32_sve`.
- **Important symbols/config**:
  - Entry point: `ChaCha20_ctr32_sve`.
  - Runtime feature check: `OPENSSL_armcap_P` with `ARMV9_SVE2`.
  - Macro pipeline: `SVE_QR_GROUP`/`SVE2_QR_GROUP`, `SVE_TRANSFORMS`, `SVE*_ACCUM_STATES`.
  - `mixin` mode toggles scalar shadow computation for mixed/tail handling.
  - Includes a custom SVE encoder/emitter section (`sve_unpred`, `sve_pred`, etc.) and optional debug verifier.
- **Dependencies**:
  - `arch/arm_arch.h`.
  - `arm-xlate.pl`.
  - AArch64 SVE-capable toolchain/runtime.
- **Integration role**: High-throughput ARM64 vector backend, selected by upper-layer ARM ChaCha dispatcher.
- **Risks**:
  - VL-dependent control flow (`cntw`, `addvl`, `veclen` branches) is correctness-sensitive.
  - Dual SVE/SVE2 logic + custom encoding paths are hard to audit.
  - Tail and transpose paths differ for `VL==128` vs larger VL.
- **Study notes**:
  - Start from `chacha20_sve()` / `chacha20_sve2()` main loops.
  - Map state lifecycle: load states → 20 rounds → accumulate → transpose/XOR/store.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-armv8.pl`

- **Purpose**: Main ARM64 ChaCha20 backend generator with scalar, NEON (multiple interleaves), and bridge to SVE.
- **Important symbols/config**:
  - Entry points: `ChaCha20_ctr32`, `ChaCha20_ctr32_dflt`, `ChaCha20_neon`, `ChaCha20_512_neon`.
  - Runtime checks: `OPENSSL_armcap_P` for NEON/SVE.
  - Calls external `ChaCha20_ctr32_sve` when available.
  - Core macros: `ROUND`, `NEON_lane_ROUND`, `NEONROUND`.
- **Dependencies**:
  - `arch/arm_arch.h`.
  - `arm-xlate.pl`.
  - External symbol `ChaCha20_ctr32_sve`.
- **Integration role**: Primary ARM64 implementation and dispatcher glue for small/medium/large-buffer paths.
- **Risks**:
  - Many performance-specialized loops (1x, 4+1, 6+2, 512-neon) complicate validation.
  - Counter handling across SVE→dflt fallback is subtle (stack copy to preserve API semantics).
  - Endian conversions duplicated across paths.
- **Study notes**:
  - Follow top-level `ChaCha20_ctr32` dispatch first.
  - Then study `ChaCha20_ctr32_dflt` as reference correctness path before NEON variants.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-c64xplus.pl`

- **Purpose**: TI C64x+ DSP assembly generator for ChaCha20, optimized beyond compiler output.
- **Important symbols/config**:
  - Entry: `_ChaCha20_ctr32` (EABI alias handling).
  - Two major execution modes: 2x interleaved path and 1x path.
  - Heavy software-pipelined scheduling with `BNOP` interrupt-protection comments.
- **Dependencies**:
  - TI assembler syntax/ABI conventions.
  - No perlasm xlate dependency; emits target asm directly.
- **Integration role**: DSP-specific backend for OpenSSL ChaCha20 on C64x+.
- **Risks**:
  - Hand-scheduled VLIW bundles are brittle; tiny edits can break timing/correctness.
  - Extensive big-endian swap logic and byte-tail loop are easy bug sources.
  - Architecture niche means lower CI coverage likelihood.
- **Study notes**:
  - Understand register maps (`@X`, `@Y`, `@DAT`) before reading loops.
  - Compare 2x vs 1x paths to see where counter/key duplication diverges.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-ia64.pl`

- **Purpose**: Itanium (IA-64) ChaCha20 assembly generator using instruction bundles/predication.
- **Important symbols/config**:
  - Entry: `ChaCha20_ctr32#`.
  - Rotations implemented via `extr/dep` sequences inside `ROUND`.
  - Predicate-driven byte-tail processing after full-block path.
  - `ADDP` macro adapts HPUX ILP32/LP64 differences.
- **Dependencies**:
  - IA-64 assembler and ABI conventions.
- **Integration role**: Legacy IA-64 backend in OpenSSL’s ChaCha implementation set.
- **Risks**:
  - Very architecture-specific scheduling and predication assumptions.
  - Obsolete platform risk: reduced real-world testing and toolchain drift.
- **Study notes**:
  - Focus on one `ROUND` expansion to decode rotation idioms.
  - Then inspect predicate mask usage in final XOR/store pass.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-loongarch64.pl`

- **Purpose**: LoongArch64 ChaCha20 generator with scalar, LSX (128-bit), and LASX (256-bit) vector paths.
- **Important symbols/config**:
  - Entry: `ChaCha20_ctr32`.
  - Runtime hwcap gate: `OPENSSL_loongarch_hwcap_P` with `LOONGARCH_HWCAP_LSX/LASX`.
  - Paths: `.LChaCha20_1x`, `.LChaCha20_4x`, `.LChaCha20_8x`.
  - ABI-sensitive FPR save/restore (`fs0..fs7`) due vector/FPR aliasing.
- **Dependencies**:
  - `arch/loongarch_arch.h`.
  - LoongArch toolchain with LSX/LASX support.
- **Integration role**: Modern LoongArch backend with dynamic SIMD scaling.
- **Risks**:
  - Many tail-split branches (64/128/… thresholds) raise edge-case risk.
  - Mixed scalar/vector register state and stack staging are nontrivial.
- **Study notes**:
  - Start from capability dispatch in prologue.
  - Study scalar `ROUND` first, then map equivalent LSX/LASX round macros.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-ppc.pl`

- **Purpose**: PowerPC ChaCha20 generator covering scalar integer, AltiVec (VMX), and VSX 2.07 paths.
- **Important symbols/config**:
  - Flavor controls ABI/word size/endian transforms (`ppc32/ppc64`, `le`).
  - Key functions emitted: `.ChaCha20_ctr32_int`, `.ChaCha20_ctr32_vmx`, `.ChaCha20_ctr32_vsx`.
  - Build translation via `ppc-xlate.pl`.
  - Extensive endian-dependent instruction rewriting at emit time.
- **Dependencies**:
  - `ppc-xlate.pl`.
  - Platform vector support (VMX/VSX).
- **Integration role**: PPC backend family enabling architecture-tuned ChaCha performance tiers.
- **Risks**:
  - Endian-conditional opcode rewrites are hard to reason about.
  - Misalignment handling with permutation masks is subtle.
  - Multiple independent optimized kernels increase regression surface.
- **Study notes**:
  - Read scalar path for baseline semantics.
  - Then examine VMX and VSX differences (mixed scalar+vector vs vector-heavy).

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-riscv64-v-zbb.pl`

- **Purpose**: RISC-V RV64 ChaCha20 generator using Vector (`V`) + `Zbb`, with optional `Zvkb` rotate acceleration.
- **Important symbols/config**:
  - Generated symbol suffix: `_v_zbb` or `_v_zbb_zvkb`.
  - Uses `vsetvli` dynamically for block count and scalar-tail byte ops.
  - Core helpers: `chacha_sub_round`, `chacha_quad_round_group`.
  - Assumes required ISA/features listed in header (including misaligned memory support).
- **Dependencies**:
  - Perl `riscv` helper module.
  - Target ISA extensions: RV64I + V + Zbb (+ optional Zvkb) + Zicclsm.
- **Integration role**: RISC-V high-performance ChaCha backend with VL-scaled parallelism.
- **Risks**:
  - Correctness depends on ISA/environment assumptions (notably misaligned loads/stores).
  - Hybrid vector/scalar block progression and counter updates need careful auditing.
- **Study notes**:
  - Trace one `.Lblock_loop` iteration: vector blocks, then scalar block extraction from stack buffer.
  - Compare Zvkb/non-Zvkb rotate code paths for equivalence.

---

## FILE: `sources/security/openssl/crypto/chacha/asm/chacha-s390x.pl`

- **Purpose**: s390x ChaCha20 generator with scalar path, 4x VX “vertical”, and 6x VX “horizontal” implementations.
- **Important symbols/config**:
  - Entry: `ChaCha20_ctr32`; runtime probes `OPENSSL_s390xcap_P` / STFLE VX capability.
  - Alternate kernels: `ChaCha20_ctr32_4x`, `ChaCha20_ctr32_vx`.
  - Uses perlasm s390x helpers and ABI mode split (`31/32` vs `zSeries`).
- **Dependencies**:
  - `perlasm::s390x`.
  - `arch/s390x_arch.h`.
  - Runtime capability word `OPENSSL_s390xcap_P`.
- **Integration role**: s390x backend with dynamic choice between scalar and two vector strategies based on CPU/length.
- **Risks**:
  - Three algorithm layouts + ABI split substantially increase complexity.
  - Counter/state packing between scalar and VX paths is easy to mis-handle.
- **Study notes**:
  - Begin with top-level dispatch (`ChaCha20_ctr32`).
  - Study 4x vertical first (simpler), then 6x horizontal throughput path and its tail logic.

