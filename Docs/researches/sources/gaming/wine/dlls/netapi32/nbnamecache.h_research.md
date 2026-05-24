# Research: sources/gaming/wine/dlls/netapi32/nbnamecache.h

Source group: `group-019219-178a7c773073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/netapi32/Makefile.in`
- **Purpose**: Build definition for `netapi32.dll` plus Unix sidecar `netapi32.so`.
- **Important symbols/config**:
  - `MODULE`, `UNIXLIB`, `IMPORTLIB` set PE/Unix outputs.
  - `IMPORTS` declares runtime DLL dependencies (`rpcrt4`, `iphlpapi`, `ws2_32`, `advapi32`, `dnsapi`, `netutils`).
  - `SOURCES` ties together NetBIOS/NBT core (`netbios.c`, `nbt.c`), helpers (`nbcmdqueue.c`, `nbnamecache.c`), API surface (`netapi32.c`), and Unix bridge (`unixlib.c`), plus RPC IDL (`atsvc.idl`).
- **Integration role**: Central wiring point showing this DLL is a hybrid of Win32 API stubs + NetBIOS transport + Samba-backed Unix calls.
- **Risks**: Build-level coupling is high; removing a source may silently drop exported behavior if not caught by tests.
- **Study notes**: Start here to map module boundaries before reading implementation files.

## `sources/gaming/wine/dlls/netapi32/atsvc.idl`
- **Purpose**: Pull in ATSVC RPC contract for job scheduler APIs.
- **Important symbols/config**: `#pragma makedep client` and include of `wine/atsvc.idl`.
- **Dependencies**: RPC toolchain + Wine IDL definitions.
- **Integration role**: Enables `NetrJob*` client stubs used by `NetScheduleJob*` wrappers in `netapi32.c`.
- **Risks**: Minimal local logic; drift risk is mostly in external IDL contract changes.
- **Study notes**: Treat as generated-interface anchor, not business logic.

## `sources/gaming/wine/dlls/netapi32/nbcmdqueue.c`
- **Purpose**: Thread-safe queue of pending NetBIOS NCB commands with cancel/complete lifecycle.
- **Important symbols/config**:
  - `struct NBCmdQueue` with heap, critical section, head pointer.
  - `CANCEL_EVENT_PTR()` / `NEXT_PTR()` overlay `ncb_reserve` for in-band metadata.
  - Core APIs: `NBCmdQueueAdd`, `Cancel`, `Complete`, `CancelAll`, `Destroy`.
- **Dependencies**: Win32 sync/heap APIs, `nb30.h` NCB layout assumptions.
- **Integration role**: Used by `netbios.c` dispatch path to track cancellable operations.
- **Risks**:
  - `NBCmdQueueCancel()` waits on an event while holding queue lock; completion path also needs same lock -> potential lock contention/deadlock pattern.
  - `NBCmdQueueCancelAll()` calls cancel in a loop while already locked (recursive CS is allowed, but still keeps lock during waits).
  - `retcode` arg in `NBCmdQueueComplete()` is unused, suggesting incomplete intent.
  - Relies on `ncb_reserve` binary layout; fragile if structure assumptions change.
- **Study notes**: Validate cancellation semantics first when debugging hangs/reset behavior.

## `sources/gaming/wine/dlls/netapi32/nbcmdqueue.h`
- **Purpose**: Public contract for pending-command queue.
- **Important symbols/config**: Opaque `struct NBCmdQueue`; lifecycle and operation prototypes.
- **Dependencies**: `winbase.h`, `nb30.h`.
- **Integration role**: Boundary between NetBIOS dispatcher and queue internals.
- **Risks**: Comments mention returns like `NRC_TOOMANY`/`NRC_CMDOCCR`, but implementation behavior should be verified for exact codes.
- **Study notes**: Read alongside `.c`; header documents intended semantics more clearly than code does.

## `sources/gaming/wine/dlls/netapi32/nbnamecache.c`
- **Purpose**: In-memory NetBIOS name->address cache with expiry.
- **Important symbols/config**:
  - Linked-list node `NBNameCacheNode` (expire time + entry).
  - `NBNameCacheWalk()` both searches and garbage-collects expired nodes.
  - APIs: `Create`, `AddEntry`, `FindEntry`, `Destroy`.
