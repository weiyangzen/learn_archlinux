# Research: sources/security/openssl/crypto/sha/asm/sha1-armv4-large.pl

Source group: `group-026919-f70bade0ccf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sha/asm/sha1-586.pl`
- **Purpose:** Perl/perlasm generator for IA-32 SHA-1 block transform with multiple code paths: scalar x86, SSSE3, AVX, and Intel SHA extensions.
- **Important symbols/config:** `sha1_block_data_order`, `_sha1_block_data_order_ssse3`, `_sha1_block_data_order_avx`, `_sha1_block_data_order_shaext`; feature gates via `$xmm/$ymm/$shaext`; runtime dispatch via `OPENSSL_ia32cap_P`; round builders `BODY_00_15/16_19/20_39/40_59`.
- **Dependencies:** `x86asm.pl`; assembler/compiler version probes (`$ENV{CC}`, `nasm`, `ml`) to decide AVX emission.
- **Integration role:** Primary 32-bit x86 SHA-1 backend in OpenSSL; emits constants table `K_XX_XX` and fast-path jump logic.
- **Risks:** Complex hand-scheduled interleaving and ring-buffer logic is fragile; compile-time AVX capability inference can be toolchain-sensitive; architecture-specific branches increase regression surface.
- **Study notes:** Read dispatch first, then scalar path, then SSSE3/AVX schedule generators; track rotating register arrays (`@V`, `@X`) carefully.

### `sources/security/openssl/crypto/sha/asm/sha1-alpha.pl`
- **Purpose:** Generates Alpha assembly for `sha1_block_data_order`.
- **Important symbols/config:** `BODY_00_19`, `BODY_20_39`, `BODY_40_59`; vectorized byte-swap in early rounds; forward `Xupdate` from round 15+.
- **Dependencies:** No external perlasm include; emits raw Alpha asm text.
- **Integration role:** Legacy Alpha optimized backend for OpenSSL SHA-1 compression.
- **Risks:** Architecture is niche/legacy; tight instruction scheduling and mixed load/byte-manipulation are hard to modify safely.
- **Study notes:** Focus on phase transitions at rounds 20/40/60 and how context reload is fused near round 79.

### `sources/security/openssl/crypto/sha/asm/sha1-armv4-large.pl`
- **Purpose:** Multi-backend ARM generator: ARMv4 integer path, NEON path, and ARMv8 SHA-instruction path.
- **Important symbols/config:** `sha1_block_data_order`, `sha1_block_data_order_neon`, `sha1_block_data_order_armv8`; capability dispatch via `OPENSSL_armcap_P`; macros `BODY_*`, `Xupdate*`; optional `arm-xlate.pl` translation.
- **Dependencies:** `arch/arm_arch.h`, `arm-xlate.pl`; manual opcode emission helper `unsha1` for older assemblers.
- **Integration role:** Main 32-bit ARM SHA-1 transform with dynamic runtime selection of fastest available implementation.
- **Risks:** Very high complexity from three implementations in one generator; manual encoding fallback can hide assembler incompatibilities.
- **Study notes:** Understand integer path first, then NEON schedule, then ARMv8 encoded-instruction section.

### `sources/security/openssl/crypto/sha/asm/sha1-armv8.pl`
- **Purpose:** AArch64-focused SHA-1 generator with software fallback and hardware SHA path.
- **Important symbols/config:** `sha1_block_data_order` dispatches on `OPENSSL_armcap_P`; software round emitters `BODY_00_19/20_39/40_59`; hardware function `sha1_block_armv8`; constants in `.Lconst`.
- **Dependencies:** `arm-xlate.pl`, `arch/arm_arch.h`; emits `.inst` for SHA opcodes via `unsha1`.
- **Integration role:** High-performance ARMv8 SHA-1 backend for OpenSSL.
- **Risks:** Dual-path maintenance burden; endianness handling (`__AARCH64EB__`) and hand-unrolled schedule are easy to break.
- **Study notes:** Compare software and hardware loops to see what state transformations are shared vs offloaded.

### `sources/security/openssl/crypto/sha/asm/sha1-c64xplus.pl`
- **Purpose:** TI C64x+ DSP SHA-1 assembly generator.
- **Important symbols/config:** Uses `SPLOOPD/SPKERNEL`, circular addressing via `AMR`, ring-buffer pointers `$XPA/$XPB`; main symbol `_sha1_block_data_order`.
- **Dependencies:** TI assembler syntax/macros; EABI naming guard.
- **Integration role:** Specialized DSP backend emphasizing throughput and code-size balance.
- **Risks:** Requires AMR discipline (interrupt handlers must preserve/reset as noted); very pipeline-specific scheduling.
- **Study notes:** Track loop stages (`BODY_00_13`, `14`, `15`, `16_19`, etc.) and how Xupdate is overlapped one iteration ahead.

