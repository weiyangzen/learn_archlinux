# Research: sources/gaming/wine/dlls/xtajit64/xtajit64.spec

Source group: `group-019905-82d7d210ca3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/xtajit64/Makefile.in`

**Purpose**
- Defines build metadata for `xtajit64.dll`, a Wine DLL for ARM64-side x64 emulation/JIT plumbing.

**Important symbols/configuration**
- `MODULE = xtajit64.dll`
- `IMPORTS = ntdll` (only explicit DLL import)
- `EXTRADEFS = -D_CRTIMP=` (neutralizes CRT import macro usage)
- `EXTRADLLFLAGS = -nodefaultlibs` (no default runtime libs)
- `SOURCES = cpu.c` (single translation unit)

**Dependencies**
- Build/runtime tied primarily to Wine/NT layer (`ntdll`), not CRT/default libraries.

**Integration role**
- Minimal standalone module shape, likely intended to satisfy loader/export contracts while implementation matures.

**Risks**
- `-nodefaultlibs` can expose missing symbol issues if code grows without explicit linkage.
- Single-file design means all behavior is concentrated in `cpu.c`; low modularity for future expansion.

**Study notes**
- This is a scaffold-style build definition: intentionally small and constrained.


## `sources/gaming/wine/dlls/xtajit64/cpu.c`

**Purpose**
- Provides exported entry points for `xtajit64` on ARM64, mostly as stubs/placeholders.
- Explicitly labels core x64 emulation paths as unimplemented.

**Important symbols/configuration**
- Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(xtajit)`.
- Hard-fail stubs:
  - `DispatchJump`, `RetToEntryThunk`, `ExitToX64`, `BeginSimulation`
  - All log `ERR("x64 emulation not implemented")` then `NtTerminateProcess(GetCurrentProcess(), 1)`.
- No-op/trace-only notification hooks:
  - `BTCpu64FlushInstructionCache`, `BTCpu64NotifyMemoryDirty`, `BTCpu64NotifyReadFile`,
    `FlushInstructionCacheHeavy`, `NotifyMemoryAlloc/Free/Protect`, `NotifyUnmapViewOfSection`,
    `ProcessTerm`, `ResetToConsistentState`, `ThreadTerm`.
- Success-return init hooks:
  - `ProcessInit`, `ThreadInit` return `STATUS_SUCCESS`.
  - `NotifyMapViewOfSection` traces and returns `STATUS_SUCCESS`.
- Feature emulation:
  - `BTCpu64IsProcessorFeaturePresent` returns bitmask-based x86 feature availability for selected `PF_*` flags.
- CPU identity shim:
  - `UpdateProcessorInformation` forces AMD64-like values (`PROCESSOR_ARCHITECTURE_AMD64`, level 21, rev 1).
- `DllMain` disables thread callouts on process attach via `LdrDisableThreadCalloutsForDll`.

**Dependencies**
- Wine/Windows NT headers and APIs (`winnt.h`, `winternl.h`, `NtTerminateProcess`, `LdrDisableThreadCalloutsForDll`).
- Wine debug infrastructure (`wine/debug.h`).

**Integration role**
- Acts as ABI-compatible surface for ARM64X/x64 transition hooks expected by higher layers.
- Currently prioritizes “export presence + predictable fail/trace behavior” over functional emulation.

**Risks**
- Any path reaching core transition APIs terminates the process immediately.
- Cache/memory notification hooks are effectively inert (trace-only), so no real JIT coherency behavior yet.
- Reported x86 features may overpromise relative to actual emulation support.
- Fake processor info may affect software decisions in subtle ways.

**Study notes**
- Useful to map which exports are “fatal,” “no-op,” or “success shim” before enabling callers.
- This file is a staged implementation baseline, not production emulation logic.


## `sources/gaming/wine/dlls/xtajit64/xtajit64.spec`

**Purpose**
- Declares DLL export table/signatures for `xtajit64`.

**Important symbols/configuration**
- Exposes all key entry points used in `cpu.c`, including:
  - `@ extern` for low-level transition symbols (`DispatchJump`, `RetToEntryThunk`, `ExitToX64`, `BeginSimulation`)
  - `@ stdcall` for service/notification/init APIs.
- Signature list defines parameter arity/types (`ptr`, `long`) and calling convention expectations.

**Dependencies**
- Must stay synchronized with C function definitions and intended ABI contract.

**Integration role**
- Primary contract boundary between this DLL and Wine/loader/caller components.

**Risks**
- Spec/C mismatch would cause runtime linkage or stack/calling issues.
- Coarse types (`long`, `ptr`) can hide width/semantics mistakes across architectures if changed carelessly.

**Study notes**
- Compare this file first when auditing export compatibility; then verify each symbol’s behavior class in `cpu.c` (fatal/no-op/success).

