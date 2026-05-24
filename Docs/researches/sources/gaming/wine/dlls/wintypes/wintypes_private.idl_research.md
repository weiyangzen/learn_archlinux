# Research: sources/gaming/wine/dlls/wintypes/wintypes_private.idl

Source group: `group-019805-f77641e709de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wintypes/Makefile.in`
- **Purpose:** Build manifest for `wintypes.dll` WinRT support module in Wine.
- **Important config/symbols:** `MODULE = wintypes.dll`, `IMPORTLIB = wintypes`, `IMPORTS = combase`, and source list (`buffer.c`, `main.c`, `map.c`, `propertyset.c`, `storage.c`, IDLs).
- **Dependencies:** Hard link-time dependency on `combase`; IDL-generated headers/types are part of build outputs.
- **Integration role:** Defines the compilation unit boundary for WinRT activation/runtime-type helpers shipped by this DLL.
- **Risks:** Missing/incorrect source registration here would silently exclude runtimeclass support at build time.
- **Study notes:** Use this file first to map feature ownership across C/IDL files.

## FILE: `sources/gaming/wine/dlls/wintypes/buffer.c`
- **Purpose:** Implements WinRT `Windows.Storage.Streams.Buffer` factory + `IBuffer` object with raw byte access (`IBufferByteAccess`).
- **Important symbols/configuration:**  
  `buffer_factory_statics`, `buffer` struct (flexible `data[]`), `buffer_factory_statics_Create()`, `buffer_put_Length()` capacity guard, exported `buffer_activation_factory`.
- **Dependencies:** `private.h`, `robuffer.h` (`IBufferByteAccess`), COM/WinRT interfaces (`IActivationFactory`, `IInspectable`, `IBuffer`).
- **Integration role:** `DllGetActivationFactory` in `main.c` returns this factory for `Windows.Storage.Streams.Buffer`.
- **Risks:** Many metadata methods are stubbed (`GetIids`, `GetRuntimeClassName`, `GetTrustLevel`, `ActivateInstance`); callers needing full WinRT metadata behavior may fail.
- **Study notes:** Object lifetime/refcount flow is straightforward; raw data pointer is always internal `data[]`, and length/capacity semantics are mostly correct.

## FILE: `sources/gaming/wine/dlls/wintypes/classes.idl`
- **Purpose:** Declares runtimeclasses exposed by this DLL for WinRT metadata/registration.
- **Important symbols/configuration:** Runtimeclasses: `PropertyValue`, `PropertySet`, `ApiInformation`, `Buffer`, `DataWriter`; `#pragma makedep register`, `#pragma winrt ns_prefix`.
- **Dependencies:** Imports foundation/metadata/streams IDLs.
- **Integration role:** Drives generated registration/metadata used by activation and interface projections.
- **Risks:** Declared runtimeclasses can outpace implementation completeness (several implementations are partial/stubbed).
- **Study notes:** Good cross-check file for activation class strings in `DllGetActivationFactory`.

## FILE: `sources/gaming/wine/dlls/wintypes/main.c`
- **Purpose:** Core DLL entry logic for WinRT activation + major in-DLL implementations: `ApiInformation`, `PropertyValue`, `RoParseTypeName`, and metadata APIs.
- **Important symbols/configuration:**  
  `present_contracts[]` (currently only `Windows.Foundation.UniversalApiContract` up to major 10),  
  `api_information_statics_*`,  
  `property_value_statics_*` + `property_value` + many `IReference<T>` adapters,  
  `DllGetActivationFactory()`, `RoParseTypeName()`.
- **Dependencies:** `private.h` macros, WinRT string APIs, COM ABI, external factories (`property_set_factory`, `buffer_activation_factory`, `data_writer_activation_factory`).
- **Integration role:** Central factory router for runtimeclass names and home of shared runtime metadata helpers.
- **Risks:**  
  - `ApiInformation` is mostly stubs (`E_NOTIMPL`) except limited contract-major check.  
  - `RoIsApiContractMajorVersionPresent` hardcodes `FALSE`.  
  - `RoResolveNamespace` largely stubbed.  
  - `CreateEmpty` returns `NULL` `IInspectable` on success (likely behavior mismatch for some consumers).  
  - Several `IInspectable` metadata methods are unimplemented across objects.
- **Study notes:** `RoParseTypeName` has substantive parser logic (generic backtick syntax, nested params, strict space handling); this is one of the least-stubbed platform-like parts.

## FILE: `sources/gaming/wine/dlls/wintypes/map.c`
- **Purpose:** Generic `HSTRING -> IInspectable` map implementation used for WinRT collection interfaces, with iterable/view/iterator/pair support and optional locking wrapper.
- **Important symbols/configuration:**  
  `map_entry`, `map_entries_lower_bound()` (sorted-array binary search),  
  `single_threaded_map_create()`, `multi_threaded_map_create()`,  
  `map_view` serial-change detection (`E_CHANGED_STATE`),  
  `locked_map` with `SRWLOCK`.
