# Research: sources/security/openssl/crypto/sha/asm/sha256-riscv64-zvkb-zvknha_or_zvknhb.pl

Source group: `group-026920-ff952027d0bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sha/asm/sha256-586.pl`
- **Purpose:** Generates 32-bit x86 SHA-256 block transform assembly (`sha256_block_data_order`) with multiple optimized variants.
- **Important symbols/config:** `BODY_00_15`, `BODY_16_63`, `COMPACT_LOOP`, `K256`; runtime labels `loop`, `unrolled`, `SSSE3`, `AVX`, `AVX_BMI`, `shaext`; feature knobs `$xmm/$avx/$shaext/$unroll_after`.
- **Dependencies:** `x86asm.pl`, optional `OPENSSL_ia32cap_P`, toolchain capability probes via `$CC`, `nasm`, `ml`, clang macros.
- **Integration role:** Core SHA-256 compression backend for x86 OpenSSL builds; dispatches at runtime to best CPU path.
- **Risks:** Very high path complexity; toolchain-version-based AVX detection is brittle; “magic” loop sentinels and stack scheduling are hard to audit.
- **Study notes:** This file is the main reference for OpenSSL’s classic perlasm style: scalar, SIMD, and ISA-extension paths coexisting in one generator.

### `sources/security/openssl/crypto/sha/asm/sha256-armv4.pl`
- **Purpose:** Generates ARM SHA-256 block code for scalar ARMv4, NEON, and ARMv8 SHA instruction paths.
- **Important symbols/config:** `BODY_00_15`, `BODY_16_XX`, `sha256_block_data_order`, `sha256_block_data_order_neon`, `sha256_block_data_order_armv8`, `K256`, `OPENSSL_armcap_P`.
- **Dependencies:** `arm-xlate.pl`; optional arm capability runtime symbol; custom instruction emission (`INST(...)`) for older assemblers.
- **Integration role:** Single source for multiple ARM generations, selected at runtime by capability bits.
- **Risks:** Heavy preprocessor/arch branching (`__ARM_ARCH__`, `__thumb2__`, kernel/non-kernel); assembler compatibility hacks can be fragile.
- **Study notes:** Good example of gradual ISA layering (ARMv4 integer → NEON → ARMv8 crypto) in one script.

### `sources/security/openssl/crypto/sha/asm/sha256-c64xplus.pl`
- **Purpose:** Generates SHA-256 transform for TI C64x+ DSP.
- **Important symbols/config:** `_sha256_block_data_order`, AMR setup for circular buffering, software-pipelined loops (`SPLOOPD`), `K256`.
- **Dependencies:** TI assembler conventions/macros (`__TI_EABI__`, `.asmfunc`, AMR, circular addressing modes).
- **Integration role:** Platform-specific high-throughput backend for C64x+ OpenSSL ports.
- **Risks:** Uses AMR globally; interrupt handlers must preserve/clear AMR as noted in-file.
- **Study notes:** The scheduling shows DSP-specific throughput tuning rather than generic scalar unrolling.

### `sources/security/openssl/crypto/sha/asm/sha256-loongarch64.pl`
- **Purpose:** Generates LoongArch64 SHA-256 transform in scalar mode or LSX-assisted schedule mode.
- **Important symbols/config:** `$use_lsx`, function suffix (`_lsx` vs `_la64v100`), helpers `MSGSCHEDULE0/1`, `sha256_T1/T2`, `SHA256ROUND`, table `K256`.
- **Dependencies:** LoongArch assembler syntax; optional LSX vector registers/instructions.
- **Integration role:** Provides ISA-specific symbol variants for build-time or external dispatch selection.
- **Risks:** No internal runtime feature dispatch; wrong variant selection on unsupported CPUs will fail.
- **Study notes:** Clean modern generator style (strict/warnings, helper subs) compared to older perlasm files.

### `sources/security/openssl/crypto/sha/asm/sha256-mb-x86_64.pl`
- **Purpose:** Generates x86_64 **multi-buffer** SHA-256 (parallel lanes) implementations.
- **Important symbols/config:** `sha256_multi_block`, plus `sha256_multi_block_shaext`, `..._avx`, `..._avx2`; lane width controlled by `REG_SZ` (4 or 8 streams); `OPENSSL_ia32cap_P` dispatch.
- **Dependencies:** `x86_64-xlate.pl`, `x86_64-support.pl`; assembler capability probing (GNU as/nasm/ml64/clang); optional Win64 SEH metadata/handlers.
- **Integration role:** High-throughput hashing for batched workloads (e.g., TLS record pipelines).
- **Risks:** Extremely complex ABI + ISA matrix; subtle bugs possible in lane masking/counter cancellation and Win64 unwind paths.
- **Study notes:** Key OpenSSL example of throughput-oriented SIMD design (not single-message latency optimization).

### `sources/security/openssl/crypto/sha/asm/sha256-riscv64-zbb.pl`
- **Purpose:** Generates scalar RV64 SHA-256 with optional Zbb instruction usage.
- **Important symbols/config:** `$use_zbb`, symbol suffix (`_zbb` or `_riscv64`), helpers for message schedule and rounds, unrolled 64 rounds, `K256`.
- **Dependencies:** `riscv.pm` helper functions; RV64I baseline, optional Zbb (`roriw`, `rev8`).
- **Integration role:** Portable RISC-V backend with one “baseline” and one bitmanip-accelerated variant.
- **Risks:** Variant mismatch if dispatch/build logic is wrong; full unroll increases code size.
- **Study notes:** Clear contrast between extension and non-extension code paths via helper substitution.

