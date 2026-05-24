# Research: sources/gaming/wine/dlls/objsel/objsel_classes.idl

Source group: `group-019274-e90a8e65a2fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/objsel/Makefile.in`
- **Purpose:** Build definition for `objsel.dll` (Wine implementation of the AD object picker COM server).
- **Important config/symbols:**
  - `MODULE = objsel.dll`
  - `SOURCES = objsel.c objsel_classes.idl`
  - `IMPORTS = strmiids uuid ole32 advapi32`
  - `VER_FILEDESCRIPTION_STR = "Wine objsel"`
- **Dependencies:** COM/UUID and OLE infrastructure (`ole32`, `uuid`, `strmiids`), plus `advapi32` at link level.
- **Integration role:** Wires C implementation + IDL class metadata into a loadable Wine DLL.
- **Risks:** Import list may drift from actual usage while implementation is still mostly stubbed.
- **Study notes:** Track whether additional sources (registration helpers/tests) should be in this module as functionality expands.

### `sources/gaming/wine/dlls/objsel/objsel.c`
- **Purpose:** Minimal COM server implementation for `CLSID_DsObjectPicker`, with an `IDsObjectPicker` object and class factory.
- **Important symbols/behavior:**
  - `IDsObjectPickerImpl` with `IDsObjectPicker_iface` + `ref`.
  - `OBJSEL_IDsObjectPicker_QueryInterface/AddRef/Release` implemented.
  - `OBJSEL_IDsObjectPicker_Initialize()` is stub (`FIXME`, returns `S_OK`).
  - `OBJSEL_IDsObjectPicker_InvokeDialog()` is stub (`FIXME`, returns `S_FALSE`).
  - `class_factory_*` implements `IClassFactory`.
  - `DllGetClassObject()` serves only `CLSID_DsObjectPicker`.
- **Dependencies:** `objidl.h`, `objsel.h`, Wine debug macros; Win32 heap and interlocked APIs; GUID/IID/CLSID comparisons.
- **Integration role:** Entry point used by COM activation to obtain class factory and instantiate `IDsObjectPicker`.
- **Risks/compat issues:**
  - Core picker functionality is unimplemented (stubs), so callers may see success from `Initialize` but no dialog behavior.
  - `class_factory_CreateInstance()` only accepts `IID_IDsObjectPicker`; requests for `IID_IUnknown` return class-not-available instead of standard COM pattern.
  - `DllGetClassObject()` dereferences `out` without null check.
  - Static class factory refcount is increment/decremented but not tied to unload policy here.
- **Study notes:** Verify expected return semantics against native behavior; inspect related registration and any tests to confirm intended COM compatibility surface.

### `sources/gaming/wine/dlls/objsel/objsel.spec`
- **Purpose:** Declares exported DLL entry points for Wine’s PE/Spec layer.
- **Important exports:**
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
- **Dependencies:** COM server lifecycle and registration contract.
- **Integration role:** Defines what external COM/runtime loaders can call.
- **Risks:** In the provided C file, only `DllGetClassObject` is visible; implementations for other exports are not shown here.
- **Study notes:** Confirm where `DllCanUnloadNow`/registration functions are implemented (or auto-generated) to ensure spec/runtime consistency.

### `sources/gaming/wine/dlls/objsel/objsel_classes.idl`
- **Purpose:** COM class metadata for registration/type generation.
- **Important symbols/configuration:**
  - `#pragma makedep register` (registration-related build dependency hook).
  - `coclass DsObjectPicker` with UUID `17d6ccd8-3b7b-11d2-b9e0-00c04fd8dbf7`.
  - Exposes `interface IDsObjectPicker`.
  - `threading(both)` declared.
- **Dependencies:** `IDsObjectPicker` interface definition (from included headers/IDL set outside this snippet).
- **Integration role:** Declares CLSID/class threading model used by COM activation and registration artifacts.
- **Risks:** Threading model advertises broader capability than current stubbed implementation demonstrates.
- **Study notes:** Cross-check generated registry/type outputs against runtime behavior in `objsel.c` (especially interface support and activation expectations).

