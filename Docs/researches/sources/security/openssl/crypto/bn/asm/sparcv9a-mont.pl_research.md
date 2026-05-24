# Research: sources/security/openssl/crypto/bn/asm/sparcv9a-mont.pl

Source group: `group-026832-ab846ec0aad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/bn/asm/s390x-gf2m.pl`
- **Purpose:** Generates s390x assembly for `bn_GF2m_mul_2x2` (GF(2^m) polynomial multiply helper used by `bn_gf2m.c`).
- **Key symbols/config:** `SIZE_T`/`$g` switch 31/32-bit vs 64-bit ABI syntax; `_mul_1x1` builds a 16-entry nibble table and combines partials; exported `bn_GF2m_mul_2x2`.
- **Dependencies:** Perl codegen only; output depends on s390x ISA instructions (`mlgr`-style family in generated code path) and OpenSSL BN call ABI.
- **Integration role:** Architecture-specific acceleration for ECC/GF2m arithmetic hot paths.
- **Risks:** Dense register choreography and generated offsets are fragile; operand-indexed table loads imply data-dependent memory access patterns.
- **Study notes:** Compare with `sparcv9-gf2m.pl` and `x86*_gf2m.pl` to see the same nibble-table algorithm mapped to different ISAs.

## FILE: `sources/security/openssl/crypto/bn/asm/s390x-mont.pl`
- **Purpose:** Generates s390x Montgomery multiplication (`bn_mul_mont`) assembly.
- **Key symbols/config:** `flavour` toggles 32-bit highgprs compatibility (`_dswap` expansion) vs 64-bit; early size guards (`num` min/max checks) and loop counters are byte-based internally.
- **Dependencies:** OpenSSL BN Montgomery contract (`rp, ap, bp, np, n0, num`); s390x multiply/add-with-carry instructions.
- **Integration role:** Backend used by BN modular multiplication for RSA/DSA/ECDSA on s390x.
- **Risks:** Multiple ABI/word-size modes in one generator increase maintenance risk; hardcoded size limits/constraints can cause silent fallback behavior.
- **Study notes:** Inner/outer loop structure mirrors other `*-mont` implementations; useful baseline before reading T4/VIS3 specialized code.

## FILE: `sources/security/openssl/crypto/bn/asm/s390x.S`
- **Purpose:** Handwritten s390x BN primitives (word add/sub/mul/sqr/div plus Comba 4/8 kernels).
- **Key symbols/config:** Exports `bn_mul_add_words`, `bn_mul_words`, `bn_sqr_words`, `bn_div_words`, `bn_add_words`, `bn_sub_words`, `bn_mul_comba[48]`, `bn_sqr_comba[48]`.
- **Dependencies:** Directly tied to s390x ABI and instruction semantics for carry/borrow propagation.
- **Integration role:** Core low-level arithmetic used broadly by BN operations beyond Montgomery-specific paths.
- **Risks:** Extremely unrolled code is difficult to audit; epilogue consistency should be reviewed carefully in each routine.
- **Study notes:** Good reference for carry-chain idioms on s390x before reading generated `.pl` outputs.

## FILE: `sources/security/openssl/crypto/bn/asm/sparct4-mont.pl`
- **Purpose:** Generates SPARC T4 Montgomery multiply/square code using dedicated T4 instructions and exponentiation helpers.
- **Key symbols/config:** Auto-generates `bn_mul_mont_t4_{8,16,24,32}` and `bn_pwr5_mont_t4_{8,16,24,32}`; uses `.word` encodings for `montmul/montsqr`; includes gather/scatter helpers and VIS3 fallback routines.
- **Dependencies:** `sparcv9_modes.pl`, SPARC arch headers/macros, T4 capability expectations, OpenSSL capability globals.
- **Integration role:** High-performance RSA/DSA engine path for specific SPARC generations; includes fixed-size fast paths and generic fallback.
- **Risks:** Very complex save/restore window logic and sentinel checks; opaque encoded instructions are hard to validate without ISA docs.
- **Study notes:** Separate “single-op”, “multi-op (5 sqr + 1 mul)”, and fallback sections—read in that order.

## FILE: `sources/security/openssl/crypto/bn/asm/sparcv8.S`
- **Purpose:** SPARC v8 (32-bit) assembly replacement for BN core arithmetic.
- **Key symbols/config:** Implements classic primitives and Comba kernels with `umul`/`%y`-based arithmetic and loop unrolling.
- **Dependencies:** SPARC v8 ABI and integer multiplier/divider behavior.
- **Integration role:** Legacy SPARC backend when newer v9/v9+ features are unavailable.
- **Risks:** Heavy dependence on condition codes and `%y` sequencing; easy to break with small reorder changes.
- **Study notes:** Compare against `sparcv8plus.S` to see how v9 64-bit instructions simplify carry handling.

