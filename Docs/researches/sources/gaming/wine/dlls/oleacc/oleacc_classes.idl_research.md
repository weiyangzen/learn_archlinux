# Research: sources/gaming/wine/dlls/oleacc/oleacc_classes.idl

Source group: `group-019297-d7a2d4162e55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleacc/Makefile.in`
- **Purpose:** Build script for Wine’s `oleacc.dll` (MSAA/OLE Accessibility implementation).
- **Key config:** `MODULE=oleacc.dll`, `IMPORTLIB=oleacc`, imported DLLs: `uuid`, `oleaut32`, `ole32`, `user32`, `rpcrt4`.
- **Build inputs:** `client.c`, `main.c`, `oleacc.rc`, `oleacc_classes.idl`, `propservice.c`, `window.c`.
- **IDL/proxy flags:** `dlldata_EXTRADEFS` sets `ENTRY_PREFIX=OLEACC_`, `PROXY_DELEGATION`, `WINE_REGISTER_DLL` for generated proxy/stub registration.
- **Integration role:** Defines the full compilation + typelib/proxy resource pipeline for this DLL.
- **Risk/study note:** Proxy/IDL macro settings are critical; mismatches can break COM marshaling/registration behavior.

## `sources/gaming/wine/dlls/oleacc/client.c`
- **Purpose:** Implements the `OBJID_CLIENT` accessible object (`IAccessible` + `IOleWindow` + `IEnumVARIANT` + `IServiceProvider`) for window client areas.
- **Important symbols:** `Client` struct, `win_class_vtbl` extension hooks, `create_client_object`, `classes[]` window-class mapping, edit-specific handlers (`edit_*`).
- **Behavior highlights:** Generic child counting/enumeration, hit-testing, role/state/name/value access; edit controls get specialized name/shortcut/value/state logic.
- **Dependencies:** `oleacc_private.h` helpers (`convert_child_id`, `find_class_data`), Win32 window messaging (`WM_GETTEXT`, `WM_GETOBJECT`), COM automation/marshal types.
- **Integration role:** Primary runtime implementation used by `CreateStdAccessibleObject(..., OBJID_CLIENT, ...)`.
- **Risks:** Many `E_NOTIMPL` paths (IDispatch, navigation/selection/default action), simplistic mnemonic parsing (`&` -> `Alt+X`), and API methods often assume non-null out-params.
- **Study note:** Class-specific accessibility behavior is centralized via `win_class_vtbl`; extending support should follow this pattern.

## `sources/gaming/wine/dlls/oleacc/main.c`
- **Purpose:** Core exported API surface for `oleacc.dll` (object creation, object marshaling round-trip, role/state text APIs, class factory dispatch).
- **Important symbols:** `convert_child_id`, `find_class_data`, `CreateStdAccessibleObject`, `AccessibleObjectFromWindow/Point/Event`, `ObjectFromLresult`, `LresultFromObject`, `WindowFromAccessibleObject`.
- **Dependencies:** COM marshaling (`CoMarshalInterface`, `CoUnmarshalInterface`), Win32 atom/mapping/process APIs, resource loading (`LoadString*`), wrappers to generated `OLEACC_Dll*`.
- **Integration role:** Entry point glue between app-side `WM_GETOBJECT` traffic and Wine’s local accessible object implementations.
- **Risks:** Large partial implementation surface (`FIXME`/`E_NOTIMPL`), potential error-path defects (e.g., `LresultFromObject` can return stale `hr` on mapping failure; some handle cleanup paths are fragile), and state-text mapping assumes single-bit-like usage.
- **Study note:** The `LresultFromObject`/`ObjectFromLresult` atom+shared-memory protocol is the key inter-process accessibility bridge.

## `sources/gaming/wine/dlls/oleacc/oleacc.rc`
- **Purpose:** Resource strings for role text and state text returned by `GetRoleText*`/`GetStateText*`.
- **Important config:** English default language; string IDs align with constants in `resource.h` and `oleacc.h` role values.
- **Dependencies:** Included by DLL resource build; consumed by `LoadStringA/W` calls in `main.c`.
- **Integration role:** User-visible/localizable labels for accessibility roles/states.
- **Risks:** Correctness depends on strict ID alignment with code assumptions (especially state ID arithmetic in `GetStateText*`).
- **Study note:** `#msgctxt#...` entries indicate translation-context tagging conventions in Wine resources.

