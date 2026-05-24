# Research: sources/base-system/glibc/sunrpc/rpc_gethostbyname.c

Source group: `group-002610-b47f9846245e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sunrpc/Makefile`
- **Purpose:** Build rules for glibc’s legacy SunRPC subsystem.
- **Key symbols/config:** Gated by `have-GLIBC_2.31`; shared-build path defines `need-export-routines`, `routines`, `shared-only-routines`, compatibility objects (`compat-*`), and test targets.
- **Dependencies:** `../Makeconfig`, `../Rules`, thread library toggles, shared build toggles.
- **Integration role:** Controls which RPC objects are linked into `libc.so` for ABI compatibility and builds `librpc_compat_pic.a`.
- **Risks:** Conditional paths can silently change exported surface; symbol-export compatibility depends on `EXPORT_RPC_SYMBOLS` and compat object generation.
- **Study notes:** Important to map routine lists here against `Versions` to understand ABI promises.

## `sources/base-system/glibc/sunrpc/Versions`
- **Purpose:** Symbol version script for SunRPC symbols in `libc`.
- **Key symbols/config:** Version blocks from `GLIBC_2.0` through `GLIBC_2.3.4`, plus `GLIBC_PRIVATE`.
- **Dependencies:** Linker versioning and `shlib-compat` annotations in C files.
- **Integration role:** Defines public ABI, including old RPC auth/client/server/XDR APIs and private hooks (`__libc_clntudp_bufcreate`, `__libc_rpc_getport`).
- **Risks:** Any mismatch between code annotations and this script can break runtime symbol resolution.
- **Study notes:** Use as ground truth for what is contractual vs internal.

## `sources/base-system/glibc/sunrpc/auth_des.c`
- **Purpose:** Client-side `AUTH_DES` implementation (credential creation, marshal/validate/refresh/destroy).
- **Key symbols/config:** `authdes_create`, `authdes_pk_create`, `authdes_ops`, `ad_private`, `synchronize`.
- **Dependencies:** DES helpers (`cbc_crypt`, `ecb_crypt`), keyserv calls (`key_encryptsession_pk`, `key_gendes`), netname/publickey APIs, XDR authdes routines.
- **Integration role:** Provides secure-RPC auth flavor used by RPC clients when DES auth is selected.
- **Risks:** Legacy DES cryptography; explicit Y2038 comment (`tv_sec` in 32-bit XDR path); clock sync fragility; memory/key material lifetime concerns.
- **Study notes:** Track refresh path carefully: full-name credential bootstraps nickname mode after server verifier validation.

## `sources/base-system/glibc/sunrpc/auth_none.c`
- **Purpose:** Null authentication implementation (`AUTH_NONE`).
- **Key symbols/config:** Singleton `authnone_private`, one-time init (`__libc_once`), pre-marshaled auth blob.
- **Dependencies:** XDR (`xdr_opaque_auth`, `xdrmem_create`), libc once/lock helpers.
- **Integration role:** Default auth for many RPC client constructors (`clnttcp_create`, `clntudp_create`, etc.).
- **Risks:** Global singleton state; assumes returned `AUTH*` maps to first field layout.
- **Study notes:** Fast path intentionally avoids repeated marshaling by caching encoded cred+verf bytes.

## `sources/base-system/glibc/sunrpc/auth_unix.c`
- **Purpose:** `AUTH_UNIX` credential handling (uid/gid/group list style auth).
- **Key symbols/config:** `authunix_create`, `authunix_create_default`, `authunix_validate`, `authunix_refresh`, `marshal_new_auth`.
- **Dependencies:** Host/user syscalls, group enumeration (`getgroups`), XDR authunix parameters, `_null_auth`.
- **Integration role:** Common auth flavor for RPC, including keyserv client auth.
- **Risks:** Weak security model (cleartext credentials); truncates groups to `NGRPS`; several hard-fail `abort()` calls on unexpected failures.
- **Study notes:** Handles `AUTH_SHORT` server shorthand cred optimization and fallbacks to original cred.

