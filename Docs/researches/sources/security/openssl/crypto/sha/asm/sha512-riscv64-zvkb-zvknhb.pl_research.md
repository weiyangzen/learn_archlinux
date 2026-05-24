# Research: sources/security/openssl/crypto/sha/asm/sha512-riscv64-zvkb-zvknhb.pl

Source group: `group-026921-7b3c9d007bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sha/asm/sha512-mips.pl`
- **Purpose:** Perl generator for MIPS SHA-2 block transforms; emits either `sha256_block_data_order` or `sha512_block_data_order` based on output filename (`/512/`).
- **Key symbols/config:** `$flavour` (`o32/n32/64/nubi32/nubi64`) controls ABI/register ops; `$big_endian` detection controls byte-swap paths; `BODY_00_15` and `BODY_16_XX` generate round code; `K256/K512` constant tables embedded.
- **Dependencies:** Uses `arch/mips_arch.h`; depends on assembler macros/instruction availability via preprocessor guards (`_MIPS_ARCH_*R2/R6`).
- **Integration role:** Produces architecture-tuned assembly entrypoint consumed by OpenSSL SHA update code for MIPS.
- **Risks:** ABI-neutral/NUBI handling is subtle (saved-reg mask, PIC setup, `$tp/$gp` constraints); endian and R2/R6 split paths are easy to regress.
- **Study notes:** Trace one round through `BODY_00_15`, then the message schedule update in `BODY_16_XX`; verify `Ktbl` rewind and block-loop termination.

### `sources/security/openssl/crypto/sha/asm/sha512-parisc.pl`
- **Purpose:** Generates PA-RISC SHA-256/SHA-512 block routines with 32/64-bit and PA1/PA2 handling.
- **Key symbols/config:** `$LEVEL`, `$SIZE_T`, `$func`, `$rounds`; round builders `ROUND_00_15`/`ROUND_16_xx`; special SHA-512 PA1 fallback path (`L$parisc1`) in 32-bit builds.
- **Dependencies:** PA-RISC assembler syntax variants; script post-processes pseudo-instructions and can emit raw opcodes (`ldd/std/extrd/shrpd`) when needed.
- **Integration role:** Emits `sha256_block_data_order` or `sha512_block_data_order` for OpenSSL’s PA-RISC backend.
- **Risks:** Extremely ABI/assembler-sensitive; runtime PA1-vs-PA2 path split and manual opcode encoding increase maintenance risk.
- **Study notes:** Follow the final text-rewrite loop at bottom; it is critical to understand what assembly actually gets emitted.

### `sources/security/openssl/crypto/sha/asm/sha512-ppc.pl`
- **Purpose:** PowerPC SHA-256/SHA-512 generator with multiple software paths (including 32-bit SHA-512 emulation logic).
- **Key symbols/config:** `$SIZE_T`, `$LITTLE_ENDIAN`, `$func`; shared `ROUND_00_15`/`ROUND_16_xx`; dedicated PPC32 SHA-512 path (`ROUND_*_ppc32`) with stack-offloaded schedule.
- **Dependencies:** Pipes output through `ppc-xlate.pl`; relies on platform assembler behavior and perlasm translation.
- **Integration role:** Produces `sha256_block_ppc` / `sha512_block_ppc` used by OpenSSL on PPC.
- **Risks:** Complex unaligned/page-boundary logic, register aliasing, and separate PPC32 SHA-512 algorithm path are regression-prone.
- **Study notes:** Start with unaligned handling (`Lunaligned`/`Lcross_page`), then inspect how `Lsha2_block_private` consumes and updates state.

### `sources/security/openssl/crypto/sha/asm/sha512-riscv64-zbb.pl`
- **Purpose:** Scalar RV64 SHA-512 generator using Zbb bit-manipulation instructions.
- **Key symbols/config:** Requires RV64I + Zbb; helper emitters `MSGSCHEDULE0/1`, `sha512_T1/T2`, `SHA512ROUND*`; exported function `sha512_block_data_order_zbb`.
- **Dependencies:** Uses local `riscv` perlasm module (`rev8`, `rori` emit helpers).
- **Integration role:** Provides a modern RISC-V software-accelerated SHA-512 backend when vector crypto isn’t used.
- **Risks:** No in-file fallback if Zbb unsupported; fully unrolled 80-round body is large and hard to audit manually.
- **Study notes:** Verify stack layout (saved `s*` + 16-word message ring) and round ordering (`ROUND0` for 0..15, `ROUND1` for 16..79).

