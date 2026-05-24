# Research: sources/virtualization-containers/libvirt/src/rpc/virnetlibsshsession.h

Source group: `group-029643-5f51c9bc5c06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/rpc/virnetlibsshsession.c`
- **Purpose:** Implements an SSH-backed transport session (libssh) with host-key verification, multi-method auth, command-channel setup, and nonblocking channel read/write.
- **Important symbols/config:** `virNetLibsshSessionState`, `virNetLibsshAuthMethods`, `virNetLibsshSession`; `TRACE_LIBSSH` and `LIBVIRT_LIBSSH_DEBUG`; hostkey modes (`NORMAL`, `AUTO_ADD`, `IGNORE`).
- **Dependencies:** `libssh`, libvirt object/locking (`virObjectLockable`), auth callbacks (`virConnectAuthPtr`, `virAuthAskCredential`), secure erase helpers.
- **Integration role:** Public API here is the SSH session backend used by RPC transport code: configure auth + host key + command, call `Connect`, then use `ChannelRead/Write`.
- **Risks:** Security depends on hostkey mode; `IGNORE` is unsafe. Error/EOF handling is stateful and easy to misuse by callers. Interactive auth paths fail hard without callbacks. Nonblocking read cache/state transitions are subtle and regression-prone.
- **Study notes:** Trace lifecycle in order: `SessionNew` -> auth setup -> `SetHostKeyVerification` -> `SetChannelCommand` -> `Connect` -> read/write loop -> dispose.

## `sources/virtualization-containers/libvirt/src/rpc/virnetlibsshsession.h`
- **Purpose:** Declares the opaque SSH session API and host-key verification enum.
- **Important symbols/config:** `virNetLibsshSession`, `virNetLibsshHostkeyVerify`, auth-adder functions, channel command setter, connect/read/write/cached-data functions.
- **Dependencies:** `internal.h`, `viruri.h`, auth and URI path plumbing.
- **Integration role:** Contract used by higher RPC/socket layers to treat libssh as a transport with explicit auth and host-key policy.
- **Risks:** API requires correct call ordering; header does not enforce mandatory config (checked only at runtime).

## `sources/virtualization-containers/libvirt/src/rpc/virnetmessage.c`
- **Purpose:** Core RPC message buffer management plus XDR encode/decode for length/header/payload and FD metadata.
- **Important symbols/config:** `virNetMessageNew/Clear/Free`, queue ops, `DecodeLength/DecodeHeader`, `EncodeHeader/Payload/PayloadRaw`, `Encode/DecodeNumFDs`, `VIR_NET_MESSAGE_*` size limits.
- **Dependencies:** XDR helpers (`xdr_*`), `virnetprotocol` types, secure memory erase, fd utilities (`dup`, CLOEXEC).
- **Integration role:** Shared message primitive for client/server send/receive paths and RPC program dispatch serialization.
- **Risks:** Manual `bufferOffset`/`bufferLength` arithmetic can break framing; incorrect length handling causes protocol desync. FD handling requires strict slot bounds and lifecycle discipline.
- **Study notes:** Focus on length semantics: wire length includes the 4-byte length field, internal payload limits do not.

## `sources/virtualization-containers/libvirt/src/rpc/virnetmessage.h`
- **Purpose:** Declares `virNetMessage` structure and serialization/FD utility APIs.
- **Important symbols/config:** `tracked`, `buffer*`, `header`, `nfds/fds/donefds`, `next`; callback type `virNetMessageFreeCallback`.
- **Dependencies:** `virnetprotocol.h` for header/error/XDR types.
- **Integration role:** Public in-RPC struct consumed by server/client/program layers for queueing and dispatch.
- **Risks:** Struct is mutable across layers; ownership of `msg` and FDs must be consistently respected.

