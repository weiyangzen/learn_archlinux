# Research: sources/base-system/glibc/sunrpc/tst-udp-nonblocking.c

Source group: `group-002611-341c2dc4175a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sunrpc/svc_auth.c`
- **Purpose:** Central server-side auth dispatcher for SunRPC requests.
- **Important symbols/configuration:** `svcauthsw[]` maps `AUTH_NULL/UNIX/SHORT/DES` to handlers; `_authenticate`; `AUTH_MAX=3`.
- **Dependencies:** `rpc/rpc.h`, `rpc/svc.h`, `rpc/svc_auth.h`; external handlers `_svcauth_unix/_short/_des`.
- **Integration role:** Called in request path to set `rqst->rq_cred`, initialize `xp_verf`, and invoke flavor-specific auth.
- **Risks:** Hardcoded auth table size; unsupported/new auth flavors are rejected with `AUTH_REJECTEDCRED`.
- **Study notes:** Ownership boundaries are explicit: raw cred/verf remain caller-owned, cooked creds are owned by auth subsystem.

## FILE: `sources/base-system/glibc/sunrpc/svc_authux.c`
- **Purpose:** Implements server auth for `AUTH_UNIX`; `AUTH_SHORT` is intentionally disabled.
- **Important symbols/configuration:** `_svcauth_unix`, `_svcauth_short`; `MAX_MACHINE_NAME`, `NGRPS`; inline decode via `XDR_INLINE`.
- **Dependencies:** XDR auth-unix helpers (`xdr_authunix_parms`), RPC request/verifier fields.
- **Integration role:** Parses wire creds into `rqst->rq_clntcred`; copies/verifies call verifier into `xp_verf`.
- **Risks:** Manual pointer arithmetic/length checks are fragile; `AUTH_SHORT` always rejected (legacy behavior mismatch vs historical shorthand cache).
- **Study notes:** Dual decode path (fast inline vs generic XDR) is performance-oriented but raises parsing complexity.

## FILE: `sources/base-system/glibc/sunrpc/svc_raw.c`
- **Purpose:** In-process “raw” transport for RPC benchmarking/testing without kernel networking.
- **Important symbols/configuration:** `struct svcraw_private_s`, `svcraw_create`, `server_ops`.
- **Dependencies:** `xdrmem_create`, `xdr_callmsg`, `xdr_replymsg`, XDR op switching.
- **Integration role:** Provides `SVCXPRT` backend used by svc layer with in-memory packet buffer.
- **Risks:** Toy transport (single buffer/state); unsuitable for real concurrency or isolation.
- **Study notes:** Uses `RPC_THREAD_VARIABLE` storage, reducing cross-thread interference.

## FILE: `sources/base-system/glibc/sunrpc/svc_run.c`
- **Purpose:** Default RPC server event loop (`poll`-driven).
- **Important symbols/configuration:** `svc_run`, `svc_exit`, globals `svc_pollfd`, `svc_max_pollfd`.
- **Dependencies:** `__poll`, `svc_getreq_poll`, `realloc`, errno handling.
- **Integration role:** Core dispatcher loop for registered transports/services.
- **Risks:** Global mutable state, no internal threading; process-level lifecycle assumptions.
- **Study notes:** Copies `svc_pollfd` into local buffer each loop to tolerate dynamic changes.

## FILE: `sources/base-system/glibc/sunrpc/svc_simple.c`
- **Purpose:** Simplified API (`registerrpc`) for quick UDP RPC service registration.
- **Important symbols/configuration:** `__registerrpc`, linked list `proglst`, static `universal` dispatcher.
- **Dependencies:** `svcudp_create`, `svc_register`, `pmap_unset`, `svc_getargs/svc_sendreply`.
- **Integration role:** Thin convenience layer on top of full svc APIs.
- **Risks:** Uses process exit on several error paths; fixed UDP path; thread-local globals but simplistic control flow.
- **Study notes:** `NULLPROC` reserved as echo/health convention.

