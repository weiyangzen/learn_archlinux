# Research: sources/gaming/wine/dlls/win32u/win32u_private.h

Source group: `group-019642-7a92c9089aba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/win32u.spec`

### Purpose
Defines the `win32u` module export surface and syscall metadata for Wine. It maps large sets of `Nt*` entrypoints (GDI, USER, DComposition, Dxgk, input, raw input, DPI, etc.) to either implemented syscall thunks (`stdcall -syscall`) or placeholders (`stub -syscall`).

### Important symbols / configuration
- `@ extern -arch=win32 Wow64Transition __wine_syscall_dispatcher`
  - Architecture-specific syscall transition/dispatcher hook for 32-bit WoW64 path.
- `@ stdcall -syscall ...`
  - Declares callable exported syscall with calling convention and prototype signature.
- `@ stub -syscall ...`
  - Exports exist but are intentionally unimplemented stubs.
- `# extern gDispatchTableValues`
  - Indicates external dispatch table linkage for syscall routing.

### Dependencies
- Depends on Wine build tooling that parses `.spec` files into export tables/thunks.
- Tied to implementations in `win32u` C modules and Wine syscall dispatcher infrastructure.
- Implicitly coupled to Windows NTUSER/NTGDI syscall naming and ABI expectations.

### Integration role
Acts as the ABI contract layer between user-mode callers (e.g., `user32/gdi32` paths) and Wine’s `win32u` internals. It is the authoritative list for which NT-style entrypoints are exposed and how they are invoked.

### Risks
- ABI drift risk: wrong signatures/calling conventions can cause stack/register corruption.
- Compatibility gap: very large stub surface means many modern Windows behaviors are unimplemented.
- Regression risk when moving a function from `stub` to real syscall if signature/prototype mismatches spec.
- High maintenance burden due to syscall count and Windows-version churn.

### Study notes
- Prioritize high-impact `stub -syscall` clusters (input/composition/Dxgk) for app/game compatibility.
- Cross-check selected entries against implementation files and tests to detect dead exports or mismatched prototypes.
- Track which `NtUser*`/`NtGdi*` calls are hot paths for target workloads before implementation work.

---

## FILE: `sources/gaming/wine/dlls/win32u/win32u_private.h`

### Purpose
Internal umbrella header for `win32u` implementation files. It provides cross-module function declarations, shared global state, helper inlines, synchronization primitives, registry helpers, DPI/mapping utilities, GPU interop declarations, and encoding conversion helpers.

### Important symbols / configuration
- Cross-module APIs grouped by source (`clipboard.c`, `input.c`, `window.c`, `sysparams.c`, etc.).
- Shared-memory safety primitives:
  - `struct object_lock`, `OBJECT_LOCK_INIT`
  - `__SHARED_READ_FENCE`
  - `get_shared_desktop/get_shared_queue/get_shared_input` with `STATUS_PENDING` loop contract.
- Global/internal state:
  - `shared_session`, `system_info`, `hkcu_key`, `user_driver`, `zero_bits`, `ansi_cp`, `decorated_mode`, `thunk_lock_callback`.
- Helper inlines/macros:
  - `set_ntstatus()` maps `NTSTATUS` to Win32 last-error.
  - `win32u_wcsdup`, `towstr`, `ascii_to_unicode`, `asciiz_to_unicode`, `unicodez_to_ascii`.
  - `towupper`/`wcsdup` macro redirection.
  - `intersect_rect`, `debugstr_us`, `debugstr_color`.

### Dependencies
- Windows/Wine core headers: `windef.h`, `winbase.h`, `ntgdi.h`, `ntuser.h`.
- Wine internals: `wine/gdi_driver.h`, `wine/unixlib.h`, `wine/debug.h`, `wine/server.h`.
- Uses NT runtime APIs (`Rtl*`) and shared server/session object types.

### Integration role
This is the internal contract boundary for `win32u`: it wires together window management, message/input handling, GDI/user rendering, IME, raw input, monitor/DPI logic, GPU-sharing bridges, and registry-backed system parameter behavior.

### Risks
- Concurrency hazards if `user_lock/user_unlock`, seqlock protocol, or shared-memory read fences are misused.
- Correctness risk from transient shared object data if callers ignore the documented `STATUS_PENDING` loop rules.
- Memory ownership risks in helpers returning allocated strings (`win32u_wcsdup`, `towstr`).
- ANSI/Unicode conversion edge cases and locale/codepage behavior drift.
- Large global mutable state surface increases thread-safety and initialization-order risk.

### Study notes
- Treat this header as a map of subsystem boundaries; trace from declarations to implementations for behavior.
- Review lock/SHM consumers first; synchronization mistakes are likely high-impact.
- For compatibility investigations, follow `input.c`, `window.c`, `message.c`, and `sysparams.c` declarations into call paths used by exported `NtUser*`/`NtGdi*` APIs.

