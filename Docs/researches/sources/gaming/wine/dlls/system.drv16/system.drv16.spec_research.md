# Research: sources/gaming/wine/dlls/system.drv16/system.drv16.spec

Source group: `group-019498-026b2254a873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/system.drv16/Makefile.in`

- **Purpose**: Build recipe for the 16-bit `system.drv16` module in Wine.
- **Important symbols/configuration**:
  - `MODULE = system.drv16`: names the produced module.
  - `EXTRADLLFLAGS = -m16`: forces 16-bit build mode.
  - `SOURCES = system.c`: single implementation unit.
- **Dependencies**: Implicitly depends on Wine’s 16-bit build/toolchain support; no extra source-level deps listed here.
- **Integration role**: Wiring layer that registers this legacy DLL component into Wine’s build system.
- **Risks**:
  - 16-bit build flag makes this target architecture/toolchain-sensitive.
  - Single-source module means all functionality is concentrated in `system.c`.
- **Study notes**: Start here to confirm artifact identity and 16-bit compilation constraints before reading implementation.

## FILE: `sources/gaming/wine/dlls/system.drv16/system.c`

- **Purpose**: Implements exported 16-bit `SYSTEM` driver routines (timers, system inquiry, x87 state save/restore, compatibility stubs/NOPs).
- **Important symbols/configuration**:
  - `SYSTEM_TIMER` struct: `callback16`, `rate`, `ticks`.
  - `NB_SYS_TIMERS = 8`: max concurrent system timers.
  - `SYS_TIMER_RATE = 54925`: base tick resolution value used by API and scheduler decrement.
  - Global state: `SYS_Timers[]`, `SYS_NbTimers`, `SYS_timer`, `SYS_thread`, `SYS_timers_disabled`.
  - Timer flow:
    - `SYSTEM_TimerThread()` creates waitable timer and enters alertable sleep loop.
    - `SYSTEM_TimerTick()` decrements timer slots and dispatches callbacks via `WOWCallback16Ex` with constructed 16-bit `CONTEXT`.
    - `SYSTEM_StartTicks()`/`SYSTEM_StopTicks()` lifecycle.
  - Exports implemented:
    - `InquireSystem16`, `CreateSystemTimer16`, `SYSTEM_KillSystemTimer`,
      `EnableSystemTimers16`, `DisableSystemTimers16`,
      `GetSystemMSecCount16`, `Get80x87SaveSize16`,
      `Save80x87State16`, `Restore80x87State16`, `A20_Proc16`.
- **Dependencies**:
  - Win32 APIs: `CreateThread`, `CreateWaitableTimerA`, `SetWaitableTimer`, `SleepEx`, `CancelWaitableTimer`, `TerminateThread`, `CloseHandle`, `GetDriveTypeW`, `GetTickCount`.
  - Wine/WOW16 interfaces: `WOWCallback16Ex`, `FARPROC16`, `STACK16FRAME`, selector/offset macros.
  - Inline x87 assembly (`fsave`/`frstor`) for FPU state handling.
- **Integration role**:
  - Bridges legacy 16-bit Windows app expectations to Wine internals.
  - Provides ordinal-backed behavior expected by old binaries (`SYSTEM.x` entries).
- **Risks**:
  - `TerminateThread` in `SYSTEM_StopTicks()` is abrupt and can be unsafe (resource/state consistency concerns).
  - Global timer state is unsynchronized; potential races between callback thread and create/kill/enable operations.
  - x87 inline asm is architecture/compiler sensitive.
  - Timer semantics rely on legacy constants/units; conversion logic (`rate * 1000`) can be non-obvious.
- **Study notes**:
  - Focus on callback context setup (`SegCs`, `Eip`, `Ebp`, `Eax`) to understand WOW16 call ABI.
  - `InquireSystem16` code path 1 normalizes drive types (`CDROM -> REMOTE`, `NO_ROOT_DIR -> UNKNOWN`), which is compatibility behavior, not raw pass-through.
  - `A20_Proc16` intentionally NOP for Windows parity.

## FILE: `sources/gaming/wine/dlls/system.drv16/system.drv16.spec`

- **Purpose**: Defines 16-bit export table (ordinals, calling convention, return handling, and stubs) for `system.drv16`.
- **Important symbols/configuration**:
  - Ordinal mappings:
    - `1 InquireSystem -> InquireSystem16`
    - `2 CreateSystemTimer -> CreateSystemTimer16`
    - `3 KillSystemTimer -> SYSTEM_KillSystemTimer`
    - `4/5 Enable/DisableSystemTimers`
    - `6 GetSystemMSecCount`
    - `7/8/9 x87 size/save/restore`
    - `20 A20_Proc`
  - `pascal` calling convention used throughout.
  - `-ret16` marks 16-bit return handling for selected exports.
  - `13 stub INQUIRELONGINTS`; `14` noted as stub/ordinal-only comment.
- **Dependencies**:
  - Depends on matching function implementations in `system.c`.
  - Depends on Wine spec/loader machinery for 16-bit DLL exports.
- **Integration role**:
  - ABI contract for legacy callers; this file controls what old apps can import and how calls are marshaled.
- **Risks**:
  - Any mismatch between `.spec` signatures and C implementations can cause stack/call corruption in 16-bit interoperability paths.
  - Stubbed ordinals may break applications expecting those behaviors.
- **Study notes**:
  - Use this file as the authoritative external interface; then verify each ordinal behavior in `system.c`.
  - Pay attention to `-ret16` and `segptr/ptr` argument types when reasoning about pointer width and thunking.

