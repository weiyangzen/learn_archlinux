# Research: sources/gaming/wine/include/winstring.h

Source group: `group-019967-26344c26830a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/winreg.h`
- **Purpose:** Declares Win32 registry/shutdown API surface for Wine (`advapi32`-style), plus key constants and type aliases.
- **Important symbols/config:** Predefined root keys (`HKEY_*` magic handles), `VALENTA/VALENTW` for `RegQueryMultipleValues`, `REGSAM`, `LSTATUS`, `RRF_*` flags for `RegGetValue`, shutdown reason aliases, broad `Reg*`/shutdown A/W prototypes with `WINELIB_NAME_AW`.
- **Dependencies:** Relies on Windows base types/macros (`HKEY`, `ACCESS_MASK`, `WINADVAPI`, etc.) and includes `reason.h`.
- **Integration role:** Central contract header for registry operations and system-shutdown APIs used by app code and Wine DLL implementations.
- **Risks:** Bit-flag correctness and WOW64 key-view flags (`RRF_SUBKEY_WOW6432KEY/6464KEY`) are compatibility-sensitive; any mismatch breaks cross-arch registry behavior.
- **Study notes:** Track how `WINELIB_NAME_AW` dispatches ANSI/Unicode entry points and where `Reg*` implementations map to Wine’s registry backend.

## FILE: `sources/gaming/wine/include/winresrc.h`
- **Purpose:** Resource-script umbrella header establishing default platform version macros and pulling common `.rh`/resource headers.
- **Important symbols/config:** Default `WINVER=0x0500`, `_WIN32_IE=0x0501`, `_WIN32_WINDOWS=0x0410`, `_WIN32_WINNT=0x0500`.
- **Dependencies:** Includes `winuser.rh`, `commctrl.rh`, `dde.rh`, `winnt.rh`, `dlgs.h`, `winver.h`.
- **Integration role:** Gives RC files a stable baseline if project/toolchain didn’t predefine version targets.
- **Risks:** Silent defaulting can mask intended newer API targeting.
- **Study notes:** Check build-system defines first; this header only fills gaps when macros are absent.

## FILE: `sources/gaming/wine/include/winsafer.h`
- **Purpose:** Exposes Software Restriction Policies (SAFER) API types/constants/prototypes.
- **Important symbols/config:** `SAFER_LEVEL_HANDLE`, token flags (`SAFER_TOKEN_*`), `SAFER_CODE_PROPERTIES_V2`, scope IDs, level IDs (`DISALLOWED`..`FULLYTRUSTED`), policy/object info enums, `Safer*` APIs.
- **Dependencies:** `guiddef.h`, `wincrypt.h`, plus base Win32 types (`HWND`, `LARGE_INTEGER`, `ALG_ID`).
- **Integration role:** Policy-evaluation interface for sandboxing/trust-level decisions in Windows-compatible security flows.
- **Risks:** Struct packing (`#pragma pack(push,8)`) and field-size/layout must exactly match Windows ABI.
- **Study notes:** Verify callers set `cbSize` correctly and choose V2 fields appropriately (package metadata fields are newer-era additions).

## FILE: `sources/gaming/wine/include/winscard.h`
- **Purpose:** Smart Card API declaration layer (`winscard`) for reader/card management and APDU transport.
- **Important symbols/config:** `SCARDCONTEXT`, `SCARDHANDLE`, reader state structs A/W, state/share/disposition flags, extensive `SCard*` prototypes.
- **Dependencies:** `wtypes.h`, `winioctl.h`, `winsmcrd.h`, `scarderr.h`.
- **Integration role:** High-level PC/SC-compatible API used by apps; defers protocol/io details to `winsmcrd.h`.
- **Risks:** Duplicate `SCARD_SCOPE_*` defines appear twice; usually benign but indicates header hygiene issues.
- **Study notes:** Follow allocation conventions (`SCARD_AUTOALLOCATE`, `SCardFreeMemory`) carefully to avoid ownership bugs.

## FILE: `sources/gaming/wine/include/winsmcrd.h`
- **Purpose:** Low-level smart-card protocol/attribute constants and I/O request structure.
- **Important symbols/config:** `SCARD_PROTOCOL_*`, card state values, `SCARD_ATTR_VALUE`, class IDs, `SCARD_CTL_CODE`, `SCARD_IO_REQUEST`.
- **Dependencies:** Expects `CTL_CODE`, `FILE_DEVICE_SMARTCARD`, and Win32 integer types from included parents (typically via `winscard.h`).
- **Integration role:** Shared constants between smart-card control calls (`SCardControl`) and protocol negotiation paths.
- **Risks:** IOCTL code correctness is critical; wrong control codes break device communication.
- **Study notes:** Map `SCARD_ATTR_*` composition to class/tag space when adding new attributes.

