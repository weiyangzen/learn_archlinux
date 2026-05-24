# Research: sources/gaming/wine/dlls/adsldp/adsldp_private.h

Source group: `group-018421-4db75b0956d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/adsldp/Makefile.in`
- **Purpose:** Defines build recipe for Wine’s `adsldp.dll` (Active Directory LDAP provider implementation).
- **Important symbols/configuration:** `MODULE=adsldp.dll`, `SOURCES` list (`adsldp.c`, `adsldp.idl`, `ldap.c`, `schema.c`, `rsrc.rc`), `EXTRADLLFLAGS=-Wb,--prefer-native`.
- **Dependencies:** Static imports `ole32`, `oleaut32`, `secur32`, `activeds`, `uuid`; delayed import `wldap32` (LDAP runtime path can fail at use-time, not load-time).
- **Integration role:** Connects COM/ADSI-facing code with LDAP transport and schema parsing units into one provider DLL.
- **Risks:** `--prefer-native` can bias behavior toward native DLL if present, affecting reproducibility when debugging Wine-built implementation.
- **Study notes:** Track import boundaries: COM/object model in `adsldp.c`, LDAP error mapping in `ldap.c`, schema typing in `schema.c`.

## FILE: `sources/gaming/wine/dlls/adsldp/adsldp.c`
- **Purpose:** Core ADSI LDAP provider implementation exposing COM classes for `LDAP`, `LDAPNamespace`, and `ADSystemInfo`.
- **Important symbols/configuration:** `CLSID_LDAP`, `CLSID_LDAPNamespace`; class factory table; main object `LDAP_namespace` implementing `IADs`, `IADsOpenDSObject`, `IDirectorySearch`, `IDirectoryObject`, `IADsObjectOptions`.
- **Dependencies:** Uses Win32 COM (`IUnknown`, `IDispatch`, class factory), ADSI interfaces (`iads.h`), LDAP APIs (`winldap.h`, `winber.h`), SSPI/secur32 for negotiate bind, helper functions from `adsldp_private.h`.
- **Integration role:** Bridges ADSI calls to LDAP operations: path parsing (`LDAP://...`), bind/auth (`ldap_bind_sW` or `ldap_simple_bind_sW`), search execution/paging, attribute conversion to `VARIANT`, schema-based type selection.
- **Risks:** Large surface still stubbed (`E_NOTIMPL`) across automation/type info, many `IADs`/`IDirectoryObject` methods, `ADSystemInfo` methods; behavior gaps vs native Windows likely. Memory/resource ownership is complex (LDAP handles, BER, safe arrays, value buffers), so leaks/invalid frees are key regression risk. Some parsing is permissive/fallback-heavy (virtual objects, path retries), which may mask incorrect input semantics.
- **Study notes:** Prioritize flows: `OpenDSObject` path and bind fallback, `GetInfoEx` attribute cache fill, `IDirectorySearch` paging loop, `ADsPath` synthetic column, and schema-driven conversion (`add_column_values` + `get_schema_type`).

## FILE: `sources/gaming/wine/dlls/adsldp/adsldp.idl`
- **Purpose:** Declares COM coclasses and registration metadata for provider objects.
- **Important symbols/configuration:** Coclasses `LDAP` (`IParseDisplayName`), `ADs` (`IADs`, UUID `228d9a82...`), `ADSystemInfo` (`IADsADSystemInfo`); `threading(both)`, `progid` values.
- **Dependencies:** ADSI interface definitions and Wine IDL toolchain.
- **Integration role:** Source of typelib/registration metadata consumed by COM activation and Wine registration.
- **Risks:** If interface exposure here diverges from actual implemented interfaces in `adsldp.c`, activation/query patterns may succeed but later calls fail.
- **Study notes:** Validate CLSID/progid parity with class factory and registry script.