### `sources/security/openssl/crypto/sha/asm/sha512-riscv64-zvkb-zvknhb.pl`
- **Purpose:** Vector-crypto SHA-512 generator for RV64 with V+Zvkb+Zvknhb.
- **Key symbols/config:** Function `sha512_block_data_order_zvkb_zvknhb`; vector state remapping via indexed loads; two execution branches based on `vlenb` (`zvl128` vs `zvl256/zvl512`).
- **Dependencies:** Requires vector crypto ISA instructions (`vsha2cl/ch`, `vsha2ms`, `vrev8`, etc.) and `riscv` emit helpers.
- **Integration role:** High-throughput SHA-512 path for capable RISC-V vector CPUs.
- **Risks:** Strict ISA assumptions; endian/index remap correctness is critical; duplicated branch bodies increase maintenance surface.
- **Study notes:** Focus on the initial lane-reordering comment and `vsuxei8` store-back, since that defines correctness of state layout.

### `sources/security/openssl/crypto/sha/asm/sha512-s390x.pl`
- **Purpose:** s390x SHA-256/SHA-512 generator with optional hardware KIMD acceleration and software fallback.
- **Key symbols/config:** `$kimdfunc` selects SHA mode for KIMD; checks `OPENSSL_s390xcap_P`; software rounds via `BODY_00_15`/`BODY_16_XX`.
- **Dependencies:** Includes `arch/s390x_arch.h`; depends on capability fields and s390 instruction set variants for 31/64-bit contexts.
- **Integration role:** Runtime-dispatching backend: hardware hash instruction when available, otherwise tuned software loop.
- **Risks:** Capability probing correctness is security/perf critical; mixed 31/64-bit support and register-save conventions are fragile.
- **Study notes:** Read hardware fast-path first (`kimd` loop + partial completion handling), then software stack frame and ring-buffer schedule.

### `sources/security/openssl/crypto/sha/asm/sha512-sparcv9.pl`
- **Purpose:** SPARCv9 SHA-256/SHA-512 generator with T4 hardware SHA instruction shortcuts and software fallback.
- **Key symbols/config:** Runtime check against `OPENSSL_sparcv9cap_P` (`CFR_SHA256/CFR_SHA512`); separate HW aligned/unaligned loops; software round macros share SHA logic.
- **Dependencies:** Includes `arch/sparc_arch.h`; custom VIS opcode emit helpers (`unvis`, `unalignaddr`) to avoid assembler feature constraints.
- **Integration role:** Supplies both portable software and hardware-accelerated SPARC SHA transform entrypoints.
- **Risks:** Many architecture-specific paths (VIS encoding, alignment fixups, 32/64 ABI duality) make behavior hard to validate.
- **Study notes:** Map the control-flow split `.Lsoftware` vs HW path first; then inspect only one algorithm variant (256 or 512) end-to-end.

### `sources/security/openssl/crypto/sha/asm/sha512-x86_64.pl`
- **Purpose:** Master x86_64 SHA-256/SHA-512 generator with scalar, SSSE3, AVX, XOP, AVX2/BMI, Intel SHA, and Intel SHA512 extension paths.
- **Key symbols/config:** Toolchain/assembler capability probing drives emitted paths (`$avx`, `$shaext`); scalar rounds via `ROUND_00_15/ROUND_16_XX`; many specialized functions (`*_shaext`, `*_avx2`, `*_sha512ext`).
- **Dependencies:** Requires `x86_64-xlate.pl`; optional OS/toolchain-specific support (GNU as/NASM/MASM/clang detection); Windows SEH metadata emission.
- **Integration role:** Primary highly-optimized backend for mainstream CPUs with runtime dispatch by `OPENSSL_ia32cap_P`.
- **Risks:** Highest complexity in set: many feature gates, manual opcode emission (`sha256op38`, `sha512op`), and ABI-specific unwind logic.
- **Study notes:** Treat it as layered: scalar baseline first, then one SIMD path, then dispatch glue; don’t try to reason about all variants at once.

### `sources/security/openssl/crypto/sha/asm/sha512p8-ppc.pl`
- **Purpose:** PowerISA 2.07 vector/SHA-sigma optimized SHA-256/SHA-512 generator for POWER8+.
- **Key symbols/config:** Function `sha${bits}_block_p8`; vector round macro `ROUND`; endian handling via `vperm` mask for LE builds; constants duplicated for vector-friendly loads.
- **Dependencies:** Uses `ppc-xlate.pl`; relies on VSX/PowerISA v2.07 instructions (`vshasigma*`, vector arithmetic/select).
- **Integration role:** Faster PPC path than integer-only implementation, selected on capable CPUs.
- **Risks:** ABI correctness around vector register save/restore and `vrsave` is critical; endian permutation and schedule update ordering are sensitive.
- **Study notes:** Validate prologue/epilogue register discipline first, then inspect one 16-round chunk to understand vector schedule+state interplay.

