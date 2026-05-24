# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/bits/wordsize.h

Source group: `group-003040-228ee353877c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/bits/wordsize.h`

**Purpose**
- Selects ABI word-size macros for SPARC builds at preprocess time.
- Drives whether libc headers treat the target as 64-bit or 32-bit and exposes related compatibility flags.

**Important symbols / configuration**
- `__WORDSIZE`
  - Set to `64` when `__arch64__` or `__sparcv9` is defined.
  - Otherwise set to `32`.
- 32-bit-only helper macros (defined only in the `__WORDSIZE == 32` branch):
  - `__WORDSIZE32_SIZE_ULONG 0`
  - `__WORDSIZE32_PTRDIFF_LONG 0`
- `__WORDSIZE_TIME64_COMPAT32`
  - Always set to `1`, signaling 32-bit compatibility expectations around time64 handling.

**Dependencies**
- Depends on compiler/target predefined macros:
  - `__arch64__`
  - `__sparcv9`
- No includes or runtime dependencies; purely preprocessor-level configuration consumed by other glibc headers.

**Integration role**
- This header is part of glibc’s architecture-specific `bits/` layer for `sparc64`.
- It provides foundational ABI constants that other headers/types rely on (`long`/pointer sizing assumptions and time-related compatibility behavior).

**Risks / gotchas**
- If toolchain target macros are missing or incorrect, `__WORDSIZE` can be misdetected, causing ABI/type-size mismatches.
- The 32-bit helper macros being hardcoded to `0` assume specific SPARC 32-bit ABI properties; changing ABI expectations elsewhere without updating this header could break consistency.
- `__WORDSIZE_TIME64_COMPAT32` being unconditional may be surprising if downstream code expects conditional behavior by ABI mode.

**Study notes**
- Verify where `__WORDSIZE` and `__WORDSIZE_TIME64_COMPAT32` are consumed in nearby glibc headers to understand concrete effects (type definitions, syscall wrappers, time APIs).
- Cross-check SPARC toolchain predefined macros in actual build environments to confirm branch selection.