## `sources/gaming/wine/dlls/oleacc/oleacc.spec`
- **Purpose:** Defines exported DLL ABI (stdcall exports, private exports, extern GUID symbols, stubs).
- **Important symbols:** Exports for `AccessibleObjectFrom*`, `AccessibleChildren`, `GetRoleText*`, `GetStateText*`, `LresultFromObject`, `ObjectFromLresult`, `WindowFromAccessibleObject`; stubs for `CreateStdAccessibleProxyA/W`.
- **Dependencies:** Must match implemented functions and calling conventions exactly.
- **Integration role:** Contract boundary used by Wine loader/clients for `oleacc.dll`.
- **Risks:** Stubbed exports advertise API presence but no behavior; callers may succeed in load-time linking but fail at runtime functionality.

## `sources/gaming/wine/dlls/oleacc/oleacc_classes.idl`
- **Purpose:** COM class/type/proxy registration input for accessibility interfaces.
- **Important config:** `#pragma makedep regtypelib/proxy/register`; coclass `PSFactoryBuffer` with `IPSFactoryBuffer`, UUID `03022430-abc4-11d0-bde2-00aa001a1953`.
- **Dependencies:** Includes `oleacc.idl`; generated outputs feed proxy/stub code and registration.
- **Integration role:** Enables COM proxy/stub factory exposure (`CLSID_PSFactoryBuffer`) handled in `DllGetClassObject`.
- **Risks:** IDL/proxy generation coupling is strict; UUID/interface mismatch breaks marshaling interoperability.
- **Study note:** This file is minimal but high-impact for cross-process COM behavior.

## `sources/gaming/wine/dlls/oleacc/oleacc_private.h`
- **Purpose:** Internal shared declarations across `oleacc` C units.
- **Important symbols:** `struct win_class_data`, `find_class_data`, `create_client_object`, `create_window_object`, `get_accpropservices_factory`, `convert_child_id`.
- **Dependencies:** Pulls in generated `oleacc_classes.h` and `servprov.h`.
- **Integration role:** Internal contract linking object creation, class matching, and property-service factory wiring.
- **Risks:** `vtbl` stored as `const void *` weakens type safety; misuse can compile but fail at runtime.
- **Study note:** This header defines the extensibility seam used by both `client.c` and `window.c`.

## `sources/gaming/wine/dlls/oleacc/propservice.c`
- **Purpose:** Skeleton implementation of `IAccPropServices` and class factory for `CLSID_CAccPropServices`.
- **Important symbols:** `AccPropServicesVtbl`, `CAccPropServicesFactoryVtbl`, `get_accpropservices_factory`.
- **Behavior:** `QueryInterface` works for `IUnknown`/`IAccPropServices`; most property APIs return `E_NOTIMPL`; object/factory are static singletons with constant refcounts.
- **Dependencies:** `oleacc_private.h`, COM interfaces from accessibility headers.
- **Integration role:** Exposed via `DllGetClassObject` in `main.c` when `CLSID_CAccPropServices` requested.
- **Risks:** Functional gap is large (all meaningful property annotation APIs stubbed), and nonstandard refcount behavior may surprise strict lifetime assumptions.
- **Study note:** If accessibility property annotations are needed, this file is the primary implementation target.

## `sources/gaming/wine/dlls/oleacc/resource.h`
- **Purpose:** Numeric resource IDs for state text strings.
- **Important symbols:** `IDS_STATE_NORMAL` through `IDS_STATE_HASPOPUP` contiguous range `0x1000..0x101f`.
- **Dependencies:** Used by `oleacc.rc` definitions and `main.c` state-text lookup arithmetic.
- **Integration role:** ID anchor ensuring code-to-resource mapping consistency.
- **Risks:** Any reorder/gap breaks `GetStateText*` lookup logic that increments from `IDS_STATE_NORMAL`.
- **Study note:** Keep this contiguous ordering synchronized with rc table and bit-to-ID mapping logic.

## `sources/gaming/wine/dlls/oleacc/window.c`
- **Purpose:** Implements the `OBJID_WINDOW` accessible object wrapper.
- **Important symbols:** `Window` struct with same multi-interface shape as `Client`; `create_window_object`; partial `Window_accHitTest`; `WindowServiceProvider_QueryService`.
- **Behavior highlights:** `QueryInterface`/refcount/`IOleWindow::GetWindow` implemented; `accHitTest` maps client-area points to `OBJID_CLIENT` dispatch; most other `IAccessible`/`IEnumVARIANT` methods are stubs.
- **Dependencies:** `oleacc_private.h`, Win32 window APIs, `AccessibleObjectFromWindow`.
- **Integration role:** Created by `CreateStdAccessibleObject(..., OBJID_WINDOW, ...)`; acts as top-level window accessibility adapter forwarding into client object when possible.
- **Risks:** Major incompleteness (`E_NOTIMPL` across most interface surface), and non-client accessibility is explicitly unhandled.
- **Study note:** Together with `client.c`, this file defines the object graph (`OBJID_WINDOW` -> `OBJID_CLIENT`) used by hit-testing and object retrieval.

