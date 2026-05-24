# Research: sources/gaming/wine/dlls/olesvr.dll16/olesvr.dll16.spec

Source group: `group-019314-f8fe6f4fdbf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/olesvr.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `olesvr` module (`olesvr.dll16`), sourcing only `olesvr.c`.
- **Important configuration**
  - `MODULE = olesvr.dll16`: names the produced 16-bit DLL shim.
  - `IMPORTS = gdi32`: declares dependency on `gdi32` at link/import level.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,olesvr32.dll`: forces 16-bit build mode and ties this DLL to `olesvr32.dll` as the main paired module.
- **Dependencies**: Wine build system + `gdi32` + 32-bit companion module expectation (`olesvr32.dll`).
- **Integration role**: Acts as a compatibility bridge layer for legacy OLE server APIs in 16-bit contexts, likely forwarding/placeholder behavior for mixed 16/32-bit Wine environments.
- **Risks**
  - Only one source file and mostly stubs implies functional incompleteness.
  - Hard coupling to `olesvr32.dll` may fail if companion behavior is absent/incompatible.
- **Study notes**
  - Verify how Wine’s `--main-module` wiring is used by other `*.dll16` modules.
  - Cross-check whether `gdi32` import is actually used by current stub implementation or just historical scaffolding.

### `sources/gaming/wine/dlls/olesvr.dll16/olesvr.c`
- **Purpose**: Implements 16-bit OLE server API entry points for `olesvr`, currently as minimal stubbed behavior.
- **Important symbols/types**
  - `OLESTATUS` enum: large legacy status code surface (`OLE_OK`, many `OLE_ERROR_*`, `OLE_WARN_DELETE_DATA`).
  - `OLE_SERVER_USE` (`MULTI`/`SINGLE`), handle typedefs (`LHSERVER`, `LHSERVERDOC`), and 16-bit string alias (`LPCOLESTR16`).
  - Interface-like structs: `OLESERVER`, `OLESERVERVTBL`, `OLESERVERDOC` emulate callback/vtable contract for OLE server/document operations.
  - `static LONG OLE_current_handle`: monotonic fake handle generator for registration calls.
  - Exported APIs: `OleRegisterServer16`, `OleRevokeServer16`, `OleBlockServer16`, `OleUnblockServer16`, `OleRegisterServerDoc16`, `OleRevokeServerDoc16`, `OleRenameServerDoc16`, `OleRevertServerDoc16`, `OleSavedServerDoc16`.
- **Behavior summary**
  - Most functions log `FIXME(...): stub` and return `OLE_OK`.
  - Registration functions assign synthetic handles via `++OLE_current_handle`.
  - `OleUnblockServer16` unconditionally sets `*block = FALSE`.
- **Dependencies**
  - Wine headers: `wine/windef16.h`, `wine/debug.h`.
  - Win headers: `windef.h`, `winbase.h`, `objbase.h`.
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(ole)`.
- **Integration role**
  - Provides ABI-compatible exported entry points expected by 16-bit OLE clients.
  - Maintains load/link compatibility even without full OLE server semantics.
- **Risks**
  - **Semantic mismatch**: always-success returns can mask unsupported behavior and cause downstream logic errors.
  - **State model is fake**: no registry/object lifecycle tracking; revoke/block calls do not enforce anything.
  - **Thread safety**: `OLE_current_handle` is unsynchronized.
  - **Pointer safety**: functions dereference output pointers without null checks (`hRet`, `block`).
- **Study notes**
  - Compare expected behavior against historical Win16 OLESVR docs to identify minimum correctness requirements.
  - Trace callers in Wine tree to see whether stubs are relied on only for app startup/probing vs real OLE workflows.
  - If improving fidelity, start with handle table + validity checks + meaningful error returns before full protocol support.

### `sources/gaming/wine/dlls/olesvr.dll16/olesvr.dll16.spec`
- **Purpose**: Defines exported ordinals/signatures for the 16-bit DLL and maps implemented entries to C functions.
- **Important exports/config**
  - Ordinals `2..10` mapped to implemented `Ole*16` functions with `pascal` calling convention and Win16-style signatures.
  - Ordinal `#1 WEP` reserved (classic Win16 DLL entry pattern).
  - Multiple higher ordinals (`11`, `12`, `21..31`) marked `stub` (unimplemented APIs/window procs/helpers).
- **Dependencies**
  - Relies on matching function names/signatures in `olesvr.c`.
  - ABI/calling-convention compatibility is critical for legacy binaries.
- **Integration role**
  - Primary ABI contract for dynamic linking by ordinal/name in Win16 compatibility scenarios.
  - Clearly separates currently implemented minimal surface from unimplemented historical entry points.
- **Risks**
  - Stubbed ordinals may break applications expecting full OLESVR behavior.
  - Any signature drift between `.spec` and C prototypes would cause runtime corruption in 16-bit calls.
- **Study notes**
  - Validate ordinals against native Win16 OLESVR export tables if aiming for higher compatibility.
  - Prioritize implementing stubs most likely invoked by real apps (`OLEQUERYSERVERVERSION`, object revoke paths, wndproc-related entries).

