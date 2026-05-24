# Research: sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go

Source group: `group-033362-85031b287fa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/.cirrus.yml`
- **Purpose:** FreeBSD CI task for vendored `godbus/dbus` package.
- **Important symbols/config:** `freebsd_instance: freebsd-14-3`; installs `go125` and `dbus`; test script starts daemon, launches session vars, runs `go125 test -v ./...`.
- **Dependencies:** Cirrus CI, FreeBSD pkg repo, dbus daemon.
- **Integration role:** Ensures BSD auth/transport paths compile and pass in upstream-like environment.
- **Risks:** Hard-pinned toolchain (`go125`) can age out; relies on `dbus-launch`/rc script behavior.
- **Study notes:** Useful reference for reproducing FreeBSD test setup locally.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/.golangci.yml`
- **Purpose:** Lint/format policy for upstream package.
- **Important symbols/config:** Enables `unconvert`, `unparam`; excludes `std-error-handling`; formatter `gofumpt`; schema `version: "2"`.
- **Dependencies:** `golangci-lint`, `gofumpt`.
- **Integration role:** Governs contribution quality and style consistency.
- **Risks:** Narrow linter set may miss issues; exclusion can hide intentional-error-style concerns.
- **Study notes:** Good clue for expected code idioms in this vendor tree.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/CONTRIBUTING.md`
- **Purpose:** Contribution workflow and commit message convention.
- **Important symbols/config:** Subject format `<subsystem>: <what changed>` with rationale body and footer; 70-char subject, 80-char wrapping.
- **Dependencies:** GitHub PR flow.
- **Integration role:** Process documentation only.
- **Risks:** Refers to `README.markdown` while repo uses `README.md` in this snapshot.
- **Study notes:** Commit-style hints can help trace subsystem intent in history.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/LICENSE`
- **Purpose:** Simplified BSD (2-clause-like) license terms.
- **Important symbols/config:** Redistribution conditions + full warranty/liability disclaimer.
- **Dependencies:** None (legal metadata).
- **Integration role:** Defines reuse obligations for vendored code.
- **Risks:** Compliance risk if notices/disclaimer omitted in redistribution.
- **Study notes:** Needed for downstream legal review of vendor inclusion.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/MAINTAINERS`
- **Purpose:** Maintainer contact list.
- **Important symbols/config:** Named maintainers + email + GitHub handles.
- **Dependencies:** None.
- **Integration role:** Escalation path for upstream bugs/security coordination.
- **Risks:** May become stale.
- **Study notes:** Useful when triaging divergence from upstream.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/README.md`
- **Purpose:** High-level package intro and quick-start.
- **Important symbols/config:** Go>=1.20, install `go get github.com/godbus/dbus/v5`, feature list, pkg docs/examples links, API instability note.
- **Dependencies:** D-Bus runtime, Go toolchain.
- **Integration role:** Entry point for consumers of this package.
- **Risks:** “API unstable” warning is significant for vendoring/version pinning.
- **Study notes:** Mentions real adopters, useful for compatibility expectations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/SECURITY.md`
- **Purpose:** Vulnerability reporting policy.
- **Important symbols/config:** Only latest release gets security updates; private advisory channel via GitHub Security Advisories.
- **Dependencies:** GitHub advisory workflow.
- **Integration role:** Operational security process metadata.
- **Risks:** “Best effort” volunteer support implies patch latency risk.
- **Study notes:** Downstream may need own backport policy for vendored version.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth.go`
- **Purpose:** D-Bus auth state machine for `Conn`.
- **Important symbols/config:** `AuthStatus` (`AuthOk/AuthContinue/AuthError`), `authState`, `Auth` interface, `Conn.Auth`, `tryAuth`, `authReadLine`, `authWriteLine`.
- **Dependencies:** `transport` raw read/write + null-byte support; platform default auth providers.
- **Integration role:** Mandatory handshake before `Hello()`/message loop; negotiates UNIX FD capability.
- **Risks:** Protocol parsing is strict and line-based; malformed server behavior can force cancel/reject loops. One subtle path returns `false,nil` on write error (`waitingForOk && DATA`) potentially masking transport failure.
- **Study notes:** Critical to connection bootstrap; read alongside transport `SendNullByte` implementations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth_anonymous.go`
- **Purpose:** Implements `ANONYMOUS` auth mechanism.
- **Important symbols/config:** `AuthAnonymous()`, `authAnonymous.FirstData()` returns `AuthOk`; `HandleData()` always `AuthError`.
- **Dependencies:** `Auth` interface contract.
- **Integration role:** Optional/explicit auth method; not default.
- **Risks:** Weak identity semantics; unsuitable for trusted bus scenarios.
- **Study notes:** Minimal mechanism implementation example.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth_default_other.go`
- **Purpose:** Non-Windows default auth selection.
- **Important symbols/config:** build tag `!windows`; defaults to `AuthExternal(user)`.
- **Dependencies:** EXTERNAL mechanism + `os.Geteuid()` from caller path.
- **Integration role:** Default auth method injection when user passes none.
- **Risks:** No cookie fallback here; depends on platform/server EXTERNAL support.
- **Study notes:** Explains why Linux/Unix bootstrap starts with EXTERNAL.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth_default_windows.go`
- **Purpose:** Windows default auth selection.
- **Important symbols/config:** uses `AuthCookieSha1(user, getHomeDir())`.
- **Dependencies:** Windows-only cookie auth implementation.
- **Integration role:** Windows bootstrap auth path.
- **Risks:** Depends on keyring file availability/home resolution.
- **Study notes:** Platform asymmetry with non-Windows defaults.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth_external.go`
- **Purpose:** EXTERNAL auth mechanism implementation.
- **Important symbols/config:** `AuthExternal`, `authExternal.user`, hex-encoded uid/user string in `FirstData`.
- **Dependencies:** `encoding/hex`.
- **Integration role:** Primary default mechanism on Unix-like systems.
- **Risks:** Relies on correct user identity formatting expected by daemon.
- **Study notes:** `HandleData` intentionally unsupported (`AuthError`) since EXTERNAL is one-shot here.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/auth_sha1_windows.go`
- **Purpose:** `DBUS_COOKIE_SHA1` auth for Windows builds.
- **Important symbols/config:** challenge parsing/hex decode, cookie lookup from `~/.dbus-keyrings/<context>`, SHA1 response generation, `getHomeDir`.
- **Dependencies:** filesystem keyrings, crypto rand+sha1.
- **Integration role:** Windows default auth mechanism.
- **Risks:** SHA1 is legacy; file parsing is brittle (strict 3-field lines, newline assumptions); many errors collapse to generic auth failure.
- **Study notes:** Key for diagnosing Windows-specific handshake failures.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/call.go`
- **Purpose:** Represents async/sync method-call lifecycle.
- **Important symbols/config:** `Call` struct (`Done`, `Err`, `Body`, `ResponseSequence`, context fields), `Store`, `done`.
- **Dependencies:** `Store` conversion helper; context cancellation.
- **Integration role:** Returned by `Object.Call/Go`, completed by `callTracker`.
- **Risks:** `done()` sends on `Done`; library enforces buffered channels in send path to avoid deadlock.
- **Study notes:** `ResponseSequence` enables cross-signal/reply ordering logic.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/conn.go`
- **Purpose:** Core connection lifecycle, routing, shared bus singletons, send/receive orchestration.
- **Important symbols/config:** `Conn` fields; `SessionBus/SystemBus`; `Connect/Dial`; options (`WithAuth`, interceptors, handlers); `inWorker`; `sendMessageAndIfClosed`; `callTracker`, `nameTracker`, `serialGenerator`.
- **Dependencies:** transport registry, auth layer, object/export layers, handlers.
- **Integration role:** Central runtime glue for client/server D-Bus use.
- **Risks:** Concurrency-heavy; eavesdrop bypasses normal dispatch; non-method sends can hide send errors from returned `Call`; panic on unbuffered send channel is intentional API guard.
- **Study notes:** Start reading here for architecture, then follow `transport_*`, `message.go`, `export.go`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/conn_darwin.go`
- **Purpose:** Darwin-specific bus address discovery.
- **Important symbols/config:** session via `launchctl getenv DBUS_LAUNCHD_SESSION_BUS_SOCKET`; system default `/opt/local/.../system_bus_socket`.
- **Dependencies:** `launchctl`, env vars.
- **Integration role:** Platform hook for `getSessionBusPlatformAddress`/`getSystemBusPlatformAddress`.
- **Risks:** Depends on launchd env propagation; fallback path may not match Homebrew/MacPorts variants.
- **Study notes:** `tryDiscoverDbusSessionBusAddress` is a no-op on darwin in this code.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/conn_other.go`
- **Purpose:** Non-darwin session/system address logic and discovery heuristics.
- **Important symbols/config:** uses `dbus-launch`; `tryDiscoverDbusSessionBusAddress` checks `/run/user/<uid>/bus` and `dbus-session`; `execCommand` var for testing.
- **Dependencies:** OS user APIs, filesystem, external `dbus-launch`.
- **Integration role:** Main Linux/*nix address bootstrap path.
- **Risks:** Heuristics OS-dependent; parsing of `dbus-launch` output and session files is simple and can fail on format drift.
- **Study notes:** Good file for understanding “auto-start vs discover existing bus” behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/conn_unix.go`
- **Purpose:** Unix (non-windows/solaris/darwin) system bus defaults and `net.UnixConn` helpers.
- **Important symbols/config:** default system socket `/var/run/dbus/system_bus_socket`; `DialUnix`, `ConnectUnix`.
- **Dependencies:** `transport_unix` internals.
- **Integration role:** Convenience API for existing Unix socket connections.
- **Risks:** `ConnectUnix` performs auth/hello, so misuse with already-authenticated streams can conflict.
- **Study notes:** Mirrors `Connect` flow for custom socket ownership.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/conn_windows.go`
- **Purpose:** Windows system bus address defaulting.
- **Important symbols/config:** default `tcp:host=127.0.0.1,port=12434`; honors `DBUS_SYSTEM_BUS_ADDRESS`.
- **Dependencies:** env vars.
- **Integration role:** Platform hook for system bus connection.
- **Risks:** Local TCP default may not be valid in many installs.
- **Study notes:** Combined with cookie auth for Windows path.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/dbus.go`
- **Purpose:** Type-system utilities and value conversion (`Store`), plus validation helpers.
- **Important symbols/config:** canonical `reflect.Type` vars, `InvalidTypeError`, recursive `store*` functions, `ObjectPath.IsValid`, alignment/key/member/interface validators, `UnixFD` types.
- **Dependencies:** Used broadly by encoder/decoder/message/export/object.
- **Integration role:** Core semantic bridge between Go values and D-Bus constraints.
- **Risks:** Reflection-heavy path can produce runtime type mismatch errors; struct field skipping rules can surprise consumers.
- **Study notes:** Essential for understanding reply decoding and method arg coercion.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/decoder.go`
- **Purpose:** Wire-format decoder from D-Bus bytes to Go values.
- **Important symbols/config:** `decoder` struct with alignment tracking, panic/recover error model, container depth checks, FD index decoding, `sigByteSize`, `stringConverter` using `unsafe.String`.
- **Dependencies:** signatures (`sig.go`), type mapping (`dbus.go`), `io`/`encoding/binary`.
- **Integration role:** Called by message decoding and unix transport body decode.
- **Risks:** Panic-based control flow demands careful error wrapping; malformed input can trigger many parse failure modes; unsafe string optimization must preserve buffer lifetime (it does via append strategy/reset).
- **Study notes:** Pair with `encoder.go` for symmetry and boundary conditions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/default_handler.go`
- **Purpose:** Default server-side method/object registry and default signal fanout handler.
- **Important symbols/config:** `defaultHandler`, subtree fallback lookup, built-in introspection method, `exportedMethod` reflection call adapter, `defaultSignalHandler` with non-blocking+deferred delivery.
- **Dependencies:** interfaces from `server_interfaces.go`; `export.go` registers into this.
- **Integration role:** Out-of-box handler for exported methods and received signals.
- **Risks:** Deferred signal delivery can spawn goroutines under slow consumers; introspection output is minimal XML and not full interface schema.
- **Study notes:** Subtree resolution precedence is important for `ExportSubtree`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/doc.go`
- **Purpose:** Package-level docs for API and conversion rules.
- **Important symbols/config:** explicit Go↔D-Bus type table; struct tag behavior; Unix FD passing explanation.
- **Dependencies:** None (documentation).
- **Integration role:** Contract definition for consumers.
- **Risks:** If code behavior drifts from docs, integration bugs appear.
- **Study notes:** Quick canonical reference before digging into internals.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/encoder.go`
- **Purpose:** Encodes Go values into D-Bus wire format.
- **Important symbols/config:** alignment/padding logic, depth limit, UTF-8/null checks for strings, array/map buffering for length-prefix writing, Unix FD index substitution.
- **Dependencies:** `dbus.go` type/alignment helpers, `sig.go` types.
- **Integration role:** Used by `Message.EncodeTo*`, transport send paths.
- **Risks:** Panics on invalid types/format; large arrays >`1<<26` rejected; map iteration order non-deterministic (acceptable on wire).
- **Study notes:** `newEncoderAtOffset` is key to correct nested alignment computation.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/escape.go`
- **Purpose:** D-Bus bus-address value escaping/unescaping.
- **Important symbols/config:** `EscapeBusAddressValue`, `UnescapeBusAddressValue` via `url.PathUnescape`, `needsEscape`.
- **Dependencies:** `net/url`.
- **Integration role:** Used in address parsing/composition (`getKey`, runtime discovery).
- **Risks:** Behavior follows URL-style escaping; any spec mismatch would affect exotic addresses.
- **Study notes:** Optimized to avoid allocs for already-safe/short strings.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/export.go`
- **Purpose:** Server-side method export, call dispatch, and bus name helper APIs.
- **Important symbols/config:** standard D-Bus error values, `handleCall`, `Export*` variants, method reflection discovery, `Sender` injection, subtree exports, `RequestName`/`ReleaseName` enums.
- **Dependencies:** default handler, message send helpers, `Store`.
- **Integration role:** Converts incoming method calls into Go method invocations and replies/errors.
- **Risks:** `handleCall` sends UnknownMethod on empty member without immediate return (can lead to duplicate/error-path oddities); reflection signature rules are strict.
- **Study notes:** Distinguish `Export` (`*Error` convention) vs `ExportAll` (generic `error` supported).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/match.go`
- **Purpose:** Build routing match-rule strings for signal subscriptions.
- **Important symbols/config:** `MatchOption`, `formatMatchOptions`, `WithMatch*` helpers including arg index bounds [0..63].
- **Dependencies:** used by `Conn.AddMatchSignal` and deprecated object wrappers.
- **Integration role:** Safe constructor layer over D-Bus match-rule syntax.
- **Risks:** Values are single-quoted without escaping helper here; callers must ensure valid strings.
- **Study notes:** Prefer connection-level add/remove APIs over deprecated object methods.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/message.go`
- **Purpose:** D-Bus `Message` model plus full encode/decode/validation.
- **Important symbols/config:** message `Type`, `Flags`, `HeaderField`, required field tables, `DecodeMessageWithFDs`, `EncodeToWithFDs`, header/body validation.
- **Dependencies:** encoder/decoder/signature/type validators.
- **Integration role:** Core wire object exchanged by transports and high-level APIs.
- **Risks:** strict type equality in header fields; max message length guard (`1<<27`) can reject huge payloads; invalid messages may be dropped upstream in workers.
- **Study notes:** `String()` mimics `dbus-monitor` output for debugging.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/object.go`
- **Purpose:** Client-side remote object wrapper and property helpers.
- **Important symbols/config:** `BusObject` interface; `Object.createCall`; `GetProperty/SetProperty`; deprecated object-level `AddMatchSignal`.
- **Dependencies:** `Conn.SendWithContext`, message/signature constructors.
- **Integration role:** Main consumer-facing API for method calls.
- **Risks:** `method` parsing by last dot can mis-handle malformed names; invalid property identifiers return errors.
- **Study notes:** `Call` is synchronous wrapper over async path (`Go` + wait on `Done`).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/sequence.go`
- **Purpose:** Monotonic sequence numbers for receive-order tracking.
- **Important symbols/config:** `Sequence`, `NoSequence`, `sequenceGenerator.next()`.
- **Dependencies:** used by connection worker and `Call.ResponseSequence`.
- **Integration role:** Provides ordering metadata independent of message serials.
- **Risks:** In-memory only; resets per connection/session.
- **Study notes:** Useful for deterministic event/reply ordering in clients.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/sequential_handler.go`
- **Purpose:** Alternative signal handler guaranteeing per-channel delivery order.
- **Important symbols/config:** `NewSequentialSignalHandler`, per-channel goroutine buffering queue.
- **Dependencies:** `SignalHandler`/`SignalRegistrar` contracts.
- **Integration role:** Drop-in replacement for default signal handler when ordering matters.
- **Risks:** Unbounded queue growth if consumer channel is slow/stalled.
- **Study notes:** Tradeoff is stronger order guarantee vs memory/backpressure risk.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/server_interfaces.go`
- **Purpose:** Defines core extension interfaces for handler/method/signal abstraction.
- **Important symbols/config:** `Handler`, `ServerObject`, `Interface`, `Method`, `ArgumentDecoder`, `SignalHandler`, `SignalRegistrar`, `DBusError`, `SerialGenerator`, `Terminator`.
- **Dependencies:** implemented across handler/export/conn code.
- **Integration role:** SPI boundary for custom dispatch and signal handling strategies.
- **Risks:** Custom implementations must respect concurrency/cancellation expectations from `Conn`.
- **Study notes:** Key file for advanced customization beyond defaults.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/sig.go`
- **Purpose:** D-Bus signature generation, parsing, validation, and type mapping.
- **Important symbols/config:** `Signature`, `SignatureOf*`, `ParseSignature`, `validSingle`, depth counters, `typeFor`.
- **Dependencies:** reflection types from `dbus.go`, used by encoder/decoder/message/variant parser.
- **Integration role:** Central schema logic for both runtime encoding and API validation.
- **Risks:** `Signature.Single()` implementation appears suspicious (`err != nil && r == ""`), potential logic bug.
- **Study notes:** Container depth constraints (array/struct/dict-entry <=32) enforce spec safety.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_darwin.go`
- **Purpose:** Darwin-specific null-byte send for unix transport.
- **Important symbols/config:** `unixTransport.SendNullByte()` writes single zero byte.
- **Dependencies:** `unixTransport`.
- **Integration role:** Auth bootstrap primitive on darwin.
- **Risks:** No credential ancillary data on this platform path.
- **Study notes:** Compare with Linux/FreeBSD credential-carrying variants.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_generic.go`
- **Purpose:** Generic transport wrapper for any `io.ReadWriteCloser` without Unix FD support.
- **Important symbols/config:** runtime endianness detection, `genericTransport`, FD prohibition in `SendMessage`.
- **Dependencies:** `Message` encode/decode.
- **Integration role:** Used by `NewConn` and TCP-based transports.
- **Risks:** Any message containing `UnixFD` fails if not negotiated/supported.
- **Study notes:** Endianness autodetect cached in `nativeEndian`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_nonce_tcp.go`
- **Purpose:** `nonce-tcp` transport implementation (non-Windows).
- **Important symbols/config:** requires `host`, `port`, `noncefile`; reads nonce file and writes nonce bytes immediately after connect.
- **Dependencies:** `net`, `os`, `tcpFamily`.
- **Integration role:** Supports D-Bus nonce-authenticated TCP endpoints.
- **Risks:** Nonce file handling errors abort connect; cleartext TCP unless externally protected.
- **Study notes:** Registers itself via `init()` into transport registry.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_tcp.go`
- **Purpose:** Plain TCP transport implementation.
- **Important symbols/config:** `tcpFamily` supports `tcp/tcp4/tcp6`; requires `host`+`port`.
- **Dependencies:** `net`, transport registry.
- **Integration role:** Enables remote/non-unix D-Bus connection strings.
- **Risks:** No built-in encryption/auth beyond higher-layer D-Bus mechanisms.
- **Study notes:** Returns `NewConn(socket)` using generic transport semantics.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unix.go`
- **Purpose:** Unix-socket transport with optional FD passing and OOB handling.
- **Important symbols/config:** `unixTransport`, `oobReader`, custom `ReadMessage` decoding path, `SendMessage` with `SCM_RIGHTS`, address forms (`path` vs `abstract`), `FieldUnixFDs`.
- **Dependencies:** `net.UnixConn`, `syscall`, encoder/decoder/message validator.
- **Integration role:** Primary transport for Linux/Unix local bus communication.
- **Risks:** Complex OOB parsing and alignment logic; strict assumptions (single SCM control message); FD index validation errors can reject messages.
- **Study notes:** Most critical transport implementation; read with unixcred files and auth negotiation.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go`
- **Purpose:** DragonFly BSD credential-carrying null-byte auth support.
- **Important symbols/config:** local `Ucred`, `UnixCredentials`, `ParseUnixCredentials`, custom cmsg alignment.
- **Dependencies:** cgo (`sys/ucred.h`), syscall.
- **Integration role:** Platform-specific `SendNullByte` implementation for EXTERNAL auth semantics.
- **Risks:** Low-level ABI/cmsg assumptions are platform-fragile.
- **Study notes:** Mirrors historical Go syscall patterns with local compatibility shims.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_freebsd.go`
- **Purpose:** FreeBSD credential-carrying null-byte support.
- **Important symbols/config:** FreeBSD `Ucred`/`SizeofCmsgcred`, cmsg helpers, `SendNullByte`.
- **Dependencies:** `golang.org/x/sys/unix`, syscall internals.
- **Integration role:** Required for EXTERNAL-style auth on FreeBSD sockets.
- **Risks:** Hardcoded credential struct size and layout assumptions.
- **Study notes:** Explains why FreeBSD CI explicitly runs dbus daemon/auth tests.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_linux.go`
- **Purpose:** Linux credential-based null-byte send.
- **Important symbols/config:** uses `syscall.Ucred` + `syscall.UnixCredentials`.
- **Dependencies:** Linux syscall support.
- **Integration role:** Standard Linux auth bootstrap behavior for unix transport.
- **Risks:** Short-write handling only checks OOB length, not payload count separately.
- **Study notes:** Simplest unixcred implementation among BSD variants.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_netbsd.go`
- **Purpose:** NetBSD null-byte send without ancillary credentials.
- **Important symbols/config:** `WriteMsgUnix([]byte{0}, nil, nil)` and short-write check.
- **Dependencies:** unix socket API.
- **Integration role:** Platform-specific auth bootstrap.
- **Risks:** No explicit creds in OOB may rely on kernel/socket semantics.
- **Study notes:** Minimal fallback compared to Linux/FreeBSD paths.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_unixcred_openbsd.go`
- **Purpose:** OpenBSD null-byte send without ancillary credentials.
- **Important symbols/config:** same pattern as NetBSD.
- **Dependencies:** unix socket API.
- **Integration role:** Platform-specific auth bootstrap.
- **Risks:** Same as NetBSD: credential behavior delegated to OS defaults.
- **Study notes:** Tiny compatibility shim.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/transport_zos.go`
- **Purpose:** z/OS null-byte send implementation.
- **Important symbols/config:** writes single zero byte directly.
- **Dependencies:** unix transport write.
- **Integration role:** Auth bootstrap for z/OS build target.
- **Risks:** Lacks explicit credential passing semantics.
- **Study notes:** Another platform-specific auth primitive.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/variant.go`
- **Purpose:** D-Bus `Variant` type, formatting, parsing bridge.
- **Important symbols/config:** `Variant{sig,value}`, `MakeVariant*`, `ParseVariant`, `String()/format()`, `Store`.
- **Dependencies:** signature engine, lexer/parser files, reflection.
- **Integration role:** Encapsulates dynamically-typed D-Bus values across APIs.
- **Risks:** `MakeVariant` panics for unsupported types; string formatting may be ambiguous without explicit `@sig`.
- **Study notes:** Helpful for debugging dynamic payloads and property values.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/variant_lexer.go`
- **Purpose:** Tokenizer for GVariant-style textual parser.
- **Important symbols/config:** token types (`tokNumber`, `tokType`, etc.), state-machine lexers (`varLex*`), type keyword map (`boolean`, `int32`, ...).
- **Dependencies:** used by `ParseVariant`.
- **Integration role:** Front-end for textual variant parsing.
- **Risks:** Custom lexer must handle escapes/EOF carefully; invalid tokens surface as parser errors.
- **Study notes:** Supports both `@signature` and friendly type names.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/godbus/dbus/v5/variant_parser.go`
- **Purpose:** Parses variant token stream into typed AST and Go values with type inference.
- **Important symbols/config:** `varNode` hierarchy (`numNode`, `arrayNode`, `dictNode`, `variantNode`, etc.), signature set intersection, numeric/string escape conversion, inference fallback (`varInfer`).
- **Dependencies:** lexer output, signatures/type mapping.
- **Integration role:** Powers `ParseVariant` textual-to-runtime conversion.
- **Risks:** Ambiguous literals can infer unexpectedly; malformed escapes/numeric bases produce runtime parse errors.
- **Study notes:** Strong example of constrained type inference under D-Bus signature rules.

