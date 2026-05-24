# Research: sources/gaming/wine/libs/unwind/include/__libunwind_config.h

Source group: `group-020250-45a0357bee76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/unwind/include/__libunwind_config.h`
- **Purpose:** Central compile-time target configuration for libunwind internals: picks active architecture, unwind model hints, and fixed storage sizes used by public structs.
- **Important symbols/configuration:**
  - `_LIBUNWIND_ARM_EHABI` enabled for ARM when not using SJLJ/DWARF/SEH.
  - Per-arch max DWARF register constants (`_LIBUNWIND_HIGHEST_DWARF_REGISTER_*`).
  - `_LIBUNWIND_IS_NATIVE_ONLY` branch selects one concrete target from compiler macros (`__x86_64__`, `__aarch64__`, etc.), defines `_LIBUNWIND_TARGET_*`, `_LIBUNWIND_CONTEXT_SIZE`, `_LIBUNWIND_CURSOR_SIZE`, and active `_LIBUNWIND_HIGHEST_DWARF_REGISTER`.
  - Non-native-only branch enables all targets with worst-case sizes (`CONTEXT_SIZE=167`, `CURSOR_SIZE=179`, highest reg `287`).
- **Dependencies:** Relies entirely on compiler/ABI/platform predefines (`__arm__`, `_WIN64`, `_MIPS_SIM`, `__SEH__`, etc.); consumed by `libunwind.h` and `unwind.h`.
- **Integration role:** Defines ABI-critical layout parameters for `unw_context_t`/`unw_cursor_t` and controls which register sets/error codes/features are compiled in downstream headers.
- **Risks:**
  - Wrong target macro path causes struct size mismatch and ABI break.
  - Unsupported arch/ABI hits hard `#error`.
  - Multi-target mode increases object sizes and may hide portability issues until runtime.
- **Study notes:** Treat this file as the root of unwind ABI shape; verify build flags/macros first when debugging unwind corruption.

### `sources/gaming/wine/libs/unwind/include/libunwind.h`
- **Purpose:** Public C API compatible with nongnu libunwind for stack walking, register access, and resume operations.
- **Important symbols/configuration:**
  - `LIBUNWIND_AVAIL` availability annotation logic (mostly Apple-specific).
  - Error enum (`UNW_E*`), including conditional `UNW_ECROSSRASIGNING` for AArch64 cross-unwind contexts.
  - ABI structs: `unw_context_t` and `unw_cursor_t` sized from config macros.
  - Core APIs: `unw_getcontext`, `unw_init_local`, `unw_step`, register getters/setters, `unw_resume`, proc info/name helpers.
  - Arch register-number enums for x86/x86_64/PPC/PPC64/ARM64/ARM/OR1K/MIPS/SPARC, including aliases (e.g., `UNW_ARM64_FP`, `UNW_ARM64_LR`).
- **Dependencies:** Includes `__libunwind_config.h`, standard integer/size headers, optional Apple availability headers, optional remote API types when `UNW_REMOTE`.
- **Integration role:** External interface used by runtimes/debuggers/backtrace utilities; bridges architecture-neutral calls to architecture-specific register numbering and unwind metadata.
- **Risks:**
  - Register-number misuse across architectures leads to wrong register reads/writes.
  - Binary compatibility depends on config-derived struct sizes matching linked libunwind build.
  - Conditional remote API surface may compile but not be portable across platforms.
- **Study notes:** Start from `unw_step` + `unw_get_reg` path, then map to arch enum block relevant to target ISA.

### `sources/gaming/wine/libs/unwind/include/unwind.h`
- **Purpose:** C++ ABI Level 1 unwind interface (`_Unwind_*`) used by exception runtimes/personality functions; supports Itanium-style model plus ARM EHABI and SEH-conditioned paths.
- **Important symbols/configuration:**
  - Core enums: `_Unwind_Reason_Code`, `_Unwind_Action`.
  - Dual data model:
    - ARM EHABI: `_Unwind_Control_Block`-based exception object and VRS APIs.
    - Non-EHABI: `_Unwind_Exception` with private fields (or SEH-specific array layout).
  - Core entry points: `_Unwind_RaiseException`, `_Unwind_Resume`, `_Unwind_DeleteException`, forced unwind, backtrace, CFA/IP/GR accessors, FDE registration/query APIs.
  - ARM EHABI inline wrappers for `_Unwind_GetGR/_SetGR/_GetIP/_SetIP` intentionally header-inlined for ABI/link compatibility with libgcc.
  - SEH bridge hook: `_GCC_specific_handler` when `__SEH__` and non-SJLJ.
- **Dependencies:** Includes `__libunwind_config.h`, stdint/stddef, and Windows headers/version guards for SEH builds.
- **Integration role:** Contract layer between compiler-generated EH code (`__cxa_throw`, personalities, rethrow) and unwinder implementation; also exposes GCC extensions used by tooling/JIT runtimes.
- **Risks:**
  - Mixing EH models (SJLJ vs DWARF/EHABI/SEH) yields link or runtime incompatibility.
  - Exception object layout/alignment is ABI-sensitive; mismatches are catastrophic.
  - Apple-marked unavailable APIs can compile differently across targets and break portability assumptions.
- **Study notes:** For exception-flow debugging, follow `_Unwind_RaiseException` → personality callback signature variant for the active model, then inspect GR/IP helpers and forced-unwind stop callback behavior.

