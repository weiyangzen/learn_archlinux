# Research: sources/gaming/wine/programs/rpcss/rpcss_main.c

Source group: `group-020407-4eb78826bb3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/rpcss/Makefile.in`
- **Purpose**: Build definition for `rpcss.exe` in Wine’s `programs/rpcss` module.
- **Important symbols/config**:
  - `MODULE = rpcss.exe`
  - `IMPORTS = rpcrt4 advapi32` (RPC runtime + service/control APIs)
  - `EXTRADLLFLAGS = -mconsole -municode` (Unicode console-style entry)
  - `SOURCES`: IDL and C files for endpoint mapper (`epm*`), ROT (`irot*`), RPCSS SCM-ish interface (`irpcss*`), and main service bootstrap.
- **Dependencies**: Wine build system IDL generation pipeline; `rpcrt4`, `advapi32`.
- **Integration role**: Declares the full server surface combined into one process (`rpcss.exe`) hosting multiple RPC interfaces.
- **Risks**: Source list is authoritative for build wiring; missing/extra file here silently removes/adds RPC surface.
- **Study notes**: Use as map of subsystem boundaries before deep-diving code.

---

### `sources/gaming/wine/programs/rpcss/epm.idl`
- **Purpose**: Server-side IDL inclusion unit for Endpoint Mapper RPC interface.
- **Important symbols/config**:
  - `#pragma makedep server` marks server stub generation dependency.
  - Includes `wine/epm.idl` (canonical interface contract).
- **Dependencies**: Wine shared IDL definition (`wine/epm.idl`).
- **Integration role**: Connects common EPM contract to this program’s generated server stubs.
- **Risks**: Behavior changes come from shared `wine/epm.idl`; this file is mostly wiring.
- **Study notes**: Real protocol semantics live in shared IDL + `epmp.c` implementations.

---

### `sources/gaming/wine/programs/rpcss/epmp.c`
- **Purpose**: In-process Endpoint Mapper implementation (register/delete/map endpoints).
- **Important symbols/config**:
  - `struct registered_ept_entry` stores object UUID, interface/syntax IDs, protseq/endpoint/address, annotation.
  - Global registry: `registered_ept_entry_list`.
  - Synchronization: `csEpm` critical section.
  - Core operations: `ept_insert`, `ept_delete`, `ept_map`.
  - Stubs/unimplemented: `ept_lookup`, `ept_lookup_handle_free`, `ept_inq_object`, `ept_mgmt_delete`, rundown handler (`FIXME`).
  - Helpers: `find_ept_entry`, `delete_registered_ept_entry`.
- **Dependencies**:
  - RPC runtime helpers: `TowerExplode`, `TowerConstruct`, `I_RpcFree`.
  - Wine list/debug utilities.
  - Types/statuses from `epm.h`.
- **Integration role**: Supplies endpoint resolution for other RPC services hosted by `rpcss.exe`.
- **Risks**:
  - `find_ept_entry` ignores endpoint/address fields despite signature (potential false matches).
  - Partial cleanup paths in `ept_insert`/`ept_map` marked `FIXME` can leak/inconsistently apply batched operations.
  - Major API portions are stubs, limiting compatibility.
- **Study notes**:
  - Focus on tower explode/construct flow and object UUID matching semantics.
  - Compare with Windows behavior for `replace` and version matching edge cases.

---

### `sources/gaming/wine/programs/rpcss/irot.idl`
- **Purpose**: Server-side IDL inclusion unit for IROT (Running Object Table RPC).
- **Important symbols/config**:
  - `#pragma makedep server`
  - Includes `wine/irot.idl`.
- **Dependencies**: Shared Wine IROT contract.
- **Integration role**: Generates server stubs binding RPC dispatch to `irotp.c`.
- **Risks**: Thin wrapper; drift risk is in shared IDL/implementation mismatch.
- **Study notes**: Cross-check operation signatures against `irotp.c` for marshalling correctness.

---

