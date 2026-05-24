# Research: sources/gaming/wine/dlls/krnl386.exe16/Makefile.in

Source group: `group-018970-f59403a9f400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/Makefile.in`
**Purpose**: Build definition for Wine’s 16-bit `krnl386` executable module (kernel-side DOS/Win16 runtime pieces).

**Important symbols/configuration**:
- `MODULE = krnl386.exe16`
- `IMPORTLIB = kernel` and `EXTRADLLFLAGS = -m16 -Wb,--dll-name,kernel` indicate 16-bit build/link identity.
- `DELAYIMPORTS = user32` defers some USER dependencies.
- `SOURCES` enumerates core Win16 kernel/DOSVM components (atoms, memory, interrupts, tasks, NE loader, thunking, etc.).

**Dependencies**:
- Build-time dependence on Wine’s 16-bit toolchain and linker behavior (`-m16`).
- Runtime coupling to USER and many internal kernel16 modules listed in `SOURCES`.

**Integration role**:
- Central manifest that composes the Win16 kernel emulation surface used by DOS/Win16 apps.

**Risks**:
- Tight coupling: source list must stay synchronized with exported behavior.
- 16-bit flags/toolchain assumptions can be fragile across build environments.

**Study notes**:
- Use this as the module map: it tells you which files own DOS interrupts, memory model, thunking, NE module loading, and legacy API shims.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/atom.c`
**Purpose**: Implements 16-bit atom table APIs (`InitAtomTable16`, `AddAtom16`, `DeleteAtom16`, `FindAtom16`, `GetAtomName16`, `GetAtomHandle16`).

**Important symbols/configuration**:
- `ATOMENTRY`, `ATOMTABLE` define hash-bucket + chained-entry layout.
- `DEFAULT_ATOMTABLE_SIZE=37`, `MAX_ATOM_LEN=255`.
- Handle/atom encoding macros: `ATOMTOHANDLE`, `HANDLETOATOM`.
- `ATOM_IsIntAtomA` supports integer atoms (`#123` / low-word pointer form).

**Dependencies**:
- 16-bit memory and segment machinery: `LocalAlloc16`, `LocalFree16`, `MapSL`, `MAKESEGPTR`, `CURRENT_DS`.
- Per-instance storage via `INSTANCEDATA->atomtable`.
- Win32 error path via `SetLastError`.

**Integration role**:
- Provides KERNEL atom semantics used by legacy modules expecting case-insensitive atom lookup and refcounted lifecycle.

**Risks**:
- Explicit alignment assumption: `LocalAlloc16` must return 4-byte-aligned blocks.
- No strong validation for arbitrary atom handles in read/delete paths.
- Table and refcount operations are not obviously synchronized for concurrency.

**Study notes**:
- `AddAtom16` pads trailing bytes intentionally to match app expectations.
- `ATOM_GetTable` reloads instance pointer after potential movement; this is important in segmented memory emulation.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/dosexe.h`
**Purpose**: Shared DOSVM/real-mode interface header for register macros, BIOS data layout, device headers, and interrupt handler declarations.

**Important symbols/configuration**:
- `DOSVM_RELAY_DATA_SIZE`, `MAX_DOS_DRIVES`.
- Register/flag helpers (`AX_reg`, `SET_AX`, `SET_CFLAG`, `PUSH_WORD16`, etc.).
- Packed structs: `BIOSDATA` (BDA fields), `DOS_DEVICE_HEADER`.
- Global externs: `DOSVM_psp`, `int16_sel`.
- Interrupt and I/O handler prototypes (`DOSVM_Int21Handler`, `DOSVM_inport`, etc.).

**Dependencies**:
- `CONTEXT` from `winnt.h`.
- LDT pointer helpers (`ldt_get_ptr`) and kernel16 internals.

**Integration role**:
- Contract layer tying together `dosmem.c`, `instr.c`, `intXX.c`, `fpu.c`, and interrupt dispatch code.

**Risks**:
- Macro-heavy direct register mutation can hide subtle calling/flag bugs.
- Packed struct field offsets are ABI-critical; accidental layout drift breaks emulation fidelity.

**Study notes**:
- Treat this as canonical DOSVM ABI documentation inside this module.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/dosmem.c`
**Purpose**: Emulates DOS low memory (first MB/HMA), BIOS data/ROM stubs, ISR table, and DOS MCB allocator.

