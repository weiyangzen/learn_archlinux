# Research: sources/virtualization-containers/qemu/host/include/aarch64/host/crypto/aes-round.h

Source group: `group-036196-af07c10d3ca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/host/include/aarch64/host/crypto/aes-round.h`

- **Purpose:** AArch64 host-side AES round primitive wrappers using NEON/AES instructions, exposing inline helpers for encrypt/decrypt sub-steps (SubBytes/ShiftRows/MixColumns/AddRoundKey variants) with optional big-endian lane handling.
- **Important symbols/configuration:**
  - `HAVE_AES_ACCEL`: compile-time true with `__ARM_FEATURE_AES`, otherwise runtime-gated via `cpuinfo & CPUINFO_AES`.
  - `ATTR_AES_ACCEL`: adds `__attribute__((target("+crypto")))` when building generic binaries with `CONFIG_ARM_AES_BUILTIN` and no global AES target feature.
  - Instruction wrappers: `aes_accel_aese`, `aes_accel_aesd`, `aes_accel_aesmc`, `aes_accel_aesimc`, plus fused helpers `aes_accel_aese_mc` and `aes_accel_aesd_imc`.
  - Endianness helper: `aes_accel_bswap` (byte-reverses 128-bit state with `vqtbl1q_u8`).
  - Round APIs: `aesenc_MC_accel`, `aesenc_SB_SR_AK_accel`, `aesenc_SB_SR_MC_AK_accel`, `aesdec_IMC_accel`, `aesdec_ISB_ISR_AK_accel`, `aesdec_ISB_ISR_AK_IMC_accel`, `aesdec_ISB_ISR_IMC_AK_accel`.
- **Dependencies:**
  - `host/cpuinfo.h` for `cpuinfo`, `CPUINFO_AES`, `likely(...)`.
  - `<arm_neon.h>` for vector/AES intrinsics types (`uint8x16_t`, `vaeseq_u8`, etc.).
  - External types not defined here: `AESState`, `AESStateVec`.
- **Integration role:**
  - Provides the architecture-optimized backend for higher-level AES code paths in QEMU host crypto.
  - Balances portability and speed: uses intrinsics when available, otherwise inline asm with `.arch_extension aes`.
  - Handles big-endian representations explicitly by pre/post byte-swap around instructions that assume little-endian lane interpretation.
- **Risks/attention points:**
  - Endianness correctness is subtle; wrong `be` propagation can silently corrupt crypto results.
  - Runtime gating (`HAVE_AES_ACCEL`) must be honored by callers to avoid illegal instruction faults on unsupported CPUs.
  - Mixed compile/runtime feature strategy (`CONFIG_ARM_AES_BUILTIN`, target attributes, asm fallback) can be fragile across toolchains.
  - Fused helpers assume microarchitectural fusion benefit; performance gains may vary by CPU.
- **Study notes:**
  - Verify where `be` originates and how host/guest byte order contracts are defined.
  - Trace callers to confirm `HAVE_AES_ACCEL` dispatch happens before reaching these helpers.
  - Compare these helpers to non-AArch64 generic AES round implementations for semantic parity tests.

## FILE: `sources/virtualization-containers/qemu/host/include/aarch64/host/crypto/clmul.h`

- **Purpose:** AArch64 carry-less multiply (CLMUL/PMULL) helper for 64x64→128 operations, likely for GHASH/GCM-style finite-field math.
- **Important symbols/configuration:**
  - `HAVE_CLMUL_ACCEL`: compile-time true with `__ARM_FEATURE_AES`, else runtime check `cpuinfo & CPUINFO_PMULL`.
  - `ATTR_CLMUL_ACCEL`: same `target("+crypto")` mechanism as AES header when needed.
  - `clmul_64_accel(uint64_t n, uint64_t m)`: returns `Int128` via `vmull_p64` intrinsic or inline asm `pmull`.
- **Dependencies:**
  - `host/cpuinfo.h` for feature bits/gating.
  - `<arm_neon.h>` for `poly64_t`, `poly128_t`, and intrinsic.
  - External `Int128` type definition from broader codebase.
- **Integration role:**
  - Supplies a minimal, architecture-specific primitive that higher-level crypto code can call for polynomial multiplication.
  - Shares the same feature-detection/build model as AES acceleration, keeping dispatch behavior consistent across host crypto primitives.
- **Risks/attention points:**
  - Caller must respect runtime capability checks to avoid unsupported-instruction traps.
  - `__ARM_FEATURE_AES` is used as umbrella for PMULL availability in this file; this assumption must stay aligned with compiler/arch feature definitions.
  - Inline asm operand typing (`"w"(n)`, `"w"(m)`) relies on compiler handling scalar-to-SIMD register constraints correctly.
- **Study notes:**
  - Confirm all callsites gate with `HAVE_CLMUL_ACCEL` or equivalent dispatch.
  - Review associated GHASH/GCM implementation paths to validate byte-order and reduction logic around this raw multiply primitive.

