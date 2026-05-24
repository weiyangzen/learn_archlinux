# Research: sources/gaming/wine/dlls/devenum/devenum_classes.idl

Source group: `group-018732-ee13aa774765`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/devenum/Makefile.in`
- **Purpose:** Build definition for `devenum.dll` (Wine’s Device Enumerator library).
- **Important symbols/config:** `MODULE=devenum.dll`, `IMPORTS` (DirectShow/COM/multimedia stack), `DELAYIMPORTS=msvfw32`, version metadata, source list (`createdevenum.c`, `devenum_classes.idl`, `devenum_main.c`, `mediacatenum.c`, `parsedisplayname.c`).
- **Dependencies:** Heavy COM + multimedia linkage (`ole32`, `oleaut32`, `winmm`, `dsound`, `avicap32`, DMO GUID libs).
- **Integration role:** Defines compilation/link surface for all runtime registration/enumeration behavior.
- **Risks:** Import list implies runtime coupling to legacy media APIs; delayed import of `msvfw32` may shift failures to runtime.
- **Study notes:** Start here to map which C files own COM entrypoints vs moniker/property-bag logic.

### `sources/gaming/wine/dlls/devenum/createdevenum.c`
- **Purpose:** Implements `ICreateDevEnum` (`SystemDeviceEnum`) and runtime population of device/filter entries exposed as monikers.
- **Important symbols/config:**
  - `devenum_factory_*` (`QueryInterface/AddRef/Release/CreateClassEnumerator`).
  - Registration helpers: `register_codec`, `register_legacy_filters`, `register_dsound_devices`, `register_waveout_devices`, `register_wavein_devices`, `register_midiout_devices`, `register_vfw_codecs`, `register_avicap_devices`.
  - Filter-data pipeline: `DEVENUM_ReadPins`, `DEVENUM_ReadPinTypes`, `create_filter_data`, `write_filter_data`, `free_regfilter2`.
- **Dependencies:** COM (`IParseDisplayName`, `IPropertyBag`, `IAMFilterData`, `IFilterMapper2`), registry APIs, WinMM (`wave*`, `midi*`), DirectSound enumeration, VFW/AVICap.
- **Integration role:** Core producer of per-category moniker backing data; writes codec/device metadata to registry-backed property bags before enumeration.
- **Risks:**
  - Registry-driven parsing is tolerant but can silently skip malformed entries.
  - Some code paths do not check all API return values (best-effort behavior).
  - Fixed-size buffers and legacy registry schema assumptions.
  - Legacy/stub-like completeness (`FIXME` comments, reduced media type coverage).
- **Study notes:** This file explains why enumerations are “materialized on demand” per category instead of static registration-only behavior.

### `sources/gaming/wine/dlls/devenum/devenum.spec`
- **Purpose:** Export table for DLL entrypoints.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Matches COM server contract expected by Wine/Windows loader.
- **Integration role:** Connects runtime loader to class factory and registration logic.
- **Risks:** Exports marked private; interoperability depends on Wine internal expectations.
- **Study notes:** Cross-check implementation presence (e.g., `DllGetClassObject`/registration in `devenum_main.c`).

### `sources/gaming/wine/dlls/devenum/devenum_classes.idl`
- **Purpose:** Declares COM coclasses and category CLSIDs used by devenum.
- **Important symbols/config:** `SystemDeviceEnum`, `DeviceMoniker`, and category coclasses (`AudioRendererCategory`, `VideoInputDeviceCategory`, `LegacyAmFilterCategory`, etc.) with fixed UUIDs and `threading(both)`.
- **Dependencies:** MIDL-generated registration/type metadata.
- **Integration role:** Authoritative CLSID definitions referenced throughout enumeration/registration code.
- **Risks:** Any CLSID mismatch would break category discovery/interop.
- **Study notes:** Treat this as the canonical GUID map for interpreting registry paths and moniker class routing.

### `sources/gaming/wine/dlls/devenum/devenum_main.c`
- **Purpose:** DLL COM bootstrap: class factories, `DllGetClassObject`, register/unregister server.
- **Important symbols/config:**
  - `class_factory` wrapper with static instances for `devenum_factory` and `devenum_parser`.
  - `DllGetClassObject` supports `CLSID_SystemDeviceEnum` and `CLSID_CDeviceMoniker`.
  - `DllRegisterServer` creates DirectShow categories via `IFilterMapper2_CreateCategory`.
- **Dependencies:** COM class factory interfaces, Wine resource registration helpers, `IFilterMapper2`.
- **Integration role:** Entry boundary between COM activation and implementation objects in other files.
- **Risks:** `DllUnregisterServer` is effectively stubbed except resource unregistration; possible stale category artifacts.
- **Study notes:** Good file to understand object lifetime model (static non-heap singleton objects + lightweight class factories).

### `sources/gaming/wine/dlls/devenum/devenum_private.h`
- **Purpose:** Internal shared declarations/types for devenum implementation files.
- **Important symbols/config:** `enum device_type` (`FILTER/CODEC/DMO`), `struct moniker` (dual `IMoniker` + `IPropertyBag`), creation APIs (`*_moniker_create`, `enum_moniker_create`, `create_filter_data`), globals (`devenum_factory`, `devenum_parser`).
- **Dependencies:** DirectShow/DMO headers (`dshow.h`, `dmo.h`, `dmodshow.h`).
- **Integration role:** Defines common object model used by parser/enumerator/binder logic.
- **Risks:** Shared struct layout is critical; refcount/interface misuse would cascade across files.
- **Study notes:** Read before `mediacatenum.c` and `parsedisplayname.c` to follow interface composition.

### `sources/gaming/wine/dlls/devenum/mediacatenum.c`
- **Purpose:** Implements `IEnumMoniker`, `IMoniker`, and `IPropertyBag` behavior for device/category entries.
- **Important symbols/config:**
  - Dynamic storage helper: `array_reserve`.
  - `property_bag_Read/Write` mapping moniker types to registry/DMO-derived metadata.
  - `moniker_BindToObject` creates filter instances from `CLSID` property or wraps DMOs via `CLSID_DMOWrapperFilter`.
  - `moniker_GetDisplayName` formats `@device:sw:`, `@device:cm:`, `@device:dmo:` names.
  - Enumerator sequencing: DMOs first, then DirectShow (`sw_key`), then codec (`cm_key`).
- **Dependencies:** COM moniker/property bag contracts, registry, DMO APIs (`DMOEnum`, `DMOGetTypes`, `DMOGetName`), filter data serialization (`create_filter_data`).
- **Integration role:** Runtime bridge from registry/DMO catalogs to bindable COM monikers consumed by graph-building clients.
- **Risks:**
  - Several COM moniker methods are stubs/partial (`ComposeWith`, `Clone`, etc.).
  - Potential resource-leak or key-handle edge cases need careful audit in failure branches.
  - Behavior depends on registry schema correctness and legacy key presence.
- **Study notes:** This is the central behavior file for client-observable enumeration and binding semantics.

### `sources/gaming/wine/dlls/devenum/parsedisplayname.c`
- **Purpose:** Implements `IParseDisplayName` to convert `@device:*` strings into moniker objects.
- **Important symbols/config:** `devenum_parser_ParseDisplayName` parses `sw:`, `cm:`, `dmo:` prefixes; optional class GUID for filter/codec; mandatory clsid+class pair for DMO form.
- **Dependencies:** `devenum_private.h` moniker constructors, GUID parsing (`CLSIDFromString`).
- **Integration role:** Used by registration helpers (`register_codec`) and external COM callers to resolve string display names into monikers.
- **Risks:**
  - Parsing assumes delimiter and prefix structure; malformed names return `MK_E_SYNTAX`.
  - Uses fixed-size temp buffer (`MAX_PATH`) with GUID-based slicing assumptions.
- **Study notes:** Pair with `moniker_GetDisplayName` in `mediacatenum.c` to verify round-trip expectations.

