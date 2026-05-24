# Research: sources/gaming/wine/include/winternl.h

Source group: `group-019968-09d5835ab0f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/winternl.h`

### Purpose
`winternl.h` is Wine’s central internal Native API contract: it declares NT kernel/user-mode data structures, enums, constants, macros, and `Nt*`/`Rtl*`/`Ldr*` function prototypes used to emulate Windows internals in user space. It is compatibility-critical because many fields are layout-sensitive and mirror undocumented Windows behavior.

### Important symbols and configuration
- Core scalar/string types: `NTSTATUS`, `STRING`, `UNICODE_STRING`, `OBJECT_ATTRIBUTES`, `IO_STATUS_BLOCK`.
- Process/thread internals: `PEB`, `TEB`, `RTL_USER_PROCESS_PARAMETERS`, loader tables (`PEB_LDR_DATA`, `LDR_DATA_TABLE_ENTRY`).
- WoW64/arch variants: `PEB32/64`, `TEB32/64`, `*_STRING32/64`, plus `C_ASSERT` size checks and `_WIN64` branches.
- File/system query model: large `FILE_INFORMATION_CLASS`, `SYSTEM_INFORMATION_CLASS`, `PROCESSINFOCLASS`, `THREADINFOCLASS` enums and matching payload structs.
- IPC and runtime internals: LPC/ALPC structs, activation context stack structs, FLS internals, ApiSet v6 structs.
- Compile-time feature gates:
  - `__WINESRC__`: Wine-only extensions/enums/struct variants and internal exception codes.
  - `_WIN64`: 64-bit-specific layouts/APIs.
  - `WINE_UNIX_LIB`: Unix-side helper declarations.
- Utility macros/inlines: list operations (`InitializeListHead`, `InsertTailList`, etc.), byte swap helpers, `NtCurrentProcess/Thread`.

### Dependencies
- Direct includes: `ntdef.h`, `windef.h`.
- Implicitly depends on many Win32/NT typedefs/macros from broader Wine headers (`LIST_ENTRY`, `RTL_CRITICAL_SECTION`, `SID`, `GUID`, `CONTEXT`, `ACCESS_MASK`, etc.).
- API surface assumes linkage with `ntdll`-like exports implemented in Wine runtime.

### Integration role
- Serves as the shared ABI boundary for Wine components implementing or consuming native NT calls.
- Enables low-level modules (loader, memory manager emulation, threading, registry, security, IPC, WoW64) to exchange binary-compatible structures.
- Used by both internal runtime code and select consumer code that needs native-layer behavior beyond Win32 APIs.

### Risks
- Extremely high ABI fragility: wrong field ordering/packing/size causes silent corruption.
- Architecture skew risk: 32/64/WoW64 layouts must stay in lockstep with actual usage and asserted sizes.
- Undocumented/guessed fields are present (`FIXME`, comments); upstream Windows changes can invalidate assumptions.
- Macro-heavy header increases namespace collision and misuse risk in external consumers.
- Duplicated declarations/near-duplicates (e.g., repeated prototypes) can drift during maintenance.

### Study notes
- Treat as a reference map, not a casual include: focus on subsystem slices (PEB/TEB, file info classes, process/thread info, ALPC, loader).
- Track `__WINESRC__` deltas separately from Windows-compatible portions.
- When debugging behavior mismatches, verify:
  1. struct size/asserts for target arch,
  2. enum value parity,
  3. pointer-width variants used at call boundary,
  4. flags semantics (especially `FILE_*`, `OBJ_*`, `PS_ATTRIBUTE_*`).

