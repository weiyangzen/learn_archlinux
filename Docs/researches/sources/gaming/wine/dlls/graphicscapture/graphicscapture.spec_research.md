# Research: sources/gaming/wine/dlls/graphicscapture/graphicscapture.spec

Source group: `group-018869-c6a929a3fd16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/graphicscapture/Makefile.in`
- **Purpose**: Build definition for Wine’s `graphicscapture.dll` WinRT component.
- **Important symbols/config**:
  - `MODULE = graphicscapture.dll`
  - `IMPORTS = combase` (COM/WinRT base runtime dependency)
  - `SOURCES = classes.idl main.c session.c`
- **Dependencies**: Wine build system + `combase`; generated headers/type info from IDL.
- **Integration role**: Wires IDL + implementation sources into one DLL that exports activation entry points.
- **Risks**: Minimal build surface, but missing imports or source additions can silently block runtime class activation.
- **Study notes**: This file is the authoritative source list; when behavior seems missing, first verify whether the implementing `.c` file is actually included here.

### `sources/gaming/wine/dlls/graphicscapture/classes.idl`
- **Purpose**: Declares WinRT runtime class metadata for this DLL.
- **Important symbols/config**:
  - `#pragma makedep register` (register-related build handling)
  - `#pragma winrt ns_prefix`
  - Imports `windows.graphics.capture.idl`
  - Declares `runtimeclass GraphicsCaptureSession` under `Windows.Graphics.Capture`.
- **Dependencies**: Upstream WinRT capture IDL definitions and Wine’s WIDL toolchain.
- **Integration role**: Provides runtime class identity used by activation (`RuntimeClass_Windows_Graphics_Capture_GraphicsCaptureSession` in C code).
- **Risks**: Namespace/class-name mismatch would break `DllGetActivationFactory` lookup.
- **Study notes**: Treat this as the class-contract side; implementation compatibility depends on exact runtime class naming.

### `sources/gaming/wine/dlls/graphicscapture/graphicscapture.spec`
- **Purpose**: Declares exported DLL entry points in Wine spec format.
- **Important symbols/config**:
  - `DllCanUnloadNow` (private export)
  - `DllGetActivationFactory(ptr ptr)` (private export)
- **Dependencies**: Exported functions must exist in compiled objects or linked helpers.
- **Integration role**: Exposes WinRT activation plumbing to loader/COM infrastructure.
- **Risks**: Export/signature drift causes runtime load/activation failures.
- **Study notes**: `DllGetActivationFactory` is implemented in `main.c`; `DllCanUnloadNow` is not shown in provided sources (likely elsewhere or unresolved stub path).

### `sources/gaming/wine/dlls/graphicscapture/main.c`
- **Purpose**: Implements class-to-factory dispatch for WinRT activation.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(capture)`
  - `DllGetActivationFactory(HSTRING classid, IActivationFactory **factory)`
  - Uses `WindowsGetStringRawBuffer`, compares against `RuntimeClass_Windows_Graphics_Capture_GraphicsCaptureSession`.
  - Uses global `session_factory`.
- **Dependencies**: `private.h`, WinRT string APIs, factory object from `session.c`.
- **Integration role**: Central activation gate; maps runtime class string to factory interface.
- **Risks**:
  - No null-check of `factory`/`classid` before dereference/use.
  - Only one class supported; any additional runtimeclasses require explicit branching.
- **Study notes**: Behavior is intentionally narrow: unknown class returns `CLASS_E_CLASSNOTAVAILABLE`, matching WinRT activation expectations.

### `sources/gaming/wine/dlls/graphicscapture/private.h`
- **Purpose**: Internal shared header for this DLL’s WinRT/COM types and helper macros.
- **Important symbols/config**:
  - Includes Win32/WinRT headers (`activation.h`, `windows.foundation.h`, `windows.graphics.capture.h`)
  - `extern IActivationFactory *session_factory;`
  - `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` macro family to forward interface methods to a base `IInspectable`.
- **Dependencies**: COM ABI conventions (`COBJMACROS`, `CONTAINING_RECORD`), Wine/Windows headers.
- **Integration role**: Reduces boilerplate for secondary interfaces (used in `session.c` for `IGraphicsCaptureSessionStatics` forwarding).
- **Risks**:
  - Macro-heavy forwarding can hide ownership/lifetime mistakes.
  - Assumes the forwarded base interface is valid and layout-consistent.
- **Study notes**: Key pattern: one object hosts multiple interfaces, with non-primary interfaces delegating QI/AddRef/Release to primary base.

### `sources/gaming/wine/dlls/graphicscapture/session.c`
- **Purpose**: Implements the activation factory object and `IGraphicsCaptureSessionStatics`.
- **Important symbols/config**:
  - `struct session` with:
    - `IActivationFactory_iface`
    - `IGraphicsCaptureSessionStatics_iface`
    - `LONG ref`
  - `factory_QueryInterface` supports `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`, `IGraphicsCaptureSessionStatics`.
  - `factory_AddRef/Release` use interlocked refcounting.
  - Many methods are stubs returning `E_NOTIMPL` (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`, `ActivateInstance`).
  - `session_statics_IsSupported` sets `*result = FALSE`, returns `S_OK`.
  - Global singleton `session_statics`; exported pointer `session_factory`.
- **Dependencies**: `private.h`, Wine debug logging, COM/WinRT interfaces.
- **Integration role**: Provides the concrete factory object returned by `DllGetActivationFactory`; currently reports Graphics Capture as unsupported.
- **Risks**:
  - Stubbed `IInspectable`/activation methods may break callers expecting full WinRT metadata/activation behavior.
  - `IsSupported = FALSE` hard-disables feature at API level.
  - Singleton with non-destructive `Release` is fine for process lifetime, but unload semantics depend on broader DLL handling.
- **Study notes**: This is a compatibility skeleton: interface surface exists, but functional capture is intentionally not implemented yet.

