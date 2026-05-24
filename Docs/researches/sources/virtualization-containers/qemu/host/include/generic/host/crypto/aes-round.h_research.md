# Research: sources/virtualization-containers/qemu/host/include/generic/host/crypto/aes-round.h

Source group: `group-036198-a592866fa6bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/host/include/generic/host/crypto/aes-round.h`

### Purpose
Generic host fallback declaration header indicating **no host AES round acceleration** is available for this build target.

### Important symbols / configuration
- `HAVE_AES_ACCEL false`: compile-time feature flag advertising acceleration absence.
- `ATTR_AES_ACCEL`: defined empty (no special function attributes on generic path).
- Declared accel entry points that are intentionally unusable here:
  - Encrypt-side: `aesenc_MC_accel`, `aesenc_SB_SR_AK_accel`, `aesenc_SB_SR_MC_AK_accel`
  - Decrypt-side: `aesdec_IMC_accel`, `aesdec_ISB_ISR_AK_accel`, `aesdec_ISB_ISR_AK_IMC_accel`, `aesdec_ISB_ISR_IMC_AK`
- Each declaration is annotated with `QEMU_ERROR("unsupported accel")`, signaling hard compile/use-time rejection if called in this configuration.

### Dependencies
- Types/macros required but not defined in-file:
  - `AESState`
  - `bool`
  - `QEMU_ERROR(...)`
- Depends on include-selection logic elsewhere choosing this `generic/host/...` header when no architecture-specific acceleration header applies.

### Integration role
Acts as a **capability contract** for shared crypto code:
- Exposes the same accel API surface as optimized backends.
- Forces callers to gate usage via `HAVE_AES_ACCEL` and use software AES fallback when false.

### Risks
- If callers invoke these functions without feature checks, build/runtime integration fails (by design).
- Empty `ATTR_AES_ACCEL` can hide attribute expectations if code assumes optimization/target attributes exist in all variants.

### Study notes
- Verify call sites use `#if HAVE_AES_ACCEL` (or equivalent) before accel path selection.
- Compare with arch-specific `host/crypto/aes-round.h` variants to map the full accel ABI and expected semantics of each round-composition function.

---

## `sources/virtualization-containers/qemu/host/include/generic/host/crypto/clmul.h`

### Purpose
Generic host fallback declaration header indicating **no carry-less multiply (CLMUL) acceleration** support.

### Important symbols / configuration
- `HAVE_CLMUL_ACCEL false`: feature flag disabling accelerated CLMUL path.
- `ATTR_CLMUL_ACCEL`: empty attribute macro for generic target.
- `clmul_64_accel(uint64_t, uint64_t) -> Int128` declared with `QEMU_ERROR("unsupported accel")`.

### Dependencies
- External types/macros:
  - `Int128`
  - `uint64_t`
  - `QEMU_ERROR(...)`
- Included through host crypto abstraction layer that swaps in generic vs optimized implementations.

### Integration role
Provides a uniform accel API symbol while enforcing that generic builds must route CLMUL operations to non-accelerated software implementations.

### Risks
- Unguarded calls to `clmul_64_accel` in this config will fail integration (intended fail-fast behavior).
- Mismatch risk if higher-level crypto code assumes CLMUL availability independent of `HAVE_CLMUL_ACCEL`.

### Study notes
- Audit GHASH/GCM or polynomial-multiply call paths for strict gating on `HAVE_CLMUL_ACCEL`.
- Cross-read architecture-specific `clmul.h` to confirm expected operand/result conventions (`Int128` layout/endianness handling).