## FILE: `sources/security/openssl/crypto/bn/asm/sparcv8plus.S`
- **Purpose:** SPARC v8plus/v9-mode BN arithmetic tuned for UltraSPARC-era CPUs.
- **Key symbols/config:** Uses `mulx` and 64-bit intermediates while storing 32-bit words; compile-mode-dependent `FRAME_SIZE`; detailed historical/ABI notes in comments.
- **Dependencies:** Compiler/assembler mode assumptions (`__SUNPRO_C`, `__GNUC__`, `__arch64__`), SPARC v9 instruction availability.
- **Integration role:** Faster drop-in backend versus generic C / pure v8 paths on compatible systems.
- **Risks:** Relies on subtle ABI/context-switch assumptions noted in comments; portability across toolchains is sensitive.
- **Study notes:** Comments document rationale and performance tradeoffs; valuable for understanding why multiple SPARC variants coexist.

## FILE: `sources/security/openssl/crypto/bn/asm/sparcv9-gf2m.pl`
- **Purpose:** Generates SPARCv9 GF(2^m) `bn_GF2m_mul_2x2` with VIS3 fast path plus software fallback.
- **Key symbols/config:** Runtime capability check (`OPENSSL_sparcv9cap_P & SPARCV9_VIS3`); VIS3 path uses encoded `xmulx/xmulxhi`; software path uses nibble-table composition.
- **Dependencies:** SPARC arch headers/capability bits; OpenSSL global CPU capability state.
- **Integration role:** ECC/GF2m acceleration with runtime dispatch to best available path.
- **Risks:** Dual-path correctness parity is critical; encoded instructions reduce readability/debuggability.
- **Study notes:** Fallback algorithm is structurally similar to s390/x86 GF2m generators.

## FILE: `sources/security/openssl/crypto/bn/asm/sparcv9-mont.pl`
- **Purpose:** Pure integer (IALU-only) SPARCv9 Montgomery multiplication generator (`bn_mul_mont_int`), including dedicated squaring path.
- **Key symbols/config:** Uses modulo-scheduled loops; branches to `.Lbn_sqr_mont` when `ap==bp`; extensive register-role mapping in Perl variables.
- **Dependencies:** SPARCv9 integer multiply/addcarry behavior; OpenSSL BN Montgomery interface.
- **Integration role:** Non-VIS fallback/performance path, especially relevant where FPU-heavy mont code is undesirable.
- **Risks:** High algorithmic complexity and manual carry staging; two large codepaths (mul vs sqr) must stay behaviorally aligned.
- **Study notes:** Good file to study “same math, different scheduling” compared with `sparcv9a-mont.pl` and `vis3-mont.pl`.

## FILE: `sources/security/openssl/crypto/bn/asm/sparcv9a-mont.pl`
- **Purpose:** UltraSPARC/VIS-based Montgomery multiplication generator (`bn_mul_mont_fpu`) using FPU-assisted partial-product flow.
- **Key symbols/config:** Requires even `num >= 4`; uses ASI-based 16-bit FP loads (`ASI_FL16_P`), heavy FP register tiling, and runtime-independent VIS assumptions for this routine.
- **Dependencies:** `arch/sparc_arch.h`, VIS-capable hardware semantics, assembler acceptance of VIS ops (with explicit encoding workaround for `fzeros`).
- **Integration role:** High-performance specialized mont path for compatible SPARC chips.
- **Risks:** Very architecture-specific and hard to maintain; mixed integer/FPU state handling (`%asi`) is error-prone.
- **Study notes:** Comments explain why this path existed historically and where it loses/wins relative to pure integer alternatives.

## FILE: `sources/security/openssl/crypto/bn/asm/via-mont.pl`
- **Purpose:** x86 wrapper around VIA PadLock `rep montmul` hardware instruction (`bn_mul_mont_padlock`).
- **Key symbols/config:** Enforces hardware constraints (`num % 4 == 0`, `8 <= num <= 1024` words), allocates/aligned padded vectors, prepares VIA-defined control block layout.
- **Dependencies:** `x86asm.pl` perlasm framework, PadLock instruction availability, OpenSSL BN Montgomery signature.
- **Integration role:** Optional hardware-offload backend for supported VIA CPUs.
- **Risks:** Hardware/vendor-specific behavior and constraints; stack/frame layout is tightly coupled to instruction contract.
- **Study notes:** Useful example of “wrapper + marshaling” rather than pure arithmetic implementation.

