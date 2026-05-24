# Research: sources/gaming/wine/dlls/combase/combase_private.h

Source group: `group-018517-03fc14499245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/combase/Makefile.in`
- **Purpose:** Build recipe for `combase.dll` in Wine; defines module identity, import library, and source compilation set.
- **Important symbols/configuration:** `MODULE=combase.dll`, `IMPORTLIB=combase`, `EXTRADEFS=-DWINOLE32API=`, `IMPORTS` (advapi32/ole32/user32/gdi32/uuid/rpcrt4), `DELAYIMPORTS=oleaut32`.
- **Dependencies:** Core Win32/COM/RPC/user32/gdi dependencies indicate this DLL spans COM activation, marshaling, RPC, and message-driven apartment plumbing.
- **Integration role:** Aggregates apartment, marshaling, allocation, error-info, and WinRT/RO APIs into one COM runtime layer.
- **Risks:** Build-order or import changes can silently alter runtime behavior (especially delay-load oleaut32 and RPC-related imports).
- **Study notes:** Use this file as the top-level map of implementation units; it shows where to look for lifecycle (`apartment.c`), API surface (`combase.c`), and support subsystems (`malloc.c`, `errorinfo.c`, etc.).

### `sources/gaming/wine/dlls/combase/apartment.c`
- **Purpose:** Implements COM apartment lifecycle, per-thread/process apartment discovery, in-proc class loading, host-apartment bridging, and apartment message-window dispatch.
- **Important symbols/configuration:** Global apartment state (`mta`, `main_sta`, `apts`), locks (`apt_cs`, `dlls_cs`), loaded DLL tracking (`opendll`, `apartment_loaded_dll`), host messaging (`DM_EXECUTERPC`, `DM_HOSTOBJECT`), local server marshalling via `IServiceProvider`.
- **Dependencies:** Uses TLS accessors from `combase_private.h`, RPC hooks (`rpc_execute_call` etc.), Win32 loader/registry APIs, COM marshaling (`CoMarshalInterface`, `CoUnmarshalInterface`), message loop/window APIs.
- **Integration role:** Central runtime coordinator behind `CoInitializeEx`/`CoUninitialize` semantics (via `enter_apartment`/`leave_apartment`) and activation-time threading-model adaptation (`apartment_hostobject_in_hostapt`).
- **Risks:** High concurrency complexity (global + per-apartment locks), delicate refcount/teardown ordering, race-prone host-thread creation/messaging, and heuristic DLL unload delay for multithreaded objects.
- **Study notes:** Track flows in this order: apartment creation (`apartment_get_or_create`) -> class object fetch (`apartment_get_inproc_class_object`) -> cross-model hosting -> shutdown (`apartment_release` + library unload path).

### `sources/gaming/wine/dlls/combase/combase.c`
- **Purpose:** Main COMBASE API implementation: class/object activation, registry/ActCtx resolution, COM init/uninit, context/call-state APIs, proxy security helpers, class registration, and many exported utility APIs.
- **Important symbols/configuration:** Global counters (`com_lockcount`, `com_server_process_refcount`), registries/lists (`registered_classes`, `registered_proxystubs`), built-in class factory for `CLSID_GlobalOptions`, TLS cleanup (`com_cleanup_tlsdata`), wait/message pumping (`CoWaitForMultipleHandles`).
- **Dependencies:** Heavy coupling to `apartment.c` (apartment retrieval, inproc loading, MTA usage), RPC layer (`rpc_*`), Win32 registry/Nt key APIs, activation context COM redirection structures, marshaling/stub manager helpers.
- **Integration role:** Entry point glue between exported COM API surface and internal subsystems; routes activation across in-proc/handler/local server contexts and manages process/thread COM state.
- **Risks:** Many partial/stubbed exports (`FIXME`/`E_NOTIMPL` paths), complex WOW64 registry fallback behavior, subtle lock/refcount interactions around class registration/revocation and init-spy callbacks.
- **Study notes:** For activation behavior, follow `CoCreateInstanceEx -> com_get_class_object -> apartment_get_inproc_class_object/rpc_get_local_class_object`; for initialization semantics, follow `CoInitializeEx/CoUninitialize` with `tlsdata->inits` and `com_lockcount`.

### `sources/gaming/wine/dlls/combase/combase.spec`
- **Purpose:** Export definition file for `combase.dll`; declares callable ABI (stdcall/stub/private/aliases) and architecture-specific export variants.
- **Important symbols/configuration:** Large exported surface includes core COM, marshaling helpers, WinRT `Ro*`, HSTRING helpers, many `ObjectStublessClient*`/`NdrProxyForwardingFunction*`, and numerous stubs.
- **Dependencies:** Must match implemented symbols in `combase.c` and companion sources; ties into generated marshal/user marshal entrypoints and cross-DLL consumers.
- **Integration role:** ABI contract layer; determines what applications can import and which functions are currently placeholders.
- **Risks:** Spec/implementation drift can cause runtime import failures or incorrect behavior; extensive stubs mean compatibility gaps despite symbol presence.
- **Study notes:** Cross-check this file against `FIXME` implementations to identify unimplemented-but-exported APIs and prioritize behavior gaps.