### `sources/security/openssl/crypto/sha/asm/sha256-riscv64-zvkb-zvknha_or_zvknhb.pl`
- **Purpose:** Generates RISC-V vector-crypto SHA-256 transform using Zvkb + Zvknh*.
- **Important symbols/config:** `sha256_block_data_order_zvkb_zvknha_or_zvknhb`, vector state reshaping via `vluxei8`/`vsuxei8`, rounds via `vsha2cl/vsha2ch/vsha2ms`, constants in `K256`.
- **Dependencies:** RVV with `VLEN>=128`, Zvkb, and Zvknha or Zvknhb extensions.
- **Integration role:** Hardware-accelerated vector SHA-256 backend for capable RISC-V CPUs.
- **Risks:** Hard ISA requirements; must never be selected without extension probing.
- **Study notes:** Good reference for vector-lane state packing/unpacking around cryptographic vector instructions.

### `sources/security/openssl/crypto/sha/asm/sha512-586.pl`
- **Purpose:** Generates 32-bit x86 SHA-512 transform with integer and MMX/SSE2/SSSE3 paths.
- **Important symbols/config:** `sha512_block_data_order`, `BODY_00_15_x86`, `BODY_00_15_sse2`; runtime SSE2/SSSE3 selection via `OPENSSL_ia32cap_P`; `K512` table.
- **Dependencies:** `x86asm.pl`, MMX/SSE2 instruction support.
- **Integration role:** Legacy x86 SHA-512 backend with runtime SIMD upgrade when available.
- **Risks:** MMX state handling (`emms`) correctness is critical; very dense hand-scheduled code is hard to modify safely.
- **Study notes:** Shows dual-maintenance burden of old scalar path plus SIMD path in one generator.

### `sources/security/openssl/crypto/sha/asm/sha512-armv4.pl`
- **Purpose:** Generates ARMv4 SHA-512 scalar code and ARMv7 NEON variant.
- **Important symbols/config:** `BODY_00_15`, NEON macros, `WORD64` with `HI/LO` mapping, runtime branch to `.LNEON` via `OPENSSL_armcap_P`.
- **Dependencies:** `arm-xlate.pl`, arch macros (`__ARM_ARCH__`, `__ARM_MAX_ARCH__`, `__KERNEL__`), endianness controls (`__ARMEL__`).
- **Integration role:** Covers older ARM scalar environments and newer NEON-capable systems from one source.
- **Risks:** 64-bit arithmetic synthesized from 32-bit regs is fragile; endian and ABI conditionals are easy regression points.
- **Study notes:** Useful for understanding pre-AArch64 SHA-512 implementation strategies.

### `sources/security/openssl/crypto/sha/asm/sha512-armv8.pl`
- **Purpose:** Unified ARMv8 generator for SHA-256 and SHA-512 (selected by output filename), with scalar/hardware/NEON paths.
- **Important symbols/config:** `$BITS/$SZ` mode switch, `$func`, ARM capability checks (`ARMV8_SHA256`, `ARMV8_SHA512`, `ARMV7_NEON`), hardware instruction emitters (`unsha256`, `unsha512`).
- **Dependencies:** `arm-xlate.pl`, AArch64 assembler, OpenSSL armcap symbol.
- **Integration role:** Main AArch64 SHA backend family with runtime dispatch and hardware acceleration support.
- **Risks:** Filename-driven mode selection can misgenerate if naming conventions break; multiple path families increase verification load.
- **Study notes:** Strong example of one generator producing both algorithm widths and multiple execution engines.

### `sources/security/openssl/crypto/sha/asm/sha512-c64xplus.pl`
- **Purpose:** Generates SHA-512 transform for TI C64x+ DSP.
- **Important symbols/config:** `_sha512_block_data_order`, circular buffer via AMR, endian aliases `KHI/KLO`, loops `loop0_15` and `loop16_79`, `K512`.
- **Dependencies:** TI DSP assembler/toolchain features and calling convention macros.
- **Integration role:** Performance backend for DSP-targeted OpenSSL deployments.
- **Risks:** AMR side effects and ISR preservation requirement; schedule is tightly tuned and difficult to alter.
- **Study notes:** Emphasizes DSP pipeline constraints (shift pair dominance) more than generic instruction count.

### `sources/security/openssl/crypto/sha/asm/sha512-ia64.pl`
- **Purpose:** Generates IA-64 SHA-256 or SHA-512 transform depending on output filename.
- **Important symbols/config:** `$func/$TABLE/$SZ` selected from filename, explicit IA-64 bundle scheduling, rotate helpers (`shrp`), endian-dependent input handling.
- **Dependencies:** IA-64 assembler semantics, optional HP-UX/GNU behavior branches.
- **Integration role:** Legacy Itanium high-performance backend.
- **Risks:** Highly specialized scheduling assumptions; maintainability is low; filename-mode selection is error-prone.
- **Study notes:** Valuable historical example of architecture-specific VLIW scheduling in cryptographic primitives.

### `sources/security/openssl/crypto/sha/asm/sha512-loongarch64.pl`
- **Purpose:** Generates LoongArch64 SHA-512 transform with scalar and optional LSX message-schedule acceleration.
- **Important symbols/config:** `$use_lsx`, symbol suffix (`_lsx` / `_la64v100`), `MSGSCHEDULE0/1`, `sha512_T1/T2`, `SHA512ROUND`, `K512`.
- **Dependencies:** LoongArch64 assembler; LSX extension for vector path.
- **Integration role:** Supplies LoongArch-specific SHA-512 implementations as separate ISA-targeted symbols.
- **Risks:** Requires correct external dispatch/build targeting; extension misuse causes runtime incompatibility.
- **Study notes:** Mirrors the SHA-256 LoongArch script structure, making cross-algorithm maintenance more consistent.