**Important symbols/configuration**:
- Memory constants: `DOSMEM_SIZE=0x110000`, `DOSMEM_64KB`.
- MCB model: `MCB`, `MCB_TYPE_NORMAL/LAST`, `MCB_PSP_FREE`.
- Global selectors: `DOSMEM_0000H`, `DOSMEM_BiosDataSeg`, `DOSMEM_BiosSysSeg`.
- Lazy fault-driven init via vectored exception handler (`dosmem_handler` + `DOSMEM_InitDosMemory`).
- BIOS tick timer thread (`DOSVM_start_bios_timer`).

**Dependencies**:
- NT VM APIs (`NtAllocateVirtualMemory`, `VirtualProtect`), exception APIs, threading/timers.
- Win16 selector APIs (`GLOBAL_CreateBlock`, `SetSelectorBase`).
- `dosexe.h` for BIOSDATA and interrupt macros.

**Integration role**:
- Core substrate for DOS interrupt execution and real-mode data expectations.
- Supplies DOS memory blocks to global allocator (`GlobalDOSAlloc16` in `global.c`).

**Risks**:
- File notes thread-safety caveat during one-time DOS init.
- Complex dual-base (`DOSMEM_dosmem`/`DOSMEM_sysmem`) mapping increases edge-case risk.
- Timer thread lifecycle is fire-and-forget.
- MCB corruption handling is mostly detect/log/fail, not recover.

**Study notes**:
- Three operating modes (protected-only reservation, partial commit, full DOS layout map) are key to understanding behavior.
- `DOSMEM_MapDosLayout` switches to true first-MB mapping for DOS mode transitions.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/error.c`
**Purpose**: Implements Win16-style error/reporting wrappers and parameter error handling hooks.

**Important symbols/configuration**:
- Error code namespaces and modifiers (`ERR_WARNING`, `ERR_PARAM`, size masks).
- Lookup tables `ErrorStrings[]`, `ParamErrorStrings[]`.
- APIs: `SetLastError16`, `GetLastError16`, `LogError16`, `LogParamError16`.
- `HandleParamError` (KERNEL.327) unwinds frame and redirects execution for non-warning parameter errors.

**Dependencies**:
- Win32 last-error API.
- 16-bit context/stack mapping via `MapSL`, segmented register fields.

**Integration role**:
- Diagnostic compatibility layer for legacy KERNEL/USER/GDI callers expecting classic LogError/LogParamError behavior.

**Risks**:
- Static buffers in string formatters are not thread-safe.
- `HandleParamError` relies on exact stack-frame conventions; mismatches can corrupt control flow.

**Study notes**:
- Behavior is closer to compatibility tracing than robust exception infrastructure.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/file.c`
**Purpose**: Win16 file/profile/directory API bridge to Win32, plus DOS-handle translation table.

**Important symbols/configuration**:
- `dos_handles[256]` table and reserved std slots initialization (`FILE_InitProcessDosHandles`).
- Handle bridge APIs: `DosFileHandleToWin32Handle`, `Win32HandleToDosFileHandle`, `DisposeLZ32Handle`.
- `OpenFile16` supports legacy `OF_*` semantics (`OF_SEARCH`, `OF_REOPEN`, `OF_VERIFY`, `OF_DELETE`, etc.).
- Many thin wrappers for profile APIs, temp file APIs, find-file APIs, and path attributes.

**Dependencies**:
- Extensive Win32 file/profile/path APIs.
- Win16 globals/tasks for current module path and task directory updates (`TDB`, `GetCurrentTask`, `GetModuleFileName16`).

**Integration role**:
- Compatibility façade for legacy KERNEL file and INI behavior expected by Win16/DOS software.

**Risks**:
- Static handle table init/updates are not visibly synchronized.
- Semantics intentionally differ from Win95 model (noted in comments), which may affect edge cases.
- `OpenFile16` has complicated branch logic; subtle mode-combination regressions are possible.

**Study notes**:
- `GetPrivateProfileString16` has custom section-key extraction logic when `entry == NULL`; this is behaviorally significant.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/fpu.c`
**Purpose**: Handles DOS FPU emulation interrupts `int 34h`-`int 3Eh`.

**Important symbols/configuration**:
- Central helper `FPU_ModifyCode`.
- Implemented handlers map interrupts to ESC opcodes (`0xd8`..`0xdf`) or `0x90` for standalone FWAIT case.
- `int 3C` and `int 3E` are explicitly not implemented (`FIXME` + `INT_BARF`).

**Dependencies**:
- `dosexe.h` context utilities.
- LDT code pointer access (`ldt_get_ptr`).

**Integration role**:
- Supports old software using interrupt-driven FPU instruction stubs by patching code stream and rewinding IP.

**Risks**:
- Self-modifying code (`code[-2]`, `code[-1]`) assumes writable/executable memory model and valid instruction layout.
- Unimplemented vectors may break specific runtimes.

**Study notes**:
- This is compatibility glue, not full software-FPU emulation.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/global.c`
**Purpose**: Implements Win16 global heap model: handle/selector arena tracking, allocation, lock/unlock, DOS-memory variants, owner bookkeeping.