## FILE: `sources/security/openssl/crypto/bn/asm/vis3-mont.pl`
- **Purpose:** SPARCv9 VIS3 Montgomery multiplication implementation (`bn_mul_mont_vis3`) for T3+ CPUs.
- **Key symbols/config:** Uses VIS3-era ops (`umulxhi`, `addxc`, `addxccc`) and a post-pass encoder (`unvis3`) that emits `.word` when assembler flags lack VIS3 awareness.
- **Dependencies:** SPARC arch headers/macros, VIS3-capable runtime selection by higher layers.
- **Integration role:** Mid-generation optimized path between pure v9 integer code and T4 dedicated-instruction paths.
- **Risks:** Encoded-op fallback can hide assembler/ISA mismatches; converted temporary buffers (`anp`) add complexity.
- **Study notes:** Read `unvis3` helper to understand portability strategy for build systems.

## FILE: `sources/security/openssl/crypto/bn/asm/x86-gf2m.pl`
- **Purpose:** Generates x86 GF(2^m) `bn_GF2m_mul_2x2` with three runtime paths: integer, MMX, and optional PCLMULQDQ.
- **Key symbols/config:** Capability gating via `OPENSSL_ia32cap_P`; helper routines `_mul_1x1_ialu` and `_mul_1x1_mmx`; SSE2 define enables PCLMUL path.
- **Dependencies:** `x86asm.pl`, CPU feature bits, MMX/SSE state management (`emms`).
- **Integration role:** Field-multiply hotspot acceleration for 32-bit x86 ECC workloads.
- **Risks:** Multiple ISA paths increase test matrix; MMX state interactions can be fragile if call boundaries change.
- **Study notes:** Nice side-by-side view of the same polynomial multiply mapped to scalar, MMX, and CLMUL techniques.

## FILE: `sources/security/openssl/crypto/bn/asm/x86-mont.pl`
- **Purpose:** Generates x86 Montgomery multiplication (`bn_mul_mont`) with SSE2 and integer code paths, including a dedicated squaring branch.
- **Key symbols/config:** Runtime SSE2 check (when compiled with capability support); large stack layout with explicit page-walk probing; separate labels for mul/madd/sqr flows.
- **Dependencies:** `x86asm.pl`, OpenSSL IA32 capability globals, x86 carry-flag arithmetic semantics.
- **Integration role:** Main 32-bit x86 mont backend, with fallback behavior for non-SSE2 scenarios.
- **Risks:** Very complex control flow and manual stack management; subtle alias/branch assumptions (`ap==bp` path) require careful regression coverage.
- **Study notes:** `common_tail` reduction/copy logic mirrors other mont files and is a good cross-arch comparison anchor.

## FILE: `sources/security/openssl/crypto/bn/asm/x86_64-gcc.c`
- **Purpose:** GCC inline-asm BN accelerator fallback/implementation for x86_64 when external asm path is not used.
- **Key symbols/config:** Macros `mul_add`, `mul`, `sqr`, Comba helper macros, and exported BN primitives/comba routines in C + inline asm.
- **Dependencies:** GCC inline asm constraints and x86_64 ABI; includes `bn_local.h`; non-GCC path includes `bn_asm.c`.
- **Integration role:** Portable-in-repo bridge between pure C and external perlasm-generated assembly.
- **Risks:** Inline-asm constraint fragility across compilers/versions; maintenance burden due to dual C/asm semantics.
- **Study notes:** Clearer algorithmic reference than raw `.S`; useful for validating logic against assembly generators.

## FILE: `sources/security/openssl/crypto/bn/asm/x86_64-gf2m.pl`
- **Purpose:** Generates x86_64 `bn_GF2m_mul_2x2` with PCLMULQDQ fast path and scalar fallback.
- **Key symbols/config:** Runtime bit test on `OPENSSL_ia32cap_P`; helper `_mul_1x1`; Win64-vs-UNIX ABI handling; Win64 SEH metadata/emission included.
- **Dependencies:** `x86_64-xlate.pl` backend, optional Windows unwind/SEH conventions, CLMUL-capable CPUs.
- **Integration role:** 64-bit x86 GF2m acceleration with robust cross-platform ABI support.
- **Risks:** Dual ABI + exception-unwind plumbing is easy to regress; scalar fallback and CLMUL path must remain bit-identical.
- **Study notes:** Good example of perlasm handling platform ABI divergence without duplicating core arithmetic logic.

