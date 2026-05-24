# Research: sources/virtualization-containers/libvirt/src/rpc/virnetsshsession.h

Source group: `group-029644-222be5b11cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/rpc/virnetsocket.c`
- **Purpose**: Core RPC socket abstraction (`virNetSocket`) for listen/connect/accept, nonblocking I/O, event-loop integration, TLS/SASL/SSH transport layering, FD passing on UNIX sockets, and restart-state serialization.
- **Important symbols/config**:
  - `struct _virNetSocket`: owns fd/watch/pid/addr strings + optional `tlsSession`, `saslSession`, `sshSession`, `libsshSession`.
  - Constructors: `virNetSocketNewListenTCP/UNIX/FD`, `virNetSocketNewConnectTCP/UNIX/Command/SSH/LibSSH2/Libssh/External/SockFD`.
  - I/O paths: `virNetSocketReadWire/WriteWire`, `virNetSocketReadSASL/WriteSASL`, `virNetSocketRead/Write`.
  - Event hooks: `virNetSocketAddIOCallback`, `Update`, `Remove`.
  - Restart flow: `virNetSocketPreExecRestart` / `virNetSocketNewPostExecRestart`.
- **Dependencies**: libvirt utility layers (`virCommand`, `virSocketAddr`, `virEvent`, `virProcess`, `virFile`, `virJSON`), optional `WITH_SASL`, `WITH_SSH2`, `WITH_LIBSSH`, `WITH_SELINUX`, platform credential APIs.
- **Integration role**: Transport backbone for libvirt RPC clients/servers; higher layers treat it as unified stream regardless of plain TCP, UNIX, TLS, SSH tunnel, or SASL-wrapped channel.
- **Risks**:
  - Security knobs can weaken trust (`noVerify`, permissive SSH host key modes).
  - Complex ownership rules (`ownsFd`, libssh taking FD ownership) can cause close/double-close regressions.
  - `virNetSocketNewPostExecRestart` appears to use `getsockname` for both local and remote (likely remote should be `getpeername`), worth verification.
  - EOF/`quietEOF` special return `-2` can be mishandled by callers if not explicitly handled.
- **Study notes**: Trace callers of `virNetSocketHasCachedData/HasPendingData` and handshake-state checks to understand nonblocking scheduling behavior under TLS+SASL+SSH combinations.

### `sources/virtualization-containers/libvirt/src/rpc/virnetsocket.h`
- **Purpose**: Public API for the socket abstraction used by RPC stack.
- **Important symbols/config**:
  - Opaque `virNetSocket`; callback type `virNetSocketIOFunc`.
  - Full constructor matrix for local/remote transports.
  - Introspection (`GetFD`, `GetPort`, `GetPath`, UNIX identity/SELinux context).
  - I/O (`Read/Write`, `SendFD/RecvFD`) and event registration APIs.
- **Dependencies**: `virsocketaddr`, `vircommand`, `virnettlscontext`, optional `virnetsaslcontext`, `virjson`, `viruri`.
- **Integration role**: Stable contract between RPC protocol code and concrete socket/transport internals.
- **Risks**:
  - API surface mixes transport setup + runtime I/O + lifecycle; misuse is easy without strict call ordering.
  - Conditional features (`WITH_SASL`, SSH backends) may differ by build.
- **Study notes**: Map which APIs are server-only vs client-only in actual call graph to reduce misuse risk.

### `sources/virtualization-containers/libvirt/src/rpc/virnetsshsession.c`
- **Purpose**: libssh2-backed SSH transport session handling (handshake, host-key verification, auth methods, channel I/O buffering).
- **Important symbols/config**:
  - `virNetSSHSessionState` for lifecycle/error-state gating.
  - Auth methods: keyboard-interactive, password, private key, agent (`virNetSSHAuthenticate*`).
  - Host key policy via `virNetSSHCheckHostKey` and `virNetSSHHostkeyVerify`.
  - Channel API: `virNetSSHChannelRead/Write`, internal read cache (`rbuf`, `bufUsed`).
- **Dependencies**: `libssh2` (+ known_hosts, agent), libvirt auth callback (`virConnectAuthPtr`), `virURI` for auth file lookup, virObject locking.
- **Integration role**: Plugs into `virNetSocket` as an alternate encrypted transport over a TCP socket FD.
- **Risks**:
  - `HOSTKEY_VERIFY_IGNORE` permits MITM exposure.
  - Interactive auth paths depend on callback credential types; poor callback config yields hard failures.
  - State-machine errors can surface as generic I/O failures if caller ignores prior auth/handshake logs.
- **Study notes**: Compare behavior against `virnetlibsshsession` to understand backend-specific semantics and failure mapping.

### `sources/virtualization-containers/libvirt/src/rpc/virnetsshsession.h`
- **Purpose**: Public interface for libssh2 session object and auth/verification configuration.
- **Important symbols/config**:
  - Host key policies: `NORMAL`, `AUTO_ADD`, `IGNORE`.
  - Known-host file flags: `READONLY`, `CREATE`.
  - API to add ordered auth methods before `virNetSSHSessionConnect`.
- **Dependencies**: `internal.h`, `viruri.h`, auth callback types.
- **Integration role**: Consumed by socket transport setup (`virNetSocketNewConnectLibSSH2`).
- **Risks**:
  - Header declares `virNetSSHSessionFree` while implementation primarily relies on object unref disposal; verify consistency in broader tree.
