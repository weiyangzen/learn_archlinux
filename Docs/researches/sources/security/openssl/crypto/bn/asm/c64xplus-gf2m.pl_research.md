# Research: sources/security/openssl/crypto/bn/asm/c64xplus-gf2m.pl

Source group: `group-026829-f64f9c977519`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bn/asm/alpha-mont.pl`
- **Purpose:** Perl generator for Alpha assembly implementing `bn_mul_mont` (Montgomery multiplication).
- **Important symbols/config:** Register role map at top (`$rp/$ap/$bp/...`), emitted function `bn_mul_mont`, loops `.L1st/.Louter/.Linner`, final subtract/copy `.Lsub/.Lcopy`, early exit when `num < 4`.
- **Dependencies:** Alpha ISA (`mulq/umulh`, calling convention), `<asm/regdef.h>`/`<asm.h>`, OpenSSL BN Montgomery contract.
- **Integration role:** Architecture-specific fast path used by BN modular arithmetic (RSA/DSA/ECC big-number operations).
- **Risks:** Very architecture- and ABI-specific; manual carry/borrow logic is fragile; stack alignment and temporary wipe logic are easy to break during edits.
- **Study notes:** Read as “generate CIOS-style Montgomery reduction + conditional subtraction” with explicit carry propagation and final constant-shape conditional copy.

### `sources/security/openssl/crypto/bn/asm/armv4-gf2m.pl`
- **Purpose:** Generates ARM code for `bn_GF2m_mul_2x2` (GF(2^m) polynomial multiply), with scalar and NEON variants.
- **Important symbols/config:** `mul_1x1_ialu`, `bn_GF2m_mul_2x2`, runtime NEON gate via `OPENSSL_armcap_P` + `ARMV7_NEON`, `arm-xlate.pl` flavour pipeline.
- **Dependencies:** `arch/arm_arch.h`, `arm-xlate.pl`, ARMv4+ integer ISA, ARMv7 NEON for vector path.
- **Integration role:** Low-level primitive used by `bn_gf2m.c` for binary-field ECC math.
- **Risks:** Dual path complexity (scalar/NEON), runtime capability probing correctness, and toolchain compatibility tricks (`bx lr` encoding rewrite for older march).
- **Study notes:** Core algorithm is three-way product combination (`a1*b1`, `a0*b0`, `(a1+a0)*(b1+b0)`), then XOR recomposition.

### `sources/security/openssl/crypto/bn/asm/armv4-mont.pl`
- **Purpose:** Generates ARM Montgomery multiply `bn_mul_mont`, with integer path and NEON `bn_mul8x_mont_neon`.
- **Important symbols/config:** Runtime dispatch: if `num % 8 == 0` and NEON cap set, jump to NEON path; otherwise integer `.Lialu`. Large register alias block and stack argument layout macros.
- **Dependencies:** `arch/arm_arch.h`, `OPENSSL_armcap_P`, `arm-xlate.pl`, ARM/Thumb interoperability handling.
- **Integration role:** Primary ARMv4-era BN modular multiply backend.
- **Risks:** Complex state machine across rewinds of `ap/np/bp`, subtle carry handling, and very large NEON kernel maintenance burden.
- **Study notes:** Two implementations coexist: classic limb-wise Montgomery loop and 8-limb vectorized reduction engine.

### `sources/security/openssl/crypto/bn/asm/armv8-mont.pl`
- **Purpose:** Generates AArch64 Montgomery multiplication/squaring backend with scalar, 4x, 8x, and NEONized paths.
- **Important symbols/config:** `bn_mul_mont` dispatcher, `bn_mul8x_mont_neon`, `__bn_sqr8x_mont`, `__bn_mul4x_mont`; runtime flag `OPENSSL_armv8_rsa_neonized`; PAC-style macros `AARCH64_SIGN_LINK_REGISTER`/`...VALIDATE...`.
- **Dependencies:** `arch/arm_arch.h`, `arm-xlate.pl`, AArch64 ISA + NEON.
- **Integration role:** High-performance BN core for ARMv8 RSA/DSA/ECC modular arithmetic.
- **Risks:** Extremely high complexity and multiple specialized kernels; easy to introduce regressions in carry/top-bit logic or post-subtraction conditional copy.
- **Study notes:** Dispatch strategy is shape-driven (`num` divisibility, sqr vs mul, runtime flag), then each kernel performs Montgomery reduction in different granularity.

### `sources/security/openssl/crypto/bn/asm/bn-586.pl`
- **Purpose:** x86 perlasm generator for basic BN word primitives (`mul_add`, `mul`, `sqr`, `div`, `add`, `sub`, `sub_part`).
- **Important symbols/config:** Optional SSE2 path enabled by `-DOPENSSL_IA32_SSE2`, cpuid gate via `OPENSSL_ia32cap_P` bit test, fallback non-SSE2 loops.
- **Dependencies:** `x86asm.pl` perlasm framework; IA-32/MMX/SSE2 instructions.
- **Integration role:** Foundational arithmetic kernels used broadly by BN higher-level operations.
- **Risks:** MMX state handling (`emms`) correctness is critical; mixed SSE2/non-SSE2 code paths increase verification surface.
- **Study notes:** Good entry point for understanding OpenSSL BN limb primitives before Montgomery-specific files.

### `sources/security/openssl/crypto/bn/asm/bn-c64xplus.asm`
- **Purpose:** TI C64x+ assembly implementations of BN primitives plus small Comba variants.
- **Important symbols/config:** `_bn_mul_add_words`, `_bn_mul_words`, `_bn_sqr_words`, `_bn_add_words`, `_bn_sub_words`, `_bn_div_words`, `_bn_{mul,sqr}_comba{4,8}`; EABI symbol aliasing blocks.
- **Dependencies:** TI assembler directives/instructions (`SPLOOP`, `SPKERNEL`, `MPY32U`, etc.), C64x+ DSP architecture.
- **Integration role:** Platform backend for BN arithmetic on TI DSP targets.
- **Risks:** Highly toolchain-specific syntax/semantics; scheduling assumptions tightly coupled to DSP pipeline behavior.
- **Study notes:** Comments document cycle model; useful for studying software-pipelined big-int loops.

### `sources/security/openssl/crypto/bn/asm/c64xplus-gf2m.pl`
- **Purpose:** Perl generator for C64x+ GF(2^m) `bn_GF2m_mul_2x2`.
- **Important symbols/config:** Helper emitters `mul_1x1_upper`, `mul_1x1_merged`, `mul_1x1_lower`; final `_bn_GF2m_mul_2x2` symbol.
- **Dependencies:** C64x+ `XORMPY` instruction, TI assembler conventions, OpenSSL GF2m interface.
- **Integration role:** Binary-field multiplication primitive for ECC paths using GF(2^m).
- **Risks:** Relies on specific ISA instructions not portable to non-C64x+ targets; dense instruction interleaving complicates review.
- **Study notes:** Implements Karatsuba-style recombination over polynomial products in XOR arithmetic.

### `sources/security/openssl/crypto/bn/asm/co-586.pl`
- **Purpose:** x86 perlasm generator for Comba multiplication/squaring (`bn_mul_comba{4,8}`, `bn_sqr_comba{4,8}`).
- **Important symbols/config:** Core helper routines `mul_add_c`, `sqr_add_c`, `sqr_add_c2`; index choreography generated by Perl loops.
- **Dependencies:** `x86asm.pl`.
- **Integration role:** Fixed-size fast paths for small-limb multiplies/squares in BN.
- **Risks:** Carry-flow correctness is distributed across helper macros and generated control flow; difficult manual auditing.
- **Study notes:** Best read by tracking one output word at a time and how carry registers rotate (`c0/c1/c2`).

### `sources/security/openssl/crypto/bn/asm/ia64-mont.pl`
- **Purpose:** Perl generator for IA-64 Montgomery multiply with two paths: general and 8-limb-specialized.
- **Important symbols/config:** Entry `bn_mul_mont` dispatches to `bn_mul_mont_general` or `bn_mul_mont_8`; heavy use of rotating registers/predicates; optional HP-UX `addp4` handling.
- **Dependencies:** IA-64 floating multiply-accumulate instructions (`xma`, `xmpy`), ABI/predicate machinery.
- **Integration role:** IA-64 modular multiplication accelerator for BN.
- **Risks:** Very fragile schedule-sensitive code; path-specific padding behavior for short vectors can surprise performance expectations.
- **Study notes:** The 8-limb path zero-pads to fixed width to fit core-loop critical path assumptions.

### `sources/security/openssl/crypto/bn/asm/ia64.S`
- **Purpose:** Handwritten IA-64 assembly suite for many BN primitives (add/sub/mul words, mul_add, sqr, comba, div).
- **Important symbols/config:** Functions like `bn_add_words`, `bn_sub_words`, `bn_mul_words`, `bn_mul_add_words`, `bn_sqr_words`, `bn_mul_comba{4,8}`, `bn_sqr_comba{4,8}`, `bn_div_words`; frequent `rum 1<<5`.
- **Dependencies:** IA-64 assembler/environment, optional platform macros (`ADDP`, VMS aliasing).
- **Integration role:** Broad IA-64 BN backend beyond Montgomery-only routines.
- **Risks:** Obsolete platform + instruction scheduling assumptions; dense predicate/rotation logic is high-maintenance.
- **Study notes:** Long commentary explains design tradeoffs and performance context; valuable for historical optimization rationale.

### `sources/security/openssl/crypto/bn/asm/mips-mont.pl`
- **Purpose:** Generates MIPS `bn_mul_mont` with multi-ABI support (`o32`, `n32`, `64`, `nubi32`, `nubi64`).
- **Important symbols/config:** ABI-neutral register model comments, flavour-dependent op macros (`$LD/$ST/$MULTU/...`), entry `bn_mul_mont` with internal worker `bn_mul_mont_internal`.
- **Dependencies:** `arch/mips_arch.h`, MIPS ISA/ABI variants.
- **Integration role:** MIPS Montgomery multiplication backend.
- **Risks:** ABI branching and save/restore masks are error-prone; performance tradeoffs vary strongly by key size and core type.
- **Study notes:** Explicitly documents limited benefit on long keys; good example of portability-first perlasm with architecture knobs.

### `sources/security/openssl/crypto/bn/asm/mips.pl`
- **Purpose:** Generates broad MIPS BN primitive set (word ops, add/sub, div, comba mul/sqr).
- **Important symbols/config:** Flavour-driven macro selection (32/64-bit ops), optional NUBI handling, R6-friendly div macro wrappers, many emitted symbols (`bn_mul_add_words`, `bn_mul_words`, `bn_sqr_words`, `bn_add_words`, `bn_sub_words`, `bn_div_words`, `bn_mul_comba*`, `bn_sqr_comba*`).
- **Dependencies:** `arch/mips_arch.h`, assembler support for chosen ABI/ISA.
- **Integration role:** Core non-Montgomery arithmetic backend used across BN operations; complements `mips-mont.pl`.
- **Risks:** Large generated control flow and carry choreography; subtle ISA differences (R6 divide behavior, mult/div hazards) can break correctness/perf.
- **Study notes:** Useful to map shared arithmetic patterns across functions; `add_c2` helper is central for square-comba carry handling.

