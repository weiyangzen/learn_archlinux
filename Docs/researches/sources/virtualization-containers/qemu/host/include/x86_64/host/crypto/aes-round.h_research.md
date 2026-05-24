# Research: sources/virtualization-containers/qemu/host/include/x86_64/host/crypto/aes-round.h

Source group: `group-036204-84b9e6fd623b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/host/include/x86_64/host/crypto/aes-round.h`

### Purpose
x86-64 host-side AES round-operation acceleration layer using AES-NI/SSSE3 intrinsics, exposed as `static inline` helpers for AES transform steps.

### Important symbols / configuration
- `HAVE_AES_ACCEL`
  - Compile-time `true` when `__AES__` and `__SSSE3__` are enabled.
  - Otherwise runtime-gated via `likely(cpuinfo & CPUINFO_AES)`.
- `ATTR_AES_ACCEL`
  - Empty when already compiling with AES/SSSE3.
  - Else function-level target attribute: `target("aes,ssse3")`.
- `aes_accel_bswap(__m128i x)`
  - Byte-lane shuffle helper for endianness conversion path (`be` flag).
- Round helpers (all `static inline`, `ATTR_AES_ACCEL`):
  - Encrypt-side: `aesenc_MC_accel`, `aesenc_SB_SR_AK_accel`, `aesenc_SB_SR_MC_AK_accel`
  - Decrypt-side: `aesdec_IMC_accel`, `aesdec_ISB_ISR_AK_accel`, `aesdec_ISB_ISR_AK_IMC_accel`, `aesdec_ISB_ISR_IMC_AK_accel`
- Data model assumptions:
  - `AESState` contains vector field `v`, castable to/from `__m128i` via `AESStateVec`.

### Dependencies
- Internal: `host/cpuinfo.h` (`cpuinfo`, `CPUINFO_AES`, `likely`).
- ISA intrinsics: `<immintrin.h>` (`_mm_aes*`, `_mm_shuffle_epi8`, `_mm_setzero_si128`).
- External types not defined here: `AESState`, `AESStateVec`.

### Integration role
Acts as the x86-optimized backend for AES state-round primitives likely consumed by higher-level crypto code. The `be` switch suggests same round helpers are reused for multiple state byte-order conventions.

### Risks
- Correctness depends on `be` handling and exact byte shuffle mapping; any mismatch breaks interoperability.
- Runtime gating must be respected by callers when binary is not globally compiled with AES/SSSE3.
- Type-punning/casting between `AESStateVec` and `__m128i` relies on layout guarantees from external definitions.

### Study notes
- Verify where `HAVE_AES_ACCEL` is checked before calling these helpers in non-AES baseline builds.
- Confirm `aes_accel_bswap` behavior against expected AES state layout in the broader code.
- Map each helper name suffix (`SB/SR/MC/AK/IMC/ISB/ISR`) to AES step order used elsewhere.

---

## FILE: `sources/virtualization-containers/qemu/host/include/x86_64/host/crypto/clmul.h`

### Purpose
x86-64 host-side carry-less multiply acceleration wrapper for 64-bit operands (GF(2) polynomial multiply), returning 128-bit product.

### Important symbols / configuration
- `HAVE_CLMUL_ACCEL`
  - Compile-time `true` with `__PCLMUL__`.
  - Else runtime-gated via `likely(cpuinfo & CPUINFO_PCLMUL)`.
- `ATTR_CLMUL_ACCEL`
  - Empty or function-level `target("pclmul")`.
- `clmul_64_accel(uint64_t n, uint64_t m) -> Int128`
  - Uses `_mm_clmulepi64_si128(..., imm=0)` on low 64-bit lanes.
  - Returns via union reinterpretation `{ __m128i v; Int128 s; }`.

### Dependencies
- Internal: `host/cpuinfo.h` (`cpuinfo`, `CPUINFO_PCLMUL`, `likely`).
- ISA intrinsics: `<immintrin.h>` (`_mm_clmulepi64_si128`, `_mm_set_epi64x`).
- External type: `Int128`.

### Integration role
Provides a minimal optimized primitive likely used by GHASH/GCM or other GF(2^n) routines in the host crypto path, abstracting direct intrinsic usage.

### Risks
- Requires correct caller gating on CPUs lacking PCLMUL when not globally compiled for it.
- Union-based bit reinterpretation assumes `Int128` binary layout compatibility with `__m128i`.
- Endianness/bit-order semantics are not documented in this header; higher layers must align expectations.

### Study notes
- Trace `Int128` definition to confirm representation and portability assumptions.
- Locate call sites to confirm operand ordering and reduction logic (this function only multiplies, no modular reduction).


