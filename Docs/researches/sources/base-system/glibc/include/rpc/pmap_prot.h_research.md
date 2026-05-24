# Research: sources/base-system/glibc/include/rpc/pmap_prot.h

Source group: `group-002340-a206584f50df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/include/rpc/auth.h`
- **Purpose:** Internal wrapper over `<sunrpc/rpc/auth.h>` adding glibc-private RPC auth declarations.
- **Important symbols/config:** `libc_hidden_proto(...)` for auth/key APIs; internal `struct key_netstarg` + `key_setnet`; gated by `#ifndef _ISOMAC` (not exposed in strict installed-header mode).
- **Dependencies:** SunRPC auth types (`AUTH`, `des_block`, `opaque_auth`) and keyserv-related structs/functions.
- **Integration role:** Central auth entry points for UNIX/DES auth creation, key negotiation, and netname mapping used by client/server auth paths.
- **Risks:** Legacy DES/keyserv surface; hidden/internal declarations must stay consistent with implementations to avoid subtle ABI/internal linkage breaks.
- **Study notes:** Track which functions are public RPC API vs glibc-hidden internals; map call flow between `auth*`, `key_*`, and netname helpers.

## FILE: `sources/base-system/glibc/include/rpc/auth_des.h`
- **Purpose:** Internal DES-auth wrapper over `<sunrpc/rpc/auth_des.h>`.
- **Important symbols/config:** `getpublickey`, `getsecretkey`, `rtime`; XDR helpers `xdr_authdes_cred/verf`; server auth hook `_svcauth_des`.
- **Dependencies:** XDR (`XDR*`), auth DES structs, RPC server request/message types.
- **Integration role:** Bridges DES credential encoding/verification with server-side auth decision path.
- **Risks:** DES and secret-key handling are security-sensitive and largely legacy; time-sync (`rtime`) assumptions can affect auth validity.
- **Study notes:** Follow `_svcauth_des` consumers in svc auth pipeline; inspect where `authdes_getucred` is used for credential extraction.

## FILE: `sources/base-system/glibc/include/rpc/auth_unix.h`
- **Purpose:** Internal UNIX-auth wrapper over `<sunrpc/rpc/auth_unix.h>`.
- **Important symbols/config:** Hidden prototype `xdr_authunix_parms`.
- **Dependencies:** XDR + `authunix_parms` structure from SunRPC headers.
- **Integration role:** Serialization/deserialization primitive for AUTH_UNIX credentials.
- **Risks:** Credential field parsing must stay strict (uid/gid/groups bounds).
- **Study notes:** Check how `xdr_authunix_parms` is paired with `_svcauth_unix` on server side.

## FILE: `sources/base-system/glibc/include/rpc/clnt.h`
- **Purpose:** Internal client-side RPC wrapper over `<sunrpc/rpc/clnt.h>`.
- **Important symbols/config:** `_openchild`; internal UDP constructor `__libc_clntudp_bufcreate`; many hidden `clnt_*` APIs for TCP/UDP/UNIX/raw clients and error formatting.
- **Dependencies:** `CLIENT`, socket/address types, `timeval`, stdio (`FILE`).
- **Integration role:** Core client transport creation and error-reporting surface for SunRPC consumers inside glibc.
- **Risks:** IPv4-specific signatures (`sockaddr_in`), transport setup edge cases, duplicated internal/public constructors can drift.
- **Study notes:** Differentiate `clntudp_bufcreate` vs `__libc_clntudp_bufcreate` call sites and flag/size semantics.

## FILE: `sources/base-system/glibc/include/rpc/des_crypt.h`
- **Purpose:** Internal DES crypto wrapper over `<sunrpc/rpc/des_crypt.h>`.
- **Important symbols/config:** `xencrypt/xdecrypt` externs; hidden `des_setparity`, `ecb_crypt`, `cbc_crypt`.
- **Dependencies:** DES block/key conventions from SunRPC DES layer.
- **Integration role:** Low-level crypto helpers used by AUTH_DES/keyserv-related paths.
- **Risks:** DES is obsolete cryptographically; misuse or lingering dependency is a modernization/security concern.
- **Study notes:** Identify whether these are compatibility-only or still active in runtime auth flows.