## FILE: `sources/base-system/glibc/sunrpc/svc_tcp.c`
- **Purpose:** TCP server transport: listener (“rendezvous”) + per-connection record stream.
- **Important symbols/configuration:** `svctcp_create`, `svcfd_create`, `makefd_xprt`, `svctcp_*`, `rendezvous_request`; 35s poll timeout in `readtcp`.
- **Dependencies:** socket syscalls, `xdrrec_*`, svc registration (`xprt_register`), poll/read/write wrappers.
- **Integration role:** Main stream transport backend for RPC over TCP.
- **Risks:** Blocking model and fixed timeout; transport lifecycle complexity; memory ownership split between rendezvous/connection structs.
- **Study notes:** Listener `xp_ops` intentionally aborts unsupported ops, enforcing control-path correctness.

## FILE: `sources/base-system/glibc/sunrpc/svc_udp.c`
- **Purpose:** UDP server transport with optional reply cache for retransmit dedup (“at-most-once”-like behavior).
- **Important symbols/configuration:** `svcudp_bufcreate/create`, `svcudp_enablecache`, `cache_get/cache_set`, `SPARSENESS=4`.
- **Dependencies:** datagram socket I/O, XDR memory stream, optional `IP_PKTINFO` ancillary data path.
- **Integration role:** Stateless transport used widely by classic RPC services.
- **Risks:** Cache is best-effort, not strong exactly-once; collision/FIFO eviction behavior; IP_PKTINFO path is platform-conditional and intricate.
- **Study notes:** `xp_pad` is reused as control-message scratch storage when IP_PKTINFO is enabled.

## FILE: `sources/base-system/glibc/sunrpc/svc_unix.c`
- **Purpose:** AF_UNIX stream transport equivalent of `svc_tcp.c`, plus optional credentials passing.
- **Important symbols/configuration:** `svcunix_create/svcunixfd_create`, `__sockaddr_un_set` length validation, `SCM_CREDENTIALS` path.
- **Dependencies:** UNIX sockets, `xdrrec_*`, `__msgread/__msgwrite` with control messages.
- **Integration role:** Local IPC RPC transport for loopback-like use cases.
- **Risks:** Global credential buffer (`cm`) noted non-thread-safe; SO_PASSCRED/SCM_CREDENTIALS portability limits.
- **Study notes:** Recent hardening is visible via explicit long-path rejection path support (`EINVAL` tested elsewhere).

## FILE: `sources/base-system/glibc/sunrpc/svcauth_des.c`
- **Purpose:** Server-side `AUTH_DES` authentication, replay protection, nickname cache, unix-cred mapping.
- **Important symbols/configuration:** `_svcauth_des`, `AUTHDES_CACHESZ=64`, LRU arrays, `svcauthdes_stats`, `authdes_getucred`.
- **Dependencies:** DES crypto (`cbc_crypt/ecb_crypt`), key services (`getpublickey`, `key_decryptsession_pk`, `netname2user`), time checks.
- **Integration role:** Legacy secure auth flavor handler plugged via `svc_auth.c`.
- **Risks:** DES-era security model is obsolete; cache/thread-variable interactions; timestamp/window logic is correctness-critical.
- **Study notes:** Handles both full-name and nickname credentials; converts nickname back to full credential on success.

## FILE: `sources/base-system/glibc/sunrpc/thrsvc.c`
- **Purpose:** Concurrency regression test for RPC calls from main and child thread.
- **Important symbols/configuration:** `dispatch`, `test_one_call`, `thread_wrapper`, `PROCQUIT`.
- **Dependencies:** `svcudp_create`, `svc_run`, `clntudp_create`, pthread APIs, fork.
- **Integration role:** Verifies client/server behavior under basic threaded call usage.
- **Risks:** Uses `exit(0)` from server dispatch; test-only robustness.
- **Study notes:** Same client handle is used across threads to probe thread behavior.

## FILE: `sources/base-system/glibc/sunrpc/tst-bug22542.c`
- **Purpose:** Regression test for overlong UNIX-hostname handling in `clnt_create` (bug 22542).
- **Important symbols/configuration:** crafts name `2 * sizeof(sockaddr_un.sun_path)`.
- **Dependencies:** `clnt_create`, errno checks via test framework.
- **Integration role:** Guards against buffer overflow and validates `EINVAL`.
- **Risks:** None beyond platform-specific AF_UNIX path semantics.
- **Study notes:** Minimal negative test with explicit error-contract assertion.

