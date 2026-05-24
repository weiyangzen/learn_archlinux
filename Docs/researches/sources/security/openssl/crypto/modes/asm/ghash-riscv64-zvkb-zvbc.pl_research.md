# Research: sources/security/openssl/crypto/modes/asm/ghash-riscv64-zvkb-zvbc.pl

Source group: `group-026894-f96094c78e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/modes/asm/aesni-gcm-x86_64.pl`
- **Purpose:** PerlAsm generator for x86_64 AES-GCM fast path that stitches AES-CTR (AES-NI) and GHASH (PCLMULQDQ), exporting `aesni_gcm_encrypt`/`aesni_gcm_decrypt` plus internal 6-block kernels.
- **Important symbols/config:** toolchain feature probing sets `$avx`; AVX-capable path emits `_aesni_ctr32_ghash_6x`, `_aesni_ctr32_6x`, constants (`.Lbswap_mask`, `.Lpoly`, counter increments), Windows SEH glue, Win64 register save/restore.
- **Dependencies:** requires `x86_64-xlate.pl`; depends on assembler/compiler capabilities (GNU as/NASM/MASM/clang detection), AES-NI + PCLMULQDQ instructions at runtime.
- **Integration role:** backend for OpenSSL GCM on x86_64 when large enough buffers and suitable CPU/toolchain; updates Xi state and counter state in-place.
- **Risks:** complex modulo scheduling and alias-avoidance stack logic are fragile; assembler capability mis-detection can force stub path; ABI/SEH correctness is critical on Win64.
- **Study notes:** trace call chain `aesni_gcm_encrypt -> _aesni_ctr32_6x -> _aesni_ctr32_ghash_6x`; separately verify counter overflow handling labels (`.Lhandle_ctr32*`).

### `sources/security/openssl/crypto/modes/asm/ghash-alpha.pl`
- **Purpose:** Alpha-specific 4-bit table GHASH generator (`gcm_gmult_4bit`, `gcm_ghash_4bit`).
- **Important symbols/config:** reusable `loop()` emits nibble-walking GF(2^128) multiply schedule; `rem_4bit` table and PIC helper `picmeup`.
- **Dependencies:** Alpha assembler headers (`asm/regdef.h` or `asm.h`), OpenSSL GHASH table layout conventions.
- **Integration role:** software fallback GHASH for Alpha targets.
- **Risks:** heavy scheduling assumptions; endian/byte-swap reconstruction is hand-rolled and easy to break.
- **Study notes:** understand `extbl` nibble extraction + alternating low/high nibble table lookups; compare with ARM/PA-RISC variants for shared algorithm pattern.

### `sources/security/openssl/crypto/modes/asm/ghash-armv4.pl`
- **Purpose:** ARM GHASH generator with both integer 4-bit implementation and NEON polynomial-multiply implementation.
- **Important symbols/config:** optional translation through `arm-xlate.pl`; exports `gcm_ghash_4bit`, `gcm_gmult_4bit`, and NEON path (`gcm_init_neon`, `gcm_gmult_neon`, `gcm_ghash_neon`); endian-dependent stores via `Zsmash()`.
- **Dependencies:** `arch/arm_arch.h`, optional NEON (`__ARM_MAX_ARCH__>=7`), assembler flavor support.
- **Integration role:** architecture-tuned GHASH backend selected by CPU feature dispatch.
- **Risks:** byte/dword order contract with caller is explicit and nontrivial; mixed Thumb/ARM compatibility code paths increase maintenance risk.
- **Study notes:** NEON path uses Karatsuba-style decomposition + reduction adapted from x86; validate with endianness macros first.

### `sources/security/openssl/crypto/modes/asm/ghash-c64xplus.pl`
- **Purpose:** TI C64x+ GHASH generator using hardware GF multiply (`XORMPY`) despite `_4bit` naming.
- **Important symbols/config:** exports `_gcm_gmult_4bit`, `_gcm_ghash_4bit`; has EABI naming adaptation; deeply software-pipelined `SPLOOPD` kernel.
- **Dependencies:** TI assembler semantics/macros (`.asmfunc`, `.if __TI_EABI__`, `XORMPY`, `SPKERNEL`).
- **Integration role:** high-performance GHASH for DSP builds.
- **Risks:** VLIW slot/schedule coupling is architecture-sensitive; endian branches (`.LITTLE_ENDIAN`) affect correctness.
- **Study notes:** read pipeline comments block to map instruction issue lanes; this file is performance-schedule-first, readability-second.

