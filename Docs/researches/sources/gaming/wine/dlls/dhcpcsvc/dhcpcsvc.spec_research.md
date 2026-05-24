# Research: sources/gaming/wine/dlls/dhcpcsvc/dhcpcsvc.spec

Source group: `group-018734-5a81fc24c30f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dhcpcsvc/Makefile.in`

**Purpose**
Build recipe for Wine’s `dhcpcsvc.dll` (Windows DHCP client service API shim).

**Important symbols / configuration**
- `MODULE = dhcpcsvc.dll`: output DLL name.
- `IMPORTLIB = dhcpcsvc`: import library exposed to other Wine modules/apps.
- `DELAYIMPORTS = iphlpapi`: defers linking/loading of IP Helper API dependency.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: prefers native Windows implementation when present.
- `SOURCES = dhcpcsvc.c`: single C implementation unit.

**Dependencies**
- Build-time dependence on Wine build system conventions and `iphlpapi` import surface.

**Integration role**
- Defines this DLL as a lightweight compatibility boundary; most behavior is implemented in one source file and exported via `.spec`.

**Risks**
- `--prefer-native` can create behavior variability between pure-Wine and mixed native setups.
- Single-source structure concentrates functionality; future expansion may require refactoring.

**Study notes**
- Confirm intended native/builtin load order policy for test environments.
- Track if delayed `iphlpapi` calls can fail late at runtime and how errors propagate.

---

## FILE: `sources/gaming/wine/dlls/dhcpcsvc/dhcpcsvc.c`

**Purpose**
Partial implementation of DHCP Client API entry points for Wine, primarily `DhcpRequestParams`, with many APIs still stubbed.

**Important symbols / configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(dhcpcsvc)`: logs under `dhcpcsvc`.
- Implemented exports:
  - `DhcpCApiCleanup()` -> stub (`FIXME` only).
  - `DhcpCApiInitialize(LPDWORD version)` -> sets `*version = 2`, returns `ERROR_SUCCESS`.
  - `DhcpRequestParams(...)` -> main functional path.
- Helper functions:
  - `get_adapter_luid(...)`: accepts GUID-string (`{...}`) or name, resolves to `NET_LUID`.
  - `get_adapter_name(...)`: converts adapter to alias then to Unix codepage string.
- IOCTL bridge:
  - Opens `MOUNTMGR_DOS_DEVICE_NAME`.
  - Uses `IOCTL_MOUNTMGR_QUERY_DHCP_REQUEST_PARAMS`.
  - Packs `mountmgr_dhcp_request_params` request with requested DHCP option IDs.
  - Copies returned option payloads into caller buffer and fills `recv_params`.

**Dependencies**
- Windows/Wine headers: DHCP SDK, IP helper (`iphlpapi.h`, `netioapi.h`), NTDLL string/GUID helpers, MountMgr DDK extension.
- Runtime kernel object access via `CreateFileW` + `DeviceIoControl` to mount manager.
- Character conversion via `WideCharToMultiByte(CP_UNIXCP)`.

**Integration role**
- Acts as translation layer:
  - Windows adapter identity -> LUID -> interface alias -> Unix interface name.
  - DHCP option request/response marshaling between Win32 API shape and Wine mount manager backend.
- Enables consumers of `DhcpRequestParams` to retrieve DHCP option data without full native DHCP stack emulation.

**Risks**
- `send_params` is effectively unsupported (logs `FIXME`); callers expecting send-option behavior may break.
- `flags` handling is incomplete (only synchronous expected).
- Buffer sizing logic is subtle (`ERROR_MORE_DATA` path computes required length from packed struct math).
- Uses fixed `IF_NAMESIZE 16`; long alias handling depends on upstream conversion behavior.
- `recv_params` contents are only populated when `buf` is non-null; caller expectations around probe-only calls should be verified.
- Broad stub surface (`DhcpCApiCleanup` and others in spec) means many API consumers remain unserved.

**Study notes**
- Validate semantics against Windows for:
  - `buf == NULL` sizing calls,
  - `recv_params` mutation guarantees,
  - partial/zero-size option behavior.
- Inspect MountMgr contract (`mountmgr_dhcp_request_params`) for alignment/offset assumptions across architectures.
- Add tests around adapter identifiers (GUID form vs alias form) and `ERROR_INVALID_PARAMETER` conversion failures.

---

## FILE: `sources/gaming/wine/dlls/dhcpcsvc/dhcpcsvc.spec`

**Purpose**
Export table definition for `dhcpcsvc.dll`; declares calling conventions and implementation status.

**Important symbols / configuration**
- Only a few exports are wired:
  - `DhcpCApiCleanup` (`stdcall`)
  - `DhcpCApiInitialize` (`stdcall`)
  - `DhcpRequestParams` (`stdcall`, signature mapped with `long/ptr/wstr/int64` tokens).
- Large number of exports marked `@ stub` (DHCP lease/notify/register APIs, multicast APIs, service entry).

**Dependencies**
- Tied to Wine spec-loader/export generation; function ordinal ordering and signatures must match expected Windows ABI.

**Integration role**
- Presents Windows-compatible DLL API surface so binaries can link/load, even when functionality is not yet implemented.
- Determines which calls fail as stubs versus execute real code in `dhcpcsvc.c`.

**Risks**
- Stub-heavy surface can produce runtime failures in software expecting broader DHCP functionality.
- Typo-like export name `DhcpGetDhcpServicedConnctions` appears as-is; if mismatch exists vs Windows naming, compatibility issues may arise.
- Signature mismatches in spec vs C prototypes would cause ABI bugs; requires strict verification.

**Study notes**
- Cross-check each stub against real Windows export names/spellings and parameter conventions.
- Prioritize implementation candidates based on common app call paths (`DhcpRequestCachedParams`, lease renew/release paths, notifications).

