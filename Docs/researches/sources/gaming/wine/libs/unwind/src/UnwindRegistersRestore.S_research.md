# Research: sources/gaming/wine/libs/unwind/src/UnwindRegistersRestore.S

Source group: `group-020253-9ab48bed43a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/unwind/src/UnwindCursor.hpp`

- **Purpose:** Core C++ unwind cursor implementation. It encapsulates register state + current frame metadata, discovers unwind info for the current PC, and advances frames across multiple unwind formats (Compact Unwind, DWARF, EHABI, SEH).
- **Important symbols/configuration:** `AbstractUnwindCursor`; templated `UnwindCursor<A,R>`; `DwarfFDECache<A>`; `setInfoBasedOnIPRegister()`; `step()`; format-specific paths guarded by `_LIBUNWIND_SUPPORT_*` macros; Apple compact-unwind table reader classes (`UnwindSection*`); EHABI parser path; SEH-specific paths and `UNWIND_INFO`.
- **Dependencies:** `AddressSpace.hpp`, `Registers.hpp`, `DwarfInstructions.hpp`, `EHHeaderParser.hpp`, `CompactUnwinder.hpp`, `RWMutex.hpp`, `libunwind.h`, `Unwind-EHABI.h`, platform headers (`windows.h`, dyld headers).
- **Integration role:** This is the execution engine behind public `unw_*` APIs in `libunwind.cpp`. `unw_init_local` instantiates it; `unw_step`, `unw_get_reg`, `unw_resume`, etc. delegate to it.
- **Risks:** Very high macro/arch complexity; subtle off-by-one PC handling (`isReturnAddress` decrements PC); many architecture-specific `FIXME` stubs (non-Windows SEH support, threadArg constructors, some ARM SEH fields); cache growth uses manual `malloc`/`free`; heavy reliance on unwind section correctness.
- **Study notes:** Start from `setInfoBasedOnIPRegister()` (format selection order), then `step()` (how frame advances), then examine one format path deeply (DWARF first). Track `_info` fields (`start_ip`, `end_ip`, `handler`, `lsda`, `format`) through each path.

---

## FILE: `sources/gaming/wine/libs/unwind/src/UnwindLevel1-gcc-ext.c`

- **Purpose:** Implements GCC/ABI extension entry points beyond base level-1 unwind API (`_Unwind_Backtrace`, `_Unwind_Find_FDE`, frame registration shims, resume-or-rethrow path).
- **Important symbols/configuration:** `_Unwind_Resume_or_Rethrow`, `_Unwind_Backtrace`, `_Unwind_FindEnclosingFunction`, `_Unwind_Find_FDE`, `_Unwind_GetCFA`, `_Unwind_GetIPInfo`; conditional no-op frame registration APIs under `_LIBUNWIND_SUPPORT_FRAME_APIS`; EHABI-specific backtrace behavior.
- **Dependencies:** `libunwind.h`, `libunwind_ext.h`, `Unwind-EHABI.h`, `unwind.h`, `config.h`; calls core APIs (`unw_getcontext`, `unw_init_local`, `unw_step`, `unw_get_proc_info`).
- **Integration role:** ABI compatibility layer for runtimes and toolchains expecting GCC-style unwind extension functions; bridges to libunwind cursor operations.
- **Risks:** `_Unwind_GetDataRelBase` / `_Unwind_GetTextRelBase` intentionally abort (not implemented); some extension APIs are intentionally no-ops for compatibility; behavior differs significantly on EHABI.
- **Study notes:** Compare `_Unwind_Backtrace` normal vs EHABI branches; map each extension function to the underlying `unw_*` primitive it wraps.

---

## FILE: `sources/gaming/wine/libs/unwind/src/UnwindLevel1.c`

