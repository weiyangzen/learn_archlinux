# Research: sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go

Source group: `group-027698-9b7cedcf4e08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/.cirrus.yml`
- Purpose: FreeBSD CI job definition.
- Important symbols/configuration: `freebsd-14-3`, installs `go125` and `dbus`, runs `dbus` service + `dbus-launch`, then `go125 test -v ./...`.
- Dependencies: Cirrus CI runtime, FreeBSD pkg repos, dbus daemon.
- Integration role: Verifies vendor library behavior on FreeBSD, especially auth/transport paths needing a live bus.
- Risks: Hard-pinned toolchain (`go125`) can lag upstream; CI depends on service startup behavior.
- Study notes: Good reference for reproducing FreeBSD test env locally.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/.golangci.yml`
- Purpose: Lint/format policy.
- Important symbols/configuration: enables `unconvert`, `unparam`; excludes `std-error-handling`; formatter `gofumpt`.
- Dependencies: `golangci-lint`, `gofumpt`.
- Integration role: Keeps vendored code style/static checks consistent with upstream.
- Risks: Narrow linter set may miss issues; exclusion preset can hide useful diagnostics.
- Study notes: Useful baseline if comparing local patches against upstream quality gates.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/CONTRIBUTING.md`
- Purpose: Contributor workflow and commit message format.
- Important symbols/configuration: `<subsystem>: <what changed>` + wrapped body/footer conventions.
- Dependencies: GitHub PR flow.
- Integration role: Process doc, not runtime.
- Risks: Mentions `master` and “rough convention”; may be partially outdated.
- Study notes: Commit format hints help trace subsystem intent in history.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/LICENSE`
- Purpose: Simplified BSD 2-clause style license text.
- Important symbols/configuration: redistribution conditions + warranty disclaimer.
- Dependencies: None.
- Integration role: Governs legal reuse of vendored package.
- Risks: Compliance risk if notices are stripped in redistribution.
- Study notes: Confirms permissive licensing for vendor inclusion.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/MAINTAINERS`
- Purpose: Maintainer contact list.
- Important symbols/configuration: three named maintainers with emails/handles.
- Dependencies: None.
- Integration role: Escalation path for upstream issues/security coordination.
- Risks: Contact staleness over time.
- Study notes: Useful for provenance and patch-routing research.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/README.md`
- Purpose: High-level package overview and usage pointers.
- Important symbols/configuration: Go `1.20+`, package `github.com/godbus/dbus/v5`, API instability note.
- Dependencies: D-Bus runtime and Go modules.
- Integration role: Entry point for consumers; links examples and docs.
- Risks: “API unstable” warning implies vendor drift risk for downstream code.
- Study notes: Confirms scope: native protocol implementation + introspection/property helpers.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/SECURITY.md`
- Purpose: Security reporting policy.
- Important symbols/configuration: only latest release supported; private advisory reporting.
- Dependencies: GitHub security advisories workflow.
- Integration role: Defines vulnerability disclosure path.
- Risks: Best-effort volunteer response may extend fix timelines.
- Study notes: Important for triage expectations in downstream products.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth.go`
- Purpose: Core D-Bus auth conversation state machine.
- Important symbols/configuration: `AuthStatus`, `authState`, `Conn.Auth`, `tryAuth`, `authReadLine`, `authWriteLine`.
- Dependencies: `Conn.transport`, default auth providers, UNIX FD negotiation (`NEGOTIATE_UNIX_FD`).
- Integration role: Required pre-`Hello` handshake for private connections; enables `inWorker` on success.
- Risks: Panics on impossible states; strict protocol parsing may fail on nonconforming daemons; short-write handling is explicit.
- Study notes: Key file for debugging connection bring-up and auth fallback behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth_anonymous.go`
- Purpose: Implements `ANONYMOUS` auth mechanism.
- Important symbols/configuration: `AuthAnonymous`, `authAnonymous.FirstData/HandleData`.
- Dependencies: `Auth` interface from `auth.go`.
- Integration role: Optional mechanism for permissive buses/testing.
- Risks: Inherently weak identity semantics.
- Study notes: Minimal implementation; always `AuthOk` initially, rejects any `DATA`.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth_default_other.go`
- Purpose: Non-Windows default auth selection.
- Important symbols/configuration: build tag `!windows`; default `[AuthExternal(user)]`.
- Dependencies: `AuthExternal`.
- Integration role: Chooses safe OS-default mechanism in `Conn.Auth(nil)`.
- Risks: No cookie fallback on these platforms in default path.
- Study notes: Explains why Linux/*BSD default auth is EXTERNAL-only.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth_default_windows.go`
- Purpose: Windows default auth selection.
- Important symbols/configuration: default `[AuthCookieSha1(user, getHomeDir())]`.
- Dependencies: `AuthCookieSha1`, `getHomeDir`.
- Integration role: Windows-specific fallback since EXTERNAL credentials flow differs.
- Risks: Depends on keyring file availability.
- Study notes: Important for cross-platform behavior diffs.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth_external.go`
- Purpose: EXTERNAL mechanism implementation.
- Important symbols/configuration: `AuthExternal`, hex-encoding of user ID.
- Dependencies: `encoding/hex`, `Auth` interface.
- Integration role: Primary auth path on Unix-like systems.
- Risks: Assumes server expects authz-id in hex and can map provided user string.
- Study notes: Small, deterministic mechanism with no challenge round trips.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/auth_sha1_windows.go`
- Purpose: `DBUS_COOKIE_SHA1` auth for Windows.
- Important symbols/configuration: challenge decode, cookie lookup in `~/.dbus-keyrings`, SHA-1 response, random client challenge.
- Dependencies: filesystem keyring, `crypto/rand`, `crypto/sha1`.
- Integration role: Windows default auth backend.
- Risks: Uses SHA-1 (protocol-defined but legacy); brittle file parsing returns generic auth failure; no detailed error propagation.
- Study notes: `HandleData` and `getCookie` are primary failure points when Windows auth breaks.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/call.go`
- Purpose: Represents async/sync method call lifecycle.
- Important symbols/configuration: `Call` fields (`Done`, `Err`, `Body`, `ResponseSequence`, context cancel hooks), `Store`, `done`.
- Dependencies: `Store` conversion logic, `context`.
- Integration role: Returned by `Object.Call/Go` and completed by `callTracker`.
- Risks: Caller must provide buffered channel for custom `Done`; context cancellation timing affects completion.
- Study notes: `ResponseSequence` enables relative ordering with signals/replies.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/conn.go`
- Purpose: Main connection management, message routing, lifecycle, shared/private bus helpers.
- Important symbols/configuration: `Conn`, `Connect/Dial`, options (`WithAuth`, interceptors, handlers), `inWorker`, trackers (`nameTracker`, `callTracker`), `serialGenerator`.
- Dependencies: transport registry, auth module, handlers, object/message layers.
- Integration role: Central orchestrator for auth, hello, send/receive, signal delivery, export-call dispatch.
- Risks: Panics on certain malformed signal bodies; eavesdrop channel drops on backpressure; multi-goroutine complexity around close/send paths.
- Study notes: Start here for end-to-end flow: `Connect` -> `Auth` -> `Hello` -> `inWorker`.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/conn_darwin.go`
- Purpose: macOS-specific session/system bus address discovery.
- Important symbols/configuration: `launchctl getenv DBUS_LAUNCHD_SESSION_BUS_SOCKET`, default system socket under `/opt/local/...`.
- Dependencies: `os/exec`, environment vars.
- Integration role: Platform adapter used by `ConnectSessionBus`/`ConnectSystemBus`.
- Risks: Strongly tied to launchd/MacPorts conventions; empty output yields hard failure.
- Study notes: `tryDiscoverDbusSessionBusAddress` intentionally returns empty on Darwin.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/conn_other.go`
- Purpose: Non-Darwin session bus discovery/autolaunch helpers.
- Important symbols/configuration: `dbus-launch` parsing, `/run/user/<uid>/bus` and `dbus-session` discovery.
- Dependencies: `os/exec`, `os/user`, filesystem.
- Integration role: Fills `DBUS_SESSION_BUS_ADDRESS` when missing.
- Risks: Parsing assumptions on `dbus-launch` output; user lookup/runtime dir can fail in constrained environments.
- Study notes: Discovery-first strategy avoids unnecessary autolaunch.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/conn_unix.go`
- Purpose: Unix (non-windows/solaris/darwin) system bus defaults and UnixConn adapters.
- Important symbols/configuration: default `/var/run/dbus/system_bus_socket`, `DialUnix`, `ConnectUnix`.
- Dependencies: `net.UnixConn`, unix transport.
- Integration role: Convenience APIs for already-open Unix sockets.
- Risks: `ConnectUnix` still requires successful auth/hello; failure closes connection.
- Study notes: Mirrors generic `Connect` flow but with preexisting socket.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/conn_windows.go`
- Purpose: Windows system bus address default.
- Important symbols/configuration: default `tcp:host=127.0.0.1,port=12434`, env override.
- Dependencies: environment only.
- Integration role: Platform-specific address provider.
- Risks: Assumes local TCP daemon convention; may not match all Windows setups.
- Study notes: No session discovery logic here; only system bus helper.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/dbus.go`
- Purpose: Core type helpers, `Store` conversion engine, validation utilities.
- Important symbols/configuration: reflect type singletons, `InvalidTypeError`, recursive `store*` functions, `ObjectPath.IsValid`, alignment/key/interface/member validators.
- Dependencies: reflection-heavy conversion logic used across decode/call/property APIs.
- Integration role: Glue between decoded wire values and user Go types.
- Risks: Reflection conversions can fail at runtime with opaque mismatches; struct field filtering impacts compatibility.
- Study notes: Critical for understanding why `Call.Store` succeeds/fails.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/decoder.go`
- Purpose: D-Bus wire decoder with alignment/container-depth handling.
- Important symbols/configuration: `decoder.Decode/decode`, `FormatError`, 64-depth guard, `stringConverter` optimization using `unsafe.String`.
- Dependencies: signature parser/validator (`validSingle`, `typeFor`), reflection for arrays/maps.
- Integration role: Used by message decoding and unix transport body parsing.
- Risks: Panic/recover control flow; malformed input can trigger many parse branches; unsafe string optimization depends on buffer lifecycle correctness.
- Study notes: Performance-sensitive path; good target for profiling/parsing bugs.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/default_handler.go`
- Purpose: Default server-side method/signal handlers and introspection support.
- Important symbols/configuration: `defaultHandler`, `defaultSignalHandler`, `exportedObj/exportedIntf/exportedMethod`, subtree fallback, non-blocking signal delivery with goroutine fallback.
- Dependencies: reflection method invocation, handler interfaces.
- Integration role: Backing implementation for `Export*`, `Signal`, and incoming method call dispatch.
- Risks: Reflection invocation errors surface late; deferred signal goroutines can grow under sustained slow consumers.
- Study notes: Understand subtree matching and default introspection injection here.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/doc.go`
- Purpose: Package-level API and type-system documentation.
- Important symbols/configuration: conversion matrix, struct field rules, Unix FD behavior guidance.
- Dependencies: None (docs).
- Integration role: Semantic contract for encoder/decoder/store/export behavior.
- Risks: If code drifts from docs, consumers may make wrong assumptions.
- Study notes: Best quick reference before tracing encode/decode internals.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/encoder.go`
- Purpose: D-Bus wire encoder with alignment, size checks, and FD index mapping.
- Important symbols/configuration: `encoder.Encode/encode`, depth limit 64, array size guard `1<<26`, UTF-8/null checks, variant/map/struct encoding.
- Dependencies: reflection, `Signature`/type helpers, native endian path in message layer.
- Integration role: Core outbound serialization used by `Message.EncodeTo*`.
- Risks: Panic/recover control flow; map iteration nondeterministic order (protocol-valid but can affect reproducibility).
- Study notes: Pair with decoder for round-trip reasoning and bug isolation.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/escape.go`
- Purpose: Escape/unescape D-Bus address values.
- Important symbols/configuration: `EscapeBusAddressValue`, `UnescapeBusAddressValue`, byte-level whitelist.
- Dependencies: `net/url` for unescape.
- Integration role: Used when parsing/building transport addresses, especially runtime-discovered paths.
- Risks: Any mismatch with spec escaping rules can break connection strings.
- Study notes: Includes small allocation optimization for short strings.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/export.go`
- Purpose: Server-side export/call dispatch utilities plus name management helpers.
- Important symbols/configuration: standard error values, `Export*` family, `handleCall`, `Emit`, `RequestName/ReleaseName`.
- Dependencies: default handler, reflection, message send path.
- Integration role: Bridges incoming method calls to Go methods and emits replies/errors/signals.
- Risks: Invalid method signatures silently excluded from export; some error logging writes to stderr; reply building depends on valid return signatures.
- Study notes: Key file for service implementation semantics and D-Bus error mapping.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/match.go`
- Purpose: Build signal match-rule fragments.
- Important symbols/configuration: `MatchOption`, `formatMatchOptions`, `WithMatch*` helpers, arg index range checks (0..63) panic on invalid.
- Dependencies: string formatting only.
- Integration role: Consumed by `Conn.AddMatchSignal` and deprecated object-level match helpers.
- Risks: Rule values are string-concatenated; malformed values can produce invalid bus rules.
- Study notes: Thin abstraction over D-Bus routing syntax.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/message.go`
- Purpose: Message model, validation, encoding/decoding wrappers, and string formatting.
- Important symbols/configuration: `Message`, `Flags`, `Type`, `HeaderField`, `requiredFields`, `validateHeader`, `EncodeToWithFDs`, `DecodeMessageWithFDs`.
- Dependencies: encoder/decoder, signature/type validators, native endianness.
- Integration role: Protocol boundary object used by transports and connection layer.
- Risks: Strict validation rejects malformed/partial peer messages; length limits (`1<<27`) hard-fail large messages.
- Study notes: Primary spot for protocol correctness checks and observability (`String()`).

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/object.go`
- Purpose: Client-side proxy for remote D-Bus objects.
- Important symbols/configuration: `BusObject` interface, `Object.createCall`, property helpers, deprecated object-level match helpers.
- Dependencies: `Conn.SendWithContext`, message/signature constructors.
- Integration role: High-level API most consumers call (`Call`, `Go`, `GetProperty`, `SetProperty`).
- Risks: Panics on nil context in `GoWithContext`; property string parsing is strict `iface.member`.
- Study notes: Method name parsing uses last dot as interface/member delimiter.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/sequence.go`
- Purpose: Monotonic sequence IDs for receive ordering metadata.
- Important symbols/configuration: `Sequence`, `NoSequence`, `sequenceGenerator.next`.
- Dependencies: None.
- Integration role: Annotates call replies/signals with relative ordering independent of D-Bus serials.
- Risks: Not thread-safe alone; used within single reader goroutine contexts.
- Study notes: Starts at `1`; `0` reserved for “absent”.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/sequential_handler.go`
- Purpose: Signal handler variant guaranteeing per-channel ordered delivery.
- Important symbols/configuration: `NewSequentialSignalHandler`, per-channel `in` queue + `bufferSignals` goroutine.
- Dependencies: signal handler interfaces, sync primitives.
- Integration role: Alternative to default signal handler when order is more important than latency.
- Risks: Unbounded queue growth if receiver is slow/stalled.
- Study notes: Tradeoff is deterministic order vs potential memory pressure.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/server_interfaces.go`
- Purpose: Core server abstraction interfaces.
- Important symbols/configuration: `Handler`, `ServerObject`, `Interface`, `Method`, `ArgumentDecoder`, `SignalHandler`, `SerialGenerator`, `DBusError`, `Terminator`.
- Dependencies: None.
- Integration role: Contracts implemented by default and custom handlers.
- Risks: Mis-implementations can break dispatch semantics without compile-time behavior guarantees.
- Study notes: Read before authoring custom handler/signal backends.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/sig.go`
- Purpose: Signature generation, parsing, validation, and type mapping.
- Important symbols/configuration: `Signature`, `SignatureOf`, `ParseSignature`, `validSingle`, `depthCounter`, `typeFor`.
- Dependencies: reflection, D-Bus grammar utilities.
- Integration role: Shared by encoder/decoder/message validation/variant parsing.
- Risks: Panics for unsupported types in `SignatureOf`; depth/length limits can reject complex schemas.
- Study notes: Central for diagnosing “invalid signature/type mismatch” failures.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_darwin.go`
- Purpose: Darwin-specific null-byte send for unix transport.
- Important symbols/configuration: `SendNullByte` writes single `0` byte.
- Dependencies: `unixTransport` write path.
- Integration role: Auth bootstrap for EXTERNAL on macOS.
- Risks: No credential ancillary data unlike Linux/FreeBSD variants.
- Study notes: OS-specific behavior split across `transport_unixcred_*` files.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_generic.go`
- Purpose: Generic transport wrapper for non-UnixFD streams.
- Important symbols/configuration: `nativeEndian` detection via unsafe, `genericTransport`, UnixFD rejection in `SendMessage`.
- Dependencies: message encode/decode.
- Integration role: Used by `NewConn(io.ReadWriteCloser)` and as base fallback.
- Risks: Unsafe endian detection (standard trick, low risk); cannot carry FDs by design.
- Study notes: Helpful for testing via in-memory pipes or custom streams.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_nonce_tcp.go`
- Purpose: Nonce-protected TCP transport factory (non-Windows).
- Important symbols/configuration: transport key requirements `host/port/noncefile`, nonce file bytes written immediately after connect.
- Dependencies: TCP transport family parser, filesystem nonce file.
- Integration role: Registers `nonce-tcp` transport in global map.
- Risks: Returns `NewConn(socket)` as `transport` (works via embedding but non-obvious layering); nonce file handling failure closes socket.
- Study notes: Security relies on nonce secrecy and file integrity.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_tcp.go`
- Purpose: Plain TCP transport factory.
- Important symbols/configuration: `tcpFamily` supports `tcp/tcp4/tcp6`, requires `host` and `port`.
- Dependencies: network dialer and key parsing.
- Integration role: Registers `tcp` transport.
- Risks: No built-in auth/privacy at transport level; relies on D-Bus auth + deployment controls.
- Study notes: Like nonce-tcp, returns wrapped `NewConn(socket)` transport.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unix.go`
- Purpose: Unix-socket transport with ancillary FD passing support.
- Important symbols/configuration: `unixTransport`, `oobReader`, header/body decode split, `FieldUnixFDs` handling, `SendMessage` with `WriteMsgUnix`.
- Dependencies: syscall SCM rights parsing, encoder/decoder/message validation.
- Integration role: Primary Linux/*BSD local bus transport.
- Risks: Complex OOB parsing paths; strict checks on control messages and FD indices; potential incompatibility with unusual kernel behaviors.
- Study notes: Most intricate transport file; central for FD-related bugs.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go`
- Purpose: DragonFlyBSD credential-cmsg implementation for auth null-byte send.
- Important symbols/configuration: custom `Ucred`, `UnixCredentials`, `ParseUnixCredentials`, `SendNullByte` with SCM creds.
- Dependencies: cgo (`sys/ucred.h`), syscall control-message APIs.
- Integration role: OS-specific EXTERNAL credential conveyance.
- Risks: cgo/platform struct-layout sensitivity.
- Study notes: Mirrors older Go/Linux credential logic with DragonFly adjustments.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_freebsd.go`
- Purpose: FreeBSD credential-cmsg implementation.
- Important symbols/configuration: `Ucred`/`SizeofCmsgcred`, pointer-size alignment via `x/sys/unix`, `SendNullByte` with SCM creds.
- Dependencies: syscall + `golang.org/x/sys/unix`.
- Integration role: FreeBSD auth credential path.
- Risks: Assumes fixed cmsgcred size; kernel/userspace ABI mismatch would break auth.
- Study notes: Includes explanatory comments about FreeBSD `cmsgcred` layout.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_linux.go`
- Purpose: Linux credential-cmsg null-byte sender.
- Important symbols/configuration: `syscall.Ucred`, `syscall.UnixCredentials`, `WriteMsgUnix`.
- Dependencies: Linux syscall support.
- Integration role: Standard EXTERNAL auth bootstrap on Linux.
- Risks: Short OOB writes return errors; deprecated syscall package usage could need future migration.
- Study notes: Simplest credential-enabled implementation.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_netbsd.go`
- Purpose: NetBSD null-byte send without explicit creds.
- Important symbols/configuration: `WriteMsgUnix` with no OOB; validates one-byte write.
- Dependencies: Unix socket write APIs.
- Integration role: NetBSD auth bootstrap variant.
- Risks: Relies on kernel-side credential semantics rather than explicit SCM creds.
- Study notes: Minimal platform shim.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_unixcred_openbsd.go`
- Purpose: OpenBSD null-byte send without explicit creds.
- Important symbols/configuration: same one-byte `WriteMsgUnix` pattern as NetBSD.
- Dependencies: Unix socket write APIs.
- Integration role: OpenBSD auth bootstrap variant.
- Risks: Same implicit-credential assumptions as NetBSD.
- Study notes: Tiny OS adapter.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/transport_zos.go`
- Purpose: z/OS null-byte send shim.
- Important symbols/configuration: direct `Write([]byte{0})`.
- Dependencies: `unixTransport` write method.
- Integration role: z/OS-specific auth bootstrap behavior.
- Risks: No explicit credential passing in this path.
- Study notes: Another platform-specific minimal override.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/variant.go`
- Purpose: Variant type representation, formatting, parsing entrypoint, and storage conversion.
- Important symbols/configuration: `Variant{sig,value}`, `MakeVariant`, `ParseVariant`, `String`/`format`, `Store`.
- Dependencies: signature inference, lexer/parser, reflection for containers.
- Integration role: Core dynamic-typed value container used in headers/properties/bodies.
- Risks: Formatting/parsing ambiguity for some types; parser complexity can produce subtle type-inference edge cases.
- Study notes: Essential for property APIs and debug output interpretation.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/variant_lexer.go`
- Purpose: Tokenizer for GVariant-like textual syntax used by `ParseVariant`.
- Important symbols/configuration: token types (`tokNumber`, `tokType`, etc.), state-machine lexers for strings/numbers/types/bytestrings.
- Dependencies: Unicode and signature parser for `@sig` validation.
- Integration role: Front-end of variant parser pipeline.
- Risks: Lexer ambiguities around type vs bool/bytestring prefixes; malformed escapes return lexical errors.
- Study notes: Heavily state-driven; good for debugging parse failures at token stage.

### `sources/virtualization-containers/buildah/vendor/github.com/godbus/dbus/v5/variant_parser.go`
- Purpose: AST nodes + parser + type inference/conversion for textual variants.
- Important symbols/configuration: `varNode` hierarchy (`numNode`, `arrayNode`, `dictNode`, etc.), `sigSet` intersection logic, `varInfer`.
- Dependencies: lexer tokens, signature/type helpers, reflection.
- Integration role: Converts textual data into typed `Variant` values.
- Risks: Complex inference on empty/mixed containers; subtle conversion errors for numeric bases/annotated signatures.
- Study notes: `sigSet` intersection is core mechanism to reconcile explicit and inferred types.

