# Research: sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go

Source group: `group-028869-8bbe931724b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/CONTRIBUTING.md`
- **Purpose:** Contributor workflow and commit-message conventions for `godbus/dbus`.
- **Important symbols/config:** Commit format `<subsystem>: <what changed>` + blank line + rationale + footer; subject length and wrapping limits.
- **Dependencies/integration:** Process document tied to repo README/tests/PR flow.
- **Risks:** Non-compliant commit messages and missing tests reduce maintainability/review quality.
- **Study notes:** Treat as governance metadata for vendored source provenance, not runtime behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/LICENSE`
- **Purpose:** Simplified BSD (2-clause style) license grant/disclaimer.
- **Important symbols/config:** Redistribution conditions for source/binary + warranty/liability disclaimer.
- **Dependencies/integration:** Governs legal reuse of vendored package in containerd tree.
- **Risks:** Distribution must preserve notices; compliance obligations for downstream packaging.
- **Study notes:** Confirms permissive licensing suitable for vendoring.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/MAINTAINERS`
- **Purpose:** Lists upstream maintainers/contact handles.
- **Important symbols/config:** Human ownership metadata only.
- **Dependencies/integration:** Useful for escalation/upstream patch routing.
- **Risks:** May become stale in vendored copy.
- **Study notes:** Keep in mind for source archaeology and patch attribution.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/README.md`
- **Purpose:** High-level package overview, install/use pointers, feature list.
- **Important symbols/config:** Requires Go 1.12+ (historical), API instability warning, links to examples/docs.
- **Dependencies/integration:** Frames expectations for client API (`channels`, async calls, introspection/property helpers).
- **Risks:** Vendored copy may lag current upstream docs and compatibility statements.
- **Study notes:** Good orientation before reading internals (`auth`, `conn`, `message`, `variant` paths).

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/auth.go`
- **Purpose:** Implements D-Bus SASL-like auth handshake orchestration on `Conn`.
- **Important symbols/config:** `Auth` interface, `AuthStatus` (`AuthOk/AuthContinue/AuthError`), state machine (`waitingForData/Ok/Reject`), `Conn.Auth`, `tryAuth`, line protocol helpers.
- **Dependencies/integration:** Uses transport raw I/O (`SendNullByte`, `authReadLine`, `authWriteLine`), default methods from `AuthExternal` + `AuthCookieSha1`; starts `conn.inWorker()` after `BEGIN`.
- **Risks:** Strict protocol parsing can fail on malformed peer responses; several `panic` paths on invalid internal state assumptions.
- **Study notes:** Core gate before `Hello`; also negotiates Unix FD support via `NEGOTIATE_UNIX_FD`.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/auth_anonymous.go`
- **Purpose:** ANONYMOUS auth mechanism implementation.
- **Important symbols/config:** `AuthAnonymous`, `authAnonymous.FirstData()` returns mechanism name and `AuthOk`; `HandleData` always `AuthError`.
- **Dependencies/integration:** Plugged into `Conn.Auth` as optional mechanism.
- **Risks:** Typically low-trust mode; server policy may reject.
- **Study notes:** Minimal mechanism wrapper for environments permitting anonymous bus auth.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/auth_external.go`
- **Purpose:** EXTERNAL mechanism (UID-based) implementation.
- **Important symbols/config:** `AuthExternal(user)`, hex-encodes user in `FirstData`, no follow-up data handling.
- **Dependencies/integration:** Default-first mechanism in `Conn.Auth(nil)` path.
- **Risks:** Depends on peer accepting EXTERNAL and credential semantics of transport.
- **Study notes:** Fast-path auth on Unix sockets with peer creds.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/auth_sha1.go`
- **Purpose:** `DBUS_COOKIE_SHA1` challenge-response auth.
- **Important symbols/config:** `AuthCookieSha1`, cookie lookup in `~/.dbus-keyrings/<context>`, client challenge generation, SHA-1 of `server:client:cookie`.
- **Dependencies/integration:** Uses `os`, `bufio`, `crypto/rand`, `sha1`, `hex`; fallback mechanism after EXTERNAL.
- **Risks:** SHA-1 is legacy; file parsing returns generic failure (`nil`) on many conditions; assumes keyring file format strictness.
- **Study notes:** Important for compatibility with buses not accepting EXTERNAL.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/call.go`
- **Purpose:** Represents lifecycle/result of async method invocation.
- **Important symbols/config:** `Call` fields (`Done`, `Err`, `Body`, `ResponseSequence`, context canceler), `Store`, `done`.
- **Dependencies/integration:** Used by `Conn.send`, `callTracker`, and `Object.Call/Go`.
- **Risks:** Consumer must drain/use `Done`; misuse can leak goroutines or block call completion channels.
- **Study notes:** `ResponseSequence` gives ordering relative to other messages on same connection.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/conn.go`
- **Purpose:** Central connection management, send/receive loops, bus helpers, options, trackers.
- **Important symbols/config:** Shared/session/system singletons, `ConnOption` set (`WithAuth`, interceptors, handlers, context), `inWorker`, `send`, `outputHandler`, `serialGenerator`, `nameTracker`, `callTracker`.
- **Dependencies/integration:** Orchestrates transport, auth, hello, message dispatch (`handleReply`, `handleSignal`, `handleCall`), signal routing and bus-name bookkeeping.
- **Risks:** Concurrency-heavy code paths; panic-on-type-assert assumptions in message headers/body; eavesdrop mode bypasses normal dispatch and can drop messages if channel not writable.
- **Study notes:** Primary integration hub; understand this file first for runtime behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/conn_darwin.go`
- **Purpose:** macOS-specific session/system bus address discovery.
- **Important symbols/config:** Uses `launchctl getenv DBUS_LAUNCHD_SESSION_BUS_SOCKET`; default system path `/opt/local/.../system_bus_socket`.
- **Dependencies/integration:** Called by `getSessionBusAddress`/`ConnectSystemBus` flow.
- **Risks:** Fails when launchd var absent; hardcoded default may not match all macOS installs.
- **Study notes:** `tryDiscoverDbusSessionBusAddress` is intentionally no-op on Darwin.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/conn_other.go`
- **Purpose:** Non-Darwin session bus discovery/autolaunch logic.
- **Important symbols/config:** Runs `dbus-launch`; discovery from `/run/user/<uid>/bus` or `dbus-session`; `execCommand` var for testability.
- **Dependencies/integration:** Supports `getSessionBusAddress` fallback path.
- **Risks:** Environment/file-layout assumptions are distro-dependent; uses deprecated `ioutil.ReadFile`.
- **Study notes:** Key portability layer for Linux/Unix user sessions.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/conn_unix.go`
- **Purpose:** Default system bus address on Unix-like non-Windows/Solaris/Darwin.
- **Important symbols/config:** `DBUS_SYSTEM_BUS_ADDRESS` override; fallback `/var/run/dbus/system_bus_socket`.
- **Dependencies/integration:** Used by `ConnectSystemBus`.
- **Risks:** Path assumption may differ across systems/containers.
- **Study notes:** Tiny but critical for default connection behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/conn_windows.go`
- **Purpose:** Windows system bus address defaults.
- **Important symbols/config:** Env override + default `tcp:host=127.0.0.1,port=12434`.
- **Dependencies/integration:** `ConnectSystemBus` on Windows.
- **Risks:** Requires external D-Bus daemon on expected TCP endpoint.
- **Study notes:** No Unix-credential path, TCP-centric setup.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/dbus.go`
- **Purpose:** Core type conversion/storage utilities and low-level validators.
- **Important symbols/config:** `Store`, recursive `store*` helpers, `InvalidTypeError`, `ObjectPath.IsValid`, alignment rules, interface/member validators.
- **Dependencies/integration:** Used across decoder/message/call/property paths to map wire values into Go structures.
- **Risks:** Reflection-heavy conversions can fail at runtime with type-mismatch errors; silent assumptions around struct field ordering/tags.
- **Study notes:** Essential for understanding how decoded `[]interface{}` becomes typed Go values.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/decoder.go`
- **Purpose:** Binary D-Bus wire decoder with alignment and signature-driven dispatch.
- **Important symbols/config:** `decoder.Decode`, `decode` switch over type chars, depth limits, FD index handling, `FormatError`, `sigByteSize`.
- **Dependencies/integration:** Invoked by `DecodeMessage` and unix transport FD flows.
- **Risks:** Panic/recover pattern for control flow; malformed inputs map to format errors; recursion limits protect against deep container abuse.
- **Study notes:** Mirror image of `encoder.go`; depth and alignment behavior are key correctness points.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/default_handler.go`
- **Purpose:** Default server-side method/signal dispatch implementations.
- **Important symbols/config:** `defaultHandler`, exported object/interface/method wrappers, introspection interface injection, `defaultSignalHandler`.
- **Dependencies/integration:** Used unless custom `Handler`/`SignalHandler` supplied via options; tied to `Export*` and `Conn.handleCall`.
- **Risks:** Reflection call path can panic if argument wiring mismatches; deferred signal delivery spawns goroutines under backpressure.
- **Study notes:** Subtree fallback export logic is important for path-based service APIs.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/doc.go`
- **Purpose:** Package-level behavior contract and type mapping docs.
- **Important symbols/config:** Conversion rules, struct/tag behavior, Unix FD semantics.
- **Dependencies/integration:** Explains why `Store`, `SignatureOf`, `SupportsUnixFDs` behave as implemented.
- **Risks:** Documentation may diverge from current code if vendored snapshot ages.
- **Study notes:** Useful reference when debugging type/signature mismatches.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/encoder.go`
- **Purpose:** Binary D-Bus wire encoder with alignment and container handling.
- **Important symbols/config:** `encoder.Encode`, per-kind encoding, depth/array-size limits, FD substitution to indices.
- **Dependencies/integration:** Used by `Message.EncodeTo*`, `CountFds`, and transport send paths.
- **Risks:** Panics converted to errors; invalid UTF-8/null in strings rejected; maps iterate in Go-randomized key order (wire order non-deterministic but valid).
- **Study notes:** Alignment math (`padding`, `newEncoderAtOffset`) is critical for protocol correctness.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/escape.go`
- **Purpose:** Escape/unescape address values per D-Bus address spec.
- **Important symbols/config:** `EscapeBusAddressValue`, `UnescapeBusAddressValue`, byte-class rules.
- **Dependencies/integration:** Used by bus address parsing/discovery (`getKey`, session address discovery).
- **Risks:** Escaping policy is strict byte-based; misuse can break transport address parsing.
- **Study notes:** Optimized for low-allocation on short strings.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/export.go`
- **Purpose:** Server-side method export, invocation handling, and standard D-Bus error mapping.
- **Important symbols/config:** `Export*` variants, `handleCall`, error constants/helpers, `Sender` injection, method-table export, name request/release wrappers.
- **Dependencies/integration:** Works with `defaultHandler` and `Conn.inWorker` method-call branch.
- **Risks:** Export APIs require default handler type; invalid replies are dropped with stderr log; reflection constraints on method signatures.
- **Study notes:** Understand `standardMethodArgumentDecode` to reason about signature/argument errors.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/homedir.go`
- **Purpose:** Resolve current user home directory for auth cookie lookup.
- **Important symbols/config:** `getHomeDir` with `HOME` env first, then `user.Current()`, fallback `/`.
- **Dependencies/integration:** Used by default `AuthCookieSha1` setup.
- **Risks:** Static linking/cgo/nss caveats can affect `user.Current()` reliability.
- **Study notes:** Small helper but influences auth behavior on unusual runtime setups.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/match.go`
- **Purpose:** Build D-Bus match-rule strings for signal routing.
- **Important symbols/config:** `MatchOption`, `WithMatch*` constructors, `formatMatchOptions`, arg index range checks.
- **Dependencies/integration:** Used by `Conn.AddMatchSignal*` and deprecated object-level variants.
- **Risks:** Options are string-concatenated without escaping helpers; invalid values can produce bus-side parse errors.
- **Study notes:** Encapsulates routing filters but leaves semantic validity to caller/bus daemon.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/message.go`
- **Purpose:** D-Bus message model plus full encode/decode/validate/stringify.
- **Important symbols/config:** `Message`, `Type`, `Flags`, `HeaderField`, `DecodeMessage*`, `EncodeTo*`, `validateHeader`, `CountFds`.
- **Dependencies/integration:** Core wire object used by transports, conn send/receive, call/export paths.
- **Risks:** Validation is strict; malformed/oversized messages rejected; body requires signature header when non-empty.
- **Study notes:** Central protocol boundary; combines structural checks with semantic name/path checks.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/object.go`
- **Purpose:** Client-side remote object abstraction.
- **Important symbols/config:** `BusObject` interface, `Object.createCall`, `Call/Go` sync/async variants, property helpers, deprecated signal match wrappers.
- **Dependencies/integration:** Builds method-call `Message` and delegates to `Conn.SendWithContext`.
- **Risks:** Panics on nil context/unbuffered channels via lower layers; property names must be `interface.member`.
- **Study notes:** Thin convenience wrapper around message construction and call tracking.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/sequence.go`
- **Purpose:** Monotonic sequence IDs for received message ordering metadata.
- **Important symbols/config:** `Sequence`, `NoSequence`, `sequenceGenerator`.
- **Dependencies/integration:** Used in `Conn.inWorker` and `Call.ResponseSequence`.
- **Risks:** In-memory only; no persistence across reconnects.
- **Study notes:** Helpful for deterministic ordering in consumers handling mixed replies/signals.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/sequential_handler.go`
- **Purpose:** Alternate signal handler guaranteeing per-channel delivery order.
- **Important symbols/config:** `NewSequentialSignalHandler`, queueing goroutine per registered channel (`bufferSignals`).
- **Dependencies/integration:** Plug in via `WithSignalHandler`.
- **Risks:** Unbounded in-memory queue if consumer channel is slow/stalled.
- **Study notes:** Tradeoff vs default handler: ordering guarantees for potential memory/backpressure cost.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/server_interfaces.go`
- **Purpose:** Interface contracts for handlers, exported methods, signal delivery, custom errors, serial generation.
- **Important symbols/config:** `Handler`, `ServerObject`, `Interface`, `Method`, `ArgumentDecoder`, `SignalHandler`, `DBusError`, `SerialGenerator`.
- **Dependencies/integration:** Defines extension points used throughout `conn`, `export`, default handlers.
- **Risks:** Custom implementations must obey concurrency and type expectations to avoid runtime panics.
- **Study notes:** Best entry point for understanding pluggable architecture.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/sig.go`
- **Purpose:** Signature parsing/validation/inference and Go-type mapping.
- **Important symbols/config:** `Signature`, `SignatureOf`, `ParseSignature`, `validSingle`, `typeFor`, depth counters.
- **Dependencies/integration:** Used by encoder/decoder/message validation/variant parsing.
- **Risks:** Many helpers panic on invalid/unrepresentable types; signature length/depth limits enforced.
- **Study notes:** This file is the type-system backbone of the library.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_darwin.go`
- **Purpose:** Darwin-specific null-byte auth prelude write.
- **Important symbols/config:** `unixTransport.SendNullByte` writes a single `0` byte.
- **Dependencies/integration:** Called at start of `Conn.Auth`.
- **Risks:** No credential SCM attachment here; relies on platform semantics.
- **Study notes:** Contrast with Unix-cred variants on Linux/*BSD.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_generic.go`
- **Purpose:** Generic transport wrapper for plain `io.ReadWriteCloser`.
- **Important symbols/config:** Endianness detection, no-ops for Unix FD support, `ReadMessage`/`SendMessage`.
- **Dependencies/integration:** Used by `NewConn` and as fallback transport implementation.
- **Risks:** Rejects messages carrying Unix FDs; not suitable when FD passing needed.
- **Study notes:** Clean abstraction for non-Unix-ancillary channels.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_nonce_tcp.go`
- **Purpose:** `nonce-tcp` transport dialing plus noncefile handshake.
- **Important symbols/config:** Requires `host`, `port`, `noncefile`; writes nonce bytes immediately after connect.
- **Dependencies/integration:** Registered in `transports` map at init; family selection via `tcpFamily`.
- **Risks:** Reads nonce from filesystem (permission/existence sensitivity); plaintext TCP transport semantics.
- **Study notes:** Specialized transport used by some D-Bus setups.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_tcp.go`
- **Purpose:** Standard TCP transport constructor.
- **Important symbols/config:** `tcpFamily` (`tcp/tcp4/tcp6`) based on `family` key; requires host+port.
- **Dependencies/integration:** Registered transport for `tcp:` addresses.
- **Risks:** No built-in encryption/auth beyond D-Bus auth mechanism.
- **Study notes:** Works cross-platform where Unix sockets unavailable.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unix.go`
- **Purpose:** Unix socket transport including Unix FD OOB receive/send.
- **Important symbols/config:** `unixTransport`, `oobReader`, address parsing (`path` vs `abstract`), `ReadMessage` FD extraction, `SendMessage` FD rights via `WriteMsgUnix`.
- **Dependencies/integration:** Registered `unix` transport; heavily used on Linux desktops/servers.
- **Risks:** Complex OOB parsing and index substitution paths; malformed ancillary data errors; FD passing requires prior negotiation.
- **Study notes:** Most critical transport implementation for container/host Linux scenarios.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go`
- **Purpose:** DragonFly BSD implementation of credentialed null-byte send.
- **Important symbols/config:** Local `Ucred`, SCM_CREDS control message helpers, `SendNullByte` with OOB creds.
- **Dependencies/integration:** Platform-specific override for auth prelude.
- **Risks:** cgo/syscall ABI coupling; credential structure mismatch risks on platform changes.
- **Study notes:** Mirrors Linux idea where peer credentials back EXTERNAL auth.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_freebsd.go`
- **Purpose:** FreeBSD credentialed null-byte send implementation.
- **Important symbols/config:** Similar to DragonFly variant, with FreeBSD-aligned cmsg alignment and `Ucred`.
- **Dependencies/integration:** Used by `unixTransport.SendNullByte` on FreeBSD builds.
- **Risks:** cgo dependency and kernel ABI assumptions.
- **Study notes:** Platform portability shim for EXTERNAL-style credential auth.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_linux.go`
- **Purpose:** Linux credentialed null-byte send using `syscall.UnixCredentials`.
- **Important symbols/config:** `SendNullByte` attaches `syscall.Ucred` OOB data.
- **Dependencies/integration:** Standard Linux path for auth prelude.
- **Risks:** Short-write/OOB mismatch yields immediate auth setup failure.
- **Study notes:** Simpler than BSD versions due to stdlib support.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_netbsd.go`
- **Purpose:** NetBSD null-byte prelude without explicit credentials.
- **Important symbols/config:** `WriteMsgUnix` of single byte, checks `n == 1`.
- **Dependencies/integration:** Platform-specific auth-prelude behavior.
- **Risks:** Credential semantics delegated to OS defaults/socket policy.
- **Study notes:** Minimal implementation compared to Linux/BSD SCM_CREDS variants.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_unixcred_openbsd.go`
- **Purpose:** OpenBSD null-byte prelude without explicit credentials.
- **Important symbols/config:** Same pattern as NetBSD variant.
- **Dependencies/integration:** Build-target override for auth setup.
- **Risks:** As above, no explicit credential control message.
- **Study notes:** Lightweight platform compatibility layer.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/transport_zos.go`
- **Purpose:** z/OS-specific `SendNullByte` implementation.
- **Important symbols/config:** Writes literal zero byte via `Write`.
- **Dependencies/integration:** Auth prelude for z/OS builds.
- **Risks:** No Unix FD/credential-specific handling.
- **Study notes:** Another platform shim for shared auth flow.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/variant.go`
- **Purpose:** D-Bus `Variant` type, text parse/format helpers, typed storage.
- **Important symbols/config:** `Variant{sig,value}`, `MakeVariant`, `ParseVariant`, `String`, `Store`.
- **Dependencies/integration:** Uses signature engine and parser/lexer; appears in message headers/bodies and conversion routines.
- **Risks:** `MakeVariant` panics for unsupported types; formatted output ambiguity handled with explicit `@sig` annotations.
- **Study notes:** Key abstraction when dealing with dynamic D-Bus payloads.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/variant_lexer.go`
- **Purpose:** Tokenizer for GVariant-like textual syntax.
- **Important symbols/config:** Token types (`tokNumber`, `tokType`, `tokByteString`, delimiters), state-machine lex functions.
- **Dependencies/integration:** Front-end for `variant_parser.go` in `ParseVariant`.
- **Risks:** Lexer emits error tokens for malformed input; type keyword map includes specific aliases only.
- **Study notes:** Handles annotations like `@signature` and raw type names.

### `sources/virtualization-containers/containerd/vendor/github.com/godbus/dbus/v5/variant_parser.go`
- **Purpose:** AST-based parser/inferencer/evaluator for variant text into typed Go values.
- **Important symbols/config:** `varNode` hierarchy (num/string/bool/array/dict/variant/bytestring), signature set intersection, `varInfer`, escape parsing.
- **Dependencies/integration:** Consumes lexer tokens; uses `Signature`, `typeFor`, reflection constructors.
- **Risks:** Complex inference can fail on ambiguous/empty literals without annotations; parser errors are runtime/user-input facing.
- **Study notes:** Strongly typed conversion pipeline from textual literals to D-Bus-compatible values.

