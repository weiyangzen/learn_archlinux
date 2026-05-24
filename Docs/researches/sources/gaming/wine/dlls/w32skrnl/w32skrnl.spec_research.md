# Research: sources/gaming/wine/dlls/w32skrnl/w32skrnl.spec

Source group: `group-019607-a5cc8ae43aef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/w32skrnl/Makefile.in`
**Purpose**
- Declares build metadata for Wine’s `w32skrnl.dll` (Win32s support DLL).

**Important symbols/configuration**
- `MODULE = w32skrnl.dll`: output module name.
- `IMPORTS = kernel`: links against Wine’s `kernel` module.
- `SOURCES = w32skernel.c`: single translation unit; all implemented exports currently come from this file.

**Dependencies**
- Wine build system (`Makefile.in` conventions).
- Runtime dependency on `kernel` import library.

**Integration role**
- Minimal glue layer: defines this DLL as a standalone Wine module with only one source file, matching the `.spec` export table.

**Risks**
- Very sparse implementation surface vs. large spec table implies many exported APIs are unresolved stubs (behavioral gaps for Win32s-era apps).

**Study notes**
- Cross-check with `w32skrnl.spec` to see which ordinals are implemented vs. stubbed and what app compatibility might depend on those gaps.

---

### `sources/gaming/wine/dlls/w32skrnl/w32skernel.c`
**Purpose**
- Implements the small subset of `w32skrnl` behavior currently provided: Win32s directory lookup and current task retrieval.

**Important symbols/configuration**
- `GetWin32sDirectory` (exported as `_kGetWin32sDirectory@0` via spec alias):  
  - Gets system directory length via `GetSystemDirectoryA(NULL, 0)`.
  - Allocates heap memory with `HeapAlloc(GetProcessHeap(), ...)`.
  - Appends `"\\win32s"` and returns allocated `LPSTR`.
- `GetCurrentTask32` (ordinal 3): thin wrapper returning `GetCurrentTask()` (`HTASK16`).

**Dependencies**
- Win32 APIs from included headers: `GetSystemDirectoryA`, `HeapAlloc`, `GetProcessHeap`, `strcat`, `GetCurrentTask`.
- 16-bit compatibility header: `wine/winbase16.h`.

**Integration role**
- Bridges legacy Win32s expectations into Wine:
  - Provides a path helper for Win32s subsystem files.
  - Exposes a 32-named entry point that maps to legacy task APIs.

**Risks**
- No error checks:
  - `HeapAlloc` failure is not handled before `GetSystemDirectoryA`/`strcat`.
  - `GetSystemDirectoryA` return values are assumed valid.
- Ownership contract is implicit: caller must eventually free returned heap buffer (likely with process heap), but this file does not document it.
- Uses ANSI path API (`A` variant), potentially limiting non-ASCII behavior.

**Study notes**
- Confirm expected allocator/free contract from original Win32s behavior or other Wine call sites.
- Verify whether return string format (`<systemdir>\win32s`) matches historical app assumptions.

---

### `sources/gaming/wine/dlls/w32skrnl/w32skrnl.spec`
**Purpose**
- Defines ordinal/name export table for `w32skrnl.dll`, including calling conventions, forwarding, and stub declarations.

**Important symbols/configuration**
- Implemented/non-stub highlights:
  - `3 stdcall GetCurrentTask32()`
  - `14 stdcall _kGetWin32sDirectory@0() GetWin32sDirectory`
  - `17 stdcall -i386 W32S_BackTo32() kernel32.W32S_BackTo32` (arch-specific forward)
  - `30 stdcall _RtlNtStatusToDosError(long) ntdll.RtlNtStatusToDosError`
- Large number of `stub` exports across ordinals `1..609` with many gaps commented out (`#...`), indicating partial API surface.
- Mixed naming conventions (`_name@N`, plain names) reflect legacy Win32s/16-bit thunk expectations.

**Dependencies**
- Forwarded calls to `kernel32` and `ntdll`.
- Runtime linkage must match ordinals/signatures expected by Win32s consumers.

**Integration role**
- Compatibility contract layer: even unimplemented APIs are exported as stubs so binaries can resolve symbols.
- Connects implemented C functions and external forwards into one stable ordinal map.

**Risks**
- Extensive stubbing can allow load-time success but fail at runtime when apps hit unimplemented paths.
- Signature/calling-convention mismatches would be high-impact for legacy thunking scenarios.
- Commented uncertainty on ordinal 30 (`#FIXME: not sure`) signals potential semantic mismatch risk.

**Study notes**
- Prioritize app-driven implementation by tracking which stub ordinals are actually called in target workloads.
- Validate forwarded/implemented entries against historical Win32s export tables to reduce ABI drift.