### `sources/security/openssl/crypto/modes/asm/ghash-ia64.pl`
- **Purpose:** IA-64 GHASH generator with both classic 4-bit (`gcm_gmult_4bit`) and optimized streamed “512B/528B-style” `gcm_ghash_4bit`.
- **Important symbols/config:** detects endianness and HP-UX add instruction form (`$ADDP`); large precomputed `rem_8bit`; extensive modulo-scheduled rotating-register loops.
- **Dependencies:** IA-64 explicit bundle syntax, rotating predicates/registers, platform flags.
- **Integration role:** optimized GHASH path for Itanium-class systems.
- **Risks:** correctness tied to bundle scheduling and predicate flow; endianness transform (`mux1 @rev`) is conditionally rewritten.
- **Study notes:** compare `loop()` kernel with simpler arch files to see same nibble algorithm expressed with rotating registers.

### `sources/security/openssl/crypto/modes/asm/ghash-parisc.pl`
- **Purpose:** PA-RISC GHASH generator supporting 32-bit (PA1.0) and 64-bit (PA2.0W) assembly outputs.
- **Important symbols/config:** dynamically sets frame/register conventions by flavor; emits `gcm_gmult_4bit` and `gcm_ghash_4bit`; includes manual opcode encoding helpers for PA2.0 instructions when assembling under lower level.
- **Dependencies:** flavor argument, GNU as quirks, optional assembler capability probe.
- **Integration role:** portable across PA-RISC variants with per-ISA tuned loops.
- **Risks:** dual ISA paths and custom instruction encoders are brittle; typo in ASCII tag (`GRYPTOGAMS`) indicates low-level handcrafted maintenance area.
- **Study notes:** key value is compatibility scaffolding (`assemble`, `$ldd/$std/$extrd/...`) as much as GHASH math.

### `sources/security/openssl/crypto/modes/asm/ghash-riscv64-zvkb-zvbc.pl`
- **Purpose:** RV64 vector-crypto GHASH using V + Zvkb + Zvbc (vector bit-manip + vector carryless multiply).
- **Important symbols/config:** exports `gcm_init_rv64i_zvkb_zvbc`, `gcm_gmult_rv64i_zvkb_zvbc`, `gcm_ghash_rv64i_zvkb_zvbc`; relies on `riscv` perlasm helpers and `Lpolymod`.
- **Dependencies:** VLEN>=128 and required vector crypto extensions.
- **Integration role:** modern RISC-V accelerated GHASH path.
- **Risks:** heavy reliance on vector lane ordering and explicit byte-reversal steps; extension availability must be guaranteed by dispatch layer.
- **Study notes:** reduction is a Montgomery-like variant (commented); worthwhile to compare with scalar `ghash-riscv64.pl` clmul reduction.

### `sources/security/openssl/crypto/modes/asm/ghash-riscv64-zvkg.pl`
- **Purpose:** RV64 GHASH using dedicated Zvkg GCM/GMAC vector instructions.
- **Important symbols/config:** two init variants (`gcm_init_rv64i_zvkg`, `_zvkg_zvkb`) and fast ops (`gcm_gmult_rv64i_zvkg`, `gcm_ghash_rv64i_zvkg`) based on `vgmul`/`vghsh`.
- **Dependencies:** RISC-V V + Zvkg; optional Zvkb for faster byte reversal.
- **Integration role:** simplest/highest-level RISC-V GHASH backend when hardware has direct GCM instructions.
- **Risks:** correctness depends on normalized byte order contract in init; fallback routing must avoid calling this on missing Zvkg.
- **Study notes:** this is the cleanest “hardware semantic” implementation; good reference for expected GHASH API behavior.

### `sources/security/openssl/crypto/modes/asm/ghash-riscv64.pl`
- **Purpose:** RV64 scalar GHASH using Zbc clmul, with sub-variants for Zbb/Zbkb bit operations.
- **Important symbols/config:** exports multiple init/gmult/ghash symbols (`gcm_*_zbc`, `*_zbc__zbb`, `*_zbc__zbkb`); explicit `brev8`/`rev8` normalization and `Lpolymod` (`0x87`).
- **Dependencies:** RV64I plus Zbc, optionally Zbb or Zbkb.
- **Integration role:** non-vector accelerated GHASH fallback/primary path on scalar RISC-V crypto-capable CPUs.
- **Risks:** bit-reversal convention is easy to misuse across init and runtime calls; no-Karatsuba choice trades code simplicity vs some microarch latency sensitivity.
- **Study notes:** comments include performance-model rationale (clmul latency thresholds), useful for tuning decisions.