### `sources/security/openssl/crypto/sha/asm/sha1-ia64.pl`
- **Purpose:** Generates Itanium (IA-64) SHA-1 transform with explicit VLIW bundle scheduling.
- **Important symbols/config:** `BODY_00_15/16_19/20_39/40_59/60_79`; optional “human-readable” register naming mode; HP-UX-specific `$ADDP` handling.
- **Dependencies:** No perlasm include; relies on IA-64 assembler semantics (`.mmi/.mib/...` bundles, `mux2/shrp` usage).
- **Integration role:** Architecture-tuned backend for IA-64 OpenSSL builds.
- **Risks:** Extremely schedule-sensitive; portability branch for HP-UX compiler options can be brittle.
- **Study notes:** Understand the “duplicated 32-bit value in 64-bit register” rotation trick before touching round bodies.

### `sources/security/openssl/crypto/sha/asm/sha1-mb-x86_64.pl`
- **Purpose:** Multi-buffer SHA-1 generator for x86_64 processing 4 lanes (SSE/AVX) or 8 lanes (AVX2), with SHAEXT variant.
- **Important symbols/config:** `sha1_multi_block`, `sha1_multi_block_shaext`, `sha1_multi_block_avx`, `sha1_multi_block_avx2`; compile-time AVX level probing; lane counter/masking logic.
- **Dependencies:** `x86_64-xlate.pl`, `x86_64-support.pl`; optional Win64 SEH unwind metadata emitters.
- **Integration role:** Throughput-oriented backend for parallel hashing workloads (often paired with AES pipelines).
- **Risks:** Large dispatch/specialization matrix; counter-mask correctness is critical to avoid mixing active/inactive lanes; complex Windows unwind support.
- **Study notes:** Study scalar lane packing/unpacking and per-lane block counters before round-body details.

### `sources/security/openssl/crypto/sha/asm/sha1-mips.pl`
- **Purpose:** MIPS SHA-1 generator supporting multiple ABIs/flavours and MIPS32r2 optimizations.
- **Important symbols/config:** ABI-neutral register mapping comments (NUBI focus); endian-sensitive byte swap; `BODY_00_14/15_19/20_39/40_59`; compile-time ops selected by flavour (`addu`/`daddu`, `sw`/`sd` etc.).
- **Dependencies:** `arch/mips_arch.h`; assembler preprocessor macros for ISA level (`_MIPS_ARCH_MIPS32R2`, R6).
- **Integration role:** Portable MIPS backend across o32/n32/64/nubi variants.
- **Risks:** ABI and endianness branching is dense; unaligned load handling differs by ISA generation and can regress silently.
- **Study notes:** Verify stack frame/save masks per flavour first; then inspect per-round logic under R2 vs non-R2 code paths.

### `sources/security/openssl/crypto/sha/asm/sha1-parisc.pl`
- **Purpose:** PA-RISC SHA-1 generator for 32-bit and 64-bit modes.
- **Important symbols/config:** Mode-dependent frame/save ops (`stw/std`, `ldw/ldd`); alignment handling via `shd` and `%sar`; round bodies `BODY_00_19/20_39/40_59`.
- **Dependencies:** Toolchain flavor affects emitted syntax; optional GNU as fixups near end.
- **Integration role:** PA-RISC optimized SHA-1 compression function for OpenSSL.
- **Risks:** Handled unaligned input logic and flavour-specific assembly directives are easy failure points.
- **Study notes:** Track prologue/epilogue generation and `.LEVEL/.SPACE` rewriting for GNU assembler compatibility.

### `sources/security/openssl/crypto/sha/asm/sha1-ppc.pl`
- **Purpose:** PowerPC SHA-1 generator for 32/64-bit, with special handling for unaligned/page-crossing input.
- **Important symbols/config:** `.sha1_block_data_order`, private worker `Lsha1_block_private`; `loadbe` helper for LE byte swap; page-boundary fallback copy path.
- **Dependencies:** `ppc-xlate.pl`; flavour controls instruction names (`stwu/stdu`, `lwz/ld`, etc.).
- **Integration role:** PPC backend emphasizing practical handling of alignment hazards.
- **Risks:** Boundary-copy path correctness is critical; dual endianness behavior increases test matrix.
- **Study notes:** Read `Lunaligned/Lcross_page` flow first; then private loop and round emitters.

