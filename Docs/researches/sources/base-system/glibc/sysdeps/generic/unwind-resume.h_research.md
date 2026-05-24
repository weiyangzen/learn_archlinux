# Research: sources/base-system/glibc/sysdeps/generic/unwind-resume.h

Source group: `group-002684-7af397fc292a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/generic/unwind-dw2.c`
- **Purpose:** Core DWARF2 call-frame unwinding engine: parses CIE/FDE metadata, computes CFA/register recovery, and exposes `_Unwind_*` context accessors used by exception handling/backtrace.
- **Important symbols/config:** `_Unwind_Context`, `_Unwind_FrameState`, `extract_cie_info`, `execute_cfa_program`, `uw_frame_state_for`, legacy `__frame_state_for`; macros `DWARF_FRAME_REGISTERS`, `PRE_GCC3_DWARF_FRAME_REGISTERS`, `STACK_GROWS_DOWNWARD`, `_LIBC` feature split.
- **Dependencies:** `dwarf2.h`, `unwind.h`, `unwind-pe.h`, `unwind-dw2-fde.h`, builtins (`__builtin_*`), optional `gthr.h`; relies on `_Unwind_Find_FDE` and pointer-encoding readers from `unwind-pe`.
- **Integration role:** Acts as the generic fallback/runtime implementation for unwinding state transitions; feeds personality/LSDA discovery and context install/resume flows (`unwind.inc` inclusion for shared unwinder entrypoints).
- **Risks:** Heavy reliance on trusted unwind metadata; many malformed-data paths call `abort` or fatal libc path. Fixed stack depth (`execute_stack_op` local stack[64]) and register-column assumptions can be portability/robustness hazards.
- **Study notes:** Distinguish `_LIBC` vs non-`_LIBC` code paths; CFA program interpretation is the semantic center. The `context->ra - 1` convention is important for call-site lookup correctness.

### `sources/base-system/glibc/sysdeps/generic/unwind-link.h`
- **Purpose:** Abstraction for dynamically binding glibc unwinding calls to external unwinder (`libgcc_s` or `libunwind`) in shared builds.
- **Important symbols/config:** `struct unwind_link`, `__libc_unwind_link_get`, `UNWIND_LINK_PTR`, `UNWIND_SONAME`, conditional fields via `HAVE_CC_WITH_LIBUNWIND`, `UNWIND_LINK_*` arch hooks.
- **Dependencies:** `unwind.h`, `unwind-arch.h`, `pointer_guard.h`, `unwind-resume.h`; uses pointer mangling/demangling in shared mode.
- **Integration role:** Central indirection layer so callers in glibc can call unwinder functions uniformly for static and shared builds.
- **Risks:** ABI/config mismatches across compiler/unwinder combinations; wrong function table population or demangling would break unwind at runtime.
- **Study notes:** Non-shared path returns dummy non-null link and uses direct symbol addresses, enabling single call-site logic.

### `sources/base-system/glibc/sysdeps/generic/unwind-pe.c`
- **Purpose:** Compilation unit that instantiates inline/STATIC definitions from `unwind-pe.h` under `_LIBC_DEFINITIONS`.
- **Important symbols/config:** `_LIBC_DEFINITIONS` define before including `unwind-pe.h`.
- **Dependencies:** `stdlib.h`, `unwind.h`, and all decoding helpers/macros in `unwind-pe.h`.
- **Integration role:** Produces concrete pointer-encoding helper symbols for libc unwinder internals.
- **Risks:** Minimal; correctness entirely tied to header implementation and macro gating.
- **Study notes:** This file is intentionally tiny; real logic is in header for ABI/link-compat reasons.

### `sources/base-system/glibc/sysdeps/generic/unwind-pe.h`
- **Purpose:** DWARF EH pointer-encoding definitions and decoders (`ULEB/SLEB`, encoded pointer size/base/value readers).
- **Important symbols/config:** `DW_EH_PE_*` constants; `size_of_encoded_value`, `read_uleb128`, `read_sleb128`, `read_encoded_value_with_base`, `read_encoded_value`, optional `NO_BASE_OF_ENCODED_VALUE`.
- **Dependencies:** `_Unwind_Context` accessors (`_Unwind_GetTextRelBase`, `_Unwind_GetDataRelBase`, `_Unwind_GetRegionStart`), libc visibility attributes under `_LIBC`.
- **Integration role:** Shared primitive for CIE/FDE parsing and LSDA/personality pointer decoding across unwinder code.
- **Risks:** Bad encoding or overflow can misdecode addresses; unknown encodings abort. Relocation-base handling must match architecture ABI exactly.
- **Study notes:** Key subtlety is base selection (`pcrel/textrel/datarel/funcrel`) and optional indirection bit processing.