- **Purpose:** Main implementation of C++ ABI Level 1 zero-cost exception unwind operations (`_Unwind_RaiseException`, `_Unwind_Resume`, `_Unwind_ForcedUnwind`, register/IP/LSDA accessors).
- **Important symbols/configuration:** `unwind_phase1`, `unwind_phase2`, `unwind_phase2_forced`; exported APIs above; disabled when `_LIBUNWIND_ARM_EHABI` or SJLJ mode; extra exclusion for `_LIBUNWIND_SUPPORT_SEH_UNWIND` around phase logic.
- **Dependencies:** `libunwind.h`, `unwind.h`, `config.h`; uses `unw_*` cursor API and personality routine callbacks (`__personality_routine`).
- **Integration role:** High-level policy/state machine of two-phase unwinding; consumes frame metadata produced by cursor/unwind-format logic from `UnwindCursor`.
- **Risks:** Correctness depends on personality contracts; fatal paths abort or return fatal reason codes; typos in logs (`ex_ojb`) are harmless but indicate legacy code; phase mismatch paths are terminal.
- **Study notes:** Read in control-flow order: `_Unwind_RaiseException` -> `unwind_phase1` -> `unwind_phase2`; then forced unwind and resume semantics (`private_1/private_2` usage).

---

## FILE: `sources/gaming/wine/libs/unwind/src/UnwindRegistersRestore.S`

- **Purpose:** Architecture-specific restore-and-jump routines (`Registers_*::jumpto`) used to resume execution from saved register state.
- **Important symbols/configuration:** C++ mangled `jumpto` symbols for x86/x86_64/ppc/ppc64/arm/arm64/mips/or1k/sparc; conditional Windows calling-convention handling; ARM helper restore routines for VFP/iWMMX.
- **Dependencies:** `assembly.h` macros, target assembler semantics, exact `Registers_*` memory layout.
- **Integration role:** Backend for `UnwindCursor::jumpto()`/`unw_resume()` and landing-pad transfer during phase 2.
- **Risks:** Extremely layout-sensitive; any struct offset drift breaks control transfer catastrophically; per-ABI calling convention divergence (Win64, ARM Thumb, PPC vector handling).
- **Study notes:** Cross-check offsets against `Registers.hpp`; verify each arch’s saved-PC/SP conventions and delayed restoration order (e.g., restore SP late, branch via saved PC/LR/RA).

---

## FILE: `sources/gaming/wine/libs/unwind/src/UnwindRegistersSave.S`

- **Purpose:** Architecture-specific `unw_getcontext` implementations that snapshot machine registers into `unw_context_t`.
- **Important symbols/configuration:** `DEFINE_LIBUNWIND_FUNCTION(unw_getcontext)` variants for major architectures; ARM64EC special symbol mapping; helper save routines for ARM VFP/iWMMX.
- **Dependencies:** `assembly.h`, ABI register conventions, `unw_context_t` layout.
- **Integration role:** Entry point for local unwinding (`unw_init_local` expects context captured here).
- **Risks:** Layout/calling-convention mismatch causes bad unwinds; some arches save partial state by design (EHABI comments note core-only baseline); platform-specific symbol/section handling on Windows ARM64EC is nontrivial.
- **Study notes:** Pair this file with `UnwindRegistersRestore.S` and register class definitions to verify round-trip fidelity (save -> mutate via unwind -> restore).

---

## FILE: `sources/gaming/wine/libs/unwind/src/assembly.h`

- **Purpose:** Shared assembler macro layer for symbol declaration, visibility/export, platform directives, and architecture glue.
- **Important symbols/configuration:** `DEFINE_LIBUNWIND_FUNCTION`, `DEFINE_LIBUNWIND_PRIVATE_FUNCTION`, `SYMBOL_NAME`, `EXPORT_SYMBOL`, `HIDDEN_SYMBOL`, `NO_EXEC_STACK_DIRECTIVE`, PPC64 OPD helpers, ARM `JMP` abstraction.
- **Dependencies:** Target object format macros (`__ELF__`, `__APPLE__`, `_WIN32`), architecture macros.
- **Integration role:** Normalizes assembly source across many targets; all `.S` files depend on this for correct linkage and visibility.
- **Risks:** Macro mistakes propagate globally; platform condition matrix is dense; unsupported target branch hard-errors.
- **Study notes:** Understand this before editing any unwind assembly; especially symbol decoration/export behavior differs by Mach-O/ELF/COFF.

---