## `sources/base-system/glibc/sunrpc/authdes_prot.c`
- **Purpose:** XDR serializers for DES auth credential/verifier structs.
- **Key symbols/config:** `xdr_authdes_cred`, `xdr_authdes_verf`, `ADN_FULLNAME` vs `ADN_NICKNAME`.
- **Dependencies:** `rpc/auth_des.h`, base XDR primitives.
- **Integration role:** Wire-format layer used by `auth_des.c`.
- **Risks:** Strict enum branching; malformed flavor values fail decode.
- **Study notes:** Fullname mode serializes name, encrypted key, and window; nickname mode sends compact token.

## `sources/base-system/glibc/sunrpc/authuxprot.c`
- **Purpose:** XDR serializer for `authunix_parms`.
- **Key symbols/config:** `xdr_authunix_parms`; size-dependent serialization for `uid_t`/`gid_t`; group array bounded by `NGRPS`.
- **Dependencies:** XDR primitives, `rpc/auth_unix.h`.
- **Integration role:** Shared encode/decode for AUTH_UNIX credentials and refresh.
- **Risks:** Assumes uid/gid fit supported XDR integer types; hard ceiling at `NGRPS`.
- **Study notes:** This file explains why caller side truncates supplementary groups.

## `sources/base-system/glibc/sunrpc/clnt_gen.c`
- **Purpose:** Generic `clnt_create` entry point selecting transport by protocol string.
- **Key symbols/config:** Supports `"unix"`, UDP, TCP; sets `rpc_createerr` on failures.
- **Dependencies:** Host resolution helper `__libc_rpc_gethostbyname`, `getprotobyname_r`, specific client creators.
- **Integration role:** User-facing convenience constructor for RPC clients.
- **Risks:** IPv4-only hostname path; protocol lookup buffer growth via alloca loop; limited protocol support.
- **Study notes:** Timeouts are intentionally not forced post-create (commented-out code).

## `sources/base-system/glibc/sunrpc/clnt_perr.c`
- **Purpose:** Client error formatting/printing utilities.
- **Key symbols/config:** `clnt_sperror`, `clnt_perror`, `clnt_sperrno`, `clnt_spcreateerror`, auth status mapping tables.
- **Dependencies:** `get_rpc_createerr`, localized strings (`libintl`), thread-variable buffer macro.
- **Integration role:** Human-readable diagnostics for RPC failures.
- **Risks:** Allocating/freeing thread buffer each call; output includes errno text that depends on current locale/runtime.
- **Study notes:** `__rpc_freemem` releases per-thread error buffer.

## `sources/base-system/glibc/sunrpc/clnt_raw.c`
- **Purpose:** In-process memory-backed RPC client for testing/timing.
- **Key symbols/config:** `clntraw_create`, `clntraw_call`, thread variable `clntraw_private`.
- **Dependencies:** `svc_getreq` loopback dispatch, XDR call/reply functions, `authnone_create`.
- **Integration role:** Simulates network RPC without kernel/network stack.
- **Risks:** Not general-purpose transport; shared static thread state; minimal error reporting in `geterr/control/destroy`.
- **Study notes:** Invokes server-side processing directly (`svc_getreq(1)`), so behavior differs from real transport timing/error modes.

## `sources/base-system/glibc/sunrpc/clnt_simp.c`
- **Purpose:** `callrpc` convenience API with cached UDP client.
- **Key symbols/config:** Thread-local cache (`callrpc_private`), host/prog/vers reuse logic, cleanup hook.
- **Dependencies:** `clntudp_create`, host resolver helper, `clnt_call`.
- **Integration role:** Legacy one-shot API wrapper, avoiding full manual client setup.
- **Risks:** Fixed host buffer (255 chars copied); UDP-only; returns integer status codes with implicit global state side effects.
- **Study notes:** On any call failure, cache invalidates and client will be rebuilt next call.

## `sources/base-system/glibc/sunrpc/clnt_tcp.c`
- **Purpose:** Stateful TCP RPC client transport.
- **Key symbols/config:** `clnttcp_create`, `clnttcp_call`, `ct_data`, `clnttcp_control` options (`CLSET_TIMEOUT`, `CLSET_XID`, etc.).
- **Dependencies:** Portmapper (`pmap_getport`) when port unset, `xdrrec` stream framing, poll/read/write helpers.
- **Integration role:** Main reliable transport for RPC request/response with optional batching.
- **Risks:** Legacy semantics and direct buffer field offsets; timeout/poll behavior sensitive to caller settings.
- **Study notes:** Uses credential refresh retry loop and per-client stored last error (`ct_error`).

