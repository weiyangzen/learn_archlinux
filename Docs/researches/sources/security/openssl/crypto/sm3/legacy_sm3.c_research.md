# Research: sources/security/openssl/crypto/sm3/legacy_sm3.c

Source group: `group-026925-6ee163b809b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/sm3/build.info`
- **Purpose**: Build recipe for SM3 within `libcrypto`, selecting C-only vs arch-accelerated implementations and wiring generated assembly sources.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`: targets OpenSSL `libcrypto`.
  - Conditional gates: `!$disabled{sm3}` and `!$disabled{asm}`.
  - Per-arch source vars: `$SM3ASM_aarch64`, `$SM3ASM_riscv64`, `$SM3ASM_x86_64`.
  - Per-arch macro var: `$SM3DEF_* = OPENSSL_SM3_ASM`.
  - Target dispatch via `$target{asm_arch}` into `$SM3ASM` / `$SM3DEF`.
  - `SOURCE[...] = sm3.c legacy_sm3.c $SM3ASM`; `DEFINE[...] = $SM3DEF`.
  - `GENERATE[...]` rules for `.S` from Perl scripts (`asm/*.pl`).
- **Dependencies**: OpenSSL unified build system templating, target architecture metadata, Perl asm generators.
- **Integration role**: Central switchboard that decides whether runtime can use hardware-backed SM3 paths by compiling in asm and defining `OPENSSL_SM3_ASM`.
- **Risks**:
  - Misdetected `asm_arch` can silently drop acceleration.
  - Generator/script mismatch can break platform builds.
  - Adding new arch requires coordinated source + macro + generate rules.
- **Study notes**: Pair with `sm3_local.h` and arch-specific files to understand compile-time vs runtime dispatch layers.

## `sources/security/openssl/crypto/sm3/legacy_sm3.c`
- **Purpose**: Exposes legacy digest descriptor entrypoint `EVP_sm3()` for EVP layer compatibility.
- **Important symbols/config**:
  - Static `EVP_MD sm3_md` with:
    - `NID_sm3`
    - `NID_sm3WithRSAEncryption`
    - `SM3_DIGEST_LENGTH`
    - `EVP_ORIG_GLOBAL`
    - `SM3_CBLOCK`
  - `const EVP_MD *EVP_sm3(void)` returns `&sm3_md`.
- **Dependencies**: `crypto/evp.h`, `internal/sm3.h`, legacy EVP method model.
- **Integration role**: Registers SM3 metadata into EVP API surface used by older/global-method flows.
- **Risks**:
  - Legacy/static method structures can diverge from provider-based behavior if not kept aligned.
- **Study notes**: Useful for tracing old EVP call paths; digest computation logic is elsewhere (`sm3.c`/common md32 code).

## `sources/security/openssl/crypto/sm3/sm3.c`
- **Purpose**: Core software SM3 compression implementation and state initialization.
- **Important symbols/config**:
  - `ossl_sm3_init(SM3_CTX *c)`: zeroes context and sets IV words `SM3_A..SM3_H`.
  - `ossl_sm3_block_data_order(...)`: block compression loop over `num` 512-bit blocks.
  - Uses `HOST_c2l` for big-endian word load and macros `R1`, `R2`, `EXPAND` for 64 rounds.
  - Final feed-forward: `ctx->A..H ^= A..H`.
- **Dependencies**: `sm3_local.h` macro framework; `MD32_REG_T`; endian/load helpers from internal cryptlib stack.
- **Integration role**: Baseline portable SM3 path; also fallback when hardware/asm paths unavailable.
- **Risks**:
  - Macro-heavy unrolled rounds are hard to audit and easy to break during edits.
  - Side effects/order in macro expansions demand strict compiler/UB awareness.
- **Study notes**: Read together with `sm3_local.h` macro definitions; verify against SM3 spec round constants/boolean functions when reviewing correctness.

## `sources/security/openssl/crypto/sm3/sm3_local.h`
- **Purpose**: Internal SM3 wiring header defining algorithm macros, dispatch selection, and md32 integration glue.
- **Important symbols/config**:
  - Hash framework mapping (`HASH_CTX`, `HASH_UPDATE`, `HASH_FINAL`, etc.) consumed by `md32_common.inc`.
  - `HASH_MAKE_STRING` serializes internal state words to digest output.
  - Compile-time accel hook under `OPENSSL_SM3_ASM`; per-arch `HWSM3_CAPABLE` checks:
    - ARM64: `OPENSSL_armcap_P & ARMV8_SM3`
    - RISC-V64: enabled when CPUID object path is compiled
    - x86_64: capability bits from `OPENSSL_ia32cap_P`
  - `HASH_BLOCK_DATA_ORDER` chooses hw vs software at runtime.
  - Core SM3 primitives: `P0`, `P1`, `FF0/1`, `GG0/1`, `EXPAND`, `RND`, `R1`, `R2`, IV constants.
  - Optional RISC-V inline asm overrides for `P0/P1` when `__riscv_zksh`.
- **Dependencies**: `internal/cryptlib.h`, `internal/sm3.h`, arch capability headers, `crypto/md32_common.inc`.
- **Integration role**: The key abstraction layer joining generic digest framework with SM3-specific math and platform dispatch.
- **Risks**:
  - Capability macro conditions are platform-fragile.
  - Inline asm and fallback macros must stay behaviorally identical.
  - Any macro change can impact both correctness and constant-time/performance characteristics.
- **Study notes**: This is the best single file to understand control-plane decisions (compile/runtime dispatch) plus SM3 round-function definitions.

## `sources/security/openssl/crypto/sm3/sm3_riscv.c`
- **Purpose**: RISC-V runtime dispatcher for SM3 choosing among vector crypto (`zvksh`), bitmanip (`zbb`), or scalar C fallback.
- **Important symbols/config**:
  - Exported `ossl_hwsm3_block_data_order(...)`.
  - Dispatch order:
    1. `RISCV_HAS_ZVKB_AND_ZVKSH()` and `riscv_vlen() >= 128` -> `ossl_hwsm3_block_data_order_zvksh`
    2. `RISCV_HAS_ZBB()` -> `ossl_sm3_block_data_order_zbb`
    3. else -> `ossl_sm3_block_data_order`
- **Dependencies**: `internal/sm3.h`, `arch/riscv_arch.h`, external asm/C symbols for `zvksh` and `zbb` paths.
- **Integration role**: Runtime bridge between compile-in RISC-V accelerated objects and portable implementation.
- **Risks**:
  - ISA detection correctness directly affects safety/performance (wrong positive could call unsupported instructions).
  - Presence of `<stdio.h>` appears unused; potential hygiene issue.
- **Study notes**: Compare with `build.info` RISC-V source list to map each called symbol to generated/object files and ensure link completeness.