- **Dependencies**: Win32 heap + `GetTickCount`, `CRITICAL_SECTION`.
- **Integration role**: Used by NBT resolution logic (`nbt.c`) for global and per-adapter caches.
- **Risks**:
  - Linear lookup complexity.
  - Expiry check uses `GetTickCount() > expireTime`; wraparound-safe comparisons are not used.
  - Matching uses only first `NCBNAMSZ - 1` bytes by design, which can collapse distinct suffix variants.
- **Study notes**: Good candidate for behavioral tests around expiration and replacement.

## `sources/gaming/wine/dlls/netapi32/nbnamecache.h`
- **Purpose**: Data model and API for name cache.
- **Important symbols/config**:
  - `NBNameCacheEntry` flexible-array style (`addresses[1]`) with name, resolved NetBIOS name, and address list.
  - Thread-safety caveat: destroy is not safe against concurrent users.
- **Dependencies**: `nb30.h` constants/types.
- **Integration role**: Shared contract consumed by NBT transport.
- **Risks**: Ownership is transferred on add; caller misuse can cause double-free/lifetime bugs.
- **Study notes**: Understand ownership comments before touching resolution code.

## `sources/gaming/wine/dlls/netapi32/nbt.c`
- **Purpose**: NetBIOS-over-TCP/IP transport implementation (name service + session service client paths).
- **Important symbols/config**:
  - Global tunables: DNS enablement, query counts/timeouts, WINS servers, scope ID, cache timeout.
  - Ports/constants: NBNS `137`, NBDG `138`, NBSS `139`; packet parsing/building macros.
  - Core flows: `NetBTInternalFindName()`, `NetBTCall()/Send()/Recv()/Hangup()`, `NetBTAstat()/FindName()`, adapter enumeration and transport registration in `NetBTInit()`.
  - Reads registry keys (Windows + Wine-specific) for behavior.
- **Dependencies**: Winsock, DNS API, registry APIs, IP helper (`GetIpAddrTable`, `GetIfEntry`), NetBIOS core (`netbios.h`), name cache.
- **Integration role**: Concrete transport plugged into `NetBIOSRegisterTransport()`, enabling `Netbios()` command execution in `netbios.c`.
- **Risks**:
  - Many `FIXME` limitations (no server-side session listener, no datagram server/name defense, partial semantics).
  - Blocking socket operations with limited cancellation responsiveness.
  - Parser robustness assumptions (fixed-size recv buffer, pointer arithmetic checks are partial).
  - Global mutable state, minimal hard synchronization.
- **Study notes**: Key file for network behavior; focus on `NetBTInternalFindName` resolution order and session receive framing (`NBSS`).

## `sources/gaming/wine/dlls/netapi32/netapi32.c`
- **Purpose**: Main exported NETAPI32 API implementations; mix of real implementations, partials, and stubs.
- **Important symbols/config**:
  - Startup/shutdown: `DllMain()` initializes Unix call bridge, NetBIOS core, and NetBT transport.
  - `samba_init()` + `SAMBA_CALL()` lazy-init remote operations via `unixlib`.
  - Implemented/partial areas: `NetServerGetInfo`, `NetWkstaGetInfo`, `NetUser*` subset, `NetLocalGroup*` subset, `DsGetDcNameW`, WebDAV UNC/HTTP conversions, AT scheduler wrappers via RPC (`NetrJob*`).
  - Many APIs log `FIXME` and return compatibility placeholders.
- **Dependencies**: Broad Win32 surface (`lm*`, LSA, DNS, IP helper, RPC, NetBIOS, davclnt, unixlib bridge).
- **Integration role**: User-facing DLL entrypoint layer binding together local emulation + Samba-backed remote calls + RPC.
- **Risks**:
  - Stub-heavy behavior can satisfy probes but break real workloads.
  - In-memory fake user database (`user_list`) is process-local/non-persistent.
  - Mixed error semantics across local/remote paths.
- **Study notes**: For feature support triage, check this file first, then confirm export wiring in `.spec`.

## `sources/gaming/wine/dlls/netapi32/netapi32.spec`
- **Purpose**: Export table and calling conventions for `netapi32.dll`.
- **Important symbols/config**:
  - Explicit `stdcall` exports, forwarded exports to `netutils`/`ntdll`, and many `stub` declarations.
  - Defines which APIs are callable and whether implementation is real vs stubbed.