### `sources/gaming/wine/programs/rpcss/irotp.c`
- **Purpose**: RPC-backed Running Object Table implementation.
- **Important symbols/config**:
  - `struct rot_entry`: marshaled object, moniker, moniker comparison blob, cookie, timestamp, refcount.
  - Global list: `RunningObjectTable`; lock: `csRunningObjectTable`.
  - Cookie generator: `last_cookie` via `InterlockedIncrement`.
  - Key RPC methods: `IrotRegister`, `IrotRevoke`, `IrotIsRunning`, `IrotGetObject`, `IrotNoteChangeTime`, `IrotGetTimeOfLastChange`, `IrotEnumRunning`.
  - Context teardown: `IrotContextHandle_rundown`.
  - RPC allocators: `MIDL_user_allocate/free` mapped to `I_RpcAllocate/Free`.
- **Dependencies**:
  - RPC/MIDL allocator conventions.
  - Wine list/debug; Win32 sync/interlocked APIs.
  - `irot.h` data contracts.
- **Integration role**: Implements shared ROT state for COM activation/discovery flows via RPCSS.
- **Risks**:
  - `IrotRegister` appears to add entry even when duplicate moniker detected (`MK_S_MONIKERALREADYREGISTERED`), which may diverge from intended uniqueness semantics.
  - Allocation failure cleanup in `IrotEnumRunning` uses `end = i - 1`; check off-by-one behavior carefully.
  - In-memory only; no persistence/recovery semantics.
- **Study notes**:
  - Validate duplicate-registration behavior versus Windows ROT semantics.
  - Inspect rundown/refcount lifecycle for disconnect/crash scenarios.

---

### `sources/gaming/wine/programs/rpcss/irpcss.idl`
- **Purpose**: Server-side IDL inclusion unit for RPCSS-specific interface.
- **Important symbols/config**:
  - `#pragma makedep server`
  - Includes `wine/irpcss.idl`.
- **Dependencies**: Shared RPCSS interface contract.
- **Integration role**: Stub generation for class registration/object retrieval RPC endpoints implemented in `rpcss_main.c`.
- **Risks**: Thin forwarding layer; correctness depends on shared IDL + implementation agreement.
- **Study notes**: Pair with `irpcss_server_*` methods in `rpcss_main.c`.

---

### `sources/gaming/wine/programs/rpcss/rpcss_main.c`
- **Purpose**: RPCSS service entrypoint; registers/listens RPC interfaces and implements class-object registry operations.
- **Important symbols/config**:
  - Service identity: `rpcssW = L"RpcSs"`, `wmain` uses `StartServiceCtrlDispatcherW`.
  - RPC init: `RPCSS_Initialize()` registers interfaces:
    - `epm_v3_0_s_ifspec`
    - `Irot_v0_2_s_ifspec`
    - `Irpcss_v0_0_s_ifspec`
  - Protocol endpoints:
    - EPM over `ncacn_np` `\\pipe\\epmapper`
    - EPM over `ncalrpc` `epmapper`
    - IROT/IRPCSS via constants from headers (`IROT_*`, `IRPCSS_*`)
  - Local class registry:
    - `struct registered_class` (`clsid`, marshaled object, `cookie`, `single_use`)
    - APIs: `irpcss_server_register`, `irpcss_server_revoke`, `irpcss_get_class_object`, `irpcss_get_thread_seq_id`.
  - Service control: `service_handler` stop/shutdown path stops listener and unregisters some interfaces.
- **Dependencies**:
  - `rpcrt4` server APIs, Windows service APIs.
  - Local RPC interfaces from `irot.h`, `epm.h`, `irpcss.h`.
  - Wine list/debug utilities.
- **Integration role**: Central host process tying endpoint mapper, ROT, and RPCSS class factory lookup into one service lifecycle.
- **Risks**:
  - Stop handler unregisters EPM + IROT explicitly, but not `Irpcss_v0_0_s_ifspec` (possible shutdown asymmetry).
  - `irpcss_server_revoke` returns `S_OK` even if cookie not found (ambiguous error signaling).
  - `irpcss_get_class_object` revokes `single_use` entry while iterating list; relies on immediate break (works but fragile pattern).
- **Study notes**:
  - Verify service stop/unregister completeness across all registered interfaces.
  - Check class registration semantics against COM `REGCLS_*` expectations, especially `single_use` behavior.

