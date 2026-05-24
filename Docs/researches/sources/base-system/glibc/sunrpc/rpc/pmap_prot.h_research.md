# Research: sources/base-system/glibc/sunrpc/rpc/pmap_prot.h

Source group: `group-002612-1cc5a9fc7f44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sunrpc/rpc/auth.h`
- **Purpose**: Core client-side RPC authentication ABI: auth status codes, opaque credential format, `AUTH` handle + virtual ops table, and constructors for `AUTH_NONE`/UNIX/DES flavors.
- **Important symbols/config**: `enum auth_stat`, `struct opaque_auth` (`oa_flavor`, `oa_base`, `oa_length`), `struct AUTH` with `ah_ops` callbacks (`ah_marshal`, `ah_validate`, etc.), auth flavor constants (`AUTH_SYS`, `AUTH_DES`, `AUTH_KERB`), `MAX_AUTH_BYTES`.
- **Dependencies**: `<rpc/xdr.h>`, system UID/GID/socket types; exports XDR helpers (`xdr_opaque_auth`, `xdr_des_block`).
- **Integration role**: Used by `clnt.h` (`CLIENT.cl_auth`) and wire-message structures (`rpc_msg.h`), plus keyserv/netname helpers bridging RPC auth and key management.
- **Risks**: Legacy DES/keyserv API, fixed-size limits, function-pointer macro dispatch with limited type safety, and security weakness of some flavors (notably AUTH_SYS/NONE).
- **Study notes**: Trace `AUTH_MARSHALL` and `AUTH_VALIDATE` call sites in client transports; compare how `authunix_create` vs `authdes_create` populate `ah_cred`/`ah_verf`.

## `sources/base-system/glibc/sunrpc/rpc/auth_des.h`
- **Purpose**: Data model and helper API for DES-style RPC auth credentials/verifiers.
- **Important symbols/config**: `enum authdes_namekind`, `struct authdes_cred`, `struct authdes_verf`, alias macros (`adv_timestamp`, `adv_nickname`), `struct rpc_timeval` (32-bit-safe RPC time fields).
- **Dependencies**: `<rpc/auth.h>` for `des_block` and core auth types.
- **Integration role**: Defines credential/verifier payload interpreted by AUTH_DES implementation and related user-cred mapping (`authdes_getucred`).
- **Risks**: DES-era crypto model and timestamp-window replay semantics are legacy; careful with 32-bit time field conversions.
- **Study notes**: Map these structs to corresponding XDR routines/serialization paths and to server-side verifier validation logic.

## `sources/base-system/glibc/sunrpc/rpc/auth_unix.h`
- **Purpose**: Protocol schema for UNIX-style RPC auth credentials.
- **Important symbols/config**: `MAX_MACHINE_NAME`, `NGRPS`, `struct authunix_parms` (uid/gid/groups/machine/time), `struct short_hand_verf`, `xdr_authunix_parms`.
- **Dependencies**: `<rpc/types.h>`, `<rpc/auth.h>`, `<rpc/xdr.h>`.
- **Integration role**: Wire format for `AUTH_SYS`/`AUTH_SHORT` credential handling in client/server auth paths.
- **Risks**: Explicitly weak scheme (unencrypted creds, null verifier commonly), group list length cap (`NGRPS=16`).
- **Study notes**: Check how servers cook `rq_clntcred` from `rq_cred` and when `AUTH_SHORT` optimization is emitted.

## `sources/base-system/glibc/sunrpc/rpc/clnt.h`
- **Purpose**: Main client-side RPC interface: client handle abstraction, call ops, creation helpers, error model, and control ioctl-like API.
- **Important symbols/config**: `enum clnt_stat`, `struct rpc_err`, `struct CLIENT`/`cl_ops`, macros `CLNT_CALL`, `CLNT_CONTROL`, control codes (`CLSET_TIMEOUT`, `CLGET_FD`, etc.), transport creators (`clnttcp_create`, `clntudp_create`, `clntunix_create`).
- **Dependencies**: `<rpc/auth.h>`, `<rpc/types.h>`, network socket structs.
- **Integration role**: Front door for user RPC clients; ties auth, XDR arg/result procs, and transport implementations together.
- **Risks**: Macro-based polymorphism, legacy status surface (many transport-specific failure modes), thread-safety concerns around global `rpc_createerr` unless MT wrappers are used.
- **Study notes**: Follow `cl_call` implementations per transport; inspect how `_seterr_reply` maps wire errors to `clnt_stat`.

## `sources/base-system/glibc/sunrpc/rpc/des_crypt.h`
- **Purpose**: Public DES encrypt/decrypt utility API (CBC/ECB) used by RPC security code.
- **Important symbols/config**: `DES_MAXDATA`, mode bitmasks (`DES_ENCRYPT`, `DES_DECRYPT`, `DES_HW`, `DES_SW`), error codes (`DESERR_*`), `DES_FAILED`.
- **Dependencies**: Minimal (`<features.h>`), no RPC structs required.
- **Integration role**: Lower-level crypto primitive interface consumed by auth/key components.
- **Risks**: DES is obsolete; length must be multiple of 8; hardware/software fallback semantics can hide degraded mode.
- **Study notes**: Audit callers for strict return-code handling and parity setup (`des_setparity`) before encryption.

