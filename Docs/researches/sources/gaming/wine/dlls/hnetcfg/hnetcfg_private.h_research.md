# Research: sources/gaming/wine/dlls/hnetcfg/hnetcfg_private.h

Source group: `group-018879-27dd24f7669c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/hnetcfg/Makefile.in`
- **Purpose:** Build script for `hnetcfg.dll` (Wine implementation of Windows firewall/UPnP COM server).
- **Important config:** `MODULE=hnetcfg.dll`; `EXTRADLLFLAGS=-Wb,--prefer-native` biases toward native DLL when present.
- **Dependencies:** Static imports `oleaut32`, `ole32`, `advapi32`, `mpr`, `uuid`; delay-loads `ws2_32`, `winhttp`, `shcore`, `xmllite`.
- **Integration role:** Wires together COM-facing sources (`manager.c`, `policy.c`, `profile.c`, `service.c`, `apps.c`, `port.c`, registry/type library IDLs).
- **Risks/study notes:** Delay imports mean runtime paths can fail late (network/XML code especially in `port.c`).

## `sources/gaming/wine/dlls/hnetcfg/apps.c`
- **Purpose:** Implements `INetFwAuthorizedApplication` and `INetFwAuthorizedApplications`, plus shared `get_typeinfo()`/`release_typelib()`.
- **Important symbols:** `fw_app`, `fw_apps`, `NetFwAuthorizedApplication_create`, `NetFwAuthorizedApplications_create`, `get_typeinfo`.
- **Dependencies:** COM automation (`IDispatch` via `ITypeInfo`), `mpr` (`WNetGetUniversalNameW`), filesystem path normalization (`GetFullPathNameW`, `GetLongPathNameW`).
- **Integration role:** Supplies app-level firewall policy objects used from profile/policy APIs.
- **Risks:** Many methods are stubs (`E_NOTIMPL` or no-op `S_OK`). `fw_app_get_Enabled` writes through `enabled` without null-check.  
- **High-risk mismatch:** `tid_id[]` does not match `enum type_id` in `hnetcfg_private.h` (missing `INetFwRule`/`INetFwRules` entries), which can cause wrong typeinfo dispatch or out-of-bounds access.

## `sources/gaming/wine/dlls/hnetcfg/hnetcfg.c`
- **Purpose:** DLL entrypoint/class factory router (`DllMain`, `DllGetClassObject`) for exposed COM classes.
- **Important symbols:** `hnetcfg_cf`, `hnetcfg_cf_CreateInstance`, class-factory singletons (`fw_manager_cf`, `fw_app_cf`, `fw_openport_cf`, `fw_policy2_cf`, `fw_rule_cf`, `upnpnat_cf`).
- **Dependencies:** COM class factory contracts; `release_typelib()` on process detach.
- **Integration role:** Central activation layer mapping CLSIDs to per-feature constructors.
- **Risks/study notes:** `AddRef/Release` are fixed constants (static factory pattern; intentional but nonstandard looking). Only subset of coclasses registered here (e.g., no explicit `NetFwProduct(s)` factory).

## `sources/gaming/wine/dlls/hnetcfg/hnetcfg.idl`
- **Purpose:** COM coclass registration metadata (ProgIDs, threading model, CLSIDs).
- **Important config:** `#pragma makedep register` drives registration artifacts; coclasses for `FwMgr`, `FwAuthorizedApplication`, `FwOpenPort`, `FwPolicy2`, `FwRule`, `FwProduct`, `FwProducts`.
- **Dependencies:** `netfw.idl` interface definitions (indirectly through build).
- **Integration role:** Declares activatable COM classes expected by scripts/apps.
- **Risks:** `NetFwAuthorizedApplication` coclass is declared with `interface INetFwAuthorizedApplications` (plural), likely inconsistent with class name and implementation intent.

## `sources/gaming/wine/dlls/hnetcfg/hnetcfg.spec`
- **Purpose:** Wine export table for DLL entrypoints.
- **Important symbols:** `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` exported as private stdcall.
- **Dependencies:** COM loader/registration machinery in Wine.
- **Integration role:** Makes the DLL loadable/registrable as COM server.
- **Risks/study notes:** Exports imply registration lifecycle support must exist elsewhere and stay consistent with IDL/CLSID map.

## `sources/gaming/wine/dlls/hnetcfg/hnetcfg_private.h`
- **Purpose:** Internal shared declarations for typeinfo IDs and object constructors.
- **Important symbols:** `enum type_id`, `get_typeinfo`, create-functions (`NetFwMgr_create`, `NetFwPolicy2_create`, `IUPnPNAT_create`, etc.).
- **Dependencies:** COM `ITypeInfo` usage across modules.
- **Integration role:** Contract layer linking modules to shared typelib lookup and factory functions.
- **Risks:** Enum ordering is critical; any mismatch with lookup tables (currently in `apps.c`) can silently corrupt behavior.

