# Research: sources/gaming/wine/dlls/krnl386.exe16/interrupts.c

Source group: `group-018971-c75bec0c8779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/int21.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/int21.c)
- **Purpose:** Main DOS `INT 21h` service dispatcher for Wine’s 16-bit DOS VM, covering file I/O, directory ops, FCB APIs, LFN (`AH=71h`), IOCTL, FAT32 (`AH=73h`), country/codepage, memory/process functions, and error mapping.
- **Important symbols/configuration:** `DOSVM_Int21Handler`; `INT21_HEAP`/`INT21_DPB`; `INT21_FillDrivePB`; `INT21_CreateFile`; `INT21_FileAttributes`; `INT21_LongFilename`; `INT21_Ioctl_*`; `INT21_Fat32`; FCB structs (`FCB`, `XFCB`), DTA structs (`FINDFILE_DTA`, `FINDFILE_FCB`); global/static `brk_flag`, `INT21_FindHandle`, `INT21_FindPath`.
- **Dependencies:** Heavy Win32 bridging (`CreateFileW`, `GetDiskFreeSpaceW`, `FindFirstFileW`, `SetFileTime`, `GetVolumeInformationW`, etc.), Wine 16-bit memory/task APIs (`ldt_get_ptr`, `GlobalAlloc16`, `GlobalLock16`, `GetCurrentTask`), DOS handle conversion (`Win32HandleToDosFileHandle`, `DosFileHandleToWin32Handle`), raw disk helpers (`DOSVM_RawRead/Write`).
- **Integration role:** Core DOS syscall compatibility layer used by DOS apps and Win16 components expecting DOS semantics; also coordinates with interrupt framework via `DOSVM_Int21Handler`.
- **Risks/limitations:** Many explicit `FIXME`s and semantic mismatches (per-drive CWD behavior, fake/approximate DPB/BPB, incomplete locale data, partial IOCTL/LFN/FAT32 behavior, UNC/path edge cases, static global find-state, incomplete FCB correctness, coarse error remapping, unsupported network paths/functions).
- **Study notes:** Treat as translation/emulation layer, not a faithful DOS kernel. Focus first on path/drive mapping, handle translation, DTA/FCB state flow, and carry/error conventions (`CF`, `AX`, extended error `AH=59h`).

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/int25.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/int25.c)
- **Purpose:** Implements `INT 25h` absolute disk read and shared helper `DOSVM_RawRead`.
- **Important symbols/configuration:** `DOSVM_RawRead`, `DOSVM_Int25Handler`; extended parameter block handling when `CX=0xffff`.
- **Dependencies:** Win32 device path open (`\\\\.\\X:`), `CreateFileW`, `SetFilePointer`, `ReadFile`; 16-bit memory translation via `ldt_get_ptr`.
- **Integration role:** Used by DOS disk-level callers and by higher-level `int21` IOCTL block paths that need raw sector operations.
- **Risks/limitations:** Hard-coded 512-byte sectors; minimal error checking after seek/read; `fake_success` path can synthesize sector signature bytes; no geometry/media nuance.
- **Study notes:** Good candidate for correctness hardening (I/O result checks, sector-size assumptions, alignment/overflow safety).

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/int26.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/int26.c)
- **Purpose:** Implements `INT 26h` absolute disk write and shared helper `DOSVM_RawWrite`.
- **Important symbols/configuration:** `DOSVM_RawWrite`, `DOSVM_Int26Handler`; same extended format parsing as `int25`.
- **Dependencies:** Win32 raw device write (`CreateFileW` on `\\\\.\\X:`), `SetFilePointer`, `WriteFile`; pointer mapping via `ldt_get_ptr`.
- **Integration role:** Raw write backend for DOS absolute write and some IOCTL paths in `int21`.
- **Risks/limitations:** Same 512-byte and weak error-check assumptions; destructive potential if mapped to host volumes; `fake_success` can hide failure; no explicit media protection model.
- **Study notes:** Security/safety-sensitive surface. Behavior is compatibility-first, not strict safety-first.

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/int2f.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/int2f.c)
- **Purpose:** DOS multiplex `INT 2Fh` handler with many install checks/stubs plus substantial MSCDEX CD-ROM emulation and selected Windows/DPMI multiplex services.
- **Important symbols/configuration:** `DOSVM_Int2fHandler`; `do_int2f_16`; `MSCDEX_Handler`; `MSCDEX_Request`; `CDROM_HEAP`/`CDROM_DEVICE_HEADER`; macros for CD frame/MSF conversions.
- **Dependencies:** Win32 storage/CDROM IOCTLs (`IOCTL_CDROM_*`, `IOCTL_STORAGE_*`), TOC/Q-channel structures, 16-bit memory mapping (`MapSL`, `MAKESEGPTR`, `GlobalAlloc16`), version/module APIs for VxD entry points.
- **Integration role:** Compatibility glue for DOS extenders, TSR checks, MSCDEX-aware apps/games, and Windows enhanced-mode style multiplex calls.
- **Risks/limitations:** Large stub surface; many paths intentionally “not installed”; CD command coverage partial; several comments note wrong/approximate behavior; request parsing is low-level and error-prone.
- **Study notes:** For CD issues, trace `AX=1500h..1510h` style MSCDEX flows through `MSCDEX_Handler` → `MSCDEX_Request`, then inspect IOCTL response translation.

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/int31.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/int31.c)
- **Purpose:** DPMI 0.9 emulation (`INT 31h`) for selector management, DOS memory, interrupt vectors, simulated real-mode calls, and linear memory block services.
- **Important symbols/configuration:** `DOSVM_Int31Handler`; `DPMI_xalloc`/`DPMI_xfree`/`DPMI_xrealloc`; `REALMODECALL`; `simulate_real_mode_interrupt`; static `lastvalloced` for monotonic linear allocation.
- **Dependencies:** Win16 selector APIs (`AllocSelectorArray16`, `SetSelectorBase`, `ldt_*`), DOS memory APIs (`GlobalDOSAlloc16`), Win32 VM APIs (`VirtualAlloc`, `VirtualQuery`), NT system info (`NtQuerySystemInformation`).
- **Integration role:** Enables DPMI-dependent DOS extenders/apps to run in Wine’s protected-mode DOS VM with partial feature coverage.
- **Risks/limitations:** Many 1.0+ and advanced features stubbed/unimplemented; real-mode simulation is special-cased; linear allocator has wrap/fallback behavior and can diverge from strict expectations; some operations are “ignored (no paging)”.
- **Study notes:** For extender compatibility, prioritize implemented subsets (`0000h` selector ops, `0100h` DOS mem, `0501h` linear alloc, `0204/0205h` PM vectors) and treat others as soft-fail/stub.

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/interrupts.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/interrupts.c)
- **Purpose:** Central interrupt emulation framework: vector table, built-in handler routing, PM software/hardware interrupt emulation, and several BIOS/DOS interrupt handlers.
- **Important symbols/configuration:** `DOSVM_VectorsBuiltin`, `DOSVM_Vectors16`; `DOSVM_EmulateInterruptPM`; `DOSVM_HardwareInterruptPM`; `DOSVM_GetPMHandler16`/`DOSVM_SetPMHandler16`; helper `return_to_interrupt_handler`; built-in handlers `Int11/12/17/19/1a/20/2a/41/4b/5c`.
- **Dependencies:** Wine task state (`TDB`), selector/segment utilities, DOS memory init (`DOSMEM_InitDosMemory`), handler bridge `__wine_call_int_handler16`.
- **Integration role:** Dispatch backbone connecting CPU interrupt execution to Wine’s C handlers; manages stack/context mechanics needed for correct 16/32-bit transitions.
- **Risks/limitations:** Many interrupts default/no-op/stub; some hardware reports are synthetic; int25/int26 special flag-stack handling is delicate; behavior depends on segmented stack correctness.
- **Study notes:** This is the control-plane file for interrupt flow. When debugging wrong interrupt behavior, start here to confirm whether path is builtin, hooked PM vector, or task-specific override.

### FILE: [sources/gaming/wine/dlls/krnl386.exe16/ioports.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/krnl386.exe16/ioports.c)
- **Purpose:** Emulates selected x86 I/O ports for DOS VM (`in`/`out`) including PIT 8253 timers, CMOS RAM, minimal parallel/speaker behavior, and a few common status ports.
- **Important symbols/configuration:** `DOSVM_inport`, `DOSVM_outport`; `tmr_8253[]` state machine and flags (`TMR_*`); `cmosimage[]`; `IO_FixCMOSCheckSum`; `set_timer`/`get_timer_val`; `parport_8255`, `cmosaddress`.
- **Dependencies:** Timing APIs (`QueryPerformanceCounter`), system APIs (`Beep`, `GetTickCount`), DOS memory init.
- **Integration role:** Provides low-level hardware illusion for DOS software touching PIT/CMOS/video status and related ports directly.
- **Risks/limitations:** Explicitly partial emulation; CMOS/time values are mostly static unless modified; several behaviors approximate (vblank heuristic, timer semantics simplification); unsupported ports log warnings only.
- **Study notes:** Useful for legacy game compatibility triage. Expect “good enough” behavior rather than cycle-accurate hardware emulation.