## `sources/virtualization-containers/libvirt/src/rpc/virnetprotocol.x`
- **Purpose:** Defines wire ABI constants, message header schema, message type/status enums, remote error structure, stream-hole payload.
- **Important symbols/config:** `VIR_NET_MESSAGE_MAX`, `*_LEN_MAX`, `*_NUM_FDS_MAX`, `virNetMessageType`, `virNetMessageStatus`, `virNetMessageHeader`, `virNetMessageError`.
- **Dependencies:** XDR/RPC IDL toolchain; includes libvirt internal defs.
- **Integration role:** Single source for generated protocol types used by `virnetmessage` and dispatch code.
- **Risks:** ABI-sensitive; field order/enum values must remain compatible. Size constants directly affect memory and DoS boundaries.
- **Study notes:** Keep a mapping of `type/status` semantics per call/reply/stream path; many runtime branches rely on this contract.

## `sources/virtualization-containers/libvirt/src/rpc/virnetsaslcontext.c`
- **Purpose:** Wraps Cyrus SASL client/server init, negotiation steps, security properties, identity extraction, and encode/decode helpers.
- **Important symbols/config:** `virNetSASLContext`, `virNetSASLSession`, `tcpMinSSF`, `maxbufsize`, `VIR_NET_SASL_{COMPLETE,CONTINUE,INTERACT}`.
- **Dependencies:** Cyrus SASL (`sasl_*`), libvirt locking/object model, error reporting.
- **Integration role:** Provides SASL auth/encryption engine used by RPC connection/auth flows and per-client secure transport.
- **Risks:** Negotiation state errors can lock out auth. `maxbufsize` negotiation must match peer. Misconfigured secprops (`allowAnonymous`, SSF bounds) weakens security.
- **Study notes:** Follow start/step APIs symmetrically for client and server; buffer size is updated only on SASL_OK completion points.

