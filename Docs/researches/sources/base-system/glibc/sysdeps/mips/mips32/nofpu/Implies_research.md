# Research: sources/base-system/glibc/sysdeps/mips/mips32/nofpu/Implies

Source group: `group-002829-8b4995655411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/mips32/nofpu/Implies`

**Purpose**
- Declares an implicit sysdeps dependency for the MIPS32 `nofpu` variant in glibc.
- The single entry `ieee754/soft-fp` tells glibc’s sysdeps resolver to include software floating-point support code.

**Important symbols/configuration**
- File type is configuration metadata (`Implies`), not executable code.
- Key config token:
  - `ieee754/soft-fp`: selects IEEE-754 soft-float implementation paths.

**Dependencies**
- Depends on glibc sysdeps selection logic that parses `Implies` files during configuration/build.
- Pulls in sources under `sysdeps/ieee754/soft-fp` for floating-point operations when no hardware FPU is available.

**Integration role**
- Acts as a bridge from architecture-specific target (`mips32/nofpu`) to shared soft-float infrastructure.
- Ensures no-FPU MIPS builds get required FP routines from common IEEE754 software backend.

**Risks / caveats**
- Performance risk: soft-float is significantly slower than hardware FPU paths.
- ABI/config mismatch risk if toolchain or target settings expect hard-float while this path enforces soft-float support.
- Correctness depends on full soft-fp coverage for operations used by libc/runtime paths.

**Study notes**
- Compare with nearby MIPS `Implies` files (FPU-enabled variants) to understand selection differences.
- Trace how `Implies` entries are consumed in glibc’s sysdeps resolution order.
- Review `ieee754/soft-fp` implementations relevant to MIPS calling conventions and exception behavior.

