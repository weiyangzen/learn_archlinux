# Research: sources/security/openssl/crypto/poly1305/asm/poly1305-armv9-sve2.pl

Source group: `group-026903-f1aaa6e97d2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-armv4.pl`
- **Purpose:** Perl generator for ARM Poly1305 assembly with scalar (`poly1305_init`, `poly1305_blocks`, `poly1305_emit`) plus optional NEON paths.
- **Important symbols/config:** `OPENSSL_armcap_P`, `ARMV7_NEON`, `is_base2_26` at `ctx+36`, per-call function table fill in `poly1305_init`; supports `__thumb2__`, `__ARM_MAX_ARCH__`, `__ARMEB__`.
- **Dependencies:** `arm-xlate.pl` translator; `arch/arm_arch.h`; external `OPENSSL_armcap_P`.
- **Integration role:** Initializes key/hash state, chooses scalar vs NEON function pointers at runtime, processes blocks, emits final tag.
- **Risks:** High complexity from dual scalar/NEON implementations, many ABI/endianness branches, and hand-managed carry/reduction logic; v4/v5 return-compatibility rewrites are easy to break.
- **Study notes:** Track context layout offsets carefully; final Perl rewrite pass (`ret`/`bx lr`, `q#lo/#hi`) is part of correctness, not just formatting.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-armv8.pl`
- **Purpose:** AArch64 Poly1305 generator with scalar, NEON, and SVE2-dispatch integration.
- **Important symbols/config:** `poly1305_init` dispatches via `OPENSSL_armcap_P` flags (`ARMV7_NEON`, `ARMV9_SVE2_POLY1305`); helper routines `poly1305_mult`, `poly1305_splat`; `is_base2_26` state at `ctx+24`.
- **Dependencies:** `arm-xlate.pl`; `arch/arm_arch.h`; external `poly1305_blocks_sve2` symbol.
- **Integration role:** Default ARM64 backend; dynamically selects fastest blocks/emit routine while keeping one shared context format.
- **Risks:** Multiple radix transitions (2^64 ↔ 2^26), long-tail handling, and mixed scalar/vector paths make regression-prone boundary logic.
- **Study notes:** Read control flow in order: init dispatch → scalar/NEON thresholding → base conversion and power-table setup.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-armv9-sve2.pl`
- **Purpose:** SVE2 VLA Poly1305 implementation generator for ARMv9, ported/merged from existing NEON and cryptogams VLA ideas.
- **Important symbols/config:** Exported `poly1305_blocks_sve2`; helpers `poly1305_sw_2_26`, `poly1305_sqr_2_44`, `poly1305_lazy_reduce_sve2`; vector-length-dependent thresholding (`cntd`, `3*vl*16`), power cache metadata at `ctx+28`.
- **Dependencies:** `arm-xlate.pl`; `arch/arm_arch.h`; custom in-file SVE instruction encoder (`.inst` emission).
- **Integration role:** Optional high-end blocks path selected by armcap from ARMv8 init code.
- **Risks:** Custom instruction encoding layer is a major maintenance risk; subtle predicate/element-size bugs can silently corrupt tags.
- **Study notes:** Treat this as two systems: Poly1305 math path and assembler-encoding framework; validate both when modifying.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-c64xplus.pl`
- **Purpose:** TI C64x+ DSP Poly1305 generator, focused on integer pipeline scheduling and predictable interrupt behavior.
- **Important symbols/config:** Entry points `_poly1305_init`, `_poly1305_blocks`, `_poly1305_emit`; TI EABI name aliasing and endian swap macros (`SWAP2`, `SWAP4`).
- **Dependencies:** TI assembler conventions (`.asmfunc`, register aliases, ABI save/restore patterns).
- **Integration role:** Architecture-specific backend for DSP targets; same logical API as other Poly1305 asm files.
- **Risks:** Very architecture-specific scheduling and register usage; small edits can break latency assumptions or ABI compliance.
- **Study notes:** The loop body is tightly software-pipelined; read alongside comments mapping temporary registers to Poly1305 terms.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-ia64.S`
- **Purpose:** Hand-written IA-64 Poly1305 implementation (not a Perl generator).
- **Important symbols/config:** `poly1305_init#`, `poly1305_blocks#`, `poly1305_emit#`; HP-UX ABI macro variants (`ADDP`, `RUM`, `SUM`); mixed integer/floating assist (`xmpy.*`).
- **Dependencies:** IA-64 assembler semantics, predicate registers, rotating loop constructs.
- **Integration role:** Legacy Itanium backend with same init/blocks/emit contract.
- **Risks:** Predicate-heavy alignment handling and unusual instruction mix are hard to audit; platform is niche, so test coverage is likely sparse.
- **Study notes:** Focus on radix and carry flow first, then decode IA-64 scheduling bundles.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-mips.pl`
- **Purpose:** MIPS64 Poly1305 generator with support for multiple ABIs (`n32`, `64`, `nubi*`).
- **Important symbols/config:** Hard fail for non-64-bit (`die "MIPS64 only"`); per-flavour register/ABI handling; endianness conversions and R2/R6 fast paths.
- **Dependencies:** `arch/mips_arch.h`; MIPS ISA feature checks (`_MIPS_ARCH_MIPS64R2/R6`).
- **Integration role:** Supplies init/blocks/emit for MIPS64 targets while abstracting ABI differences in one source.
- **Risks:** ABI-conditional prologue/epilogue and manual byte-swap fallbacks are easy regression points.
- **Study notes:** Verify behaviour under each flavour separately; generated code shape differs materially by ABI.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-ppc.pl`
- **Purpose:** PowerPC Poly1305 generator covering 32-bit, 64-bit, and ISA 2.07/VSX accelerated path.
- **Important symbols/config:** Scalar base-2^64 and base-2^32 cores plus `.poly1305_blocks_vsx`; endian-gated source markers (`be?`/`le?`) rewritten by Perl.
- **Dependencies:** `ppc-xlate.pl`; flavour-driven ABI macros (`stdu/stwu`, `ld/lwz`).
- **Integration role:** Main PPC backend; supports runtime/compile-time capability layering with shared context layout.
- **Risks:** File combines many architectures and radixes; context layout and offset assumptions are dense and easy to desynchronize.
- **Study notes:** Split reading into scalar path, VSX init/scheduling, and emit logic; avoid cross-editing without offset map checks.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-ppcfp.pl`
- **Purpose:** PPC floating-point Poly1305 backend using biased-number technique and controlled FP environment.
- **Important symbols/config:** `.poly1305_init_fpu`, `.poly1305_blocks_fpu`, `.poly1305_emit_fpu`; constant tables for powers-of-two biasing; explicit `%fsr`/FP state handling.
- **Dependencies:** `ppc-xlate.pl`; strict FP mode assumptions (truncate/no exceptions setup).
- **Integration role:** Alternative PPC implementation tuned for FPU-heavy systems.
- **Risks:** Sensitive to FP control state and exact constants; any rounding-mode/state leak can break correctness.
- **Study notes:** Treat bias/de-bias transitions as critical invariants; verify save/restore of FP state on all exits.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-s390x.pl`
- **Purpose:** s390x Poly1305 generator with scalar and vector (`vx`) paths.
- **Important symbols/config:** Uses `perlasm::s390x`; runtime capability probe via `OPENSSL_s390xcap_P` to set function pointers; `poly1305_blocks_vx` long-input threshold and base-2^26 vector math.
- **Dependencies:** `perlasm::s390x` macro layer; `arch/s390x_arch.h`; ABI split (`$z`, 31-bit vs 64-bit style).
- **Integration role:** Full backend including dynamic path selection and shared init/emit contract.
- **Risks:** Dense macro-generated assembly and ABI forks make debugging generated output harder than handwritten asm.
- **Study notes:** Inspect generated assembly when changing Perl macros; logical flow is clearer post-expansion.

### `sources/security/openssl/crypto/poly1305/asm/poly1305-sparcv9.pl`
- **Purpose:** SPARCv9 Poly1305 generator with scalar, VIS3, and FMA implementations.
- **Important symbols/config:** Runtime selection from `OPENSSL_sparcv9cap_P`; scalar `poly1305_blocks`, VIS3 `poly1305_blocks_vis3`, FMA (`poly1305_*_fma`) biased-FP path; helper opcode encoders `unvis3`/`unfma`.
- **Dependencies:** `arch/sparc_arch.h`; SPARC ASI little-endian loads (`ldxa ... 0x88`).
- **Integration role:** Multi-path SPARC backend that writes function table pointers at init based on CPU features.
- **Risks:** Mixing integer and FP engines plus explicit instruction encoding increases maintenance burden and testing matrix size.
- **Study notes:** Confirm capability dispatch correctness first; then validate each backend independently (scalar/VIS3/FMA).