## FILE: `sources/gaming/wine/include/winsnmp.h`
- **Purpose:** Minimal WinSNMP API declarations.
- **Important symbols/config:** `smiINT/smiUINT32` typedef family, support/translation/on-off/status constants, startup/open/config/cleanup prototypes.
- **Dependencies:** Assumes Win32 types (`HANDLE`, `HWND`, `UINT`, `WINAPI`) are available from prior includes.
- **Integration role:** Compatibility layer for legacy SNMP clients expecting WinSNMP entry points.
- **Risks:** Sparse header surface suggests limited implementation scope; callers may rely on APIs not declared here.
- **Study notes:** Confirm include ordering in consumers since this header itself does not include `windows.h`.

## FILE: `sources/gaming/wine/include/winsock.h`
- **Purpose:** Winsock 1.1 compatibility header, including socket types/constants/prototypes and Unix-conflict mitigation.
- **Important symbols/config:** `USE_WS_PREFIX` namespace switch, `WS_DEFINE_SELECT` logic, BSD type aliases, `fd_set/timeval` redefinitions, classic socket APIs, WSA async APIs, error constants.
- **Dependencies:** `windows.h`, `inaddr.h`, and POSIX headers (`sys/types.h`, `time.h`, `stdlib.h`) under macro guards.
- **Integration role:** Provides old `wsock32`-style API while trying to coexist with Unix libc headers on Wine host platforms.
- **Risks:** Include-order sensitivity is extreme; wrong order yields intentionally broken macros (diagnostic defines) and select/type conflicts.
- **Study notes:** Understand prefix mode (`WS_*`) vs non-prefix mode before mixing with native Unix socket code.

## FILE: `sources/gaming/wine/include/winsock2.h`
- **Purpose:** Winsock2 primary API contract for `ws2_32.dll`, including extended types, options, ioctl codes, events, QoS, service discovery.
- **Important symbols/config:** Same Unix-conflict prelude as `winsock.h`, `WS_API_PROTOTYPES`/`WS_API_TYPEDEFS` toggles, large constant surface (`SIO_*`, `WSA_FLAG_*`, `LUP_*`, namespaces), rich structs (`WSAPROTOCOL_INFO*`, `WSAQUERYSET*`, etc.), prototypes + function-pointer typedefs.
- **Dependencies:** `windows.h`, `ws2def.h`, optional `guiddef.h`; many base networking/security/QoS types.
- **Integration role:** Canonical networking header for modern Windows socket APIs in Wine and client applications.
- **Risks:** Header sync burden is explicit (comments require typedef/prototype parity); divergence causes ABI/source incompatibility.
- **Study notes:** This file intentionally overlaps winsock1 APIs; verify macro gates when including both or migrating code.

## FILE: `sources/gaming/wine/include/winspool.h`
- **Purpose:** Very broad print spooler API header: constants, structs (`PRINTER_INFO_*`, `DRIVER_INFO_*`, `JOB_INFO_*`, etc.), registry key strings, and printer-management function prototypes.
- **Important symbols/config:** Printer/job/port status and change flags, ACL masks, driver flags, bidi types/containers, many A/W structure families via `DECL_WINELIB_TYPE_AW`, huge Winspool function set (`OpenPrinter`, `EnumPrinters`, `AddPrinterDriverEx`, `StartDocPrinter`, etc.).
- **Dependencies:** Requires many Win32 core/printing types (`DEVMODE`, `SECURITY_DESCRIPTOR`, `SYSTEMTIME`, `HRESULT`, etc.) from prior includes.
- **Integration role:** Primary API boundary for Wine print subsystem, print providers/monitors, job control, and spooler registry interactions.
- **Risks:** ABI fragility due to massive struct surface; also contains compatibility hacks (e.g., `Status` macro conflict with X11) and non-native notes (`DRIVER_INFO_7` absent), indicating edge-case divergence risk.
- **Study notes:** Treat level-based APIs (`GetPrinter` level N, `Enum*` level N) carefully; buffer-size and struct-version handling is central.