## FILE: `sources/base-system/glibc/sunrpc/tst-bug28768.c`
- **Purpose:** Regression test for long path rejection in `svcunix_create` (bug 28768).
- **Important symbols/configuration:** 109-byte pathname, expects NULL + `errno=EINVAL`.
- **Dependencies:** `compat_symbol_reference` for `svcunix_create@GLIBC_2_1`, support/check.
- **Integration role:** Confirms path-length hardening in AF_UNIX service creation.
- **Risks:** ABI-compat symbol availability matters in build/link mode.
- **Study notes:** Specifically documents no default symbol in `libc.so` for this API.

## FILE: `sources/base-system/glibc/sunrpc/tst-getmyaddr.c`
- **Purpose:** Simple sanity test for `get_myaddress`.
- **Important symbols/configuration:** compares returned sockaddr with zeroed struct.
- **Dependencies:** RPC client API, inet formatting.
- **Integration role:** Checks address discovery isn’t all-zero.
- **Risks:** Environment/network setup can affect printed output but logic is basic.
- **Study notes:** Legacy test skeleton style (`TEST_FUNCTION`).

## FILE: `sources/base-system/glibc/sunrpc/tst-svc_register.c`
- **Purpose:** Validates rpcbind interactions for `svc_register/svc_unregister` (bug 5010), including thread cleanup behavior.
- **Important symbols/configuration:** local rpcbind stub with `PMAPPROC_SET/UNSET`, matrix over thread/rpcbind/unregister options.
- **Dependencies:** namespace/root helpers, fork/thread helpers, compat symbols (`xdr_pmap`, `svc_unregister`).
- **Integration role:** High-value integration test for service lifecycle side effects on rpcbind.
- **Risks:** Requires privileged/net-namespace test environment and port 111 availability.
- **Study notes:** Captures known behavior gap: normal process exit may skip rpcbind unset.

## FILE: `sources/base-system/glibc/sunrpc/tst-udp-error.c`
- **Purpose:** Regression for UDP client use-after-free class issue (bug 21115).
- **Important symbols/configuration:** calls closed/unused port, expects `RPC_CANTRECV`.
- **Dependencies:** network namespace helpers, UDP client APIs.
- **Integration role:** Exercises client error path stability.
- **Risks:** Timing/network stack differences can affect reproducibility if environment is not isolated.
- **Study notes:** Intent is memory safety, not protocol semantics.

## FILE: `sources/base-system/glibc/sunrpc/tst-udp-garbage.c`
- **Purpose:** Ensures garbage UDP packets do not break timeout/response logic.
- **Important symbols/configuration:** background garbage sender thread loops sending 1-byte junk.
- **Dependencies:** sockets, pthread helpers, `clntudp_create/clnt_call`.
- **Integration role:** Stress test for client packet filtering and timeout handling.
- **Risks:** Infinite sender loop intentionally relies on socket closure/error to break inner loop.
- **Study notes:** Uses short periodic sends (`50ms`) to simulate noisy network.

## FILE: `sources/base-system/glibc/sunrpc/tst-udp-nonblocking.c`
- **Purpose:** Verifies non-blocking UDP client usage pattern (mirrors ypbind behavior).
- **Important symbols/configuration:** manipulates internal `cu_data` and XIDs; multiple servers with varied response delays.
- **Dependencies:** UDP svc/client APIs, fork, nonblocking sockets, test timing checks.
- **Integration role:** Covers advanced client behavior not exposed via clean public abstraction.
- **Risks:** Relies on private client struct layout (`cl_private` cast), brittle to implementation changes.
- **Study notes:** Asserts preferred fastest response server is selected via XID matching.

