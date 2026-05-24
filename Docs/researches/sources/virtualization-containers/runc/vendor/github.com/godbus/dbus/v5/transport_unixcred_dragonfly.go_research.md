# Research: sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go

Source group: `group-037105-1392ee228ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/.cirrus.yml`
- **Purpose:** FreeBSD CI job definition.
- **Important config:** Uses `freebsd-14-3`, installs `go125` + `dbus`, starts dbus daemon, runs `go125 test -v ./...`.
- **Dependencies:** Cirrus CI runtime, FreeBSD pkg repos, local dbus service.
- **Integration role:** Verifies this vendored library still works on FreeBSD (including auth/session behavior).
- **Risks:** Hard-pinned Go tool name (`go125`) may age quickly; CI depends on dbus-launch/runtime availability.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/.golangci.yml`
- **Purpose:** Lint/format policy for upstream package.
- **Important config:** Enables `unconvert`, `unparam`; excludes `std-error-handling`; enables `gofumpt`.
- **Dependencies:** golangci-lint v2 schema.
- **Integration role:** Keeps static quality/style consistent for upstream updates.
- **Risks:** Narrow linter set may miss classes of bugs.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/CONTRIBUTING.md`
- **Purpose:** Contributor workflow and commit message conventions.
- **Important symbols/config:** Subject/body/footer format; 70-char subject, 80-char wrapping.
- **Integration role:** Process guidance only (no runtime behavior).
- **Risks:** Refers to branch name “master” and may lag current workflow.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/LICENSE`
- **Purpose:** Simplified BSD-style license terms.
- **Integration role:** Legal basis for vendoring/distribution.
- **Risks:** None technical; compliance required in redistributed artifacts.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/MAINTAINERS`
- **Purpose:** Upstream maintainer contacts.
- **Integration role:** Escalation path for issues/security/upstream patches.
- **Risks:** Staleness over time.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/README.md`
- **Purpose:** High-level package intro and usage pointers.
- **Important config:** Go >=1.20; install path `github.com/godbus/dbus/v5`; points to examples and pkg docs.
- **Integration role:** Consumer-facing API entry docs.
- **Risks:** States API “unstable”; downstream should expect upstream behavior drift.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/SECURITY.md`
- **Purpose:** Vulnerability reporting policy.
- **Important config:** Security fixes only for latest release; private GH advisory channel.
- **Integration role:** Security disclosure process for this dependency.
- **Risks:** “Best effort” support model may affect patch latency.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth.go`
- **Purpose:** Core SASL-like D-Bus auth handshake state machine.
- **Important symbols:** `AuthStatus`, `Auth` interface, `Conn.Auth`, `tryAuth`, `authReadLine`, `authWriteLine`.
- **Dependencies:** `Conn.transport`, auth mechanism implementations, unix-fd negotiation.
- **Integration role:** Required before `Hello()` on private conns; starts `inWorker()` after `BEGIN`.
- **Risks:** Heavy protocol branching; some invalid statuses panic; line-oriented parsing assumes strict peer framing.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth_anonymous.go`
- **Purpose:** ANONYMOUS auth mechanism implementation.
- **Important symbols:** `AuthAnonymous`, `authAnonymous`.
- **Integration role:** Optional low-security mechanism for permissive buses.
- **Risks:** Security-weak by design; returns `AuthError` on DATA flow.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth_default_other.go`
- **Purpose:** Non-Windows default auth selection.
- **Important config:** `getDefaultAuthMethods` => `EXTERNAL`.
- **Integration role:** Default path for Linux/BSD/macOS.
- **Risks:** Assumes EXTERNAL is available and accepted by bus.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth_default_windows.go`
- **Purpose:** Windows default auth selection.
- **Important config:** uses `DBUS_COOKIE_SHA1`.
- **Integration role:** Windows-specific fallback where EXTERNAL is not defaulted.
- **Risks:** Depends on keyring file availability and SHA1-era mechanism.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth_external.go`
- **Purpose:** EXTERNAL mechanism implementation.
- **Important symbols:** `AuthExternal`, `authExternal.FirstData`.
- **Dependencies:** hex-encodes user identity bytes.
- **Integration role:** Primary non-Windows auth method.
- **Risks:** Caller must supply correct user string (typically UID text).

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/auth_sha1_windows.go`
- **Purpose:** `DBUS_COOKIE_SHA1` mechanism (Windows build path).
- **Important symbols:** cookie lookup in `~/.dbus-keyrings`, challenge generation, SHA1 response.
- **Dependencies:** filesystem, `crypto/rand`, `crypto/sha1`, home-dir resolution.
- **Integration role:** Enables auth when EXTERNAL not used.
- **Risks:** Silent `nil` returns mask root errors; strict line parsing; SHA1 mechanism legacy/security tradeoff.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/call.go`
- **Purpose:** Lifecycle model for async/sync method calls.
- **Important symbols:** `Call` fields (`Done`, `Err`, `Body`, `ResponseSequence`, context cancel).
- **Dependencies:** `Store` conversion and `callTracker`.
- **Integration role:** Returned by `Object.Call/Go` and `Conn.Send`.
- **Risks:** Consumer must drain `Done`; context cancellation semantics are subtle.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/conn.go`
- **Purpose:** Central connection management, send/receive loop, routing, signal and call tracking.
- **Important symbols:** shared/session/system singleton funcs, `ConnOption` suite, `inWorker`, `sendMessageAndIfClosed`, trackers (`nameTracker`, `callTracker`, `serialGenerator`).
- **Dependencies:** transport registry, handler/signal handler interfaces, message codec, auth + hello.
- **Integration role:** Core runtime hub used by all high-level API paths.
- **Risks:** Concurrent system with many goroutines; misuse of shared conn APIs (`Auth/Hello/Close`) can break invariants; panic points on malformed internal expectations.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/conn_darwin.go`
- **Purpose:** macOS bus address discovery.
- **Important config:** `launchctl getenv DBUS_LAUNCHD_SESSION_BUS_SOCKET`; default system socket path `/opt/local/...`.
- **Dependencies:** external `launchctl`.
- **Integration role:** platform-specific address resolution for `ConnectSessionBus/SystemBus`.
- **Risks:** runtime env/tooling differences on macOS distributions.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/conn_other.go`
- **Purpose:** Non-darwin session bus discovery/bootstrap.
- **Important symbols:** `dbus-launch` path, `/run/user/<uid>/bus` and `dbus-session` probing.
- **Dependencies:** OS user lookup, filesystem, external command exec.
- **Integration role:** Session bus address resolution across Linux-like systems.
- **Risks:** Discovery heuristics distro-dependent; environment mutation via `os.Setenv`.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/conn_unix.go`
- **Purpose:** Unix-specific system-bus default and `*net.UnixConn` helpers.
- **Important symbols:** `DialUnix`, `ConnectUnix`, default `/var/run/dbus/system_bus_socket`.
- **Integration role:** Direct Unix socket integration and ready-to-use auth+hello helper.
- **Risks:** Build-tag excludes windows/solaris/darwin; assumes standard socket path unless env override.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/conn_windows.go`
- **Purpose:** Windows system-bus default address.
- **Important config:** default `tcp:host=127.0.0.1,port=12434`.
- **Integration role:** Address resolution for Windows system bus connect.
- **Risks:** Depends on external daemon bridge listening on that TCP endpoint.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/dbus.go`
- **Purpose:** Core type conversion/store utilities and D-Bus identifier validation.
- **Important symbols:** `Store`, reflection conversion helpers, `ObjectPath.IsValid`, alignment helpers, interface/member validators.
- **Dependencies:** reflection heavily, `Variant`.
- **Integration role:** Fundamental decoding/encoding bridge used across call handling.
- **Risks:** Reflection conversion errors can be runtime-only; struct field/tag behavior can surprise callers.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/decoder.go`
- **Purpose:** Wire-format decoder for D-Bus typed values.
- **Important symbols:** `decoder.Decode`, recursive `decode`, container depth checks, `stringConverter` zero-copy-ish optimization.
- **Dependencies:** signature parser/validator (`validSingle`, `typeFor`), unsafe string conversion.
- **Integration role:** Used by message decoding and Unix transport body parsing.
- **Risks:** Panic/recover control flow; malformed input can trigger errors frequently; unsafe string conversion requires careful lifetime assumptions.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/default_handler.go`
- **Purpose:** Default server-side method/signal handling and introspection support.
- **Important symbols:** `defaultHandler`, `exportedObj`, `exportedIntf`, `exportedMethod`, `defaultSignalHandler`.
- **Dependencies:** reflection for method invocation and nil-error detection.
- **Integration role:** Default implementation backing `Conn.Export*` and signal channel registration.
- **Risks:** Reflection invocation is runtime-fragile; fallback subtree lookup semantics can be non-obvious; asynchronous signal delivery may spawn goroutines under backpressure.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/doc.go`
- **Purpose:** Package-level API and type-conversion documentation.
- **Integration role:** Explains expected encode/decode semantics, especially structs and UnixFD handling.
- **Risks:** Documentation can drift from implementation details.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/encoder.go`
- **Purpose:** Wire-format encoder for D-Bus values with alignment handling.
- **Important symbols:** `encoder.Encode`, recursion depth guard, map/array size handling, UTF-8/null validation for strings.
- **Dependencies:** reflection, signatures/types, Unix FD index substitution.
- **Integration role:** Used by message sending path and header/body serialization.
- **Risks:** Panic/recover model; large inputs may panic (`array size limitation`); map key ordering not deterministic at protocol level unless consumer tolerant.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/escape.go`
- **Purpose:** Escape/unescape D-Bus address value components.
- **Important symbols:** `EscapeBusAddressValue`, `UnescapeBusAddressValue`, custom percent-encoding.
- **Dependencies:** `net/url` for unescape.
- **Integration role:** Address parsing/building (`getKey`, runtime discovery paths).
- **Risks:** Escape policy correctness is critical for exotic path/value bytes.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/export.go`
- **Purpose:** Server-side export and method-call dispatch machinery.
- **Important symbols:** canonical D-Bus errors, `Export*` APIs, `handleCall`, argument decode, name request/release APIs.
- **Dependencies:** default handler, reflection, `Store`, message send helpers.
- **Integration role:** Turns incoming method calls into Go method invocations and returns replies/errors.
- **Risks:** Only default handler supports export path; invalid user reply payloads fall back to error responses; reflection method signature constraints easy to misconfigure.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/match.go`
- **Purpose:** Match-rule DSL helpers for signal subscription.
- **Important symbols:** `MatchOption`, `WithMatch*`, `formatMatchOptions`.
- **Integration role:** Used by `Conn.AddMatchSignal*` and deprecated object-level helpers.
- **Risks:** Some helpers panic on invalid arg index (0..63 enforced).

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/message.go`
- **Purpose:** D-Bus message model + full encode/decode + header validation.
- **Important symbols:** `Message`, `Type`, `Flags`, `HeaderField`, `DecodeMessageWithFDs`, `EncodeToWithFDs`, `validateHeader`.
- **Dependencies:** encoder/decoder/store/signature utils.
- **Integration role:** Protocol boundary object used by transports and conn routing.
- **Risks:** Strict validation; size cap (`1<<27`) rejects huge messages; mismatched header/body signatures produce runtime errors.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/object.go`
- **Purpose:** Client-side remote object wrapper and convenience APIs.
- **Important symbols:** `BusObject`, `Object.createCall`, property helpers, deprecated signal match funcs.
- **Dependencies:** `Conn.SendWithContext`, message/signature builders.
- **Integration role:** Primary ergonomic API for consumers performing method calls/property ops.
- **Risks:** Panics for nil context/unbuffered channel; property name must be `iface.member`.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/sequence.go`
- **Purpose:** Monotonic sequence abstraction for receive-order tracking.
- **Important symbols:** `Sequence`, `NoSequence`, `sequenceGenerator`.
- **Integration role:** Annotates replies/signals with relative ordering.
- **Risks:** Single-process counter only; not a global ordering across connections.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/sequential_handler.go`
- **Purpose:** Alternative signal handler guaranteeing per-channel delivery order.
- **Important symbols:** `NewSequentialSignalHandler`, buffered internal queue goroutine.
- **Dependencies:** signal handler interfaces.
- **Integration role:** Drop-in for users who need strict signal ordering under slow consumers.
- **Risks:** Backpressure can grow in-memory queue; lifecycle correctness depends on proper `RemoveSignal`/close flow.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/server_interfaces.go`
- **Purpose:** Public contracts for handlers, server objects/interfaces/methods, error mapping, serial generation.
- **Important symbols:** `Handler`, `ServerObject`, `Interface`, `Method`, `SignalHandler`, `DBusError`, `SerialGenerator`.
- **Integration role:** Extensibility seam for custom routing, argument decode, signal delivery.
- **Risks:** Implementers must satisfy concurrency and type assumptions used elsewhere.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/sig.go`
- **Purpose:** Signature generation/parsing/validation and type mapping.
- **Important symbols:** `Signature`, `SignatureOf`, `ParseSignature`, `validSingle`, `typeFor`, depth tracking.
- **Dependencies:** reflection and D-Bus type constraints.
- **Integration role:** Shared by encoder/decoder/message validation/variant.
- **Risks:** Panics for unsupported types or excessive nesting; signature limits (<=255 bytes) enforced.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_darwin.go`
- **Purpose:** Darwin override for sending auth null byte.
- **Integration role:** Part of platform-specific auth bootstrap.
- **Risks:** Minimal; relies on basic write semantics.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_generic.go`
- **Purpose:** Transport adapter for generic `io.ReadWriteCloser` without Unix FD support.
- **Important symbols:** `nativeEndian` detection, `genericTransport.SendMessage`.
- **Dependencies:** message codec.
- **Integration role:** Fallback transport for TCP/generic streams.
- **Risks:** Rejects messages containing UnixFDs; endian detection uses `unsafe`.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_nonce_tcp.go`
- **Purpose:** Nonce-authenticated TCP transport (`nonce-tcp` scheme).
- **Important symbols/config:** requires `host`, `port`, `noncefile`; writes nonce bytes immediately after connect.
- **Dependencies:** tcp family resolver, filesystem nonce file.
- **Integration role:** Supports D-Bus nonce TCP addresses.
- **Risks:** nonce file handling errors fail connect; returned value uses `NewConn(socket)` (ready conn wrapper dependency).

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_tcp.go`
- **Purpose:** Plain TCP transport registration.
- **Important symbols:** `tcpFamily` (`tcp`, `tcp4`, `tcp6`), `newTcpTransport`.
- **Dependencies:** address key parsing and network dial.
- **Integration role:** Handles `tcp:` addresses in bus address strings.
- **Risks:** No built-in encryption/auth beyond outer D-Bus auth mechanism.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unix.go`
- **Purpose:** Unix socket transport with out-of-band FD passing support.
- **Important symbols:** `unixTransport`, `oobReader`, `ReadMessage`, `SendMessage`, `decodeMessageBody`.
- **Dependencies:** syscall control messages, message codec, UnixConn APIs.
- **Integration role:** Primary Linux/Unix transport path; enables SCM_RIGHTS FD transfer.
- **Risks:** Complex OOB parsing; FD index mismatch or truncated control data errors; subtle alignment/length correctness critical.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go`
- **Purpose:** DragonFlyBSD implementation for sending Unix credentials during auth null-byte phase.
- **Important symbols:** custom `Ucred`, `UnixCredentials`, `SendNullByte`.
- **Dependencies:** cgo for `struct ucred` size, syscall cmsghdr layout assumptions.
- **Integration role:** Platform auth compatibility for EXTERNAL-style handshake.
- **Risks:** Low-level ABI sensitivity; cgo dependency surface.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_freebsd.go`
- **Purpose:** FreeBSD credential control-message support for auth null byte.
- **Important symbols:** FreeBSD `cmsgcred`-compatible struct/size constants, `SendNullByte`.
- **Dependencies:** `golang.org/x/sys/unix`, syscall struct layout.
- **Integration role:** Required for credential-passing auth behavior on FreeBSD.
- **Risks:** Struct-size assumptions must track platform ABI.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_linux.go`
- **Purpose:** Linux credential send path using `syscall.UnixCredentials`.
- **Integration role:** Linux EXTERNAL auth bootstrap.
- **Risks:** Requires kernel/socket support for credential passing; short-write guarded.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_netbsd.go`
- **Purpose:** NetBSD null-byte send path without credential OOB payload.
- **Integration role:** Platform-specific auth handshake compatibility.
- **Risks:** Depends on server-side expectations; no explicit credential SCM payload.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_unixcred_openbsd.go`
- **Purpose:** OpenBSD null-byte send path without credential OOB payload.
- **Integration role:** Platform-specific auth bootstrap.
- **Risks:** Same as NetBSD variant.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/transport_zos.go`
- **Purpose:** z/OS null-byte send implementation.
- **Integration role:** Platform compatibility shim.
- **Risks:** Minimal in-file logic; broader z/OS transport assumptions external.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/variant.go`
- **Purpose:** D-Bus `Variant` representation, formatting, parsing entrypoint.
- **Important symbols:** `Variant`, `MakeVariant`, `ParseVariant`, `Store`, `String`.
- **Dependencies:** signature inference, variant lexer/parser, reflection.
- **Integration role:** Central for dynamic typed values in headers/body and APIs.
- **Risks:** `MakeVariant` panics on unsupported types; string formatting may be ambiguous without explicit type tags.

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/variant_lexer.go`
- **Purpose:** Lexer for GVariant-like textual syntax.
- **Important symbols:** token types, `varLex*` state machine, type keyword map.
- **Dependencies:** UTF-8 rune scanning, signature parsing for `@type`.
- **Integration role:** Front-end for `ParseVariant`.
- **Risks:** Syntax edge cases can produce lexer errors; type keyword map is curated (not exhaustive aliases).

## `sources/virtualization-containers/runc/vendor/github.com/godbus/dbus/v5/variant_parser.go`
- **Purpose:** Parser + AST for variant text; type inference and concrete value construction.
- **Important symbols:** `varNode` family (`numNode`, `stringNode`, `arrayNode`, `dictNode`, `variantNode`, `byteStringNode`), `varInfer`.
- **Dependencies:** reflection for typed container construction, signature validation.
- **Integration role:** Converts textual variant expressions into runtime `Variant` values.
- **Risks:** Inference can fail on ambiguous empty containers; parse/type mismatch errors surface late depending on annotations.

**Study notes across this group**
- Core runtime centers on `Conn` + `transport` + `Message` codec + signature/type conversion.
- Error handling often uses panic/recover internally for codec speed; call sites translate to returned errors.
- Platform files are mostly about address discovery and auth null-byte credential behavior; these are common portability fault lines.
- Signal delivery has two behavior modes (`default` best-effort async vs `sequential` ordered); choose explicitly based on backpressure/order requirements.

