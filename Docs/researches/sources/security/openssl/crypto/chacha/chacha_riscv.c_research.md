# Research: sources/security/openssl/crypto/chacha/chacha_riscv.c

Source group: `group-026839-dd69dec50863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/chacha/build.info`

- **Purpose**: Build recipe for ChaCha20 objects in `libcrypto`, selecting C vs arch-specific assembly at configure/build time.
- **Important symbols/configuration**:
  - `LIBS=../../libcrypto`
  - Default: `$CHACHAASM=chacha_enc.c`
  - If asm enabled (`!$disabled{asm}`), per-arch overrides via `$CHACHAASM_<arch>`.
  - `riscv64` adds `chacha_riscv.c` plus asm files and sets `$CHACHADEF_riscv64=INCLUDE_C_CHACHA20`.
  - Final dispatch: `$CHACHAASM=$CHACHAASM_{asm_arch}` and `DEFINE[../../libcrypto]=$CHACHADEF`.
- **Dependencies**:
  - Perl asm generators in `asm/*.pl` for most architectures.
  - Object include-path tweaks for some targets (`INCLUDE[chacha-*.o]=..`).
- **Integration role**:
  - Controls which implementation provides `ChaCha20_ctr32` symbol on each platform.
  - Ensures RISC-V keeps C fallback (`ChaCha20_ctr32_c`) compiled alongside optimized dispatcher/asm.
- **Risks**:
  - Mis-set `asm_arch` or feature flags can silently pick slower or incompatible path.
  - Arch/OS conditionals (notably PPC AIX/macOS and riscv define injection) are easy regression points.
- **Study notes**:
  - Track symbol ownership per target: dispatcher C files (`chacha_ppc.c`, `chacha_riscv.c`) vs raw asm/C core.
  - `GENERATE[...]` entries document exactly which asm is generated vs checked-in source.

## `sources/security/openssl/crypto/chacha/chacha_enc.c`

- **Purpose**: Portable ChaCha20 core and CTR encrypt/decrypt routine; also acts as fallback implementation.
- **Important symbols/configuration**:
  - `chacha20_core(...)` (static): 20-round block function using `QUARTERROUND`.
  - `ChaCha20_ctr32(...)` or `ChaCha20_ctr32_c(...)` (name depends on `INCLUDE_C_CHACHA20`).
  - `ROTATE` macro may use RISC-V inline asm (`rori`/`roriw`) when Zbb/Zbkb is available.
  - Endianness path via `DECLARE_IS_ENDIAN` / `IS_LITTLE_ENDIAN`.
- **Dependencies**:
  - `internal/endian.h`, `crypto/chacha.h`, `crypto/ctype.h`.
  - Caller-supplied `key[8]` and `counter[4]` (state words).
- **Integration role**:
  - Base implementation for non-asm targets.
  - On riscv64 optimized builds, compiled as `ChaCha20_ctr32_c` fallback and called by dispatcher.
- **Risks**:
  - Counter increments only `input[12]` (32-bit block counter); overflow requires caller-managed split/rekey strategy.
  - Performance-sensitive; fallback path may be much slower than vector/asm paths.
- **Study notes**:
  - Uses standard sigma constants (`"expand 32-byte k"`).
  - Same function handles encryption/decryption (XOR keystream with input).

## `sources/security/openssl/crypto/chacha/chacha_ppc.c`

- **Purpose**: PPC runtime dispatcher choosing best ChaCha20 backend by CPU capability bits.
- **Important symbols/configuration**:
  - Public entry: `ChaCha20_ctr32(...)`.
  - Candidate backends: `..._int`, `..._vmx`, `..._vsx`, `..._vsx_p10`.
  - Capability checks via `OPENSSL_ppccap_P` with `PPC_ALTIVEC`, `PPC_CRYPTO207`, `PPC_BRD31`.
  - `PPC_BRD31` path excluded on AIX/macOS by preprocessor guard.
- **Dependencies**:
  - `arch/ppc_arch.h` for capability flags.
  - Backend implementations from asm/C objects selected by build system.
- **Integration role**:
  - Single stable symbol for callers; hides platform tuning behind runtime feature detection.
- **Risks**:
  - Incorrect capability detection could call unsupported instructions.
  - OS-specific exclusion means feature parity differs across PPC platforms.
- **Study notes**:
  - Dispatch order is highest capability first, then progressively older SIMD, then integer fallback.

## `sources/security/openssl/crypto/chacha/chacha_riscv.c`

- **Purpose**: RISC-V runtime dispatcher between vector-optimized ChaCha20 and portable C fallback.
- **Important symbols/configuration**:
  - Public entry: `ChaCha20_ctr32(...)`.
  - Optimized backends: `ChaCha20_ctr32_v_zbb(...)`, `..._v_zbb_zvkb(...)`.
  - Fallback call: `ChaCha20_ctr32_c(...)`.
  - Gating conditions: `len > CHACHA_BLK_SIZE`, `RISCV_HAS_ZBB()`, `riscv_vlen() >= 128`, and `inp/out` alignment to `sizeof(size_t)`.
- **Dependencies**:
  - `arch/riscv_arch.h` (feature probes, vector length).
  - Build-time `INCLUDE_C_CHACHA20` define (from `build.info`) to expose fallback symbol in `chacha_enc.c`.
- **Integration role**:
  - Bridges build-time multi-object setup into runtime CPU-path selection for RISC-V.
- **Risks**:
  - Alignment and length gates can force frequent fallback on unfavorable buffers/sizes.
  - Correctness/perf depend on accurate runtime ISA detection macros.
- **Study notes**:
  - `ZVKB` is treated as a higher-optimization refinement over `ZBB` path.
  - Explicit fallback keeps correctness on minimal RISC-V cores.

