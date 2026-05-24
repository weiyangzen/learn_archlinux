# Research: sources/gaming/wine/dlls/windows.web/windows.web.spec

Source group: `group-019707-77c9bcc45110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.web/Makefile.in`
- **Purpose:** Build definition for `windows.web.dll` in Wine.
- **Important symbols/config:**  
  - `MODULE = windows.web.dll`  
  - `IMPORTS = combase` (WinRT/COM base dependency)  
  - `SOURCES` includes `classes.idl`, `json_array.c`, `json_object.c`, `json_value.c`, `main.c`.
- **Dependencies:** Wine build system + `combase`; generated headers from IDL.
- **Integration role:** Wires the Windows.Web JSON runtime implementation into Wine’s DLL build pipeline.
- **Risks:** No tests/config guards here; correctness depends entirely on source implementations.
- **Study notes:** Start here to confirm module boundaries and which translation units own runtime behavior.

### `sources/gaming/wine/dlls/windows.web/classes.idl`
- **Purpose:** Registers WinRT runtime classes exposed by this DLL.
- **Important symbols/config:**  
  - `#pragma makedep register` and `#pragma winrt ns_prefix`  
  - Imports `windows.data.json.idl`  
  - Declares `Windows.Data.Json.JsonArray`, `JsonObject`, `JsonValue`.
- **Dependencies:** Upstream WinRT JSON IDL contracts.
- **Integration role:** Drives generated metadata/headers so activation by runtime class name works.
- **Risks:** If class names/signatures drift from implementation or upstream IDL, activation and ABI compatibility break.
- **Study notes:** Cross-check runtime class names against `DllGetActivationFactory` string dispatch.

### `sources/gaming/wine/dlls/windows.web/json_array.c`
- **Purpose:** Implements WinRT `IJsonArray` runtime class and its activation factory.
- **Important symbols/config:**  
  - `struct json_array` (`elements`, `capacity`, `length`, COM refcount).  
  - `json_array_push()` dynamic growth (`max(32, capacity*3/2)`), AddRef on inserted value.  
  - `IJsonArrayVtbl` implements typed accessors (`GetObjectAt`, `GetArrayAt`, etc.).  
  - `json_array_factory` static activation factory.
- **Dependencies:** `IJsonValue` methods for typed extraction; WinRT/COM (`IActivationFactory`, `IInspectable`).
- **Integration role:** Used by parser in `json_value.c` for array nodes and exposed via `DllGetActivationFactory`.
- **Risks:**  
  - Many `IInspectable` methods are `E_NOTIMPL` (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`).  
  - No mutation/removal APIs beyond internal `json_array_push`; surface is partial.
- **Study notes:** Lifetime management is mostly disciplined (AddRef on push, Release on destroy).

### `sources/gaming/wine/dlls/windows.web/json_object.c`
- **Purpose:** Implements WinRT `IJsonObject` and activation factory.
- **Important symbols/config:**  
  - `struct json_object` wraps `IMap_HSTRING_IInspectable *members`.  
  - `factory_ActivateInstance()` activates `Windows.Foundation.Collections.PropertySet` and QIs to `IMap_HSTRING_IInspectable`.  
  - Methods: `GetNamedValue`, `SetNamedValue`, typed getters (`GetNamedObject/Array/String/Number/Boolean`).
- **Dependencies:** `RoActivateInstance`, `RuntimeClass_Windows_Foundation_Collections_PropertySet`, WinRT collections/map APIs.
- **Integration role:** Object backing store for parsed JSON objects and public runtime class activation.
- **Risks:**  
  - **High-risk bug pattern:** typed getters release `internal_value` before subsequent use (`get_ValueType` / `Get*`), implying use-after-release potential.  
  - `IInspectable` metadata methods are stubs (`E_NOTIMPL`).
- **Study notes:** PropertySet reuse is pragmatic (delegates key/value storage), but typed getter lifetime ordering should be audited first.

### `sources/gaming/wine/dlls/windows.web/json_value.c`
- **Purpose:** Implements `IJsonValue`, `IJsonValueStatics`, and JSON parsing/creation helpers.
- **Important symbols/config:**  
  - `struct json_value` tagged union (`JsonValueType` + bool/string/number/array/object payload).  
  - `json_value_vtbl` includes typed getters and `get_ValueType`; `Stringify` is stubbed.  
  - `json_value_statics_vtbl`: `Parse`, `TryParse` (stub), `CreateBooleanValue`, `CreateNumberValue`, `CreateStringValue`.  
  - Parser helpers: `json_buffer_next`, `json_buffer_take`, `parse_json_string`, `parse_json_value`, `parse_json_array`, `parse_json_object`.
- **Dependencies:** `json_array_factory`, `json_object_factory`, WinRT string APIs (`WindowsCreateString`, `WindowsDuplicateString`, etc.), C wide-char numeric parse (`wcstold`).
- **Integration role:** Core JSON model + parser entrypoint backing `Windows.Data.Json.JsonValue` runtime behavior.
- **Risks:**  
  - `TryParse` and `Stringify` are unimplemented (`E_NOTIMPL`) so contract coverage is incomplete.  
  - Numeric parse path relies on `wcstold`; edge-case behavior depends on `errno` and remaining-buffer validation.  
  - Parser is hand-rolled; correctness/security depends on strict state transitions.
- **Study notes:** Parsing pipeline is cleanly layered and reuses object/array activators; good focal point for conformance testing.

### `sources/gaming/wine/dlls/windows.web/main.c`
- **Purpose:** DLL entrypoints for class/factory retrieval.
- **Important symbols/config:**  
  - `DllGetClassObject()` always returns `CLASS_E_CLASSNOTAVAILABLE` (COM class object path not implemented).  
  - `DllGetActivationFactory()` dispatches by runtime class name to `json_array_factory`, `json_object_factory`, `json_value_factory`.
- **Dependencies:** WinRT HSTRING APIs + global factory symbols from other units.
- **Integration role:** Main WinRT activation hook used by runtime to instantiate JSON classes.
- **Risks:**  
  - No null checks for input pointers (`classid`, `factory`) visible here.  
  - Only 3 class IDs supported; any mismatch fails with `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes:** Confirms module is WinRT-activation-centric rather than classic COM class-object based.

### `sources/gaming/wine/dlls/windows.web/private.h`
- **Purpose:** Internal shared header for this DLL.
- **Important symbols/config:**  
  - Includes WinRT/COM headers (`activation.h`, `roapi.h`, `windows.foundation.h`, `windows.data.json.h`).  
  - Declares external factories: `json_array_factory`, `json_object_factory`, `json_value_factory`.  
  - Declares internal helper `json_array_push`.  
  - Defines `DEFINE_IINSPECTABLE` macro set for forwarding interface methods to a base `IInspectable`.
- **Dependencies:** Wine/Windows headers and generated WinRT interface declarations.
- **Integration role:** Centralizes cross-file contracts and macro utilities (notably used for `IJsonValueStatics` forwarding).
- **Risks:** Macro-heavy forwarding can obscure control flow during debugging if misapplied.
- **Study notes:** Read this before diving into per-file COM method patterns; it explains repeated boilerplate strategy.

### `sources/gaming/wine/dlls/windows.web/windows.web.spec`
- **Purpose:** Export table for the Wine DLL.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`, `DllMain`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec mechanism.
- **Integration role:** Ensures expected Windows-style DLL entrypoints are present and linkable.
- **Risks:** Some exported functions may exist as generic stubs elsewhere; behavior gaps can surface at runtime even when symbol export succeeds.
- **Study notes:** Use with `main.c` to map declared exports to actual implemented behavior.

