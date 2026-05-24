# Research: sources/gaming/wine/dlls/dhtmled.ocx/dhtmled_private.h

Source group: `group-018737-063d2db0bdf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dhtmled.ocx/Makefile.in`
- **Purpose:** Build recipe for Wine’s `dhtmled.ocx` ActiveX module.
- **Important symbols/configuration:**  
  - `MODULE = dhtmled.ocx`  
  - `IMPORTS = uuid ole32 oleaut32 user32 gdi32`  
  - `SOURCES = dhtmled.rc dhtmled_tlb.idl edit.c main.c`
- **Dependencies:** Core COM/OLE libs (`ole32`, `oleaut32`), GUIDs (`uuid`), UI/DPI helpers (`user32`, `gdi32`).
- **Integration role:** Defines the full artifact composition: COM entrypoints (`main.c`), control implementation (`edit.c`), registration/resource metadata (`.rc`, `.rgs`), and type library IDL.
- **Risks:** Missing import declarations or source list drift can break runtime COM behavior even if compilation succeeds.
- **Study notes:** This file is the quickest map of module boundaries and intended external ABI surface.

### `sources/gaming/wine/dlls/dhtmled.ocx/dhtmled.ocx.spec`
- **Purpose:** Exposes COM DLL exports for loader/registration usage.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Exported functions must be implemented (directly or via Wine helper/macros) elsewhere in module build.
- **Integration role:** Defines binary export contract expected by COM activation and registration tooling.
- **Risks:** If export signatures/order mismatch implementation, COM loading or registration can fail.
- **Study notes:** ABI declaration is minimal and conventional for in-proc COM controls.

### `sources/gaming/wine/dlls/dhtmled.ocx/dhtmled.rc`
- **Purpose:** Resource script wiring registry script into module resources.
- **Important symbols/configuration:** `1 WINE_REGISTRY dhtmled.rgs` with `@makedep` on `dhtmled.rgs`.
- **Dependencies:** Wine resource/registration pipeline; `dhtmled.rgs`.
- **Integration role:** Enables registration data packaging used by `DllRegisterServer`.
- **Risks:** Registry content inconsistency with code CLSIDs/ProgIDs causes activation failures.
- **Study notes:** This is metadata-only glue; behavior lives in `.rgs` + COM code.

### `sources/gaming/wine/dlls/dhtmled.ocx/dhtmled.rgs`
- **Purpose:** COM registry template for CLSID/ProgID and control metadata.
- **Important symbols/configuration:**  
  - CLSID `{2d360200-fff5-11d1-8d03-00a0c959bc0a}`  
  - ProgID `DHTMLEdit.DHTMLEdit` and `CurVer = DHTMLEdit.DHTMLEdit.1`  
  - `Control` key and `MiscStatus` (`'1' = '131473'`)
- **Dependencies:** Must match constants in `dhtmled.h` and runtime class factory (`CLSID_DHTMLEdit`).
- **Integration role:** Makes the control discoverable/instantiable via COM and tags it as an ActiveX control.
- **Risks:** Hard-coded status flags may not reflect actual implemented behavior in `edit.c`; host assumptions may be wrong.
- **Study notes:** Cross-check this file against `OleObject_GetMiscStatus` path and CLSID checks in `DllGetClassObject`.

### `sources/gaming/wine/dlls/dhtmled.ocx/dhtmled_private.h`
- **Purpose:** Internal interface between module entrypoint and control implementation.
- **Important symbols/configuration:**  
  - `HRESULT dhtml_edit_create(REFIID iid, void **out);`  
  - `void release_typelib(void);`
- **Dependencies:** `main.c` calls both; `edit.c` implements both.
- **Integration role:** Keeps public COM entrypoint logic decoupled from object implementation details.
- **Risks:** Small header but central lifecycle seam; signature changes would break class factory/linking.
- **Study notes:** Treat as internal API contract for object creation + typelib cleanup.

### `sources/gaming/wine/dlls/dhtmled.ocx/dhtmled_tlb.idl`
- **Purpose:** Type library build input for DHTMLEdit interfaces.
- **Important symbols/configuration:** `#pragma makedep regtypelib`, includes `dhtmled.idl`.
- **Dependencies:** External `dhtmled.idl` definitions and Wine typelib registration tooling.
- **Integration role:** Provides automation metadata consumed by `IDispatch` helpers in `edit.c` (`LoadRegTypeLib`, `ITypeInfo_Invoke`).
- **Risks:** Typelib registration/version mismatch (`LIBID_DHTMLEDLib`, version 1.0 expected in code) breaks late binding.
- **Study notes:** This file is thin, but typelib availability is critical to `GetIDsOfNames/Invoke`.

### `sources/gaming/wine/dlls/dhtmled.ocx/edit.c`
- **Purpose:** Core `DHTMLEdit` COM object implementation (multi-interface ActiveX skeleton).
- **Important symbols/configuration:**  
  - `DHTMLEditImpl` aggregates many interfaces (`IDHTMLEdit`, `IOleObject`, `IViewObjectEx`, `IPersist*`, `IOleControl`, `IConnectionPointContainer`, etc.).  
  - Typelib cache: `typelib`, `typeinfos[]`, `load_typelib()`, `get_typeinfo()`, `release_typelib()`.  
  - Interface routing via `dhtml_edit_qi()` and shared refcount helpers.  
  - Connection point configured for `DIID__DHTMLEditEvents`.  
  - Default extent computed from DPI (`192` HIMETRIC-scaled).
- **Dependencies:** COM/OLE/ActiveX contracts from `dhtmled.h` and platform headers; registered typelib (`LIBID_DHTMLEDLib`); registry misc status (`OleRegGetMiscStatus`).
- **Integration role:** Actual runtime object returned by class factory; provides automation dispatch path while most behavior is stubbed.
- **Risks:**  
  - Large functional gap: most methods return `E_NOTIMPL` or placeholder `S_OK`, so many hosts will instantiate but fail on real editing features.  
  - Partial lifecycle/event support (`IConnectionPoint` mostly stubbed) can break event-driven hosts.  
  - Some methods dereference output pointers with minimal validation; caller robustness depends on host behavior.
- **Study notes:**  
  - Implemented core today: COM identity/querying, client site set/get, extent set/get, typeinfo-backed `IDispatch`.  
  - Good starting points for future work: `ExecCommand/QueryStatus`, DOM getters/setters, persistence, in-place activation/UI methods.

### `sources/gaming/wine/dlls/dhtmled.ocx/main.c`
- **Purpose:** DLL entrypoints and class factory plumbing for `CLSID_DHTMLEdit`.
- **Important symbols/configuration:**  
  - `ClassFactoryImpl` with `create` callback.  
  - `DllMain` disables thread callbacks and releases cached typelib on process detach.  
  - `DllGetClassObject` returns class factory only for `CLSID_DHTMLEdit`.
- **Dependencies:** `dhtml_edit_create()` and `release_typelib()` from `edit.c`; COM headers/interfaces.
- **Integration role:** Activation gateway from COM runtime into control object implementation.
- **Risks:**  
  - Only one CLSID supported; any expected aliases/versions must be handled via registry, not code.  
  - No custom unload/lock tracking beyond standard stubs shown here.
- **Study notes:** Clean, minimal COM server bootstrap; most behavioral complexity intentionally delegated to `edit.c`.

