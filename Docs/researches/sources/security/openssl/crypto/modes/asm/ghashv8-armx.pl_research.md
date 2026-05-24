# Research: sources/security/openssl/crypto/modes/asm/ghashv8-armx.pl

Source group: `group-026895-11e700383203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/modes/asm/ghashv8-armx.pl`

**Purpose**
- Perl “perlasm” generator for OpenSSL’s ARMv8 GHASH implementation used by AES-GCM.
- Emits optimized assembly for both AArch64 and AArch32 paths using PMULL/NEON, including:
  - `gcm_init_v8` (precompute/twist `H` table),
  - `gcm_gmult_v8` (single GHASH multiply/update),
  - `gcm_ghash_v8` (stream GHASH),
  - `gcm_ghash_v8_4x` (AArch64 4-block aggregated fast path).

**Important symbols/configuration**
- CLI handling:
  - `$flavour`: target style/arch mode selector.
  - `$output`: output file target.
- Translator discovery/invocation:
  - Locates `arm-xlate.pl`, pipes generated code into it.
- Key register aliases:
  - Args: `$Xi` (`x0`), `$Htbl` (`x1`), `$inp` (`x2`), `$len` (`x3`), plus vector temporaries.
- Compile-time guards and mode switches:
  - `#if __ARM_MAX_ARCH__>=7`
  - AArch64: `.arch armv8-a+crypto`
  - AArch32: `.fpu neon`, Thumb2/ARM encoding helpers.
- Endianness handling:
  - `__ARMEB__` checks; uses `vrev64.8`/rotations to normalize byte order.
- GHASH reduction constant:
  - Builds `0xe1 << 57` into `xC2` (GF(2^128) reduction polynomial support).

**Dependencies**
- Perl runtime.
- `arm-xlate.pl` (OpenSSL perlasm translation layer).
- `arch/arm_arch.h`.
- Toolchain/assembler support for ARM crypto instructions; on 32-bit, raw opcode emission (`INST(...)`) is used for PMULL when assembler syntax support is limited.

**Integration role**
- Backend codegen unit in OpenSSL’s `crypto/modes` path for GCM authentication on ARM.
- Produces architecture-tuned assembly consumed by build system; runtime dispatch elsewhere in OpenSSL selects this path on capable CPUs.
- `Htable` layout is intentionally opaque and internal to these routines for performance flexibility.

**Risks**
- High-maintenance, regex-heavy codegen/translation pipeline; small edits can break one arch path silently.
- Subtle ABI/endian hazards (AArch32 callee-saved NEON handling, byte-rotation conventions).
- Complex modulo-scheduled loops and tail paths (`.Lodd_tail_v8`, `.Lone/.Ltwo/.Lthree`) are correctness-sensitive.
- 32-bit raw instruction encoding for PMULL is brittle across assemblers/toolchains.
- Side-channel profile appears length/control-flow dependent rather than data-dependent in core math, but constant-time properties should still be validated at integration level.

**Study notes**
- Track recurring pattern: Karatsuba pre-process → PMULL partial products → Karatsuba recombine → two-phase reduction.
- Compare 2x aggregation (`Loop_mod2x_v8`) vs AArch64 4x aggregation (`Loop4x`) to understand throughput gains.
- The bottom post-processing blocks are crucial:
  - AArch64 branch rewrites legacy mnemonics/register forms to modern syntax.
  - AArch32 branch rewrites back and injects encoded PMULL instructions.