### `sources/security/openssl/crypto/modes/asm/ghash-s390x.pl`
- **Purpose:** s390x GHASH generator with software 4-bit path and optional hardware `KIMD-GHASH` acceleration in `gcm_ghash_4bit`.
- **Important symbols/config:** flavor toggles 31/32 vs 64-bit register mode; capability probe via `OPENSSL_s390xcap_P` and `S390X_KIMD`; exports `gcm_gmult_4bit`, `gcm_ghash_4bit`.
- **Dependencies:** `arch/s390x_arch.h`, kernel/CPU highgprs and KIMD function availability.
- **Integration role:** dispatch-aware backend that can jump to hardware hash instruction for bulk data.
- **Risks:** mixed fast/slow path behavior varies by message size (commented small-buffer penalty); 31-bit compatibility complexities.
- **Study notes:** important integration detail: KIMD path constructs parameter block from Xi and Htable[8] layout.

### `sources/security/openssl/crypto/modes/asm/ghash-sparcv9.pl`
- **Purpose:** SPARCv9 GHASH generator including classic 4-bit path and VIS3 polynomial-multiply path (`gcm_*_vis3`).
- **Important symbols/config:** shared `rem_4bit`; VIS3 init/gmult/ghash with twisted-H precomputation; helper `unvis3` emits raw opcodes so builds need not request VIS at assemble time.
- **Dependencies:** `arch/sparc_arch.h`, runtime VIS capability expected by caller for VIS3 entry points.
- **Integration role:** maintains compatibility/performance across older and newer SPARC CPUs.
- **Risks:** manual opcode encoding and mixed 32/64 ABI assumptions can be fragile; many tightly scheduled loops.
- **Study notes:** distinguish table-driven and lookup-free VIS3 math paths; they are algorithmically different.

### `sources/security/openssl/crypto/modes/asm/ghash-x86.pl`
- **Purpose:** x86 (32-bit) GHASH generator covering: integer 4-bit, MMX/SSE table variants, and PCLMULQDQ (`gcm_*_clmul`) paths.
- **Important symbols/config:** uses `x86asm.pl`; compile-time switches `$x86only`, `$sse2`, `$unroll`; many symbol variants (`gcm_gmult_4bit*`, `gcm_ghash_4bit*`, `gcm_init_clmul`, `gcm_ghash_clmul`), plus large `rem_8bit`.
- **Dependencies:** PerlAsm infra, CPU feature dispatch in higher layers, SSE2/PCLMUL availability.
- **Integration role:** historically broad compatibility file spanning very old x86 through modern clmul-capable x86.
- **Risks:** high complexity and many mutually exclusive code paths; correctness relies on subtle reduction variants and endian swaps.
- **Study notes:** comments are a key design document (performance models, aggregation rationale); read them before touching kernels.

### `sources/security/openssl/crypto/modes/asm/ghash-x86_64.pl`
- **Purpose:** x86_64 GHASH generator with 4-bit, CLMUL, and AVX aggregated implementations.
- **Important symbols/config:** assembler capability probing for AVX; exports `gcm_gmult_4bit`, `gcm_ghash_4bit`, `gcm_init_clmul`, `gcm_gmult_clmul`, `gcm_ghash_clmul`, `gcm_init_avx`, `gcm_gmult_avx`, `gcm_ghash_avx`; includes Win64 SEH/unwind metadata.
- **Dependencies:** `x86_64-xlate.pl`, assembler feature levels, runtime PCLMUL/AVX support.
- **Integration role:** primary high-performance GHASH backend on x86_64; AVX path uses larger aggregation and Gueron-style reductions.
- **Risks:** capability detection and ABI/SEH correctness are critical; many performance-tuned branches are hard to validate by inspection.
- **Study notes:** start with CLMUL path (`reduction_alg9`, `clmul64x64_T2`) then AVX 8x loop; same math, different scheduling.

### `sources/security/openssl/crypto/modes/asm/ghashp8-ppc.pl`
- **Purpose:** PowerISA 2.07 GHASH generator for POWER8+ using vector polynomial multiply (`vpmsumd`), including 1x, 2x, and 4x aggregated flows.
- **Important symbols/config:** flavor-based 32/64 ABI handling via `ppc-xlate.pl`; exports `.gcm_init_p8`, `.gcm_gmult_p8`, `.gcm_ghash_p8`; big/little-endian templating via `le?`/`be?` markers.
- **Dependencies:** VSX/Altivec facilities and vrsave handling; platform assembler via translator.
- **Integration role:** high-throughput GHASH backend on modern PPC, with precomputed H powers in init.
- **Risks:** aggressive register usage and manual save/restore of vector registers; endian permute correctness is essential.
- **Study notes:** 4x path is best for long buffers; tail handling (`Lone/Ltwo/Lthree`) shows how aggregation degrades safely.