## `sources/base-system/glibc/sunrpc/rpc/key_prot.h`
- **Purpose**: `rpcgen`-generated keyserv protocol contract (program/version IDs, XDR types, client/server stubs).
- **Important symbols/config**: `KEY_PROG=100029`, `KEY_VERS`/`KEY_VERS2`, procedures `KEY_SET`, `KEY_ENCRYPT[_PK]`, `KEY_GET_CONV`, data structs (`cryptkeyarg`, `unixcred`, `key_netstarg`), key constants (`HEXKEYBYTES`, `KEYBYTES`).
- **Dependencies**: `<rpc/rpc.h>`, `des_block`, `netobj`, RPC runtime.
- **Integration role**: Wire/API boundary between libc RPC auth/key helpers and keyserv daemon.
- **Risks**: Generated legacy interface with old-style C compatibility branches; fixed key-size assumptions; sensitive secret/public key transport.
- **Study notes**: Treat as generated source of truth; avoid manual edits and instead locate the `.x` IDL if protocol changes are needed.

## `sources/base-system/glibc/sunrpc/rpc/pmap_clnt.h`
- **Purpose**: Client helpers for portmapper/rpcbind interactions and broadcast remote calls.
- **Important symbols/config**: `pmap_set`, `pmap_unset`, `pmap_getport`, `pmap_getmaps`, `pmap_rmtcall`, `clnt_broadcast`, `resultproc_t`.
- **Dependencies**: `<rpc/clnt.h>`, `<rpc/xdr.h>`, sockaddr types.
- **Integration role**: Service discovery/registration support used by RPC clients and servers.
- **Risks**: Legacy portmapper assumptions, broadcast attack surface/noise, UDP-specific remote-call semantics.
- **Study notes**: Compare behavior with modern rpcbind; verify timeout/error behavior in `pmap_rmtcall` paths.

## `sources/base-system/glibc/sunrpc/rpc/pmap_prot.h`
- **Purpose**: Portmapper protocol constants and core mapping list structures.
- **Important symbols/config**: `PMAPPORT=111`, `PMAPPROG=100000`, procedure IDs (`PMAPPROC_SET`...`CALLIT`), `struct pmap`, `struct pmaplist`, `xdr_pmap*`.
- **Dependencies**: `<rpc/xdr.h>`.
- **Integration role**: Shared wire schema for `pmap_clnt` operations and any portmapper-compatible service logic.
- **Risks**: Notes acknowledge potentially stale/lying mapping answers; CALLIT is UDP/null-auth oriented.
- **Study notes**: Keep distinction clear between protocol definition here and convenience APIs in `pmap_clnt.h`.

## `sources/base-system/glibc/sunrpc/rpc/pmap_rmt.h`
- **Purpose**: Data/XDR helpers for encapsulated portmapper remote-call arguments/results.
- **Important symbols/config**: `struct rmtcallargs`, `struct rmtcallres`, `xdr_rmtcall_args`, `xdr_rmtcallres`.
- **Dependencies**: `<rpc/types.h>`, `<rpc/xdr.h>`.
- **Integration role**: Used internally by broadcast/remote call wrappers (`pmap_rmtcall`, `clnt_broadcast`) to tunnel arbitrary RPC calls.
- **Risks**: Manual length fields (`arglen`, `resultslen`) must remain consistent with actual payload serialization.
- **Study notes**: Inspect XDR encode ordering and length patching logic to understand failure modes.

## `sources/base-system/glibc/sunrpc/rpc/rpc.h`
- **Purpose**: Umbrella include for core SunRPC interfaces plus thread-aware accessor macros for global RPC state.
- **Important symbols/config**: Includes `types/xdr/auth/clnt/rpc_msg/auth_unix/auth_des/svc/svc_auth/netdb`; MT accessors `__rpc_thread_*`, macros `svc_fdset`, `svc_pollfd`, optional `_RPC_MT_VARS` remap for `rpc_createerr`.
- **Dependencies**: Most of RPC subsystem.
- **Integration role**: Primary user-facing include for applications using full RPC client/server stack.
- **Risks**: Mixed legacy global-variable compatibility with MT indirection can confuse usage; include pulls wide surface area.
- **Study notes**: For new code, prefer explicit headers where possible; for legacy compatibility, verify `_RPC_MT_VARS` expectations.

## `sources/base-system/glibc/sunrpc/rpc/rpc_des.h`
- **Purpose**: Generic DES driver/ioctl parameter contract (lower-level than auth wrappers).
- **Important symbols/config**: `DES_MAXLEN`, `DES_QUICKLEN`, enums `desdir`/`desmode`, `struct desparams` with inline-vs-pointer data union.
- **Dependencies**: `<sys/types.h>`.
- **Integration role**: Bridge for kernel/device DES implementations expected by older RPC crypto code.
- **Risks**: Hardware/driver-oriented legacy API and DES obsolescence; dual-buffer mode (`des_data` vs `des_buf`) easy to misuse.
- **Study notes**: Understand which current code paths still rely on this header vs userspace `des_crypt.h`.