## FILE: `sources/gaming/wine/dlls/adsldp/adsldp.rgs`
- **Purpose:** Registry script for ADSI provider registration.
- **Important symbols/configuration:** Writes `HKLM\Software\Microsoft\ADs\Providers\LDAP = "LDAPNamespace"`.
- **Dependencies:** Loaded via Wine registry resource mechanism.
- **Integration role:** Makes ADSI discover this provider under standard ADs provider lookup path.
- **Risks:** Minimal registration scope; missing auxiliary keys could impact compatibility with software expecting fuller native registry layout.
- **Study notes:** Confirm that `LDAPNamespace` progid/class mapping resolves through COM class registration generated elsewhere.

## FILE: `sources/gaming/wine/dlls/adsldp/adsldp.spec`
- **Purpose:** Declares DLL exports for Wine loader.
- **Important symbols/configuration:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM server lifecycle conventions.
- **Integration role:** Entry-point contract allowing COM class object retrieval and registration/unregistration.
- **Risks:** If `DllCanUnloadNow`/registration behavior is incomplete in linked objects, lifecycle behavior can differ from native expectations.
- **Study notes:** Cross-check actual implementations in module sources for export completeness.

## FILE: `sources/gaming/wine/dlls/adsldp/adsldp_private.h`
- **Purpose:** Internal shared declarations/helpers for adsldp components.
- **Important symbols/configuration:** `strnUtoW` UTF-8→UTF-16 helper; `attribute_type` schema struct; prototypes `map_ldap_error`, `load_schema`, `get_schema_type`, `free_attribute_types`.
- **Dependencies:** Win32 char conversion, LDAP type declarations.
- **Integration role:** Defines schema/type contract between `adsldp.c`, `ldap.c`, `schema.c`.
- **Risks:** `strnUtoW` assumes UTF-8 and writes through `outlen`; callers must provide valid pointers and handle allocation failures.
- **Study notes:** Track ownership of allocated strings/arrays from schema loader across consuming codepaths.

## FILE: `sources/gaming/wine/dlls/adsldp/ldap.c`
- **Purpose:** Maps LDAP result codes to Win32/Directory Service error codes.
- **Important symbols/configuration:** `map_ldap_error(DWORD err)` large switch over LDAP constants.
- **Dependencies:** `winldap.h` and `winerror.h` constant sets.
- **Integration role:** Central error normalization used by bind/search/options paths in `adsldp.c` before returning HRESULTs (`HRESULT_FROM_WIN32`).
- **Risks:** Unmapped/new LDAP codes fall through unchanged, potentially yielding inconsistent HRESULT behavior.
- **Study notes:** Regression tests should assert key mappings used by common auth/search failures (server down, invalid creds, referral, timeout).

## FILE: `sources/gaming/wine/dlls/adsldp/rsrc.rc`
- **Purpose:** Embeds registry script resource into DLL.
- **Important symbols/configuration:** `1 WINE_REGISTRY adsldp.rgs` with `@makedep` linkage.
- **Dependencies:** Wine resource/registration tooling.
- **Integration role:** Ensures provider registration entries are available during `DllRegisterServer`.
- **Risks:** Resource ID/path mismatch would silently break registration behavior.
- **Study notes:** Keep `adsldp.rgs` and resource declaration synchronized during refactors.

## FILE: `sources/gaming/wine/dlls/adsldp/schema.c`
- **Purpose:** Loads LDAP schema attribute definitions and maps LDAP syntaxes to ADSI `ADSTYPEENUM`.
- **Important symbols/configuration:** `load_schema`, `parse_attribute_type`, `get_schema_type`, sorted lookup helpers, `at_cmp` ordering single-name entries before multi-name entries.
- **Dependencies:** LDAP base searches (`subschemaSubentry`, `attributeTypes`), parser for schema definition strings, ADSI type constants.
- **Integration role:** Supplies runtime typing info to `adsldp.c` so search columns and `IADs::Get/GetEx` values can be converted correctly.
- **Risks:** Parser intentionally ignores many tokens and logs FIXME on unsupported patterns; unknown syntax defaults to `ADSTYPE_CASE_IGNORE_STRING`, which may degrade type fidelity. Multi-name handling is partly linear and relies on packed name storage correctness.
- **Study notes:** High-value tests: attributes with alternate names, DN-with-binary syntax, UTC time formats, and unsupported schema tokens to measure fallback behavior.