## `sources/base-system/glibc/sunrpc/clnt_udp.c`
- **Purpose:** UDP RPC client transport with retry/timeouts.
- **Key symbols/config:** `__libc_clntudp_bufcreate`, `clntudp_call`, `cu_data` (ABI-sensitive), deadline-based timeout logic.
- **Dependencies:** Portmapper lookup, poll/recvfrom/sendto, optional `IP_RECVERR`, network-interface status checks.
- **Integration role:** Core datagram transport, including internal private entrypoint (`GLIBC_PRIVATE` symbol).
- **Risks:** ABI coupling (`cu_data` copied externally by `ypbind`); IPv4-only; complex retry/deadline logic prone to subtle timeout behavior differences.
- **Study notes:** Supports receive-only mode (`xargs == NULL`) and separates per-retry timeout vs total timeout.

## `sources/base-system/glibc/sunrpc/clnt_unix.c`
- **Purpose:** AF_UNIX stream RPC client transport.
- **Key symbols/config:** `clntunix_create`, `clntunix_call`, `__msgread`/`__msgwrite` with SCM credentials.
- **Dependencies:** UNIX sockets, `xdrrec`, authnone defaults, poll loop.
- **Integration role:** Local-host RPC transport used by keyserv socket path.
- **Risks:** Credential ancillary-message behavior varies by kernel features (`SCM_CREDENTIALS`, `SO_PASSCRED`); ENOSYS fallback when unsupported.
- **Study notes:** Mostly TCP transport logic adapted for UNIX domain sockets.

## `sources/base-system/glibc/sunrpc/create_xid.c`
- **Purpose:** Generate RPC transaction IDs.
- **Key symbols/config:** `_create_xid`, global `drand48` state, lock `createxid_lock`, per-process reseed on PID change.
- **Dependencies:** time, pid, libc locks, `lrand48_r`.
- **Integration role:** Shared xid source for multiple client transports.
- **Risks:** Non-cryptographic randomness; global lock contention under high concurrency.
- **Study notes:** Explicit comment notes legacy non-threadsafe RPC code, while this path itself is lock-protected.

## `sources/base-system/glibc/sunrpc/des_crypt.c`
- **Purpose:** DES API wrappers (`cbc_crypt`, `ecb_crypt`) over internal `_des_crypt`.
- **Key symbols/config:** `common_crypt`, `DES_MAXDATA` size checks, mode flags (`DES_ENCRYPT`, `DES_HW/SW`).
- **Dependencies:** internal `des.h`, `_des_crypt` implementation.
- **Integration role:** Cryptographic primitive layer used by AUTH_DES/key flows.
- **Risks:** Legacy DES only; confusing return semantics (`DESERR_NOHWDEVICE` even after software success when HW requested).
- **Study notes:** Still built for internal use despite deprecation concerns.

## `sources/base-system/glibc/sunrpc/des_impl.c`
- **Purpose:** Full software DES block cipher implementation.
- **Key symbols/config:** static permutation/S-box tables, key schedule (`des_set_key`), core rounds (`des_encrypt`), `_des_crypt`.
- **Dependencies:** `des.h`, fixed-width integer ops.
- **Integration role:** Backend for `des_crypt.c`.
- **Risks:** Obsolete cipher, side-channel-unhardened table-based design, complex bit-twiddling maintenance burden.
- **Study notes:** Clears some temporary key material buffers at end, but broader key lifecycle remains legacy.

## `sources/base-system/glibc/sunrpc/des_soft.c`
- **Purpose:** DES key parity helper.
- **Key symbols/config:** `des_setparity`, static parity table `partab`.
- **Dependencies:** `rpc/des_crypt.h`.
- **Integration role:** Utility for DES key normalization in secure-RPC ecosystem.
- **Risks:** DES-specific legacy cryptography.
- **Study notes:** Very small utility; parity is odd parity in low bit per byte.

## `sources/base-system/glibc/sunrpc/get_myaddr.c`
- **Purpose:** Obtain local IPv4 address for RPC/portmap operations.
- **Key symbols/config:** `get_myaddress`, loopback fallback logic, sets `sin_port = PMAPPORT`.
- **Dependencies:** `getifaddrs`, interface flags, AF_INET.
- **Integration role:** Used by older portmapper client/server registration paths.
- **Risks:** Calls `exit(1)` on `getifaddrs` failure (library-hostile behavior); no explicit error return if no usable interface.
- **Study notes:** Prefers non-loopback when available.

