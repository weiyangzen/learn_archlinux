# Research: sources/base-system/glibc/sysdeps/wordsize-64/bits/wordsize.h

Source group: `group-003216-a312a1e97173`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/bits/wordsize.h`

### Purpose
Defines core ABI-width macros for 64-bit glibc targets. This header is a low-level configuration point used by other glibc headers to select type sizes, structure layouts, and compatibility behavior.

### Important symbols / configuration
- `__WORDSIZE 64`
  - Declares native machine word size as 64 bits for this sysdeps variant.
  - Commonly influences `long`/pointer-related assumptions across libc internals and consumers of glibc headers.
- `__WORDSIZE_TIME64_COMPAT32 0`
  - Indicates no 32-bit `time_t` compatibility mode is expected in this configuration path.
  - Signals that time64 handling does not need compat-32 special casing here.

### Dependencies
- No includes in this file; it is dependency-light by design.
- Semantically depends on glibc sysdeps selection machinery choosing the correct `wordsize-64` path for the target architecture.

### Integration role
- Acts as a foundational compile-time contract for higher-level headers in `bits/` and other glibc internals.
- Incorrect values would cascade into ABI mismatches (type sizes, struct packing, syscall wrappers, time-related interfaces).

### Risks
- ABI breakage risk if this header is selected for the wrong target or macros are altered inconsistently with the rest of sysdeps.
- Time interface inconsistency risk if `__WORDSIZE_TIME64_COMPAT32` disagrees with kernel/userspace expectations in mixed-ABI environments.
- Because it is tiny and global in effect, even one-bit policy mistakes can have repository-wide impact.

### Study notes
- Treat as architecture policy, not feature logic.
- To understand downstream impact, trace where `__WORDSIZE` and `__WORDSIZE_TIME64_COMPAT32` are consumed in `bits/types*.h`, time headers, and syscall ABI conditionals.
- Compare with corresponding 32-bit `bits/wordsize.h` variants to map compat differences.