## FILE: `sources/base-system/glibc/sunrpc/tst-udp-timeout.c`
- **Purpose:** Comprehensive UDP timeout/retry behavior test, including garbage traffic and overall timeout precedence.
- **Important symbols/configuration:** custom query fields (`timeout_ms`, `wait_for_seq`, `garbage_packets`), multiple timeout assertions.
- **Dependencies:** UDP RPC APIs, forked server, timing via monotonic clock.
- **Integration role:** Regression harness for timeout math and retry scheduling.
- **Risks:** Time-based tests can be flaky under extreme scheduling pressure; mitigated with slack bounds.
- **Study notes:** Includes explicit flush/reset RPC to drain pending queued requests.

## FILE: `sources/base-system/glibc/sunrpc/tst-xdrmem.c`
- **Purpose:** Broad encode/decode round-trip test for many scalar XDR types and wrapstring.
- **Important symbols/configuration:** macro-generated test matrix across signed/unsigned widths, hyper/longlong, bool/enum/string.
- **Dependencies:** `xdrmem_create`, many `xdr_*` primitives.
- **Integration role:** Baseline correctness test for generic XDR primitives.
- **Risks:** Mostly deterministic; failures indicate serialization ABI regressions.
- **Study notes:** Verifies both value fidelity and allocated string cleanup behavior.

## FILE: `sources/base-system/glibc/sunrpc/tst-xdrmem2.c`
- **Purpose:** Tests `xdr_setpos/xdr_getpos` behavior in `xdrmem` streams around rewrites.
- **Important symbols/configuration:** maps memory at controlled address-space midpoint, rewrites encoded field.
- **Dependencies:** `mmap`, page-size probing, XDR memory backend.
- **Integration role:** Validates stream-position semantics for memory XDR.
- **Risks:** Address mapping assumptions may fail on hardened/fragmented environments (test tolerates by early success-like return).
- **Study notes:** Confirms overwrite-at-position works for both encode and decode phases.

## FILE: `sources/base-system/glibc/sunrpc/xcrypt.c`
- **Purpose:** Password-to-DES key derivation and hex-string DES encrypt/decrypt helpers.
- **Important symbols/configuration:** `passwd2des_internal`, `xencrypt`, `xdecrypt`, `hex2bin/bin2hex`.
- **Dependencies:** DES crypto API (`cbc_crypt`, `des_setparity`), malloc/free.
- **Integration role:** Utility layer used by legacy AUTH_DES/key material workflows.
- **Risks:** No validation of hex input characters; DES legacy cryptography.
- **Study notes:** Assumes secret length is multiple of 16 hex chars (64-bit block chunks).

## FILE: `sources/base-system/glibc/sunrpc/xdr.c`
- **Purpose:** Core generic XDR primitive implementations (ints, enums, bytes, strings, unions, free helper).
- **Important symbols/configuration:** `xdr_free`, scalar `xdr_*` routines, `xdr_bytes`, `xdr_string`, `xdr_union`.
- **Dependencies:** XDR ops macros (`XDR_GET/PUT*`), memory alloc/free helpers, limits/size checks.
- **Integration role:** Foundation serialization layer used by all RPC client/server paths.
- **Risks:** ABI-sensitive type-width conversions; overflow and maxsize checks are critical.
- **Study notes:** Contains multiple compatibility branches for platform integer size relationships.

## FILE: `sources/base-system/glibc/sunrpc/xdr_array.c`
- **Purpose:** XDR for variable arrays (`xdr_array`) and fixed arrays (`xdr_vector`).
- **Important symbols/configuration:** overflow guard `c > UINT_MAX / elsize`; allocation on decode; free on `XDR_FREE`.
- **Dependencies:** `xdr_u_int`, per-element `elproc`.
- **Integration role:** Common container serializer for RPC structs.
- **Risks:** Caller-provided `elsize/maxsize` correctness is essential.
- **Study notes:** `XDR_FREE` path intentionally tolerates size arithmetic overflow comments because free size arg is advisory in this impl.

## FILE: `sources/base-system/glibc/sunrpc/xdr_float.c`
- **Purpose:** XDR encode/decode for `float` and `double`, with historical VAX compatibility branches.
- **Important symbols/configuration:** `LSW` based on float word order; `vax` conditional conversion structs.
- **Dependencies:** endian macros, XDR long/int32 put/get ops.
- **Integration role:** Floating-point primitive support for XDR protocol.
- **Risks:** Architecture assumptions; complex legacy paths.
- **Study notes:** Non-VAX path mostly treats values as raw 32/64-bit words in network order.