## FILE: `sources/base-system/glibc/include/rpc/key_prot.h`
- **Purpose:** Internal wrapper over rpcgen-generated key protocol header.
- **Important symbols/config:** Hidden XDR routines for key protocol structs (`xdr_cryptkeyarg*`, `xdr_key_netstarg/res`, `xdr_getcredres`, etc.).
- **Dependencies:** Key protocol typedefs/structs from `<sunrpc/rpc/key_prot.h>`, XDR framework.
- **Integration role:** Serialization boundary for keyserv RPC calls.
- **Risks:** Any mismatch between rpcgen structs and XDR routines causes wire incompatibility.
- **Study notes:** Map these functions to key client/server calls to understand which protocol messages are still exercised.

## FILE: `sources/base-system/glibc/include/rpc/netdb.h`
- **Purpose:** RPC database lookup internals (`rpc` service entries) layered over `<inet/rpc/netdb.h>`.
- **Important symbols/config:** Reentrant internals `__getrpcbyname_r`, `__getrpcbynumber_r`, `__getrpcent_r` + `__old_*` variants; NSS macro `DECLARE_NSS_PROTOTYPES(files)`.
- **Dependencies:** `struct rpcent`, NSS `enum nss_status`, buffer-based reentrant APIs.
- **Integration role:** Connects RPC program database lookups to NSS backend(s), primarily `files`.
- **Risks:** Buffer sizing/error propagation complexity; coexistence of old/new entry points may preserve historical behavior quirks.
- **Study notes:** Compare `__old_*` and current routines to document compatibility differences.

## FILE: `sources/base-system/glibc/include/rpc/pmap_clnt.h`
- **Purpose:** Internal portmapper client wrapper over `<sunrpc/rpc/pmap_clnt.h>`.
- **Important symbols/config:** Hidden `pmap_getport/set/unset`, `clnt_broadcast`, `pmap_getmaps`, `pmap_rmtcall`; internal `__get_socket`, `__libc_rpc_getport(timeout_sec, tottimeout_sec)`.
- **Dependencies:** `sockaddr_in`, RPC program/version/protocol IDs, timeouts.
- **Integration role:** Service discovery and remote call bootstrap via portmapper/rpcbind.
- **Risks:** Portmapper dependence is legacy and network-fragile; timeout behavior can impact startup latency/failover.
- **Study notes:** Trace `__libc_rpc_getport` usage in client creation paths and default timeout policy.

## FILE: `sources/base-system/glibc/include/rpc/pmap_prot.h`
- **Purpose:** Internal wrapper for portmapper protocol XDR.
- **Important symbols/config:** Hidden `xdr_pmap`, `xdr_pmaplist`.
- **Dependencies:** Portmapper protocol structs from `<sunrpc/rpc/pmap_prot.h>`.
- **Integration role:** Wire-format support for reading/writing portmapper entries/lists.
- **Risks:** XDR/protocol struct drift would break interoperability.
- **Study notes:** Check where `xdr_pmaplist` is used (`pmap_getmaps` style flows).

## FILE: `sources/base-system/glibc/include/rpc/pmap_rmt.h`
- **Purpose:** Internal wrapper for remote call argument/result XDR used with portmapper remote call.
- **Important symbols/config:** Hidden `xdr_rmtcall_args`, `xdr_rmtcallres`.
- **Dependencies:** `<sunrpc/rpc/pmap_rmt.h>` types plus XDR engine.
- **Integration role:** Serialization for `pmap_rmtcall`/broadcast RPC mechanisms.
- **Risks:** Remote-call marshalling is brittle if procedure signatures or buffer sizing assumptions differ.
- **Study notes:** Review how auth and timeout handling combine with these XDR routines in broadcast calls.

## FILE: `sources/base-system/glibc/include/rpc/rpc.h`
- **Purpose:** Internal top-level RPC wrapper adding thread-local runtime internals.
- **Important symbols/config:** `_create_xid`; `struct rpc_thread_variables` (per-thread state for client/server/auth caches and globals); TLS pointer `__libc_tsd_RPC_VARS`; cleanup hooks `__rpc_thread_*_cleanup`, `__rpc_thread_destroy`; `RPC_THREAD_VARIABLE(x)` macro; `__libc_rpc_gethostbyname`.
- **Dependencies:** SunRPC core types (`SVCXPRT`, `rpc_createerr`, etc.), poll/select structures, thread-local storage.
- **Integration role:** Defines glibc’s MT strategy for legacy SunRPC global state isolation.
- **Risks:** TLS lifecycle and cleanup ordering bugs can leak or corrupt per-thread RPC state; IPv4-only host lookup helper (`sockaddr_in`).
- **Study notes:** This is key for understanding thread safety; map each field to owning source file noted in comments.

