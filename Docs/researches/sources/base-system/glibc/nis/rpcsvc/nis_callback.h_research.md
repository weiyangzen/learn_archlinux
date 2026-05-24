# Research: sources/base-system/glibc/nis/rpcsvc/nis_callback.h

Source group: `group-002476-aa26a7ae6b57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/nis/rpcsvc/nis.h`

- **Purpose**: Primary public NIS+ protocol/interface header. Defines core NIS+ object model, status codes, request/response structs, access-right macros, and NIS v3 RPC procedure numbers/stub prototypes.
- **Important symbols/config**:
  - Size/limit constants (`NIS_MAX*`), key types (`NIS_PK_*`), object kinds (`zotypes`), namespace types (`nstype`).
  - Core structs: `nis_object`, `directory_obj`, `table_obj`, `entry_obj`, `nis_result`, `ib_request`, `log_result`, `fd_result`.
  - Error enum `nis_error` (large protocol-level status surface).
  - Access/control macros (`NIS_READ_ACC`, `NIS_WORLD/GROUP/OWNER/NOBODY`, `DEFAULT_RIGHTS`), result/object access macros (`NIS_RES_*`, `ENTRY_VAL`, `ENTRY_LEN`).
  - RPC identity and procedures: `NIS_PROG`=`100300`, `NIS_VERSION`=`3`, `NIS_LOOKUP`…`NIS_UPDKEYS`.
- **Dependencies**: `<features.h>`, `<rpc/rpc.h>`, `<rpcsvc/nis_tags.h>`, and includes `<rpcsvc/nislib.h>` for higher-level client API declarations.
- **Integration role**: Contract boundary between glibc/libnsl-style clients, RPC stubs, and NIS+ servers; central ABI/type definition used across NIS+ code paths.
- **Risks**:
  - Manual-maintained note (“not generated with rpcgen”) increases drift risk vs `.x` sources.
  - Many variable-length/XDR fields (`*_len` + pointer) require strict memory ownership discipline.
  - Legacy compatibility macros (`WORLD/GROUP/OWNER/NOBODY`) may hide deprecated usage.
- **Study notes**: Treat as two layers in one file: (1) data model + utility macros, (2) raw RPC procedure interface. Review with `nislib.h` to separate protocol from convenience API.

## `sources/base-system/glibc/nis/rpcsvc/nis_callback.h`

- **Purpose**: RPC interface for NIS+ callback channel used during streamed/list operations.
- **Important symbols/config**:
  - `obj_p` (`nis_object *`) and `cback_data` (vector of object pointers).
  - Callback RPC program/version: `CB_PROG`=`100302`, `CB_VERS`=`1`.
  - Procedures: `CBPROC_RECEIVE`, `CBPROC_FINISH`, `CBPROC_ERROR`.
  - XDR functions: `xdr_obj_p`, `xdr_cback_data`.
- **Dependencies**: `<rpc/rpc.h>`, `<rpcsvc/nis.h>` (inherits full NIS+ type system).
- **Integration role**: Companion protocol to main NIS RPCs for asynchronous/iterative result delivery from server to client callback endpoint.
- **Risks**:
  - Pointer-heavy callback payload (`obj_p *`) can be error-prone if lifetimes/freeing are mishandled.
  - Correct callback sequencing (`RECEIVE`/`FINISH`/`ERROR`) is essential for robust clients.
- **Study notes**: Map this header to `nis_list` callback behavior in `nislib.h` to understand when data is returned inline vs via callback RPC.

## `sources/base-system/glibc/nis/rpcsvc/nis_tags.h`

- **Purpose**: Defines NIS+ operation flags and service tag IDs used for behavior control, cache actions, and server statistics/state queries.
- **Important symbols/config**:
  - Lookup/list/operation flags (`FOLLOW_LINKS`, `HARD_LOOKUP`, `ALL_RESULTS`, `MASTER_ONLY`, `RETURN_RESULT`, etc.).
  - Transport/auth modifiers (`USE_DGRAM`, `NO_AUTHINFO`).
  - Tag namespace (`TAG_DEBUG`…`TAG_ROOTSERVER`; stats start at `2048`).
  - Group behavior flags (`IMPMEM_GROUPS`, `RECURS_GROUPS`, `NEGMEM_GROUPS`).
- **Dependencies**: Standalone constants header, included by `nis.h`.
- **Integration role**: Shared bit/ID vocabulary used by both protocol structs and high-level client calls (`flags` and tag operations).
- **Risks**:
  - Bitmask misuse (combining incompatible semantics) can silently alter server behavior.
  - Typos/legacy comments indicate historical baggage; consumers must rely on defined constants, not prose.
- **Study notes**: Keep a cheat sheet mapping each flag to call sites (`nis_lookup`, `nis_list`, entry modification APIs) for faster reasoning.

## `sources/base-system/glibc/nis/rpcsvc/nislib.h`

