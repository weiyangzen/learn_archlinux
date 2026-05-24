# Research: sources/gaming/wine/dlls/win87em.dll16/win87em.dll16.spec

Source group: `group-019646-600b2d047b23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/win87em.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `win87em` module.
- **Important symbols/config**:
  - `MODULE = win87em.dll16`: declares output module identity.
  - `EXTRADLLFLAGS = -m16`: forces 16-bit build mode, critical for Win16 ABI compatibility.
  - `SOURCES = win87em.c`: single implementation unit.
- **Dependencies**:
  - Wine build system conventions for `Makefile.in`.
  - Toolchain support for 16-bit code generation (`-m16` usage in Wine context).
- **Integration role**:
  - Connects source + spec-exported Win16 entrypoints into a loadable `win87em.dll16`.
- **Risks**:
  - 16-bit build constraints can be fragile across modern compilers/toolchains.
  - Single-source module means all behavior/stubs live in one C file; no separation of concerns.
- **Study notes**:
  - Confirm how Wine maps this module into Win16 loader/runtime and whether `-m16` has platform caveats in current build targets.

---

### FILE: `sources/gaming/wine/dlls/win87em.dll16/win87em.c`
- **Purpose**: Skeleton Win16 floating-point emulator interface (`win87em`) implementation, mostly passthrough/state management around host FPU behavior.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(int)`: routes TRACE/FIXME logs to `int` debug channel.
  - `struct Win87EmInfoStruct`: metadata layout for emulator info API (`Version`, segment fields, `Have80x87`, etc.).
  - Global state:
    - `Installed` (defaults `TRUE`), `CtrlWord_1`, `CtrlWord_Internal`, `StatusWord_1`, `StatusWord_2`.
  - Core helpers:
    - `WIN87_ClearCtrlWord(CONTEXT*)`
    - `WIN87_SetCtrlWord(CONTEXT*)`
    - `WIN87_Init(CONTEXT*)`
  - Exported routines:
    - `__fpMath(CONTEXT*)` (main dispatcher by `LOWORD(context->Ebx)`)
    - `__WinEm87Info`, `__WinEm87Restore`, `__WinEm87Save` are stubs (`FIXME` only).
- **Dependencies**:
  - Wine headers/types: `windef.h`, `wine/debug.h`, `CONTEXT`, `WORD/DWORD/BOOL`.
  - x87 inline assembly (`fninit`, `fclex`, `fldcw`, `fstsw`, `frndint`, etc.).
  - Assumes host has functioning numeric coprocessor/emulation (commented explicitly).
- **Integration role**:
  - Implements ordinal 1 (`__fpMath`) control-path used by Win16 code expecting `WIN87EM`.
  - Provides ordinal 3/4/5 APIs nominally, but currently mostly unimplemented stubs for save/restore/info.
  - Emulates/reflects control-word/status-word interactions via CPU context register fields (`Eax`, `Ebx`, `Edx` low words).
- **Risks**:
  - **Incomplete behavior**: many branches are placeholders; ordinals 3/4/5 functions are stubs.
  - **Potential asm correctness issues**: source comments explicitly say some asm may be wrong.
  - **Thread-safety/global-state risk**: mutable globals without synchronization.
  - **Architecture coupling**: x87/i386 assumptions; limited portability.
  - **Semantic mismatch risk**: “Installed=TRUE” hardcoded and Linux/*BSD assumptions may diverge from strict Windows emulator semantics.
- **Study notes**:
  - Map each `EBX` case in `__fpMath` to documented Win87EM behavior (if available) and mark gaps.
  - Validate control/status-word bit handling (`0x00c3`, `0x3f`, `~0xe000`) against historical spec.
  - Prioritize implementing save/restore/info for compatibility-sensitive legacy apps.

---

### FILE: `sources/gaming/wine/dlls/win87em.dll16/win87em.dll16.spec`
- **Purpose**: Win16 export specification mapping ordinals/calling conventions to C entrypoints.
- **Important symbols/config**:
  - `1 pascal -register __fpMath()`: ordinal 1 uses register-based calling variant.
  - `3 pascal -ret16 __WinEm87Info(ptr word) __WinEm87Info`
  - `4 pascal -ret16 __WinEm87Restore(ptr word) __WinEm87Restore`
  - `5 pascal -ret16 __WinEm87Save(ptr word) __WinEm87Save`
- **Dependencies**:
  - Wine spec parser and Win16 thunk/ABI handling (`pascal`, `-ret16`, `-register`).
  - Matching implementations in `win87em.c`.
- **Integration role**:
  - Defines externally visible Win16 ABI contract for this DLL.
  - Couples ordinals directly to current implementation/stub status.
- **Risks**:
  - Exported APIs 3/4/5 currently resolve to stub functions, so callers may get logging without real functionality.
  - ABI correctness depends on strict alignment between `.spec` signatures and C prototypes.
- **Study notes**:
  - Verify whether any expected ordinal 2 export is intentionally absent or handled differently.
  - Check call sites in Wine/legacy apps to assess impact of unimplemented ordinals.