### `sources/security/openssl/crypto/sha/asm/sha1-s390x.pl`
- **Purpose:** s390x SHA-1 generator with optional hardware acceleration using `kimd`.
- **Important symbols/config:** `sha1_block_data_order`; hardware gate via `OPENSSL_s390xcap_P` and `S390X_KIMD`; software path with compact `Xupdate` vectorization using 3 rotating regs.
- **Dependencies:** `arch/s390x_arch.h`; flavour-dependent register width (`-m31` vs 64-bit style).
- **Integration role:** Enables transparent use of s390 crypto instructions with software fallback.
- **Risks:** Capability detection/hardware partial-completion loop must remain exact; mixed 31/64-bit assumptions can be subtle.
- **Study notes:** Compare hardware fast path vs software `.Lloop`; watch how constants rotate between `K_00_39` and `K_40_79`.

### `sources/security/openssl/crypto/sha/asm/sha1-sparcv9.pl`
- **Purpose:** SPARCv9 SHA-1 generator with runtime hardware SHA path (T4+) and software fallback.
- **Important symbols/config:** `sha1_block_data_order`; hardware blocks `.Lhw_loop/.Lhwunaligned_loop` using `.word` SHA opcode; software `BODY_*` with packed 64-bit X representation.
- **Dependencies:** `arch/sparc_arch.h`; custom opcode emit helpers (`unvis`, `unalignaddr`).
- **Integration role:** SPARC backend balancing legacy software performance and T4 hardware acceleration.
- **Risks:** Explicit opcode encoding and mixed aligned/unaligned hardware loops are sensitive; register packing logic is non-trivial.
- **Study notes:** Understand hardware path first (simple), then software packing trick with 8 registers for 16 words.

### `sources/security/openssl/crypto/sha/asm/sha1-sparcv9a.pl`
- **Purpose:** VIS-accelerated SPARCv9a SHA-1 generator that offloads message schedule math to VIS instructions.
- **Important symbols/config:** Heavy use of `Xupdate` + `BODY_*` modulo scheduling; VIS constants table `vis_const`; explicit VIS opcode emission via `unvis`.
- **Dependencies:** No separate xlate include; relies on assembler/preprocessor and optional explicit opcode generation.
- **Integration role:** Alternative high-ILP software backend optimized for specific older UltraSPARC cores.
- **Risks:** Highly schedule-coupled and architecture-specific; documented as not generally best on newer SPARC families.
- **Study notes:** Read comments on latency/ILP assumptions; then inspect paired-round scheduling strategy.

### `sources/security/openssl/crypto/sha/asm/sha1-thumb.pl`
- **Purpose:** Compact Thumb SHA-1 implementation intended as size benchmark, not speed.
- **Important symbols/config:** `sha1_block_data_order`; optional `$inline` to inline helper routines `.Lcommon/.Lrotate`; explicit stack-based Xload/Xupdate loops.
- **Dependencies:** Standalone emitted Thumb assembly.
- **Integration role:** Reference/size-optimized backend for constrained Thumb contexts.
- **Risks:** Performance is intentionally poor; code-size-oriented structure may hide timing bottlenecks and complicate maintenance.
- **Study notes:** Compare inline vs call-based helper mode; understand 80-word schedule generation on stack.

### `sources/security/openssl/crypto/sha/asm/sha1-x86_64.pl`
- **Purpose:** Main x86_64 SHA-1 generator with scalar, SSSE3, AVX, AVX2+BMI, and SHAEXT paths plus runtime dispatch.
- **Important symbols/config:** `sha1_block_data_order` and specialized variants (`_ssse3`, `_avx`, `_avx2`, `_shaext`); compile-time AVX capability probing; runtime checks via `OPENSSL_ia32cap_P`; many round-scheduling helpers.
- **Dependencies:** `x86_64-xlate.pl`; optional Win64 SEH metadata/handlers; custom byte-encoded SHA instruction emitters.
- **Integration role:** Core SHA-1 compression backend for modern x86_64 OpenSSL builds.
- **Risks:** Very large, multi-path codegen with architecture/toolchain conditionals; unwind metadata and dispatch must stay consistent across paths.
- **Study notes:** Start with top-level dispatch and scalar path, then SSSE3/AVX, then AVX2 and SHAEXT; keep track of rotating variable arrays and frame-layout assumptions.

