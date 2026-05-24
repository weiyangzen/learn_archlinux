# Research: sources/gaming/wine/dlls/ndis.sys/tests/Makefile.in

Source group: `group-019218-ca9fac94c092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ndis.sys/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `ndis.sys` and its single test source file.

**Important Symbols / Configuration**
- `TESTDLL = ndis.sys`: binds this test to the `ndis.sys` component.
- `IMPORTS = iphlpapi advapi32 ole32`: links required Win32 APIs used by the test.
- `SOURCES = ndis.c`: only one test compilation unit.

**Dependencies**
- Build-time dependency on Wine test infrastructure and listed import libraries.
- Runtime behavior is defined entirely in `ndis.c`.

**Integration Role**
- Entry point for Wine’s test build system to compile and run NDIS ioctl tests.

**Risks**
- Missing/incorrect imports would cause link failures.
- No per-platform gating here; environment sensitivity is handled in test code via `skip()`.

**Study Notes**
- Minimal manifest; useful as a quick map of external API surface (`iphlpapi`, registry/COM helpers).


## `sources/gaming/wine/dlls/ndis.sys/tests/ndis.c`

**Purpose**
- Validates NDIS device ioctl behavior (`IOCTL_NDIS_QUERY_GLOBAL_STATS`) against adapter data retrieved from Windows networking APIs and registry metadata.

**Important Symbols / Configuration**
- `test_ndis_ioctl()`: enumerates NICs from registry key  
  `HKLM\Software\Microsoft\Windows NT\CurrentVersion\NetworkCards`.
- `test_device(service_name, row)`: opens `\Device\<ServiceName>` and issues OID queries.
- OIDs tested:
  - `OID_GEN_MEDIA_SUPPORTED`
  - `OID_GEN_MEDIA_IN_USE`
  - `OID_802_3_PERMANENT_ADDRESS`
  - `OID_802_3_CURRENT_ADDRESS`
- Negative-path assertion:
  - `NtDeviceIoControlFile(... IOCTL_NDIS_QUERY_GLOBAL_STATS ...)` with sentinel values expects `STATUS_INVALID_PARAMETER` and unchanged `IO_STATUS_BLOCK` fields.
- Test harness macros:
  - `ok()`, `skip()`, `trace()`, `START_TEST(ndis)`.

**Dependencies**
- Native/NT APIs: `NtOpenFile`, `NtDeviceIoControlFile`, `RtlInitUnicodeString`, `InitializeObjectAttributes`.
- Network APIs: `ConvertInterfaceGuidToLuid`, `GetIfEntry2` (`netioapi`/`iphlpapi`).
- Registry APIs: `RegOpenKeyExW`, `RegEnumKeyExW`, `RegQueryValueExW`.
- COM GUID conversion: `CLSIDFromString`, `IsEqualGUID`.
- Struct/data contracts: `MIB_IF_ROW2`, `NDIS_MEDIUM`, physical address buffers.

**Integration Role**
- Cross-checks Wine NDIS emulation with system-reported NIC characteristics (media type + MAC addresses), tying registry identity (`ServiceName` GUID) to interface table entries.

**Risks**
- Highly environment-dependent:
  - Requires registry layout and NIC subkeys; otherwise skips/fails.
  - Depends on adapters exposing expected OIDs.
- Potential fragility:
  - Fixed-size buffers (`service_name[100]`, `description[100]`, `card[16]`) rely on registry value sizes fitting.
  - Uses `CLSIDFromString` return value without explicit check.
- Assumes `ServiceName` is GUID-formatted and maps to `InterfaceGuid`.

**Study Notes**
- Good reference for mapping NetworkCards registry entries to `MIB_IF_ROW2`.
- Demonstrates both Win32 `DeviceIoControl` and NT `NtDeviceIoControlFile` semantics in one test.
- Sentinel initialization (`0xdeadbeef`) is used to verify side-effect expectations on invalid input paths.

