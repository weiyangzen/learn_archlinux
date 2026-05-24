# Research: sources/gaming/wine/dlls/ntdll/make_errors

Source group: `group-019239-f32a370cb24a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/make_errors`

- **Purpose**: Perl code generator for `dlls/ntdll/error.h` NTSTATUS→Win32 error conversion tables and lookup function (`map_status`).
- **Important symbols/config**:  
  - `%error_map`: authoritative manual override list (status/error name pairs).  
  - `read_status()` parses `include/ntstatus.h` for `#define ... ((NTSTATUS)0x...)`.  
  - `read_error()` parses `include/winerror.h` across multiple macro forms (hex, decimal, typed typedef-style macros).  
  - `build_ranges()` compacts sparse mappings into range blocks; fills gaps with `ERROR_MR_MID_NOT_FOUND`.  
  - `print_ranges()` emits `error_map[]`, range `table[]`, and binary-search `map_status()`.  
  - `-l` mode prints symbolic map view for maintenance/review.
- **Dependencies**: Perl runtime; Wine headers `include/ntstatus.h`, `include/winerror.h`; output target `dlls/ntdll/error.h`.
- **Integration role**: Build-time/codegen utility that keeps ntdll runtime status mapping table synchronized with header constants while preserving custom mapping policy in `%error_map`.
- **Risks**:  
  - Regex-based header parsing can miss new macro styles.  
  - Manual `%error_map` drift can cause semantic mismatches with Windows behavior.  
  - Blindly rewrites `error.h` after marker comment; marker changes break generation.  
  - Numeric fallback behavior (`get_error`, `get_status_name`) can hide missing symbolic definitions.
- **Study notes**: Verify generated `error.h` diff after header updates; run `make_errors -l` to audit unresolved/misnamed mappings; compare selected mappings against Windows behavior for compatibility-sensitive domains (RPC, TPM, graphics, storage).

## FILE: `sources/gaming/wine/dlls/ntdll/math.c`

- **Purpose**: Implements a small set of math-related ntdll exports and i386 compiler-helper entry points.
- **Important symbols/config**:  
  - `math_error(...)`: currently no-op passthrough returning `retval`.  
  - `abs(int)`: local implementation (`i >= 0 ? i : -i`).  
  - `__i386__` block provides `_CIcos`, `_CIlog`, `_CIpow`, `_CIsin`, `_CIsqrt`, `_ftol`.  
  - `FPU_DOUBLE` / `FPU_DOUBLES` macros pop x87 stack operands via inline asm (`fstpl`), matching old x87 calling conventions.
- **Dependencies**: `math.h` (`cos/log/pow/sin/sqrt`), `float.h`; Wine headers `ntstatus.h`, `ntdll_misc.h`; GCC-style inline asm on i386.
- **Integration role**: Supplies ntdll-exported math symbols expected by some binaries/toolchains, forwarding actual math ops to C runtime/libm while preserving ABI-specific entry behavior on 32-bit x86.
- **Risks**:  
  - `abs(INT_MIN)` overflow/UB follows C integer limits.  
  - i386 asm path assumes x87 stack state/calling convention correctness.  
  - `math_error` does not set errno/status or raise structured errors.  
  - Non-i386 builds omit `_CI*`/`_ftol`, so availability is architecture-conditional.
- **Study notes**: Cross-check exported symbol list in ntdll spec files; validate `_CI*` behavior with compiler-generated callers on 32-bit targets; confirm whether `math_error` is intentionally inert or a compatibility placeholder.