## `sources/base-system/glibc/sunrpc/getrpcport.c`
- **Purpose:** Public wrapper to resolve RPC service port on remote host.
- **Key symbols/config:** `getrpcport` -> `__libc_rpc_gethostbyname` + `pmap_getport`.
- **Dependencies:** hostname resolution helper, portmapper client.
- **Integration role:** Legacy API compatibility.
- **Risks:** IPv4-only behavior, dependency on remote portmapper availability.
- **Study notes:** Returns `0` for failure/no mapping, matching historical semantics.

## `sources/base-system/glibc/sunrpc/key_call.c`
- **Purpose:** Client-side keyserv RPC API (`key_setsecret`, `key_encryptsession*`, `key_gendes`, etc.).
- **Key symbols/config:** `key_call`, `getkeyserv_handle`, cached per-thread handle, local hook pointers (`__key_*_LOCAL`), fallback `keyenvoy` path when no `SO_PASSCRED`.
- **Dependencies:** RPC client transports (notably AF_UNIX via `clnt_create`), AUTH_UNIX, key protocol XDR, locks.
- **Integration role:** Central bridge from libc secure-RPC calls to keyserver daemon.
- **Risks:** Complex privilege/credential flow; legacy fallback that execs external helper; long-lived cached client/auth objects; secret key material handling sensitivity.
- **Study notes:** Version selection is procedure-dependent (v1 vs v2 keyserv protocol).

## `sources/base-system/glibc/sunrpc/key_prot.c`
- **Purpose:** XDR serializers for keyserv protocol types.
- **Key symbols/config:** `xdr_keybuf`, `xdr_cryptkeyarg*`, `xdr_cryptkeyres`, `xdr_key_netst*`, `xdr_getcredres`.
- **Dependencies:** `rpc/key_prot.h`, base XDR routines.
- **Integration role:** Wire-format layer for keyserv RPC operations.
- **Risks:** Union decoding keyed by status; malformed status/value combinations can drop data paths.
- **Study notes:** Clean, mostly straightforward field-by-field encoding.

## `sources/base-system/glibc/sunrpc/netname.c`
- **Purpose:** Convert between user/host identifiers and Secure RPC netnames; NSS-backed reverse lookup.
- **Key symbols/config:** `user2netname`, `host2netname`, `getnetname`, `netname2user`, `netname2host`.
- **Dependencies:** hostname/domainname syscalls, NSS publickey backend (`__nss_publickey_lookup2`).
- **Integration role:** Identity naming layer used by AUTH_DES/key mechanisms.
- **Risks:** String handling is careful but legacy; `netname2host` mutates input string (`*p2 = '\0'`) if passed mutable memory expectations mismatch.
- **Study notes:** Uses `unix.<id>@<domain>` format and enforces `MAXNETNAMELEN`.

## `sources/base-system/glibc/sunrpc/openchild.c`
- **Purpose:** Internal helper to fork/exec a child with two pipes (`FILE*` in/out).
- **Key symbols/config:** `_openchild`, fd setup/dup/close loops using `_rpc_dtablesize`.
- **Dependencies:** fork/pipe/dup/exec, internal stdio symbols.
- **Integration role:** Used by keyserv fallback envoy path.
- **Risks:** Uses `execlp` search path; minimal child setup; error signaling only by return/pid and child exit status.
- **Study notes:** Explicitly marked non-public internal interface.

## `sources/base-system/glibc/sunrpc/pm_getmaps.c`
- **Purpose:** Fetch remote portmapper registration list (`pmap_getmaps`).
- **Key symbols/config:** Uses TCP call `PMAPPROC_DUMP`, minute timeout.
- **Dependencies:** `__get_socket`, `clnttcp_create`, `xdr_pmaplist`.
- **Integration role:** Diagnostic/introspection API for portmapper state.
- **Risks:** IPv4 + portmapper dependency; side-effectful error printing (`clnt_perror`).
- **Study notes:** Temporarily overrides `sin_port` to `PMAPPORT` and restores to `0`.