- **Dependencies:** WinRT string ops (`WindowsCompareStringOrdinal`, `WindowsDuplicateString`), COM interfaces from generated headers, `private.h` interface-forwarding macros.
- **Integration role:** Backing storage engine for `PropertySet` and potentially other WinRT map-like containers.
- **Risks:**  
  - `map_entry_clear()` calls `IInspectable_AddRef` instead of release: likely leak/logic bug.  
  - `map_view_create()` ignores `first` offset when copying entries (`map->entries + i`): `Split()` views likely wrong.  
  - `iterator_GetMany()` reports `*count = len` even when `items_size < len`: count mismatch risk.
- **Study notes:** Design is sorted contiguous storage (not hash map), so lookup is `O(log n)`, insert/remove `O(n)`.

## FILE: `sources/gaming/wine/dlls/wintypes/private.h`
- **Purpose:** Internal shared header for this DLL.
- **Important symbols/configuration:**  
  `struct map_iids`, factory externs (`data_writer_activation_factory`, `buffer_activation_factory`, `property_set_factory`), map create APIs, and helper macros `DEFINE_IINSPECTABLE*` for interface forwarding.
- **Dependencies:** Win32/COM headers, WinRT headers (`windows.foundation.metadata.h`, `windows.storage.streams.h`, etc.), internal generated `wintypes_private.h`.
- **Integration role:** Glue layer that standardizes ABI forwarding and cross-file symbols.
- **Risks:** Macro-heavy forwarding can hide ownership/reference semantics mistakes.
- **Study notes:** Understanding these macros is key to reading `map.c`, `propertyset.c`, and parts of `main.c` quickly.

## FILE: `sources/gaming/wine/dlls/wintypes/propertyset.c`
- **Purpose:** Implements `Windows.Foundation.Collections.PropertySet` activation and object shell.
- **Important symbols/configuration:**  
  `propertyset` struct exposing `IPropertySet` + `IObservableMap<...>`,  
  factory `factory_ActivateInstance()`,  
  use of `multi_threaded_map_create()` with map IID bundle.
- **Dependencies:** `map.c` map implementation via `private.h`; WinRT collection interfaces; COM activation.
- **Integration role:** Supplies runtimeclass `Windows.Foundation.Collections.PropertySet` and delegates map behavior to inner map object.
- **Risks:**  
  - `IObservableMap` event methods are stubs (`add_MapChanged`/`remove_MapChanged`).  
  - Most `IInspectable` metadata methods are stubs.  
  - Correctness depends on inner map implementation quality (which has suspected issues).
- **Study notes:** Outer/inner aggregation pattern is intentional; `QueryInterface` falls through to inner map for broader collection interfaces.

## FILE: `sources/gaming/wine/dlls/wintypes/storage.c`
- **Purpose:** Provides activation factory skeleton for `Windows.Storage.Streams.DataWriter`.
- **Important symbols/configuration:** `data_writer` struct (factory + refcount), exported `data_writer_activation_factory`.
- **Dependencies:** `private.h`, COM/WinRT activation interfaces.
- **Integration role:** Hooked by `DllGetActivationFactory` for `Windows.Storage.Streams.DataWriter`.
- **Risks:** `ActivateInstance` is stub-like: logs FIXME, returns `S_OK`, but does not construct/populate `instance` (likely ABI/behavior bug for consumers).
- **Study notes:** This is currently placeholder infrastructure, not a functional `DataWriter` runtimeclass.

## FILE: `sources/gaming/wine/dlls/wintypes/wintypes.spec`
- **Purpose:** Export table for `wintypes.dll`.
- **Important symbols/configuration:** Exports `DllGetActivationFactory`, `DllGetClassObject`, `RoParseTypeName`, `RoResolveNamespace`, `RoIsApiContractMajorVersionPresent`; several `Ro*` entries marked `@ stub`.
- **Dependencies:** Must match implemented ABI signatures in C sources.
- **Integration role:** Defines what external modules can import and which APIs remain placeholders.
- **Risks:** Stubbed exports may satisfy link/load but fail at runtime expectations.
- **Study notes:** Useful for quickly separating implemented surface vs declared-but-unimplemented APIs.

## FILE: `sources/gaming/wine/dlls/wintypes/wintypes_private.idl`
- **Purpose:** Internal IDL augmentation for generated private headers.
- **Important symbols/configuration:** Declares `Windows.Foundation.IReference<HSTRING>` specialization; `#pragma makedep header`.
- **Dependencies:** Imports `windows.foundation.idl`.
- **Integration role:** Ensures Wine has generated interface/type definitions for `IReference<HSTRING>` used by `PropertyValue` implementation.
- **Risks:** If this declaration is missing/mismatched, `IReference_HSTRING` ABI symbols in `main.c` break.
- **Study notes:** Small file, high leverage: it enables concrete templated WinRT interface projections not always present in base headers.