## `sources/gaming/wine/dlls/hnetcfg/hnetcfg_tlb.idl`
- **Purpose:** Declares/produces the registered type library for firewall+UPnP automation.
- **Important config:** `#pragma makedep regtypelib`; includes `netfw.idl` and `natupnp.idl`.
- **Dependencies:** Microsoft firewall and NAT UPnP interface IDLs.
- **Integration role:** Enables `IDispatch` name binding (`GetIDsOfNames`/`Invoke`) used throughout implementation.
- **Risks/study notes:** Type library version/registration must match `LoadRegTypeLib(LIBID_NetFwPublicTypeLib, 1,0,...)`.

## `sources/gaming/wine/dlls/hnetcfg/manager.c`
- **Purpose:** Implements `INetFwMgr` COM object.
- **Important symbols:** `fw_manager_*`, `NetFwMgr_create`.
- **Dependencies:** Shared typeinfo mechanism; `NetFwPolicy_create`.
- **Integration role:** Entry object for legacy firewall API chain (`Mgr -> Policy -> Profile`).
- **Risks:** Significant stubbing (`get_CurrentProfileType`, `RestoreDefaults`, `IsIcmpTypeAllowed`). `IsPortAllowed` always returns allowed/unrestricted, which may mislead callers.

## `sources/gaming/wine/dlls/hnetcfg/policy.c`
- **Purpose:** Implements `INetFwPolicy`, `INetFwPolicy2`, `INetFwRule`, and `INetFwRules` (+ basic enumerator).
- **Important symbols:** `fw_policy2_get_Rules`, `create_INetFwRules`, `NetFwRule_create`, `NetFwPolicy2_create`, `EnumVARIANT`.
- **Dependencies:** Shared typeinfo, COM automation, object graph to profile/rules.
- **Integration role:** Core policy/rules layer for both legacy and modern firewall COM APIs.
- **Risks:** Most policy2/rule operations are stubs; rules collection is mostly empty. `fwpolicy2_QueryInterface` explicitly rejects `IID_INetFwRules`. Enumerator `Next` is unimplemented (returns `S_FALSE`), so iteration APIs are mostly nonfunctional.
- **Study note:** Strong dependency on correct `type_id` mapping; currently appears inconsistent with `apps.c` lookup table.

## `sources/gaming/wine/dlls/hnetcfg/port.c`
- **Purpose:** Dual implementation:
  - Firewall open-port COM (`INetFwOpenPort`, `INetFwOpenPorts`).
  - UPnP NAT port mapping COM (`IUPnPNAT`, `IStaticPortMappingCollection`, `IStaticPortMapping`, enumerator) with real network interaction.
- **Important symbols:** `upnp_gateway_connection` global state, `grab_gateway_connection`/`release_gateway_connection`, `request_service`, `update_mapping_list`, `static_ports_Add/Remove/Item`.
- **Dependencies:** `ws2_32` SSDP discovery, `winhttp` SOAP requests, `xmllite` parsing, `shlwapi` mem stream, COM automation.
- **Integration role:** Only area with substantial live behavior (router discovery and mapping CRUD), plus firewall open-port object scaffolding.
- **Risks:** Network-facing code with many failure modes/timeouts; global mutable connection state; partial implementations for edit operations and dynamic mapping/event manager. `static_port_mapping_collection_create` returns `S_OK` with `*object=NULL` when no gateway is found (ambiguous API semantics for callers). Shared typeinfo mapping risk applies here too.

## `sources/gaming/wine/dlls/hnetcfg/profile.c`
- **Purpose:** Implements `INetFwProfile`.
- **Important symbols:** `fw_profile_*`, `NetFwProfile_create`.
- **Dependencies:** `NetFwOpenPorts_create`, `NetFwServices_create`, `NetFwAuthorizedApplications_create`.
- **Integration role:** Profile-level aggregator returning child collections (ports/services/apps).
- **Risks:** Most stateful operations are stubs; several methods return default values (`FirewallEnabled = FALSE`) that may not reflect host policy.

## `sources/gaming/wine/dlls/hnetcfg/service.c`
- **Purpose:** Implements `INetFwService` and `INetFwServices`.
- **Important symbols:** `NetFwService_create` (static), `NetFwServices_create`.
- **Dependencies:** `NetFwOpenPorts_create` for per-service port collection.
- **Integration role:** Service-level firewall abstraction hanging off profile.
- **Risks:** Broadly stubbed (`GetTypeInfo*`, invoke, most getters/setters, enumeration). Returns synthetic objects without backing system state.