## `sources/base-system/glibc/sunrpc/pm_getport.c`
- **Purpose:** Portmapper lookup implementation (`pmap_getport` and private extended form).
- **Key symbols/config:** `__get_socket`, `__libc_rpc_getport(timeout_sec,tottimeout_sec)`.
- **Dependencies:** TCP/UDP client creators, pmap XDR call, `get_rpc_createerr`.
- **Integration role:** Fundamental service discovery path for clients with unset destination port.
- **Risks:** Relies on remote portmapper; timeout tuning impacts all callers; dual behavior for TCP vs UDP.
- **Study notes:** Sets `RPC_PMAPFAILURE` and `RPC_PROGNOTREGISTERED` in global create error.

## `sources/base-system/glibc/sunrpc/pmap_clnt.c`
- **Purpose:** Register/unregister program mappings with local portmapper.
- **Key symbols/config:** `pmap_set`, `pmap_unset`, internal loopback-first `__get_myaddress`.
- **Dependencies:** UDP client calls to PMAP program.
- **Integration role:** Used by server registration (`svc_register`/`svc_unregister`) when protocol provided.
- **Risks:** Error handling includes prints and implicit assumptions about local interfaces.
- **Study notes:** Uses short fixed timeout/retry constants.

## `sources/base-system/glibc/sunrpc/pmap_prot.c`
- **Purpose:** XDR serializer for `struct pmap`.
- **Key symbols/config:** `xdr_pmap`.
- **Dependencies:** basic XDR.
- **Integration role:** Shared by pmap client/server call encoding.
- **Risks:** Minimal; straight field serialization.
- **Study notes:** Single-purpose foundational codec.

## `sources/base-system/glibc/sunrpc/pmap_prot2.c`
- **Purpose:** XDR serializer for linked `pmaplist`.
- **Key symbols/config:** `xdr_pmaplist` iterative encode/decode/free logic.
- **Dependencies:** `xdr_bool`, `xdr_reference`, `xdr_pmap`.
- **Integration role:** Enables PMAPPROC_DUMP list transfer.
- **Risks:** Manual recursion-unwinding logic can be error-prone in free/decode edge cases.
- **Study notes:** Good example of XDR list encoding via “more elements” boolean.

## `sources/base-system/glibc/sunrpc/pmap_rmt.c`
- **Purpose:** Remote portmapper “callit” support and RPC broadcast helper.
- **Key symbols/config:** `pmap_rmtcall`, `xdr_rmtcall_args`, `xdr_rmtcallres`, `clnt_broadcast`.
- **Dependencies:** UDP sockets, poll loops, broadcast interface enumeration, authunix default.
- **Integration role:** Enables discovery + remote invocation in one round trip and legacy broadcast RPC patterns.
- **Risks:** Broadcast logic is IPv4/UDP-specific and complex; potential noisy network behavior; fixed buffer sizes.
- **Study notes:** `clnt_broadcast` retries with expanding timeout windows.

## `sources/base-system/glibc/sunrpc/publickey.c`
- **Purpose:** NSS-dispatched public/secret key lookup wrappers.
- **Key symbols/config:** `getpublickey`, `getsecretkey`.
- **Dependencies:** NSS publickey switch backend.
- **Integration role:** Feeds AUTH_DES and key exchange flows with key material.
- **Risks:** Backend-dependent behavior; secret key retrieval API is sensitive by nature.
- **Study notes:** Returns success as NSS status equality, not partial/error details.

## `sources/base-system/glibc/sunrpc/rpc_cmsg.c`
- **Purpose:** Encode/decode full RPC call message.
- **Key symbols/config:** `xdr_callmsg`; optimized inline paths for encode/decode; max auth length checks.
- **Dependencies:** XDR inline macros, auth serializers, memory allocators.
- **Integration role:** Core message framing used by transports and server recv path.
- **Risks:** Manual inline buffer math; allocation/free ownership for `oa_base` fields must stay consistent.
- **Study notes:** Has fallback generic XDR path when inline fast-path unavailable.