## FILE: `sources/gaming/wine/include/winstring.h`
- **Purpose:** WinRT `HSTRING` utility API declarations.
- **Important symbols/config:** `WindowsCreateString`, `WindowsDeleteString`, buffer promotion/preallocation, substring/trim/replace helpers, ordinal compare, embedded-null check, plus RPC user marshal helpers for `HSTRING`.
- **Dependencies:** Includes `hstring.h`; relies on COM/RPC/Win32 types.
- **Integration role:** Core string ABI bridge for WinRT-style components in Wine.
- **Risks:** `HSTRING` lifetime/ownership mistakes are easy and can leak or double-free; marshal helpers imply cross-boundary semantics must be exact.
- **Study notes:** Track which functions transfer ownership (`out` handles) vs borrowed raw buffers (`WindowsGetStringRawBuffer`).

## FILE: `sources/gaming/wine/include/winsvc.h`
- **Purpose:** Service Control Manager (SCM) and service API declarations (`advapi32`).
- **Important symbols/config:** Service states/controls/accept masks, SCM/service access rights, key structs (`SERVICE_STATUS`, `SERVICE_STATUS_PROCESS`, config/failure/action structs), notification structs, extensive service-management prototypes.
- **Dependencies:** Base Win32 security/types and `WINADVAPI` import semantics.
- **Integration role:** Defines full service lifecycle operations: create/configure/query/start/stop/notify.
- **Risks:** Header macro anomaly: `EnumServicesStatusEx*` is followed by `#define EnumServicesStatus ...` (not `EnumServicesStatusEx`), which may cause naming confusion/collision.
- **Study notes:** Pay attention to A/W duals and multi-string fields (dependencies/privileges) formatting requirements.

## FILE: `sources/gaming/wine/include/winsxs.idl`
- **Purpose:** IDL definitions for Fusion/WinSxS COM interfaces (`IAssemblyCache`, `IAssemblyCacheItem`, `IAssemblyName`) and related structs/enums.
- **Important symbols/config:** `FUSION_INSTALL_REFERENCE`, `ASSEMBLY_INFO`, `ASM_NAME`, `ASM_DISPLAY_FLAGS`, `CREATE_ASM_NAME_OBJ_FLAGS`; interface methods for install/query/create stream/name handling; `cpp_quote` exports for helper functions.
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`; COM/IDL toolchain.
- **Integration role:** Contract for side-by-side assembly cache/name management (GAC/fusion-style behavior).
- **Risks:** IDL uses `local` interfaces; marshaling/remoting expectations differ from fully proxy/stubbed interfaces.
- **Study notes:** Correlate `cpp_quote` declarations with actual DLL exports to ensure generated headers and runtime symbols stay aligned.

## FILE: `sources/gaming/wine/include/wintab.h`
- **Purpose:** Wintab tablet API definitions: messages, context/config structs, packet flags, device/cursor info categories, and Wintab function prototypes.
- **Important symbols/config:** `WT_*` message IDs, `HCTX/HMGR/HWTHOOK`, packet bitmask flags (`PK_*`), `LOGCONTEXTA/W`, axis/orientation/rotation structs, numerous `WT*`/`WTMgr*` ordinals and APIs.
- **Dependencies:** Win32 base macros/types (`DECLARE_HANDLE`, `HWND`, `LPARAM`, `WINAPI`, etc.).
- **Integration role:** Compatibility layer for graphics/tablet apps expecting legacy Wintab behavior.
- **Risks:** Heavy macro/feature-guard complexity (`NOWT*`) and fixed-point helper macros can hide subtle portability/overflow issues.
- **Study notes:** Message-base customization (`WT_DEFBASE`) and context packet masks are central to event routing correctness.

## FILE: `sources/gaming/wine/include/wintabx.h`
- **Purpose:** Convenience “message cracker” macros for handling/forwarding Wintab window messages.
- **Important symbols/config:** `HANDLE_WT_*`, `FORWARD_WT_*`, and `GET_WT_*` extraction macros for packet/context/proximity/infochange events.
- **Dependencies:** Requires `wintab.h` symbols/macros (`HCTX`, `HMGR`, `_WT_*`, `WT_DEFBASE`) and Win32 message primitives.
- **Integration role:** Optional helper layer to reduce boilerplate in message loops/dialog procs.
- **Risks:** The provided macros show likely defects (missing closing parentheses, mismatched parameter names like `cp/hp` vs `c/i`), making this header prone to compile-time breakage unless corrected elsewhere.
- **Study notes:** Validate macro expansions directly before use; treat this header as convenience, not a stable ABI surface.

