# Research: sources/gaming/wine/dlls/olesvr32/olesvr32.spec

Source group: `group-019315-9c5122617b80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/olesvr32/Makefile.in`
- **Purpose:** Declares a tiny Wine DLL build target for `olesvr32.dll`.
- **Important configuration/symbols:**
  - `MODULE = olesvr32.dll`
  - `IMPORTLIB = olesvr32`
  - `SOURCES = olesvr_main.c` (single translation unit)
- **Dependencies:** Build-time dependency is only that one C file; no extra objects/resources defined here.
- **Integration role:** Registers the module in Wine’s build system as the implementation unit for OLE server compatibility exports.
- **Risks:** Minimal build config means all behavior/ABI correctness is concentrated in one source file.
- **Study notes:** Good entry point for tracing module scope; confirms there is no hidden implementation file for missing functionality.

### `sources/gaming/wine/dlls/olesvr32/olesvr32.spec`
- **Purpose:** Defines exported DLL ABI (ordinals/calling conventions) for `olesvr32`.
- **Important symbols/configuration:**
  - Exports ordinals `2..10` as `stdcall` APIs (register/revoke/block/unblock server/doc).
  - `WEP` (ordinal 1) and `OleRevokeObject`/`OleQueryServerVersion` (ordinals 11/12) are declared as `stub`.
- **Dependencies:** Couples Wine runtime loader/export resolver to the function signatures in `olesvr_main.c`.
- **Integration role:** Primary contract for Windows compatibility: external callers bind by name/ordinal here.
- **Risks:**
  - Stubbed exports indicate intentionally incomplete behavior.
  - Signature drift between `.spec` and C prototypes would be ABI-breaking.
- **Study notes:** Use this file first when verifying which legacy OLE1 entry points are expected vs intentionally unimplemented.

### `sources/gaming/wine/dlls/olesvr32/olesvr_main.c`
- **Purpose:** Implements (mostly stub) legacy OLE server APIs exported by `olesvr32`.
- **Important symbols/configuration:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(ole)` with pervasive `FIXME` logging.
  - Large local `OLESTATUS` enum and legacy types (`LHSERVER`, `LHSERVERDOC`, `LPCOLESTR16`, `OLESERVER*` vtables).
  - `static LONG OLE_current_handle;` used to synthesize server/doc handles.
  - Implemented APIs: `OleRegisterServer`, `OleRevokeServer`, `OleBlockServer`, `OleUnblockServer`, `OleRegisterServerDoc`, `OleRevokeServerDoc`, `OleRenameServerDoc`, `OleRevertServerDoc`, `OleSavedServerDoc`.
- **Dependencies:**
  - Wine/Windows headers: `windef.h`, `winbase.h`, `objbase.h`, `wine/debug.h`.
  - Runtime behavior depends on Wine debug infrastructure, not real OLE backend state.
- **Integration role:** Compatibility shim so apps expecting OLE1 server functions can link/call without hard failure; behavior is mostly success-returning no-op.
- **Risks:**
  - **Semantic false positives:** functions often return `OLE_OK` despite no real work.
  - **Null-pointer hazards:** unconditional writes (`*hRet`, `*block`) without argument validation.
  - **Thread safety:** `OLE_current_handle` increment is unsynchronized.
  - **State model gaps:** revoke/block/save/revert do not track or enforce server/doc lifecycle.
  - **Observability noise:** repeated `FIXME` logs in normal execution paths.
- **Study notes:**
  - This is a legacy OLE1 surface, not full COM/OLE2.
  - Ordinal comments (`[OLESVR32.x]`) help map source functions back to `.spec`.
  - `OleRevokeObject` and `OleQueryServerVersion` are absent here by design (stubbed in `.spec`).