**Important symbols/configuration**:
- `GLOBALARENA` metadata (base/size/handle/owner/lock/page-lock/flags/selector-count).
- Arena flags `GA_MOVEABLE`, `GA_DISCARDABLE`, `GA_DOSMEM`, etc.
- Core internals: `GLOBAL_CreateBlock`, `GLOBAL_Alloc`, `GLOBAL_FreeBlock`, `GLOBAL_MoveBlock`.
- Win16 APIs: `GlobalAlloc16`, `GlobalReAlloc16`, `GlobalFree16`, `GlobalLock16`, `GlobalUnlock16`, `GlobalDOSAlloc16`, `GlobalDOSFree16`, page-lock/fix/owner APIs.

**Dependencies**:
- Selector manager (`SELECTOR_*`, `GetSelectorLimit16`, `SetSelectorBase`).
- DOS memory allocator (`DOSMEM_*`).
- Process heap (`HeapCreate/Alloc/ReAlloc/Free`).

**Integration role**:
- Central memory ABI for Win16 modules/tasks and many APIs across this DLL.

**Risks**:
- Global arena state appears process-global and not protected for concurrent mutation.
- Mixed DOSMEM vs normal heap paths are complex; misuse of free path can be dangerous.
- Lock/page-lock counters can underflow if callers mis-pair operations.

**Study notes**:
- Handle/selector conversion rules (`GlobalHandleToSel16`) are critical for debugging invalid-handle faults.
- `GMEM_MOVEABLE` uses handle `sel-1` convention, so many APIs must normalize through `GlobalHandleToSel16`.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/instr.c`
**Purpose**: Emulates privileged/sensitive x86 instructions from trapped 16/32-bit execution contexts.

**Important symbols/configuration**:
- Prefix/instruction decode path in `__wine_emulate_instruction`.
- Selector substitution hook `INSTR_ReplaceSelector` for special selector `0x40` to BIOS data selector.
- Operand decoding via `INSTR_GetOperandAddr`; segment/size prefix aware.
- I/O emulation delegates to `DOSVM_inport`/`DOSVM_outport`.
- Vectored handler `INSTR_vectored_handler` routes AV/privileged faults for system code segments.
- Legacy entry points `DOS3Call` and `NetBIOSCall16`.

**Dependencies**:
- DOSVM interrupt/port functions from `dosexe.h`.
- LDT/selector helpers and context structures.
- Exception dispatch infrastructure.

**Integration role**:
- Core trap-and-emulate engine that lets protected environment run code expecting direct hardware/segment semantics.

**Risks**:
- Partial opcode coverage; unsupported instructions fall back to exception search.
- Complex decoding increases correctness risk for edge encodings/prefix combinations.
- Some behavior is placeholder (`FIXME` paths for control/debug register handling details).

**Study notes**:
- `INSTR_ReplaceSelector` + BIOS timer startup explains why `mov es,0x40` patterns work in Borland-era binaries.
- `ins`/`outs` REP loops are emulated in software and can be performance-sensitive.

---

## FILE: `sources/gaming/wine/dlls/krnl386.exe16/int15.c`
**Purpose**: BIOS interrupt `15h` handler with partial emulation for selected AH functions.

**Important symbols/configuration**:
- Dispatch on `AH` with helper macros (`AH_reg`, `SET_AX`, `SET_CFLAG`, etc.).
- Implemented/partially implemented branches include:
  - `AH=0x84` joystick calls (returns “no/empty device” style values).
  - `AH=0x88` extended memory size (returns `AX=64` KB).
  - `AH=0xC0` configuration pointer via KERNEL proc ordinal 194.
  - `AH=0xC2` pointing-device subfunctions (mostly success stubs).
  - `AH=0xC3` sets status for compatibility cases.
- Unknown/unsupported paths call `INT_BARF`.

**Dependencies**:
- `dosexe.h` register macros and context operations.
- Win16 proc lookup (`GetProcAddress16`, `GetModuleHandle16`).

**Integration role**:
- BIOS-service compatibility surface used by DOS extenders/runtimes probing hardware/firmware features.

**Risks**:
- Heavy use of stubs (`FIXME`) and simplified return values can mislead software doing strict BIOS behavior checks.
- Carry/status flag handling is function-specific; incomplete emulation may cause subtle boot/runtime logic failures.

**Study notes**:
- Good candidate for targeted compatibility work: many hooks exist but are intentionally skeletal.