### `sources/gaming/wine/dlls/combase/combase_private.h`
- **Purpose:** Internal shared header defining core runtime structures (`apartment`, `tlsdata`, `stub_manager`) and cross-module function contracts.
- **Important symbols/configuration:** `struct apartment` ownership/fields, TLS flags (`OLETLS_*`), message IDs (`DM_EXECUTERPC`, `DM_HOSTOBJECT`), registration origin (`CLASS_REG_ACTCTX/REGISTRY`), and extensive stub/RPC prototypes.
- **Dependencies:** Includes Wine ORPC/list infrastructure and Winternl; consumed by most combase source files.
- **Integration role:** Canonical internal interface enabling apartment, marshaling, RPC, and activation code to interoperate.
- **Risks:** Centralized state schema means field/locking annotation mistakes propagate widely; comments explicitly encode thread-safety contracts that callers must obey.
- **Study notes:** Start here to understand lifetime/locking invariants before reading implementation files; the annotation legend is key to reasoning about races.

### `sources/gaming/wine/dlls/combase/dcom.idl`
- **Purpose:** IDL definition of DCOM `IRemUnknown`, including remote QI/addref/release wire contracts.
- **Important symbols/configuration:** `IRemUnknown` UUID, `REMQIRESULT`, `REMINTERFACEREF`, methods `RemQueryInterface`, `RemAddRef`, `RemRelease`.
- **Dependencies:** Includes `wine/orpc.idl`; contributes generated RPC/proxy-stub artifacts used by marshaling/remoting.
- **Integration role:** Defines protocol-level interface used by COM remoting infrastructure for identity/reference management across process boundaries.
- **Risks:** IDL-wire contract mismatch would break remote marshaling semantics; correctness is critical for refcount coherence.
- **Study notes:** Pair with stub manager and RPC code paths to map how `STDOBJREF/IPID` are materialized and consumed.

### `sources/gaming/wine/dlls/combase/errorinfo.c`
- **Purpose:** Implements COM error object creation/storage APIs (`CreateErrorInfo`, `GetErrorInfo`, `SetErrorInfo`) and `IErrorInfo` family.
- **Important symbols/configuration:** `struct error_info` with three interfaces (`IErrorInfo`, `ICreateErrorInfo`, `ISupportErrorInfo`), TLS-backed storage via `tlsdata->errorinfo`.
- **Dependencies:** Uses OLE Automation BSTR APIs and combase TLS helpers.
- **Integration role:** Thread-local error propagation mechanism used by COM callers/callees.
- **Risks:** String setters use `wcsdup` without null guarding for inputs; behavior depends on caller validity and allocation success assumptions.
- **Study notes:** Verify reference handoff patterns in `SetErrorInfo`/`GetErrorInfo` (transfer + release semantics) when debugging leaked/stale error objects.

### `sources/gaming/wine/dlls/combase/hglobalstream.c`
- **Purpose:** Provides `IStream` implementation backed by `HGLOBAL` (`CreateStreamOnHGlobal`, `GetHGlobalFromStream`).
- **Important symbols/configuration:** `handle_wrapper` shared storage/refcount, `hglobal_stream` with position state, full `IStreamVtbl` operations (`Read/Write/Seek/SetSize/Clone/...`).
- **Dependencies:** Win32 global memory APIs (`GlobalAlloc/ReAlloc/Lock/Unlock/Free`) and COM stream contracts.
- **Integration role:** Utility stream used across COM marshaling and generic in-memory persistence operations.
- **Risks:** Uses 32-bit size/position fields in practice (`LowPart` logic), so very large stream handling is constrained; some methods are permissive stubs (`Commit/Revert` no-op).
- **Study notes:** Cloning shares underlying handle via wrapper refcount; mutations in one clone are visible to all clones.

### `sources/gaming/wine/dlls/combase/irpcss.idl`
- **Purpose:** IDL client-generation bridge for RPCSS/ROT interfaces used by combase.
- **Important symbols/configuration:** `#pragma makedep client`, includes `wine/irot.idl` and `wine/irpcss.idl`.
- **Dependencies:** Relies on external Wine IDL definitions for generated client stubs.
- **Integration role:** Enables combase to call into rpcss-related interfaces (class registration, sequence IDs, ROT operations) through generated RPC client code.
- **Risks:** Thin wrapper file; risk is mostly upstream interface/version drift.
- **Study notes:** Treat as build glue, not behavior logic; runtime semantics live in corresponding RPC implementation files.

### `sources/gaming/wine/dlls/combase/malloc.c`
- **Purpose:** Implements COM task allocator (`IMalloc`) and `CoTaskMem*` APIs, with optional `IMallocSpy` instrumentation.
- **Important symbols/configuration:** Singleton `allocator`, spy lock `allocspy_cs`, tracked spy allocations table (`blocks`, `spyed_allocations`), pending revoke behavior (`spy_release_pending`).
- **Dependencies:** Uses process heap APIs and OLE automation types; exposes COM allocation entry points consumed broadly by COM/OLE code.
- **Integration role:** Process-wide allocator backend for COM memory ownership conventions and debugging hooks.
- **Risks:** Spy bookkeeping relies on manual pointer table growth/scan; complexity around realloc/free and delayed spy revoke can introduce edge-case leaks or mismatched spy callbacks.
- **Study notes:** Focus on spy lifecycle (`CoRegisterMallocSpy`/`CoRevokeMallocSpy`) and how `Pre*`/`Post*` callbacks can alter pointers/sizes, affecting allocator correctness.

