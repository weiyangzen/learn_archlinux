# Research: sources/gaming/wine/dlls/winscard/winscard.spec

Source group: `group-019790-7df593f4573b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winscard/Makefile.in`

- **Purpose**: Build definition for Wine’s `winscard` DLL plus its Unix-side companion.
- **Important symbols/configuration**:
  - `MODULE = winscard.dll`, `IMPORTLIB = winscard`
  - `UNIXLIB = winscard.so` (Unix bridge library)
  - `UNIX_LIBS = $(PCSCLITE_LIBS)` (links PC/SC Lite)
  - Sources: `unixlib.c`, `winscard.c`
  - Version metadata identifies it as Smart Card API component.
- **Dependencies**: build-time dependency on `PCSCLITE_LIBS`.
- **Integration role**: ties Windows-facing entrypoints (`winscard.c`) to Unix backend calls (`unixlib.c`) in one DLL package.
- **Risks**: missing/incorrect `PCSCLITE_LIBS` breaks runtime smartcard support.
- **Study notes**: this file confirms architecture split (Win API shim + Unix call bridge).

## `sources/gaming/wine/dlls/winscard/unixlib.c`

- **Purpose**: Unix-call implementation layer that forwards Wine `winscard` operations to native PC/SC functions.
- **Important symbols/configuration**:
  - Native declarations for `SCard*` functions, with separate Apple vs non-Apple signatures (`UINT32` vs `UINT64` style).
  - Per-operation wrappers: `scard_establish_context`, `scard_connect`, `scard_transmit`, etc.
  - Dispatch tables:
    - `__wine_unix_call_funcs[]`
    - `__wine_unix_call_wow64_funcs[]` (`_WIN64` only)
  - `C_ASSERT(... == unix_funcs_count)` enforces ABI/index alignment.
  - Apple-specific mapping helpers:
    - `reader_state_macos`, `map_states_in/out`
    - `SCardControl132` usage instead of `SCardControl`.
- **Dependencies**:
  - Wine Unix call infrastructure (`wine/unixlib.h`)
  - Shared parameter ABI (`unixlib.h`)
  - System PC/SC library functions.
- **Integration role**: execution endpoint for `WINE_UNIX_CALL` from `winscard.c`; central ABI bridge between Windows-side structs and host PC/SC ABI.
- **Risks**:
  - ABI mismatch risk if function order diverges from enum.
  - Apple conversion paths copy/translate structs manually; prone to subtle field-size/length issues.
  - WOW64 pointer translation (`ULongToPtr`) is correctness-critical.
- **Study notes**: compare Apple/non-Apple branches first; then verify enum/table ordering and WOW64 wrappers for each function.

## `sources/gaming/wine/dlls/winscard/unixlib.h`

- **Purpose**: shared call contract between Windows DLL side and Unix backend for smartcard operations.
- **Important symbols/configuration**:
  - Parameter structs for each exported Unix call (`scard_*_params`).
  - `reader_state` and `MAX_ATR_SIZE 33` for status-change/ATR handling.
  - `io_request` for transmit PCI metadata.
  - `enum winscard_funcs` defines numeric call IDs and `unix_funcs_count`.
  - Comment notes 64-bit `DWORD` discrepancy in pcsclite, driving `UINT64` usage.
- **Dependencies**: consumed by both `winscard.c` and `unixlib.c`; depends on Wine/Windows integer types (`UINT64`, `BYTE`).
- **Integration role**: ABI-stability anchor; field widths here directly determine cross-boundary correctness.
- **Risks**:
  - Any struct layout change can break Unix call ABI.
  - `UINT64` normalization avoids host differences but requires careful cast discipline on all call sites.
- **Study notes**: treat this as the authoritative interface spec; validate every wrapper against these structs and enum indices.

## `sources/gaming/wine/dlls/winscard/winscard.c`

- **Purpose**: Windows API-facing implementation of `winscard.dll`, handling argument validation, string conversion, handle lifecycle, and Unix-call dispatch.
- **Important symbols/configuration**:
  - `UNIX_CALL(func, params)` macro wraps `WINE_UNIX_CALL`.
  - Global PCI constants: `g_rgSCardT0Pci`, `g_rgSCardT1Pci`, `g_rgSCardRawPci`.
  - Handle model:
    - `struct handle { magic; unix_handle; protocol; }`
    - `CONTEXT_MAGIC` and `CONNECT_MAGIC` for validation.
  - Encoding helpers: ANSI/UTF-16/UTF-8 conversion functions.
  - Multi-string conversion helpers: `copy_multiszA`, `copy_multiszW`.
  - Init path: `DllMain` calls `__wine_init_unix_call()`, creates `g_startedEvent`.
- **Dependencies**:
  - Wine runtime (`wine/debug.h`, `wine/unixlib.h`)
  - ABI structs/enums from `unixlib.h`
  - Windows API types and conversions (`WideCharToMultiByte`, `MultiByteToWideChar`).
- **Integration role**:
  - Exposes API surface declared in `.spec`.
  - Marshals data to UTF-8/UINT64 forms for Unix backend.
  - Manages user-visible handles independent from native `unix_handle`.
- **Risks**:
  - Many APIs are still stubs (`FIXME`/`SCARD_F_INTERNAL_ERROR` paths), causing behavioral gaps.
  - `SCARD_AUTOALLOCATE` only partially supported (e.g., rejected for ATR in status).
  - Manual memory management in conversion/multi-call length-probe pattern is error-prone.
  - `SCardAccessStartedEvent`/`SCardReleaseStartedEvent` are stub-like semantics.
- **Study notes**:
  - Core behavior is in implemented flow: establish/list/connect/status/transmit/control/attrib.
  - Audit two-pass buffer-size calls and conversion error handling for compatibility edge cases.

## `sources/gaming/wine/dlls/winscard/winscard.spec`

- **Purpose**: export table and calling convention map for `winscard.dll`.
- **Important symbols/configuration**:
  - `@ stdcall` entries for implemented functions (context, list, connect, transact, attrib, etc.).
  - Many `@ stub` entries indicate unimplemented Windows API surface.
  - `@ extern` exports for PCI constants (`g_rgSCardRawPci`, `g_rgSCardT0Pci`, `g_rgSCardT1Pci`).
- **Dependencies**: must align with function implementations in `winscard.c` and exported globals.
- **Integration role**: defines binary interface visible to Windows applications under Wine.
- **Risks**:
  - Stubbed exports may satisfy link-time requirements but fail at runtime feature usage.
  - Signature drift between `.spec` and C definitions can cause ABI breakage.
- **Study notes**: use this file as quick coverage map to distinguish implemented vs placeholder API surface.

