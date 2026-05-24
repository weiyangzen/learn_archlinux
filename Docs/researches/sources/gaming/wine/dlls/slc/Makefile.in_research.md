# Research: sources/gaming/wine/dlls/slc/Makefile.in

Source group: `group-019475-b2752f76bc19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/slc/Makefile.in`

- **Purpose**
  - Build definition for Wine’s `slc.dll` module (Software Licensing Client surface), currently from a single source file `slc.c`.

- **Important symbols / configuration**
  - `EXTRADEFS = -D_SLC_`: enables `_SLC_` compile-time path expected by included licensing headers.
  - `MODULE = slc.dll`, `IMPORTLIB = slc`: names the PE module and import library.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: loader preference is native implementation when available.
  - `SOURCES = slc.c`: minimal implementation footprint.

- **Dependencies**
  - Implicit Wine build system (`Makefile.in` conventions, Wine build tools).
  - Depends functionally on exported ABI described in `slc.spec`.

- **Integration role**
  - Declares this DLL as a compatibility shim in Wine’s licensing stack, with mostly forwarding/stub behavior defined elsewhere.

- **Risks**
  - `--prefer-native` can cause behavior divergence across environments (native Windows DLL vs Wine implementation).
  - Single-source minimal module implies broad API surface may be unimplemented.

- **Study notes**
  - Correlate this build config with `slc.spec` to understand which exports are expected to be real vs stubs.
  - Check where `_SLC_` is consumed in headers for ABI/packing assumptions.

---

## `sources/gaming/wine/dlls/slc/slc.c`

- **Purpose**
  - Implements a tiny subset of `slc.dll` APIs related to Windows licensing info retrieval.

- **Important symbols / behavior**
  - `WINE_DEFAULT_DEBUG_CHANNEL(slc)`: enables `TRACE`/`FIXME` logging under `slc`.
  - `SLGetWindowsInformation(...)`:
    - Stub (`FIXME` log), always returns `SL_E_RIGHT_NOT_GRANTED`.
    - Signature suggests generic value query (`name`, output type/value/size), but not implemented.
  - `SLGetWindowsInformationDWORD(...)`:
    - Validates args (`E_INVALIDARG` on null pointers).
    - Empty string returns `SL_E_RIGHT_NOT_GRANTED`.
    - Uses `RtlInitUnicodeString` + `NtQueryLicenseValue` to query license value.
    - Maps `STATUS_OBJECT_NAME_NOT_FOUND` -> `SL_E_VALUE_NOT_FOUND`.
    - If query succeeds (or buffer too small) but registry type is not `REG_DWORD`, returns `SL_E_DATATYPE_MISMATCHED`.
    - Final status mapping: nonzero NTSTATUS -> `E_FAIL`, zero -> `S_OK`.

- **Dependencies**
  - NT layer: `NtQueryLicenseValue`, `NTSTATUS`, `UNICODE_STRING`.
  - Windows/Wine headers: `windef.h`, `winbase.h`, `winternl.h`, `slpublic.h`, `slerror.h`.
  - Wine debug infrastructure (`wine/debug.h`, `debugstr_w`).

- **Integration role**
  - Provides enough behavior for callers expecting DWORD license queries, while leaving most SLC API functionality absent.
  - Bridges Win32-style HRESULT API to lower-level NT license query primitive.

- **Risks**
  - Error collapsing to `E_FAIL` loses NTSTATUS detail; may hinder app-specific fallback logic.
  - Type-check logic accepts `STATUS_BUFFER_TOO_SMALL` as type-discovery path, but relies on returned `type` validity.
  - Stubbed generic API can break software expecting non-DWORD licensing values.

- **Study notes**
  - Compare with native `slc.dll` behavior for edge cases (empty names, access rights, non-DWORD values).
  - Audit whether apps call `SLGetWindowsInformation` (stub) vs `...DWORD` in real-world Wine traces.

---

## `sources/gaming/wine/dlls/slc/slc.spec`

- **Purpose**
  - Export table for `slc.dll`, defining ABI-visible entry points and whether Wine implements, forwards, or stubs them.

- **Important symbols / configuration**
  - Most exports are `@ stub ...` (unimplemented placeholders).
  - Implemented/forwarded entries:
    - `SLOpen` -> `sppc.SLOpen`
    - `SLClose` -> `sppc.SLClose`
    - `SLGetLicensingStatusInformation` -> `sppc.SLGetLicensingStatusInformation`
    - `SLGetWindowsInformation` / `SLGetWindowsInformationDWORD` -> local stdcall implementations.
  - Uses stdcall signatures with typed arguments (`ptr`, `wstr`) to preserve calling convention and ordinal/name contracts.

- **Dependencies**
  - Runtime dependency on `sppc` module for forwarded licensing core functions.
  - Coupled with `slc.c` for locally implemented exports.

- **Integration role**
  - Acts as ABI contract layer so software can link/load `slc.dll` even when most functionality is not implemented.
  - Selectively delegates to `sppc` where Wine already has compatible logic.

- **Risks**
  - Large stub surface may satisfy loading but fail at runtime feature use.
  - Forwarding correctness depends on `sppc` export compatibility and behavior parity.
  - Any signature mismatch in `.spec` can cause hard-to-debug stack/call corruption.

- **Study notes**
  - Prioritize which stubs are most called in target game/app telemetry to guide incremental implementation.
  - Verify `.spec` entries against Windows versions for API availability/argument stability.