- **Dependencies**: Must match `netapi32.c` implementations and ABI signatures.
- **Integration role**: ABI contract boundary with Windows applications.
- **Risks**:
  - Signature drift or stub/impl mismatches can cause runtime failures.
  - Forwarders hide implementation location; debugging requires cross-DLL lookup.
- **Study notes**: Use as authoritative support matrix.

## `sources/gaming/wine/dlls/netapi32/netbios.c`
- **Purpose**: NetBIOS API emulator/dispatcher with adapter table, session table, async command execution, and transport abstraction.
- **Important symbols/config**:
  - Global transport registry (`gTransports`) and adapter table (`gNBTable`).
  - `NetBIOSRegisterTransport/Adapter`, enumeration (`nbInternalEnum` mark-store-sweep), dispatch (`nbDispatch`), async thread (`nbCmdThread`), public `Netbios()`.
  - Session operations: reset/call/send/recv/hangup and status mapping `NetpNetBiosStatusToApiStatus`.
- **Dependencies**: `nbcmdqueue`, transport callbacks from `netbios.h`, Win32 threading/sync.
- **Integration role**: Core execution engine that routes NCB commands to transport (`nbt.c` currently).
- **Risks**:
  - Single-transport array (`gTransports[1]`) limits extensibility.
  - Concurrency complexity around resets, shutdown, async callbacks.
  - Behavior depends on command queue cancellation correctness.
- **Study notes**: Understand command lifecycle (`Add -> transport op -> Complete`) before debugging higher APIs.

## `sources/gaming/wine/dlls/netapi32/netbios.h`
- **Purpose**: Transport abstraction contract for Wine NetBIOS core.
- **Important symbols/config**:
  - Public init/register/enumeration/session APIs.
  - Callback typedefs for transport operations (`enumerate`, `astat`, `findName`, `call/send/recv/hangup`, cleanup).
  - `NCB_CANCELLED()` convention using `ncb_reserve`.
  - Transport ID for NetBT: `TRANSPORT_NBT "MNBT"`.
- **Dependencies**: `nb30.h` command structures and return codes.
- **Integration role**: Interface boundary between generic dispatcher (`netbios.c`) and protocol backends (`nbt.c`).
- **Risks**: Contract assumes specific cancellation semantics and reserved-field usage; backend must honor them.
- **Study notes**: Read this before transport implementation changes.

## `sources/gaming/wine/dlls/netapi32/unixlib.c`
- **Purpose**: Unix-side bridge to Samba `libnetapi` and `smbpasswd`, invoked via Wine unixlib calls.
- **Important symbols/config**:
  - Dynamically loads `SONAME_LIBNETAPI`, resolves function pointers, creates context (`netapi_init`).
  - Conversion helpers between UTF-16 and Unix multibyte.
  - Marshaling for `server_getinfo`, `share_add/del/getinfo`, `wksta_getinfo`, and password change workflow.
  - Security descriptor/ACL/SID translation for share level 502.
  - WOW64 thunk variants remap pointer-sized structures.
- **Dependencies**: `dlopen/dlsym`, POSIX process APIs (`fork/exec/wait/pipe`), Samba ABI, Wine ntdll conversion helpers.
- **Integration role**: Enables remote NETAPI calls from `netapi32.c` through `WINE_UNIX_CALL`.
- **Risks**:
  - Strong ABI coupling to Samba structs/functions.
  - Complex ACL/security descriptor conversion paths are error-prone.
  - `change_password` shells out to `smbpasswd`; operational dependency outside process.
- **Study notes**: Critical when remote/share operations differ from native Windows expectations.

## `sources/gaming/wine/dlls/netapi32/unixlib.h`
- **Purpose**: Shared parameter structs and function index enum for Unix call boundary.
- **Important symbols/config**:
  - Param structs: `server_getinfo_params`, `share_*`, `wksta_getinfo_params`, `change_password_params`.
  - `enum samba_funcs` defines stable call indices (`unix_funcs_count`).
- **Dependencies**: `wine/unixlib.h` call-dispatch mechanism.
- **Integration role**: ABI contract between PE-side `netapi32.c` and Unix-side `unixlib.c`.
- **Risks**: Any struct/enum order mismatch breaks cross-boundary calls.
- **Study notes**: Treat as wire format; modify only with synchronized both-side changes.

