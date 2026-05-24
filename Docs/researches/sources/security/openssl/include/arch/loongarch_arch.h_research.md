# Research: sources/security/openssl/include/arch/loongarch_arch.h

Source group: `group-027018-657e7c854283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/include/arch/arm_arch.h`
- **Purpose:** Central ARM/AArch64 architecture normalization and capability surface for OpenSSL C/asm dispatch.
- **Key symbols/config:** `__ARM_ARCH__` derivation logic; optional `__ARM_MAX_ARCH__` constraints; runtime globals `OPENSSL_armcap_P`, `OPENSSL_arm_midr`, `OPENSSL_armv8_rsa_neonized`; capability bits (`ARMV8_AES`, `ARMV8_SHA3`, `ARMV9_SVE2`, etc.).
- **CPU identification layer:** MIDR implementer/part constants and helpers (`MIDR_PARTNUM`, `MIDR_IMPLEMENTER`, `MIDR_IS_CPU_MODEL`) enable model-specific tuning/workarounds.
- **Asm integration:** AArch64 BTI/PAC support macros emit `.note.gnu.property` and define call/return hardening instruction aliases (`AARCH64_SIGN_LINK_REGISTER`, `AARCH64_VALIDATE_LINK_REGISTER`).
- **Dependencies:** Compiler predefined macros (`__GNUC__`, `__aarch64__`, `__ARM_ARCH_*`), assembler mode (`__ASSEMBLER__`), endian defines, ELF GNU property conventions.
- **Risks:** Architecture-detection branches are brittle across toolchains; `__ARM_MAX_ARCH__` mismatches can fail builds; feature-bit correctness depends on probe code elsewhere.

## `sources/security/openssl/include/arch/loongarch_arch.h`
- **Purpose:** Minimal LoongArch capability declarations for runtime feature gating.
- **Key symbols/config:** `OPENSSL_loongarch_hwcap_P`, `LOONGARCH_HWCAP_LSX`, `LOONGARCH_HWCAP_LASX`.
- **Dependencies:** External hwcap population code (not in this file).
- **Integration role:** Lets crypto code choose LSX/LASX-optimized implementations.
- **Risks:** Very small surface; main risk is bit-definition drift vs kernel/userland hwcap ABI.

## `sources/security/openssl/include/arch/mips_arch.h`
- **Purpose:** Normalize MIPS ISA revision macros and abstract multiply-result instruction differences.
- **Key symbols/config:** Backfill `_MIPS_ARCH_MIPS32R2`/`_MIPS_ARCH_MIPS64R2` for newer revisions; macro wrappers for `dmultu/multu/mflo/mfhi` with R6-specific replacements (`mulu/muhu/dmulu/dmuhu`).
- **Dependencies:** Toolchain-provided `_MIPS_ARCH_*` and `__mips_smartmips`.
- **Integration role:** Shared asm compatibility shim so crypto assembly can compile across MIPS generations.
- **Risks:** Macro renaming of instruction mnemonics is easy to misuse/debug incorrectly; relies on accurate compiler ISA defines.

## `sources/security/openssl/include/arch/ppc_arch.h`
- **Purpose:** PPC runtime capability bit definitions and exported capability word.
- **Key symbols/config:** `OPENSSL_ppccap_P`; flags like `PPC_ALTIVEC`, `PPC_CRYPTO207`, `PPC_MFTB`.
- **Important note in file:** Flags reflect OpenSSL performance preferences, not pure hardware truth.
- **Integration role:** Dispatch/tuning gate for PPC crypto paths.
- **Risks:** Semantic ambiguity of flags can cause wrong assumptions in new code (capability vs preference).

## `sources/security/openssl/include/arch/riscv_arch.def`
- **Purpose:** X-macro registry of RISC-V extensions, internal bit positions, and Linux hwprobe mapping.
- **Key symbols/config:** `RISCV_DEFINE_CAP(NAME, INDEX, BIT, HWPROBE_KEY, HWPROBE_VALUE)` rows for scalar/vector crypto extensions (`ZBB`, `ZKNE`, `V`, `ZV*`, etc.).
- **Dependencies:** Linux `asm/hwprobe.h` numeric key/value semantics (values copied literally for compatibility with older headers).
- **Integration role:** Single source of truth reused to generate arrays, accessors, and metadata in `riscv_arch.h`.
- **Risks:** Must stay synchronized with kernel extension reporting and with all X-macro consumers; index/bit allocation errors are high-impact.

## `sources/security/openssl/include/arch/riscv_arch.h`
- **Purpose:** RISC-V capability framework: storage, generated predicates, metadata, and optional hwprobe integration.
- **Key symbols/config:** `OPENSSL_riscvcap_P[]`, generated `RISCV_HAS_*()` accessors, `RISCV_capabilities[]`, `kRISCVNumCaps`, `riscv_vlen()`.
- **Linux/hwprobe path:** Under Linux non-FIPS and when headers/syscall are present, enables `OSSL_RISCV_HWPROBE`, `OPENSSL_riscv_hwcap_P`, `VECTOR_CAPABLE`, vector-dependent range macros.
- **X-macro pattern:** Re-includes `riscv_arch.def` multiple times with different `RISCV_DEFINE_CAP` bodies (counting, declarations, definitions, predicates, metadata).
- **Integration role:** Core capability API used by RISC-V optimized crypto implementations and env/probe override mechanisms.
- **Risks:** Preprocessor-heavy design is fragile to refactors; macro/function name shadowing (notably `RISCV_HAS_ZVKB`) is subtle; portability depends on compiler support for `__has_include` and Linux-only probing paths.

## `sources/security/openssl/include/arch/s390x_arch.h`
- **Purpose:** Full s390x crypto-acceleration interface: instruction wrappers, capability structure, function/facility constants.
- **Key symbols/config:** Instruction entry points (`s390x_kimd`, `s390x_kma`, `s390x_pcc`, `s390x_kdsa`, curve mul helpers); `OPENSSL_s390xcap_P` struct with STFLE/QUERY results; many facility bits/function codes/register flags.
- **Dependencies:** `crypto/bn.h`, Linux/GCC visibility attributes, s390x instruction ABI semantics.
- **Integration role:** Bridges OpenSSL algorithms to IBM Z hardware instructions for hash, cipher, RNG, ECC/EdDSA acceleration; exposes offsets for asm access.
- **Risks:** Large constant surface is error-prone (wrong FC/bit => silent misdispatch); ABI/packing assumptions between C and asm must remain exact.

## `sources/security/openssl/include/arch/sparc_arch.h`
- **Purpose:** SPARC capability flags plus PIC/GOT and stack-model assembler helper macros for 32/64-bit builds.
- **Key symbols/config:** `OPENSSL_sparcv9cap_P[2]`; SPARCV9 feature bits; CFR opcode-support bits; PIC thunk/setup macros; `SPARC_LOAD_ADDRESS*`, `LDPTR`, `STACK_FRAME`, `STACK_BIAS`.
- **Dependencies:** Sun/ GCC predefines (`__SUNPRO_C`, `__sparcv9`, `__arch64__`, `OPENSSL_PIC`, `__PIC__`) and SPARC asm conventions.
- **Integration role:** Shared asm portability layer used by SPARC crypto assembly for symbol resolution, calling convention, and feature checks.
- **Risks:** Conditional asm macro paths are complex; incorrect PIC/arch-mode selection can break relocation or calling behavior, especially across toolchains.