- **Purpose**: Public NIS+ client library API surface (higher-level operations layered over `nis.h` protocol types).
- **Important symbols/config**:
  - CRUD/search APIs: `nis_lookup`, `nis_add`, `nis_remove`, `nis_modify`, `nis_list`, `nis_*_entry`.
  - Directory/server utilities: `nis_mkdir`, `nis_rmdir`, `nis_servstate`, `nis_stats`, server list helpers.
  - Name/subroutines: `nis_leaf_of`, `nis_domain_of`, `nis_dir_cmp`, cloning/printing/freeing helpers.
  - Error/group/ping/checkpoint helpers and “internal” APIs explicitly marked as not for general use.
  - Internal-only binding struct/functions gated by `NIS_INTERNAL || _LIBC` (`dir_binding`, `__nisbind_*`, `__nisfind_server`).
- **Dependencies**: `<rpcsvc/nis.h>`; transitively RPC and tags.
- **Integration role**: Main developer-facing NIS+ API in glibc; bridges user code to lower-level NIS v3 RPC and local cache/binding mechanisms.
- **Risks**:
  - Mixed public/internal declarations in one header can tempt unsupported use.
  - Extensive pointer-return APIs require consistent free/destroy patterns (`nis_freeresult`, `nis_destroy_object`, etc.).
  - Legacy subsystem status (NIS+) implies portability/availability concerns in modern deployments.
- **Study notes**: Separate “safe public API” from `__*` internals and `XXX INTERNAL` comments before writing new code against this interface.

## `sources/base-system/glibc/nis/rpcsvc/yp.h`

- **Purpose**: Core YP/NIS (classic, not NIS+) RPC protocol definitions: data types, statuses, program IDs, procedure stubs, XDR serializers.
- **Important symbols/config**:
  - Limits (`YPMAX*`), status enums (`ypstat`, `ypxfrstat`, `yppush_status`).
  - Key request/response structs (`ypreq_key`, `ypresp_val`, `ypresp_key_val`, `ypbind_resp`, etc.).
  - RPC programs:
    - YP service: `YPPROG`=`100004`, `YPVERS`=`2`.
    - Push response: `YPPUSH_XFRRESPPROG`=`0x40000000`.
    - Bind service: `YPBINDPROG`=`100007`, `YPBINDVERS`=`2`.
  - Full procedure sets (`YPPROC_*`, `YPPUSHPROC_*`, `YPBINDPROC_*`) and `xdr_*` declarations.
- **Dependencies**: `<features.h>`, `<rpc/rpc.h>`.
- **Integration role**: Wire-level ABI for YP client/server/bind daemons and glibc YP client wrappers.
- **Risks**:
  - Historical compatibility quirks (`STUPID_SUN_BUG`) show potential cross-implementation field-order pitfalls.
  - Fixed-size/address-port byte arrays in `ypbind_binding` need careful encoding/endianness handling.
- **Study notes**: Distinguish this low-level RPC header from `ypclnt.h` convenience APIs; this file is the protocol contract.

## `sources/base-system/glibc/nis/rpcsvc/ypclnt.h`

- **Purpose**: High-level YP client API (classic NIS client functions) and client-side error/update operation constants.
- **Important symbols/config**:
  - Client error codes (`YPERR_*`) and update op types (`YPOP_CHANGE/INSERT/DELETE/STORE`).
  - Iteration callback interface `struct ypall_callback`.
  - User-facing functions: `yp_bind`, `yp_match`, `yp_first/yp_next`, `yp_all`, `yp_master`, `yp_order`, `yp_update`, error-string helpers, `__yp_check`.
- **Dependencies**: `<features.h>` only (protocol types abstracted behind implementation).
- **Integration role**: Primary API apps call for legacy NIS map access; internally backed by `yp.h` RPC protocols and ypbind interactions.
- **Risks**:
  - String/buffer ownership in returned key/value pointers must be handled correctly by callers.
  - Domain/map runtime dependency on external ypbind/ypserv infrastructure causes frequent operational failures (`YPERR_*` paths).
- **Study notes**: Use with `ypprot_err`, `yperr_string`, `ypbinderr_string` to map protocol/runtime failures to actionable diagnostics.

## `sources/base-system/glibc/nis/rpcsvc/ypupd.h`

- **Purpose**: RPC protocol for YP update operations (change/insert/delete/store) used by map update workflows.
- **Important symbols/config**:
  - Length caps: `MAXMAPNAMELEN`, `MAXYPDATALEN`, `MAXERRMSGLEN`.
  - Payload structs: `yp_buf`, `ypupdate_args`, `ypdelete_args`.
  - RPC identity: `YPU_PROG`=`100028`, `YPU_VERS`=`1`; procedures `YPU_CHANGE`, `YPU_INSERT`, `YPU_DELETE`, `YPU_STORE`.
  - XDR functions for all payload structs.
- **Dependencies**: `<features.h>`, `<rpc/rpc.h>`.
- **Integration role**: Update-side protocol backing `yp_update`-style operations and server-side ypu handlers.
- **Risks**:
  - Strict payload size limits can truncate/reject large keys/values.
  - Update RPCs are sensitive operations; auth/authorization behavior is external and must be verified in runtime configuration.
- **Study notes**: Pair this with `ypclnt.h` update constants (`YPOP_*`) to see how client intent maps to concrete RPC procedures.