## FILE: `sources/gaming/wine/libs/unwind/src/config.h`

- **Purpose:** Central compile-time feature selection, visibility policy, logging/abort behavior, and C++ size-fit checks.
- **Important symbols/configuration:** `_LIBUNWIND_SUPPORT_{COMPACT,DWARF,SEH}_UNWIND`, `_LIBUNWIND_BUILD_{ZERO_COST,SJLJ}_APIS`, `_LIBUNWIND_SUPPORT_FRAME_APIS`, logging macros (`_LIBUNWIND_TRACE_*`, `_LIBUNWIND_DEBUG_LOG`), `_LIBUNWIND_ABORT`, `check_fit`.
- **Dependencies:** Compiler predefined macros, platform macros, debug mode (`NDEBUG`), optional bare-metal mode.
- **Integration role:** Governs which unwind engines compile and which public APIs exist; affects behavior of virtually every source file.
- **Risks:** Misconfigured macro set can silently remove critical unwind paths or API variants; debug/release logging differences may hide runtime diagnostics.
- **Study notes:** Build-time behavior starts here; map target macro combinations to enabled unwind model before investigating runtime issues.

---

## FILE: `sources/gaming/wine/libs/unwind/src/dwarf2.h`

- **Purpose:** Constant definitions for DWARF CFA opcodes, EH pointer encodings, and DWARF expression opcodes used by parsers/interpreters.
- **Important symbols/configuration:** `DW_CFA_*`, `DW_EH_PE_*`, `DW_OP_*` enums, including GNU and AArch64 extensions.
- **Dependencies:** Consumed by DWARF parsing/execution code (e.g., CFI parser/instruction interpreter).
- **Integration role:** Shared vocabulary layer for decoding unwind metadata from `.eh_frame`/related sections.
- **Risks:** Low logic risk here, but wrong constants would corrupt unwind parsing globally.
- **Study notes:** Reference file, not behavior file; useful when tracing parser branches and opcode dispatch tables elsewhere.

---

## FILE: `sources/gaming/wine/libs/unwind/src/libunwind.cpp`

- **Purpose:** Main public `unw_*` API implementation and bridge from C API to C++ cursor/address-space internals.
- **Important symbols/configuration:** `unw_local_addr_space`; `unw_init_local`; accessors/mutators (`unw_get_reg`, `unw_set_reg`, `unw_get_fpreg`, etc.); `unw_step`; `unw_resume`; proc-name/info helpers; dynamic FDE helpers (`_unw_add_dynamic_fde`, `_unw_remove_dynamic_fde`); debug env logging hooks.
- **Dependencies:** `AddressSpace.hpp`, `UnwindCursor.hpp`, `libunwind_ext.h`, `config.h`, arch-specific register classes.
- **Integration role:** Public API boundary used by exception runtimes and tooling; owns cursor construction and dispatches operations to `AbstractUnwindCursor`.
- **Risks:** Architecture selection via preprocessor is brittle; remote unwind code has `FIXME`/incomplete paths; `unw_set_reg` has subtle SP adjustment behavior when IP changes.
- **Study notes:** Start at `unw_init_local` to see cursor type binding; then inspect each API wrapper to understand which cursor virtual method it drives.

---

## FILE: `sources/gaming/wine/libs/unwind/src/libunwind_ext.h`

- **Purpose:** Internal/public extension declarations beyond base `libunwind.h`.
- **Important symbols/configuration:** `UNW_STEP_SUCCESS/END`; SPI `unw_iterate_dwarf_unwind_cache`; IPI dynamic FDE hooks `_unw_add_dynamic_fde`/`_unw_remove_dynamic_fde`; EHABI helper declarations.
- **Dependencies:** `config.h`, `libunwind.h`, `unwind.h`.
- **Integration role:** Contract between extension C APIs and core implementation (`libunwind.cpp`, GCC extension layer).
- **Risks:** Small surface, but mismatched declarations here would break ABI/linking of extension entry points.
- **Study notes:** Treat as boundary header for non-standard hooks; pair with implementations in `libunwind.cpp` and use-sites in `UnwindLevel1-gcc-ext.c`.

