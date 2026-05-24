# Research: sources/gaming/wine/dlls/dataexchange/dataexchange.spec

Source group: `group-018706-71cf5fd88da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dataexchange/Makefile.in`
- **Purpose:** Build script for `dataexchange.dll` in Wine.
- **Important config/symbols:**  
  - `MODULE = dataexchange.dll`  
  - `IMPORTS = combase user32`  
  - `SOURCES = classes.idl main.c`
- **Dependencies:** `combase` (COM/WinRT plumbing), `user32` (window/`HWND` interactions).
- **Integration role:** Wires IDL-generated WinRT metadata/types with implementation in `main.c`.
- **Risks:** Minimal source list implies feature scope is narrow; behavior is mostly determined by stubbed C code.

### `sources/gaming/wine/dlls/dataexchange/classes.idl`
- **Purpose:** Declares WinRT runtime class metadata for this DLL.
- **Important config/symbols:**  
  - `#pragma makedep register` (register dependency generation behavior)  
  - `#pragma winrt ns_prefix`  
  - Imports `windows.applicationmodel.datatransfer.dragdrop.core.idl`  
  - Declares `runtimeclass CoreDragDropManager` in `Windows.ApplicationModel.DataTransfer.DragDrop.Core`.
- **Dependencies:** External WinRT IDL for drag/drop core types.
- **Integration role:** Supplies class/interface declarations consumed by generated headers and activation paths.
- **Risks:** Very thin declaration surface; if runtime behavior diverges from declared WinRT contract, callers may activate successfully but hit unimplemented methods.

### `sources/gaming/wine/dlls/dataexchange/dataexchange.spec`
- **Purpose:** Declares exported entry points for the DLL.
- **Important symbols:**  
  - `DllCanUnloadNow` (private export)  
  - `DllGetActivationFactory` (private export)  
  - `DllGetClassObject` (private export)
- **Dependencies:** Wine loader/export system; COM/WinRT activation conventions.
- **Integration role:** Exposes the DLL as an activation/class-object provider.
- **Risks:** Export list advertises COM-style lifecycle/activation APIs even though implementation is partial; callers may get expected symbols but limited behavior.

### `sources/gaming/wine/dlls/dataexchange/main.c`
- **Purpose:** Core implementation of `dataexchange.dll` WinRT/COM objects for drag-drop interop.
- **Important symbols/configuration:**
  - `struct dataexchange`: singleton implementing:
    - `IActivationFactory`
    - `ICoreDragDropManagerStatics`
    - `IDragDropManagerInterop`
  - `dataexchange_QueryInterface`: supports `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`, `ICoreDragDropManagerStatics`, `IDragDropManagerInterop`.
  - `struct core_dragdrop_manager`: per-window object with `ICoreDragDropManager`, `HWND hwnd`, refcount.
  - `create_core_dragdrop_manager(HWND, REFIID, void**)`:
    - rejects invalid windows (`ERROR_INVALID_WINDOW_HANDLE`)
    - rejects desktop window (`E_ACCESSDENIED`)
  - `dragdrop_manager_interop_GetForWindow`: “semi-stub” that creates/returns manager.
  - `DllGetActivationFactory`: always returns global factory (no `classid` filtering).
  - `DllGetClassObject`: always `CLASS_E_CLASSNOTAVAILABLE`.
- **Dependencies:** `private.h` macros/types, Win32 window APIs (`IsWindow`, `GetDesktopWindow`), WinRT drag/drop interfaces.
- **Integration role:** Provides enough surface for apps probing drag-drop manager interop, especially window-based retrieval via `IDragDropManagerInterop`.
- **Risks:**
  - Many methods return `E_NOTIMPL` (IInspectable metadata methods, manager statics, several manager properties/events).
  - `add_TargetRequested` returns fixed token `0xdeadbeef`; removal path is unimplemented.
  - Factory ignores requested class ID, which may violate caller expectations.
  - Singleton refcount never reaches object destruction path (intentional static lifetime, but unload semantics may be incomplete).

### `sources/gaming/wine/dlls/dataexchange/private.h`
- **Purpose:** Internal include hub and helper macros for interface forwarding.
- **Important symbols/configuration:**
  - Includes COM/WinRT and Wine debug headers (`activation.h`, `dragdropinterop.h`, generated WinRT headers).
  - Defines `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macros to auto-forward `QueryInterface/AddRef/Release/GetIids/GetRuntimeClassName/GetTrustLevel` to a base `IInspectable`.
  - Uses `WIDL_using_*` defines before generated header includes to control WinRT namespace/type availability.
- **Dependencies:** Wine COM headers, WIDL-generated Windows headers.
- **Integration role:** Reduces boilerplate for secondary interfaces implemented by the same backing object (`struct dataexchange`).
- **Risks:** Macro-heavy forwarding depends on strict naming/layout conventions; mistakes in embedding/interface member naming can silently miswire casts/dispatch.

### Study Notes
- This DLL is currently a **scaffold/compat layer**: activation works, but most runtime behavior is stubbed.
- The most actionable implemented path is `IDragDropManagerInterop::GetForWindow`, with basic window validation and object creation.
- Future research focus: compare against native `CoreDragDropManager` behavior to prioritize which `E_NOTIMPL` members most impact real apps.