## `sources/base-system/glibc/sunrpc/rpc/rpc_msg.h`
- **Purpose**: Canonical RPC wire message structures for calls/replies and decode helpers.
- **Important symbols/config**: `RPC_MSG_VERSION=2`, enums (`msg_type`, `reply_stat`, `accept_stat`, `reject_stat`), structs `rpc_msg`, `call_body`, `reply_body`, accepted/rejected unions, XDR funcs (`xdr_callmsg`, `xdr_replymsg`) and `_seterr_reply`.
- **Dependencies**: `<rpc/xdr.h>`, `<rpc/clnt.h>` (`auth_stat` via chain).
- **Integration role**: Core serialization contract used by both client and server transports and dispatch loops.
- **Risks**: Complex union branching; mismatch handling must map correctly to client/server error surfaces.
- **Study notes**: Study `_seterr_reply` as key normalization point from wire reply to `struct rpc_err`.

## `sources/base-system/glibc/sunrpc/rpc/svc.h`
- **Purpose**: Server-side RPC framework: transport abstraction, service registration, dispatch/runtime loop, and standard RPC error replies.
- **Important symbols/config**: `struct SVCXPRT` + `xp_ops`, `struct svc_req`, macros `SVC_GETARGS`/`SVC_REPLY`, registration APIs (`svc_register`, `xprt_register`), runtime globals (`svc_pollfd`, `svc_fdset`), creators (`svcudp_create`, `svctcp_create`, `svcunix_create`).
- **Dependencies**: `<rpc/rpc_msg.h>` and broader RPC type stack.
- **Integration role**: Central server execution path from incoming wire message -> auth -> decode -> dispatch -> encode reply.
- **Risks**: Global descriptor state and event-loop interactions can be brittle; batching/pipelining caveats can cause deadlocks if replies are sent incorrectly.
- **Study notes**: Follow `svc_getreq*` dispatch flow and how transport `xp_ops` implementations differ by protocol.

## `sources/base-system/glibc/sunrpc/rpc/svc_auth.h`
- **Purpose**: Declares server-side authenticator entrypoint.
- **Important symbols/config**: `_authenticate(struct svc_req*, struct rpc_msg*) -> enum auth_stat`.
- **Dependencies**: `<rpc/svc.h>` (and transitively auth/message types).
- **Integration role**: Gatekeeper between message receipt and procedure dispatch.
- **Risks**: Single chokepoint for auth flavor handling; errors map directly to `svcerr_auth` behavior.
- **Study notes**: Pair with `auth_unix`/`auth_des` implementations to understand cooked credential population in `rq_clntcred`.

## `sources/base-system/glibc/sunrpc/rpc/types.h`
- **Purpose**: Legacy SunRPC foundational typedefs/macros and compatibility shims on top of system types.
- **Important symbols/config**: `bool_t`, `enum_t`, rpc numeric typedefs (`rpcprog_t` etc., currently `unsigned long`), `mem_alloc`/`mem_free`, TRUE/FALSE/NULL fallbacks, aliases (`u_long`, `caddr_t`), network constants.
- **Dependencies**: libc/system headers (`sys/types.h`, `sys/time.h`, `netinet/in.h`).
- **Integration role**: Base type layer used by all RPC headers.
- **Risks**: Historical type choices (`unsigned long`) can be portability-sensitive; macro fallbacks may conflict in modern code.
- **Study notes**: Track any TODO/migration pressure toward fixed-width types in wire-related code.

## `sources/base-system/glibc/sunrpc/rpc/xdr.h`
- **Purpose**: Core External Data Representation API: stream abstraction, primitive/composite serializers, inline macros, and stream backends.
- **Important symbols/config**: `enum xdr_op`, `struct XDR`/`xdr_ops`, op macros (`XDR_GETINT32`, `XDR_INLINE`, `XDR_DESTROY`), IXDR fast-path macros, generic `xdr_*` function suite, `xdrproc_t`, `struct netobj`, backend creators (`xdrmem_create`, `xdrstdio_create`, `xdrrec_create`).
- **Dependencies**: `<rpc/types.h>`, stdio and system integer/network utilities.
- **Integration role**: Serialization substrate for all RPC message/auth/protocol headers in this group.
- **Risks**: Varargs-like `xdrproc_t` typing and macro-heavy API reduce compile-time safety; alignment assumptions in IXDR fast path; careful memory ownership needed for DECODE/FREE paths.
- **Study notes**: Understand `XDR_ENCODE/DECODE/FREE` tri-mode contract first, then inspect representative protocol-specific `xdr_*` implementations (`rpc_msg`, `pmap`, `key_prot`).