## `sources/virtualization-containers/libvirt/src/rpc/virnetsaslcontext.h`
- **Purpose:** Declares SASL context/session APIs for setup, negotiation, security properties, identity, and codec operations.
- **Important symbols/config:** constructors for client/server contexts/sessions, `SecProps`, `GetKeySize`, `GetMaxBufSize`, `Encode/Decode`.
- **Dependencies:** `sasl/sasl.h`, `virobject.h`.
- **Integration role:** Interface consumed by server client-auth code paths and transport wrappers.
- **Risks:** Callers must manage negotiation phases and output buffers correctly; misuse can produce partial-handshake bugs.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserver.c`
- **Purpose:** Top-level RPC server orchestrator: owns services, client list, program table, worker pool, client limits, and restart serialization.
- **Important symbols/config:** `virNetServer` fields (`nclients_max`, `nclients_unauth_max`, keepalive settings), `virNetServerDispatchNewMessage`, `virNetServerCheckLimits`, `PreExecRestart/NewPostExecRestart`.
- **Dependencies:** `virThreadPool`, `virNetServerService`, `virNetServerClient`, `virNetServerProgram`, JSON state, systemd activation, TLS context reload.
- **Integration role:** Central coordinator connecting acceptors -> clients -> program dispatch (threaded or inline).
- **Risks:** Locking and refcount interplay is delicate. Unauth/client limit accounting must stay balanced. Thread-pool backlog can affect latency and keepalive behavior.
- **Study notes:** Trace flow: service accept -> `AddClient` -> client dispatcher callback -> job queue -> program dispatch -> client tx queue.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserver.h`
- **Purpose:** Public server control API for lifecycle, services, programs, clients, limits, thread pool params, and TLS reload.
- **Important symbols/config:** `virNetServerNew`, `AddService{TCP,UNIX}`, `AddProgram`, `SetClientLimits`, `GetThreadPoolParameters`.
- **Dependencies:** TLS/program/client/service/json/systemd headers.
- **Integration role:** Entry point for daemon-side RPC server assembly.
- **Risks:** API exposes many tunables; inconsistent runtime updates (limits/workers) can cause operational instability if misused.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverclient.c`
- **Purpose:** Per-connection state machine for RPC server-side clients: socket eventing, TLS handshake, optional SASL switchover, message RX/TX queues, filters, keepalive, identity.
- **Important symbols/config:** `virNetServerClient` fields (`rx/tx`, `nrequests_max`, `auth_pending`, `delayedClose`), `DispatchRead/Write/Event`, `AddFilter`, `InitKeepAlive`, `GetIdentity`.
- **Dependencies:** `virNetSocket`, `virNetMessage`, TLS session/context, optional SASL, keepalive engine, identity utilities.
- **Integration role:** Bridges raw transport and decoded RPC messages; feeds server dispatcher and enforces per-client throttling.
- **Risks:** High concurrency complexity (lock/unlock around callbacks). RX/TX throttling can starve keepalive. FD passing and message reuse paths need strict ownership correctness.
- **Study notes:** Key branch points are TLS handshake status, message length->header->fd decode pipeline, and tracked-message decrement/requeue logic.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverclient.h`
- **Purpose:** Declares client object APIs, callback contracts, filters, auth state controls, identity/transport queries, send/close lifecycle.
- **Important symbols/config:** dispatcher/filter typedefs, private-data hooks for restart, auth-pending helpers, keepalive APIs.
- **Dependencies:** message/socket/identity/json/object types plus optional SASL.
- **Integration role:** Contract between generic RPC core and daemon-specific private client state logic.
- **Risks:** Several functions require caller-held locks (`*Locked`); misuse can introduce races.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverprogram.c`
- **Purpose:** RPC program dispatcher: validates program/version/type, decodes args via XDR, invokes procedure handlers, encodes replies/errors/stream frames.
- **Important symbols/config:** `virNetServerProgramProc` lookup, `Dispatch`, `SendReplyError`, `SendStreamData`, `SendStreamHole`, `needAuth`, per-proc priority.
- **Dependencies:** `virnetmessage`, `virnetserverclient`, XDR generated types (`virNetMessageError`, `virNetStreamHole`), identity context switching.
- **Integration role:** Execution layer mapping protocol headers/procedure IDs to concrete daemon handler functions.
- **Risks:** Handler contract is strict (`rv` semantics, FD return semantics). Identity context must always be reset. Unexpected message types handled by dummy reply path; bugs here can affect backpressure.
- **Study notes:** Review `DispatchCall` carefully; it is the core “decode -> auth check -> execute -> encode” pipeline.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverprogram.h`
- **Purpose:** Declares RPC program abstraction and per-procedure descriptor structure.
- **Important symbols/config:** `virNetServerProgramProc` fields: `arg_len`, `arg_filter`, `ret_len`, `ret_filter`, `needAuth`, `priority`.
- **Dependencies:** message/client headers and XDR function pointer type.
- **Integration role:** Static dispatch table contract for each RPC program version.
- **Risks:** Mismatch between `*_len` and XDR filters can corrupt decode/encode behavior at runtime.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverservice.c`
- **Purpose:** Listener/service layer that owns listening sockets, accept loop callbacks, auth mode metadata, and temporary suspend/resume logic on accept pressure.
- **Important symbols/config:** `virNetServerService` fields (`auth`, `readonly`, `nrequests_client_max`, `timerActive`), constructors for TCP/UNIX/FD/post-restart, `Toggle`, `Close`.
- **Dependencies:** `virNetSocket`, event loop callbacks/timeouts, TLS context reference.
- **Integration role:** Front-door acceptor feeding new sockets into `virNetServer`.
- **Risks:** EMFILE handling relies on fixed 5s retry timer; prolonged fd exhaustion can stall intake. Missing/late dispatcher setup drops accepted sockets.
- **Study notes:** Understand separation: service handles listen/accept only; per-client protocol/TLS/SASL happens later in `virNetServerClient`.

## `sources/virtualization-containers/libvirt/src/rpc/virnetserverservice.h`
- **Purpose:** Declares service constructors/control methods and auth method enum.
- **Important symbols/config:** `virNetServerServiceAuthMethods` (`NONE`, `SASL`, `POLKIT`), `SetDispatcher`, `Toggle`, `TimerActive`.
- **Dependencies:** program header transitively for shared RPC types.
- **Integration role:** API used by server setup code to register network endpoints and service policy.
- **Risks:** Auth enum values drive upstream auth flow decisions; wrong selection can silently change security posture.