## `sources/base-system/glibc/sunrpc/rpc_common.c`
- **Purpose:** Defines exported global RPC data symbols.
- **Key symbols/config:** `_null_auth`, `svc_fdset`, `rpc_createerr`, `svc_pollfd`, `svc_max_pollfd`.
- **Dependencies:** compatibility symbol machinery.
- **Integration role:** Backward-compatible shared globals for old RPC APIs and thread wrappers.
- **Risks:** Global mutable state causes cross-call/thread coupling without thread-indirection helpers.
- **Study notes:** `_null_auth` placement is intentionally special for section behavior.

## `sources/base-system/glibc/sunrpc/rpc_dtable.c`
- **Purpose:** Cached wrapper around `getdtablesize`.
- **Key symbols/config:** `_rpc_dtablesize` static cached `size`.
- **Dependencies:** libc syscall wrapper.
- **Integration role:** Used by server/client internals for fd-table loops.
- **Risks:** Cache assumes fd-table size stable for process lifetime.
- **Study notes:** Micro-optimization for repeated descriptor scans.

## `sources/base-system/glibc/sunrpc/rpc_gethostbyname.c`
- **Purpose:** Internal IPv4-only host resolver for RPC.
- **Key symbols/config:** `__libc_rpc_gethostbyname` with dynamic scratch buffer growth.
- **Dependencies:** `gethostbyname2_r`, `scratch_buffer`, global `rpc_createerr`.
- **Integration role:** Shared resolution helper for client constructors and helpers.
- **Risks:** IPv4-only; legacy resolver API; error mapping to RPC status is coarse.
- **Study notes:** Handles `ERANGE` growth loop and validates returned address family/size.

## `sources/base-system/glibc/sunrpc/rpc_prot.c`
- **Purpose:** Core RPC protocol XDR and reply-to-error translation utilities.
- **Key symbols/config:** `xdr_opaque_auth`, `xdr_des_block`, `xdr_accepted_reply`, `xdr_rejected_reply`, `xdr_replymsg`, `xdr_callhdr`, `_seterr_reply`.
- **Dependencies:** RPC enums/structs, generic XDR union machinery.
- **Integration role:** Shared protocol layer used by all transports and server dispatch paths.
- **Risks:** Central correctness hotspot; enum mapping bugs propagate to all client error handling.
- **Study notes:** `_seterr_reply` is the key status bridge from wire reply to `rpc_err`.

## `sources/base-system/glibc/sunrpc/rpc_thread.c`
- **Purpose:** RPC thread-local state management and cleanup helpers.
- **Key symbols/config:** `__rpc_thread_variables`, `__rpc_thread_destroy`, per-thread wrappers (`__rpc_thread_svc_fdset`, etc.).
- **Dependencies:** TLS, libc once/locks, cleanup hooks from client/server/key modules.
- **Integration role:** Maintains backward compatibility with global vars while enabling thread-specific storage.
- **Risks:** Hybrid global/TLS behavior can be subtle; cleanup ordering matters for embedded pointers.
- **Study notes:** First-thread/single-thread path intentionally reuses global objects.

## `sources/base-system/glibc/sunrpc/rtime.c`
- **Purpose:** RFC 868 time protocol client for remote time fetch.
- **Key symbols/config:** `rtime`, UDP mode with timeout or TCP mode without, 1900→1970 offset conversion.
- **Dependencies:** sockets/poll/read/write, IPv4 timeserver port.
- **Integration role:** Used by AUTH_DES clock synchronization helper.
- **Risks:** Obsolete insecure time protocol; 32-bit wire time and offset assumptions; no authenticity guarantees.
- **Study notes:** Returns `struct rpc_timeval` and sets `errno` on timeout/error.

## `sources/base-system/glibc/sunrpc/svc.c`
- **Purpose:** Core server-side RPC framework (transport registry, service registry, request dispatch, standard error replies).
- **Key symbols/config:** `xprt_register/unregister`, `svc_register/unregister`, `svc_getreq*`, `svc_getreq_common`, `svc_sendreply`, `svcerr_*`.
- **Dependencies:** transport ops (`SVC_RECV`, `SVC_REPLY`, `SVC_STAT`), auth (`_authenticate`), portmapper registration.
- **Integration role:** Main server runtime loop and dispatch for SunRPC services.
- **Risks:** Global mutable service/transport tables; fdset/poll synchronization complexity; authentication and dispatch done in same hot path.
- **Study notes:** `svc_getreq_common` is the central control flow for decode→auth→program/version dispatch→reply.