## FILE: `sources/base-system/glibc/sunrpc/xdr_intXX_t.c`
- **Purpose:** Fixed-width integer XDR (`int8/16/32/64_t`, unsigned variants, quad aliases).
- **Important symbols/configuration:** split/join 64-bit values into two 32-bit words.
- **Dependencies:** `XDR_GETINT32/XDR_PUTINT32`, stdint types.
- **Integration role:** Modern-width serialization APIs complementing legacy `xdr_long/int`.
- **Risks:** Casting discipline needed to avoid sign-extension bugs (handled explicitly).
- **Study notes:** Exposes symbol-versioned aliases (`xdr_quad_t`, `xdr_u_quad_t`).

## FILE: `sources/base-system/glibc/sunrpc/xdr_mem.c`
- **Purpose:** XDR backend over caller-provided memory buffer.
- **Important symbols/configuration:** `xdrmem_create`, ops table (`get/put long/int32`, bytes, pos, inline).
- **Dependencies:** byte-order conversions, pointer arithmetic, `x_handy` remaining-bytes tracking.
- **Integration role:** Used by auth parsing, UDP/server buffers, tests.
- **Risks:** Bounds correctness depends on `x_handy` updates; unaligned casts may be sensitive on strict architectures.
- **Study notes:** `xdrmem_setpos` performs careful range/overflow checks.

## FILE: `sources/base-system/glibc/sunrpc/xdr_rec.c`
- **Purpose:** Record-marked XDR streams on byte-stream transports (TCP/UNIX), handling fragment headers and buffering.
- **Important symbols/configuration:** `RECSTREAM`, `LAST_FRAG`, `xdrrec_create/skiprecord/eof/endofrecord`.
- **Dependencies:** caller-provided `readit/writeit` callbacks; network order fragment headers.
- **Integration role:** Serialization engine underneath `svc_tcp`/`svc_unix` stream transports.
- **Risks:** Complex state machine (fragment boundaries, partial buffers); malformed fragments can desync parsing.
- **Study notes:** Includes sanity check rejecting zero-length nonterminal fragment headers.

## FILE: `sources/base-system/glibc/sunrpc/xdr_ref.c`
- **Purpose:** Pointer/reference serializers for recursive/non-recursive structures.
- **Important symbols/configuration:** `xdr_reference`, `xdr_pointer`.
- **Dependencies:** `xdr_bool`, allocator/free and caller-supplied object XDR proc.
- **Integration role:** Enables optional/recursive fields in RPC-generated data types.
- **Risks:** Requires consistent object size/proc pairing; misuse can leak or corrupt.
- **Study notes:** `xdr_pointer` serializes presence as discriminant bool before body.

## FILE: `sources/base-system/glibc/sunrpc/xdr_sizeof.c`
- **Purpose:** Computes encoded XDR size without producing output.
- **Important symbols/configuration:** fake `XDR` ops that just count bytes (`x_putlong/x_putbytes/x_putint32`), `xdr_sizeof`.
- **Dependencies:** dynamic buffer for inline requests, generic XDR proc callback.
- **Integration role:** Utility for sizing buffers/messages before encode.
- **Risks:** Approximation depends on target XDR proc behavior (esp. `x_inline` usage).
- **Study notes:** Returns `0` on serialization failure.

## FILE: `sources/base-system/glibc/sunrpc/xdr_stdio.c`
- **Purpose:** XDR backend over `FILE*` stdio streams.
- **Important symbols/configuration:** `xdrstdio_create`; ops for get/put long/int32, bytes, pos/setpos; no inline support.
- **Dependencies:** stdio read/write/seek wrappers (`_IO_*`), byte order conversions.
- **Integration role:** Alternate transport/storage backend for file-based XDR workflows.
- **Risks:** `xdrstdio_inline` always `NULL` (performance limitation); stdio error/flush behavior impacts correctness.
- **Study notes:** `xdrstdio_destroy` flushes but intentionally does not close file handle.

