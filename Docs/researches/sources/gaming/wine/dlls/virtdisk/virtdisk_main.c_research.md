# Research: sources/gaming/wine/dlls/virtdisk/virtdisk_main.c

Source group: `group-019597-6dd5528a1278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/virtdisk/Makefile.in`

- **Purpose**: Build definition for Wine’s `virtdisk.dll` shim module.
- **Important configuration/symbols**:
  - `MODULE = virtdisk.dll`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES = virtdisk_main.c` (single translation unit)
- **Dependencies**: Wine build system (`Makefile.in` conventions, Wine build wrapper flags).
- **Integration role**: Declares a minimal virtual disk API DLL in Wine, likely to satisfy app imports while delegating to native implementation when possible.
- **Risks**:
  - `--prefer-native` can produce behavior differences across environments depending on native DLL presence/version.
  - Single-source minimal implementation suggests limited functionality coverage.
- **Study notes**:
  - Track how `--prefer-native` is used in sibling DLLs to understand fallback behavior.
  - Confirm whether tests exist for builtin vs native selection paths.

---

### FILE: `sources/gaming/wine/dlls/virtdisk/virtdisk.spec`

- **Purpose**: Export table for `virtdisk.dll` APIs and calling conventions.
- **Important symbols/configuration**:
  - Most APIs are `@ stub` (unimplemented placeholders), e.g., `CreateVirtualDisk`, `AttachVirtualDisk`, `ResizeVirtualDisk`.
  - Implemented exports declared with signatures:
    - `DetachVirtualDisk(ptr long long)`
    - `GetStorageDependencyInformation(long long long ptr ptr)`
    - `OpenVirtualDisk(ptr wstr long long ptr ptr)`
- **Dependencies**: Wine spec mechanism (maps exported entry points to C implementations and ABI).
- **Integration role**: Provides ABI surface expected by Windows software; partial implementation allows loading/linking even when behavior is incomplete.
- **Risks**:
  - Large stubbed surface may cause runtime failures for apps needing real VHD/VHDX operations.
  - Signature correctness is critical; any mismatch can cause stack/parameter corruption.
- **Study notes**:
  - Cross-check each non-stub symbol against `virtdisk_main.c` for exact parameter/return contract.
  - Compare with upstream Windows API docs to identify highest-impact missing APIs.

---

### FILE: `sources/gaming/wine/dlls/virtdisk/virtdisk_main.c`

- **Purpose**: Minimal C implementations for a subset of `virtdisk` APIs with parameter validation and stub behavior.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(virtdisk)` enables categorized debug logging.
  - Implemented functions:
    - `GetStorageDependencyInformation(...)`
    - `OpenVirtualDisk(...)`
    - `DetachVirtualDisk(...)`
  - Uses `FIXME(...)` traces to mark stub status.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `virtdisk.h`.
  - Wine debug helpers (`wine/debug.h`, `wine_dbgstr_w`).
  - Windows error codes (`ERROR_INVALID_PARAMETER`, `ERROR_INSUFFICIENT_BUFFER`, etc.).
- **Integration role**:
  - `GetStorageDependencyInformation` returns minimal success path (`NumberEntries = 0`) after buffer/arg checks.
  - `OpenVirtualDisk` performs strict validation (mask/flags/version) then returns `ERROR_CALL_NOT_IMPLEMENTED`.
  - `DetachVirtualDisk` is effectively nonfunctional (`ERROR_INVALID_PARAMETER` unconditionally).
- **Risks**:
  - Behavior may not match Windows edge-case semantics; apps may depend on specific error codes.
  - `DetachVirtualDisk` always failing can break software that expects idempotent detach or handle-state checks.
  - Returning success with empty dependency info may hide unsupported functionality from callers.
- **Study notes**:
  - Verify whether current return codes align with Wine conformance tests (if any).
  - Prioritize implementing `OpenVirtualDisk` + `Attach/Detach` path first for practical compatibility gains.
  - Audit `GetStorageDependencyInformation` structure/version handling; currently fixed-size assumption may be incomplete.