- **Study notes**: Check call sites for auth-method ordering, since order controls fallback behavior and user prompt flow.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlscert.c`
- **Purpose**: X.509 certificate loading and validation helpers for TLS server/client paths.
- **Important symbols/config**:
  - Validation stages: time validity, basic constraints, key usage, key purpose, DN ACL/hostname checks.
  - Pair validation: `virNetTLSCertCheckPair` against CA chain.
  - Session-time checks: `virNetTLSCertValidate` (returns peer DN string).
- **Dependencies**: GnuTLS x509 APIs, libvirt file/error/log utilities, GLib pattern matching for DN ACL wildcards.
- **Integration role**: Shared validator used by TLS context/session logic before accepting peer identity.
- **Risks**:
  - Policy leniency for non-critical missing usage extensions can downgrade to warnings, not hard fail.
  - DN ACL wildcard patterns can be overbroad if misconfigured.
  - `MAX_CERTS` fixed at 16 for CA list import in sanity-check path.
- **Study notes**: Review exact meaning of “allow unknown purpose OIDs” branch (`STRNEQ(..., GNUTLS_KP_ANY)`) for policy strictness.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlscert.h`
- **Purpose**: Public declarations for certificate sanity checks, validation, and file loading.
- **Important symbols/config**:
  - `virNetTLSCertSanityCheck`, `virNetTLSCertValidateCA`, `virNetTLSCertValidate`.
  - PEM file load APIs for single cert and cert lists.
- **Dependencies**: GnuTLS core/x509 headers, libvirt `internal.h`.
- **Integration role**: Contract used by TLS context code and potentially other RPC TLS utilities.
- **Risks**:
  - Callers must manage returned cert objects and DN strings correctly to avoid leaks.
- **Study notes**: Track all callers of `virNetTLSCertValidate` to see where DN string is consumed for authz decisions.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlsconfig.c`
- **Purpose**: PKI path discovery and existence validation for CA/cert/key/CRL across custom, user, and system layouts.
- **Important symbols/config**:
  - Path builders: trust (`cacert.pem`, `cacrl.pem`) and identity (`server|client cert/key`).
  - Indexed identity support (`servercert0.pem`… up to `VIR_NET_TLS_CONFIG_MAX_INDEXED`).
  - Existence checks: `virNetTLSConfigCheckTrust`, `virNetTLSConfigCheckIdentity`.
- **Dependencies**: `configmake`-derived directories, `virFileExists`, glib string arrays/memory.
- **Integration role**: Feeds TLS context creation/reload with resolved credential file sets.
- **Risks**:
  - Indexed cert search stops at first gap; sparse numbering is unsupported.
  - Allow-missing semantics differ between server/client and between CA/identity, easy to misinterpret.
  - Error text couples cert/key existence assumptions tightly; config drift can produce confusing diagnostics.
- **Study notes**: Validate deployment docs align with indexed cert behavior and fallback from default filenames.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlsconfig.h`
- **Purpose**: Exposes TLS PKI directory macros and config helper APIs.
- **Important symbols/config**:
  - Directory macros: `LIBVIRT_PKI_DIR`, `LIBVIRT_CACERT_DIR`, `LIBVIRT_CACRL_DIR`, `LIBVIRT_KEY_DIR`, `LIBVIRT_CERT_DIR`.
  - APIs for trust/identity path generation, checks, and credential bundle discovery.
- **Dependencies**: `internal.h`, `configmake.h`.
- **Integration role**: Shared config contract between TLS context setup and callers needing explicit path resolution.
- **Risks**:
  - Compile-time directory macros can diverge from distro/runtime expectations.
- **Study notes**: Cross-check packaging/install scripts that place files into these macro-defined locations.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlscontext.c`
- **Purpose**: TLS runtime context/session engine over GnuTLS, including credential loading, handshake, peer-cert verification, and read/write wrappers.
- **Important symbols/config**:
  - `virNetTLSContext`: holds x509 creds, ACL, priority string, cert-policy flags.
  - `virNetTLSSession`: handshake state, hostname, GnuTLS session, I/O callbacks, peer DN.
  - Constructors: path-based and explicit (`NewServerPath`, `NewClientPath`, `NewServer`, `NewClient`), plus `ReloadForServer`.
  - Handshake/data path: `virNetTLSSessionHandshake`, `Read`, `Write`, handshake status enum.
- **Dependencies**: GnuTLS, cert/config helper modules, libvirt object/thread/error/probe infrastructure.
- **Integration role**: TLS layer attached to `virNetSocket`; socket I/O callbacks feed GnuTLS transport hooks.
- **Risks**:
  - `requireValidCert=false` explicitly allows continuing after failed cert validation (logged + error reset).
  - Priority string misconfiguration can break interoperability/security posture.
  - Credential reload swaps pointers carefully; failures rely on fallback restoration logic correctness.
- **Study notes**: Inspect callers deciding `requireValidCert` and `priority`; these are key security posture controls.

### `sources/virtualization-containers/libvirt/src/rpc/virnettlscontext.h`
- **Purpose**: Public API for TLS context/session lifecycle and data operations.
- **Important symbols/config**:
  - Global init `virNetTLSInit`.
  - Context creation/reload/certificate-check functions.
  - Session I/O callback contract and handshake status enum.
- **Dependencies**: `internal.h`, `virobject.h`.
- **Integration role**: Main interface used by RPC socket and server/client layers to enable TLS transport.
- **Risks**:
  - Correct sequencing is required: init context/session, set callbacks, handshake, optional cert check, then data I/O.
- **Study notes**: Build a sequence diagram from this API plus `virnetsocket.c` to document expected nonblocking handshake loop behavior.