### `sources/base-system/glibc/sysdeps/generic/unwind-resume.c`
- **Purpose:** Runtime forwarding stubs for `_Unwind_Resume`, personality, and selected `_Unwind_*` helpers via dynamic unwind link.
- **Important symbols/config:** `link()` fatal-check helper; `_Unwind_Resume` (unless arch override), `__gcc_personality_v0` path for libgcc, alternative libunwind forwarding set.
- **Dependencies:** `gnu/lib-names.h`, `unwind-link.h`, `unwind-resume.h`, `sysdep.h`, libc fatal path.
- **Integration role:** Bridges glibc EH API surface to whichever unwinder shared object is available.
- **Risks:** Missing unwinder DSOs cause fatal process termination; symbol-table mismatch between expected and actual unwinder implementation is high-impact.
- **Study notes:** Compile-time split on `HAVE_CC_WITH_LIBUNWIND` changes which symbol family is proxied.

### `sources/base-system/glibc/sysdeps/generic/unwind-resume.h`
- **Purpose:** Generic macro definitions for personality function signature and arch override flags for `_Unwind_Resume`.
- **Important symbols/config:** `PERSONALITY_PROTO`, `PERSONALITY_ARGS`, `HAVE_ARCH_UNWIND_RESUME` default `0`.
- **Dependencies:** `unwind-resume.c` and machine-specific sysdeps headers that may override.
- **Integration role:** Keeps personality forwarding ABI-consistent while allowing arch specialization.
- **Risks:** Incorrect machine override could silently desync personality call signature.
- **Study notes:** Treat as a contract header; tiny but ABI-critical.

### `sources/base-system/glibc/sysdeps/generic/unwind.h`
- **Purpose:** Public/generic unwind ABI declarations and core types based on IA-64 C++ ABI with portability adaptations.
- **Important symbols/config:** `_Unwind_Word/_Ptr/...` typedefs, `_Unwind_Reason_Code`, `_Unwind_Exception`, action flags (`_UA_*`), function prototypes for raise/resume/forced unwind/backtrace/context access.
- **Dependencies:** Compiler mode attributes (`__mode__`), external unwinder/runtime implementations.
- **Integration role:** Primary interface boundary between language runtimes, libc, and unwinder implementation.
- **Risks:** ABI drift here is catastrophic; layout/alignment of `_Unwind_Exception` and reason-code semantics must remain stable.
- **Study notes:** Comments explicitly mark ABI divergence points and compatibility constraints.

### `sources/base-system/glibc/sysdeps/generic/utmp-equal.h`
- **Purpose:** Shared helper to decide whether two `utmp` entries refer to the same logical record.
- **Important symbols/config:** `__utmp_equal`; matches only process-like `ut_type` values and compares `ut_id` when present, else `ut_line`.
- **Dependencies:** `utmp.h`, `utmp-private.h`, `string.h`.
- **Integration role:** Dedup/update matching primitive for utmp-manipulating routines.
- **Risks:** If `ut_id` is absent/fuzzy, fallback to `ut_line` can collide in edge cases (e.g., reused tty lines).
- **Study notes:** Gate on type class first prevents matching unrelated record types.

### `sources/base-system/glibc/sysdeps/generic/utmp-size.h`
- **Purpose:** Canonical expected serialized sizes for utmp-related on-disk structs in this generic 64-bit profile.
- **Important symbols/config:** `UTMP_SIZE 400`, `LASTLOG_SIZE 296`.
- **Dependencies:** Consumed by compatibility/validation code handling utmp/lastlog files.
- **Integration role:** Guards binary file format expectations across components.
- **Risks:** Platform mismatch or accidental struct layout changes break compatibility with existing files.
- **Study notes:** Values are policy constants, not derived at compile time.

### `sources/base-system/glibc/sysdeps/generic/uw-sigframe.h`
- **Purpose:** Documentation/contract header for architecture hooks to decode signal frames in SFrame-based unwinding.
- **Important symbols/config:** Expected macros `MD_DECODE_SIGNAL_FRAME(frame)` and `MD_DETECT_OUTERMOST_FRAME(frame)` returning `_URC_NO_REASON` on success.
- **Dependencies:** `sysdeps/generic/sframe.h` frame definition; arch-specific implementations.
- **Integration role:** Declares extension points for non-standard control-flow frames during backtracing/unwind.
- **Risks:** Missing/incorrect arch macro implementations lead to broken signal-frame unwinding and truncated or wrong backtraces.
- **Study notes:** Generic file provides no implementation, only required behavior.

### `sources/base-system/glibc/sysdeps/generic/xstatver.h`
- **Purpose:** Defines compatibility version constants for `xstat`/`mknod` struct-stat ABI selection.
- **Important symbols/config:** `_STAT_VER 0`, `_MKNOD_VER 0`.
- **Dependencies:** Used by compatibility wrappers choosing struct stat ABI flavor.
- **Integration role:** Simple version pin for generic target profile.
- **Risks:** Wrong constants would route calls to incompatible struct layouts.
- **Study notes:** Minimal header but participates in long-term stat ABI compatibility machinery.