## FILE: `sources/base-system/glibc/include/rpc/rpc_msg.h`
- **Purpose:** Internal RPC message/XDR wrapper.
- **Important symbols/config:** `_seterr_reply`; extern+hidden `xdr_accepted_reply`, `xdr_rejected_reply`; hidden `xdr_callhdr/callmsg/replymsg`.
- **Dependencies:** RPC message structs and XDR.
- **Integration role:** Core message encode/decode and error mapping for client/server dispatch.
- **Risks:** Reply parsing affects correctness and security; duplicate declaration style (extern then hidden proto) must remain aligned.
- **Study notes:** Inspect `_seterr_reply` mapping logic for protocol-to-API error translation behavior.

## FILE: `sources/base-system/glibc/include/rpc/svc.h`
- **Purpose:** Internal server-side RPC wrapper over `<sunrpc/rpc/svc.h>`.
- **Important symbols/config:** Transport register/unregister, service register/unregister, common server error replies; internal creators `svcfd_create`, `svcunixfd_create`; cache toggle `svcudp_enablecache`; event loop/dispatch (`svc_run`, `svc_getreq*`, `svc_getreq_poll`); hidden error backoff hooks `__svc_accept_failed`, `__svc_wait_on_error`.
- **Dependencies:** `SVCXPRT`, transport backends (UDP/TCP/UNIX), poll/select machinery.
- **Integration role:** Main service runtime API + internal control points for request handling.
- **Risks:** Event-loop and transport error handling can cause stalls/spin; UDP cache behavior impacts memory/DoS surface.
- **Study notes:** Trace how `svc_getreq_common` and poll/select variants are selected in builds/runtime.

## FILE: `sources/base-system/glibc/include/rpc/svc_auth.h`
- **Purpose:** Internal server auth wrapper over `<sunrpc/rpc/svc_auth.h>`.
- **Important symbols/config:** `_svcauth_unix`, `_svcauth_short`, hidden `_authenticate`.
- **Dependencies:** `svc_req`, `rpc_msg`, auth status enums.
- **Integration role:** Authentication dispatch/validation path for incoming server requests.
- **Risks:** Auth downgrade/short-hand auth handling must be carefully validated.
- **Study notes:** `_authenticate` is likely central switch; correlate with DES and UNIX auth modules.

## FILE: `sources/base-system/glibc/include/rpc/types.h`
- **Purpose:** Thin passthrough include of `<sunrpc/rpc/types.h>`.
- **Important symbols/config:** No extra symbols; no `_ISOMAC` block.
- **Dependencies:** Entirely delegated to upstream SunRPC types header.
- **Integration role:** Compatibility include shim within glibc include tree.
- **Risks:** Minimal here; behavior controlled by included header.
- **Study notes:** Use as anchor include for base RPC scalar/type defs.

## FILE: `sources/base-system/glibc/include/rpc/xdr.h`
- **Purpose:** Internal XDR wrapper exposing hidden prototypes for broad XDR primitive/compound helpers.
- **Important symbols/config:** Large `libc_hidden_proto` set for scalar types, arrays/strings/pointers/unions, stream backends (`xdrstdio_create`, `xdrmem_create`, `xdrrec_create`), record ops, 16/32/64-bit and quad/hyper variants.
- **Dependencies:** XDR core from `<sunrpc/rpc/xdr.h>`, stdio/memory/record transports.
- **Integration role:** Serialization backbone used by nearly all RPC/auth/key/portmap codepaths.
- **Risks:** Type-width portability and signed/unsigned variant correctness are critical for cross-platform wire compatibility.
- **Study notes:** Prioritize call graph from higher-level RPC message/auth code into these primitives; verify legacy `long`/`quad` handling on modern ABIs.

