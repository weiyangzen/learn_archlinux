# Research: sources/gaming/wine/dlls/adsldp/tests/Makefile.in

Source group: `group-018422-c77a170e738d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/adsldp/tests/Makefile.in`
- **Purpose**: Declares the `adsldp` Wine test module build inputs for LDAP/ADSI behavior validation.
- **Important symbols/config**
  - `TESTDLL = adsldp.dll`: test target module.
  - `IMPORTS = ole32 oleaut32 secur32 advapi32 activeds uuid`: required COM/OLE/security/ADSI runtime libs.
  - `SOURCES = ldap.c sysinfo.c`: two test entry units.
- **Dependencies**: Wine test infrastructure + ADSI-related Windows-compatible DLL imports.
- **Integration role**: Hooks these tests into Wine’s dll test build/run pipeline.
- **Risks**: Missing import/runtime pieces or ADSI stubs can fail module load before tests execute.
- **Study notes**: Treat this as the wiring layer; behavior expectations live in `ldap.c` and `sysinfo.c`.

### FILE: `sources/gaming/wine/dlls/adsldp/tests/ldap.c`
- **Purpose**: End-to-end ADSI LDAP namespace tests: object binding, display-name parsing, directory search semantics, directory object interfaces, and `IADs::Get/GetEx` attribute shape checks.
- **Important symbols/config**
  - GUID definitions: `CLSID_LDAP`, `CLSID_LDAPNamespace`, `CLSID_PointerMoniker`, plus `CLSID_Computers`/`CLSID_Users`.
  - `static BOOL server_down;`: global short-circuit after connectivity failure.
  - `test[]`: matrix of LDAP path forms and expected HRESULTs for `OpenDSObject`, `ADsOpenObject`, `ADsGetObject`.
  - Core test functions: `test_LDAP`, `test_ParseDisplayName`, `test_DirectorySearch`, `test_DirectoryObject`, `test_IADs_GetEx`, helper `do_search`, `get_attribute`.
- **Dependencies**
  - COM (`CoCreateInstance`, bind contexts, monikers), ADSI interfaces (`IADs*`, `IDirectorySearch`, `IDirectoryObject`), OLE automation (`BSTR`, `VARIANT`, `SAFEARRAY`).
  - External LDAP server data (`ldap.forumsys.com`) and local AD domain context (`LDAP://rootDSE`) for some checks.
- **Integration role**: Validates Wine `adsldp` compatibility against expected Windows ADSI LDAP behavior, including known gaps via `todo_wine`.
- **Risks**
  - Environment-coupled and network-coupled; many assertions depend on server availability and fixed remote directory contents/order.
  - `todo_wine` markers indicate intentional known divergences.
  - Potential logic smell in `get_attribute`: `if (V_VT(&var) | VT_ARRAY)` uses bitwise OR (likely intended array-flag check).
- **Study notes**
  - Read by scenario: binding/parsing/search/object/property retrieval.
  - Pay attention to explicit HRESULT contracts and error-path expectations (`ERROR_DS_SERVER_DOWN`, `E_ADS_*`).
  - `do_search` encodes strict expected column/value sequences; useful for regression detection but brittle to backend changes.

### FILE: `sources/gaming/wine/dlls/adsldp/tests/sysinfo.c`
- **Purpose**: Tests `CLSID_ADSystemInfo` and `IADsADSystemInfo` against Win32 identity/domain APIs.
- **Important symbols/config**
  - `test_ComputerName`: compares `IADsADSystemInfo_get_ComputerName` to `GetComputerObjectNameW(NameFullyQualifiedDN)`.
  - `test_UserName`: compares `get_UserName` to `GetUserNameExW(NameFullyQualifiedDN)`; includes `todo_wine`.
  - `test_sysinfo`: broad property/method checks (`SiteName`, `DomainDNSName`, `ForestDNSName`, `PDCRoleOwner`, `IsNativeMode`, `GetAnyDCName`), with skip when machine is not domain-joined.
- **Dependencies**
  - COM (`CoCreateInstance`), ADSI (`iads.h`), security name APIs (`security.h`: `GetUserNameExW`, `GetComputerObjectNameW`), Wine test macros.
- **Integration role**: Ensures Wine’s AD system info object aligns with expected domain identity metadata behavior.
- **Risks**
  - Strongly environment-dependent (domain join, account mapping, DC availability).
  - Some expected values are broad (`S_OK` or specific domain-related errors), reducing strictness.
  - `todo_wine` markers identify known incompatibility points.
- **Study notes**
  - Distinguish “not domain joined” skip paths from true regressions.
  - Use this file to understand ADSI system-info surface area before deeper LDAP object tests.

