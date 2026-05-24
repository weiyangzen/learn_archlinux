# Research: sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go

Source group: `group-035258-151f29281ace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/.cirrus.yml`
- **Purpose:** FreeBSD CI task for this vendored library.
- **Important config:** Uses `freebsd-14-3`; installs `go125` and `dbus`; starts daemon, launches session env, runs `go125 test -v ./...`.
- **Dependencies:** Cirrus CI runtime, FreeBSD pkg repo, D-Bus service.
- **Integration role:** Validates portability outside Linux.
- **Risks:** Hard-pinned Go/OS versions; CI can fail if package names/images drift.
- **Study notes:** Confirms tests require a live bus, not only unit mocks.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/.golangci.yml`
- **Purpose:** Lint/format policy.
- **Important config:** Enables `unconvert`, `unparam`; excludes `std-error-handling`; formatter `gofumpt`.
- **Dependencies:** `golangci-lint`, `gofumpt`.
- **Integration role:** Keeps API/runtime code strict and style-consistent.
- **Risks:** Small linter set may miss some classes of issues.
- **Study notes:** Useful for understanding upstream code quality expectations.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/CONTRIBUTING.md`
- **Purpose:** Contributor workflow and commit message convention.
- **Important symbols/configuration:** Subject/body/footer format; subject <= 70 chars; wrapped body lines.
- **Dependencies:** GitHub fork/PR flow.
- **Integration role:** Maintainer process, not runtime behavior.
- **Risks:** “rough convention” implies possible inconsistency.
- **Study notes:** Helpful if patching vendored source and syncing upstream.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/LICENSE`
- **Purpose:** Simplified BSD (2-clause style) license terms.
- **Important configuration:** Redistribution allowed with notice retention and disclaimer.
- **Dependencies:** None (legal metadata).
- **Integration role:** Governs vendoring/reuse in Podman.
- **Risks:** None technical; compliance risk if notices removed.
- **Study notes:** Confirms permissive licensing for bundled distribution.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/MAINTAINERS`
- **Purpose:** Human ownership list.
- **Important symbols/configuration:** Names, emails, GitHub handles.
- **Dependencies:** None.
- **Integration role:** Escalation/contact surface.
- **Risks:** Can become stale.
- **Study notes:** Useful for upstream issue routing.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/README.md`
- **Purpose:** High-level project description, installation, usage pointers.
- **Important symbols/configuration:** Go >=1.20; package path `github.com/godbus/dbus/v5`; API noted unstable.
- **Dependencies:** D-Bus system, Go toolchain, pkg.go.dev docs.
- **Integration role:** Entry point for consumers.
- **Risks:** “API unstable” is major downstream upgrade risk.
- **Study notes:** Mentions examples and ecosystem users for practical patterns.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/SECURITY.md`
- **Purpose:** Vulnerability reporting policy.
- **Important config:** Only latest release receives security updates; private advisory channel.
- **Dependencies:** GitHub Security Advisories.
- **Integration role:** Defines disclosure process.
- **Risks:** No backport guarantees for older vendored snapshots.
- **Study notes:** Important for distro maintainers carrying pinned versions.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth.go`
- **Purpose:** Core D-Bus authentication state machine on connection startup.
- **Important symbols/configuration:** `AuthStatus`, `Auth` interface, `Conn.Auth`, `tryAuth`, auth states (`waitingForData/Ok/Reject`), `NEGOTIATE_UNIX_FD`.
- **Dependencies:** `transport` raw read/write, auth mechanism implementations, `conn.inWorker()`.
- **Integration role:** Gate before `Hello`; enables FD passing and starts inbound dispatcher.
- **Risks:** Heavy protocol strictness; unexpected server frames lead to cancel/error; some branches `panic` on invalid internal state.
- **Study notes:** Default auth methods are platform-specific via build tags.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth_anonymous.go`
- **Purpose:** ANONYMOUS auth mechanism implementation.
- **Important symbols/configuration:** `AuthAnonymous`, `authAnonymous.FirstData` (`AuthOk`), `HandleData` always `AuthError`.
- **Dependencies:** `Auth` interface in `auth.go`.
- **Integration role:** Optional weaker mechanism for permissive buses.
- **Risks:** Security posture is intentionally low if used.
- **Study notes:** No challenge-response path.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth_default_other.go`
- **Purpose:** Default auth method on non-Windows.
- **Important config:** Build tag `!windows`; returns only `AuthExternal(user)`.
- **Dependencies:** `AuthExternal`.
- **Integration role:** Chooses safe default mechanism.
- **Risks:** Environments lacking EXTERNAL support require explicit override.
- **Study notes:** Comment in `auth.go` about trying cookie too is not reflected here.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth_default_windows.go`
- **Purpose:** Default auth method on Windows.
- **Important config:** Uses `AuthCookieSha1(user, getHomeDir())`.
- **Dependencies:** `auth_sha1_windows.go`.
- **Integration role:** Windows compatibility path where EXTERNAL is not default.
- **Risks:** SHA-1 based mechanism is legacy.
- **Study notes:** Home directory lookup fallback is `/`.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth_external.go`
- **Purpose:** EXTERNAL mechanism implementation.
- **Important symbols/configuration:** Hex-encodes user identity; returns `AuthOk` immediately.
- **Dependencies:** `encoding/hex`, auth handshake engine.
- **Integration role:** Primary Unix auth path.
- **Risks:** Assumes peer validates credentials from transport-level identity.
- **Study notes:** `HandleData` is unsupported by design.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/auth_sha1_windows.go`
- **Purpose:** `DBUS_COOKIE_SHA1` auth flow for Windows.
- **Important symbols/configuration:** Parses hex challenge, reads cookie keyring, generates random client challenge, computes SHA-1 digest.
- **Dependencies:** filesystem `~/.dbus-keyrings`, `crypto/rand`, `crypto/sha1`, hex encoding.
- **Integration role:** Completes challenge-response when cookie auth is selected.
- **Risks:** SHA-1 legacy; brittle parsing of keyring lines; broad `nil` error collapsing hides root causes.
- **Study notes:** Returns `AuthError` for any parse/read randomness failure.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/call.go`
- **Purpose:** Represents async/sync method-call lifecycle and result storage.
- **Important symbols/configuration:** `Call` struct, `Done` channel, `Err`, `Body`, `ResponseSequence`, `Store`, context cancel hooks.
- **Dependencies:** `Store` converter logic and `context`.
- **Integration role:** Main result container returned by `Object.Call/Go` and `Conn.Send`.
- **Risks:** Caller must provide buffered channel when custom `Done` is used.
- **Study notes:** `ResponseSequence` enables total-order comparisons across replies/signals.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/conn.go`
- **Purpose:** Central connection management, send/receive pipeline, bus helpers, trackers.
- **Important symbols/configuration:** `Conn`, shared bus singletons, `Connect/Dial`, options (`WithAuth`, interceptors, handlers), `inWorker`, `callTracker`, `nameTracker`, `serialGenerator`, signal/match APIs.
- **Dependencies:** transport registry, auth, message encode/decode, handlers, options, platform address funcs.
- **Integration role:** Core runtime orchestrator for all client/server operations.
- **Risks:** Type assertions on message headers can panic if malformed internals; dropped messages in eavesdrop/non-buffered paths; concurrency complexity around close/send/callback timing.
- **Study notes:** Shared connections must not call `Auth/Hello/Close`; private connections must.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/conn_darwin.go`
- **Purpose:** macOS address discovery defaults.
- **Important config:** Session socket via `launchctl getenv DBUS_LAUNCHD_SESSION_BUS_SOCKET`; default system socket under MacPorts path.
- **Dependencies:** `os/exec`, env vars.
- **Integration role:** Platform-specific bus location resolution.
- **Risks:** Assumes launchd variable or fixed path; can fail on non-MacPorts setups.
- **Study notes:** `tryDiscoverDbusSessionBusAddress` intentionally no-op on Darwin.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/conn_other.go`
- **Purpose:** Non-Darwin session bus startup/discovery logic.
- **Important symbols/configuration:** `dbus-launch` parsing, `/run/user/<uid>/bus` and `dbus-session` discovery, `execCommand` test hook.
- **Dependencies:** `os/exec`, filesystem, current user lookup.
- **Integration role:** Reduces need to autolaunch when an existing bus is present.
- **Risks:** Parsing assumes specific `dbus-launch` output format; user lookup can fail.
- **Study notes:** Escapes bus path values when constructing unix address.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/conn_unix.go`
- **Purpose:** Unix-specific system bus default and UnixConn-based connect helpers.
- **Important config:** Build tag `!windows && !solaris && !darwin`; default system socket `/var/run/dbus/system_bus_socket`.
- **Dependencies:** `net.UnixConn`, unix transport.
- **Integration role:** Fast path when caller already has a Unix socket.
- **Risks:** Same auth/hello requirements as generic `Connect`.
- **Study notes:** `ConnectUnix` mirrors `Connect` lifecycle.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/conn_windows.go`
- **Purpose:** Windows system bus address default.
- **Important config:** default `tcp:host=127.0.0.1,port=12434`, env override via `DBUS_SYSTEM_BUS_ADDRESS`.
- **Dependencies:** env lookup.
- **Integration role:** Windows transport bootstrap.
- **Risks:** Default local TCP endpoint may not exist or be secure by deployment.
- **Study notes:** No session-bus discovery logic here.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/dbus.go`
- **Purpose:** Core type metadata, conversion/store utilities, validation helpers.
- **Important symbols/configuration:** `Store`, recursive `store*` helpers, `ObjectPath.IsValid`, alignment rules, interface/member validation, `InvalidTypeError`.
- **Dependencies:** `reflect`, shared `Variant/Signature/ObjectPath` types.
- **Integration role:** Used broadly by decoding reply bodies and API marshaling.
- **Risks:** Reflection-heavy paths can surface runtime conversion errors; permissive interface conversions may hide mistakes.
- **Study notes:** Struct decode skips unexported and `dbus:"-"` fields.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/decoder.go`
- **Purpose:** Wire-format decoder with alignment and signature-driven parsing.
- **Important symbols/configuration:** `decoder.Decode`, `decode` switch by signature chars, depth limits (64), `FormatError`, `stringConverter` zero-copy optimization.
- **Dependencies:** `encoding/binary`, `reflect`, `unsafe`, signature parser/validator.
- **Integration role:** Fundamental for incoming message bodies/headers.
- **Risks:** Uses `panic`/recover for control flow; unsafe string conversion must rely on buffer lifecycle correctness.
- **Study notes:** Handles Unix FD indices (`h`) and container-depth guardrails.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/default_handler.go`
- **Purpose:** Default server-side object/interface/method and signal handlers.
- **Important symbols/configuration:** `defaultHandler`, introspection interface injection, subtree fallback interfaces, `defaultSignalHandler`, optional `NewSequentialSignalHandler` alternative elsewhere.
- **Dependencies:** reflection, handler interfaces, sync primitives.
- **Integration role:** Enables `Export*` to serve inbound method calls and fan out signals.
- **Risks:** Uses goroutines for deferred signal delivery; potential pressure if channels are persistently blocked.
- **Study notes:** Lookup can walk ancestor paths for subtree exports.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/doc.go`
- **Purpose:** Package-level API contract and conversion rules documentation.
- **Important configuration:** Type mapping table, struct field/tag behavior, Unix FD handling guidance.
- **Dependencies:** D-Bus specification references.
- **Integration role:** Canonical behavior description for users and maintainers.
- **Risks:** Docs can drift from implementation.
- **Study notes:** Incoming structs decode as `[]any`; callers should use `Store`.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/encoder.go`
- **Purpose:** D-Bus wire-format encoder with alignment and container handling.
- **Important symbols/configuration:** `encoder.Encode`, depth limit, UTF-8 and NUL checks for strings, array/map size limits, FD index substitution.
- **Dependencies:** `reflect`, `encoding/binary`, `bytes`, signature/type helpers.
- **Integration role:** Used by message encoding and validation (`IsValid` path).
- **Risks:** Panic/recover model; large map/slice allocations; map iteration order nondeterminism (wire order not stable but usually acceptable).
- **Study notes:** Handles alignment with offset-aware sub-encoders for arrays/maps.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/escape.go`
- **Purpose:** Escape/unescape bus address value components.
- **Important symbols/configuration:** `EscapeBusAddressValue`, `UnescapeBusAddressValue`, per-byte escape set.
- **Dependencies:** `net/url` for unescape.
- **Integration role:** Parsing/constructing transport address key-values.
- **Risks:** Custom escape rules must match D-Bus spec exactly.
- **Study notes:** Optimized for low-allocation short strings.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/export.go`
- **Purpose:** Server-side method export/dispatch and name management helpers.
- **Important symbols/configuration:** `Export*` variants, method filtering (`*Error` requirement in `Export` path), `handleCall`, standardized DBus errors, `RequestName/ReleaseName`.
- **Dependencies:** default handler, reflection, `Store`, message send/error helpers.
- **Integration role:** Bridges Go methods to D-Bus callable interfaces.
- **Risks:** Reflection signature requirements can silently skip methods; invalid reply serialization logs to stderr and may mask user intent.
- **Study notes:** Supports `Sender` and raw `Message` parameter injection.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/match.go`
- **Purpose:** Build match-rule fragments for bus signal filtering.
- **Important symbols/configuration:** `MatchOption`, `WithMatch*` helpers, arg index bounds 0..63.
- **Dependencies:** string/strconv.
- **Integration role:** Used by `Conn.AddMatchSignal` and legacy object methods.
- **Risks:** Values are inserted quoted without extra escaping here; caller must provide safe rule content.
- **Study notes:** Type is always forced to `"signal"` in public APIs.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/message.go`
- **Purpose:** D-Bus message model, validation, encode/decode, textual rendering.
- **Important symbols/configuration:** `Message`, `Type`, `Flags`, `HeaderField`, required headers map, `DecodeMessageWithFDs`, `EncodeToWithFDs`, `validateHeader`.
- **Dependencies:** encoder/decoder, signatures, reflection checks.
- **Integration role:** Core wire object passed through transport and handlers.
- **Risks:** Strict header/type checks reject malformed peers; size limits (`1<<27`) may reject oversized traffic.
- **Study notes:** `Serial()` intended mainly for eavesdropped incoming messages.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/object.go`
- **Purpose:** Client-side remote object abstraction.
- **Important symbols/configuration:** `BusObject` interface, `Object.createCall`, property helpers (`Get/Set/StoreProperty`), deprecated object-level match helpers.
- **Dependencies:** `Conn.SendWithContext`, message construction, `SignatureOf`.
- **Integration role:** Primary user-facing call surface (`Call`, `Go`).
- **Risks:** Panics on nil context/unbuffered channels via lower-level send path.
- **Study notes:** Splits `interface.member` at last dot to set headers.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/sequence.go`
- **Purpose:** Monotonic sequence numbering for received-event ordering metadata.
- **Important symbols/configuration:** `Sequence`, `NoSequence`, `sequenceGenerator`.
- **Dependencies:** none.
- **Integration role:** Annotates calls/signals for relative order across connection.
- **Risks:** Generator itself is not synchronized; safe because used per-worker goroutine.
- **Study notes:** Starts at `1`, reserves `0` as absent sentinel.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/sequential_handler.go`
- **Purpose:** Signal handler variant guaranteeing per-channel delivery order.
- **Important symbols/configuration:** `NewSequentialSignalHandler`, per-channel goroutine queue (`bufferSignals`), close synchronization.
- **Dependencies:** sync + channel mechanics.
- **Integration role:** Drop-in replacement when ordering matters more than throughput.
- **Risks:** Unbounded queue growth if consumer is slow.
- **Study notes:** Contrasts with default handler’s opportunistic goroutine sends.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/server_interfaces.go`
- **Purpose:** Interfaces/contracts for handlers, objects, methods, signal delivery, custom errors, serial generators.
- **Important symbols/configuration:** `Handler`, `ServerObject`, `Interface`, `Method`, `ArgumentDecoder`, `SignalHandler`, `DBusError`.
- **Dependencies:** none.
- **Integration role:** Decouples core connection from pluggable server/signal behavior.
- **Risks:** Implementer mistakes surface at runtime only.
- **Study notes:** `SignalRegistrar` is optional extension for channel registration APIs.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/sig.go`
- **Purpose:** D-Bus signature generation, parsing, validation, and signature->type mapping.
- **Important symbols/configuration:** `Signature`, `SignatureOf`, `ParseSignature`, `validSingle`, depth counters and limits, `typeFor`.
- **Dependencies:** reflection/string processing.
- **Integration role:** Backbone for encode/decode and header/body validation.
- **Risks:** Panic-based invalid-type handling in `SignatureOf`/`typeFor` can crash callers if not guarded.
- **Study notes:** Dict key type restrictions are enforced here and in encoder/decoder.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_darwin.go`
- **Purpose:** Darwin-specific null-byte auth prelude send for unix transport.
- **Important symbols/configuration:** `SendNullByte` writes single zero byte.
- **Dependencies:** unix transport write.
- **Integration role:** Part of auth handshake compatibility.
- **Risks:** No credential ancillary data on Darwin path.
- **Study notes:** Other BSD/Linux variants provide SCM credentials separately.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_generic.go`
- **Purpose:** Generic transport wrapper for any `io.ReadWriteCloser` without FD passing.
- **Important symbols/configuration:** runtime native endianness detection, `SendMessage` rejects messages containing Unix FDs.
- **Dependencies:** message encode/decode.
- **Integration role:** Fallback transport for TCP/nonce-tcp and `NewConn`.
- **Risks:** No Unix FD capability; attempts cause runtime errors.
- **Study notes:** `SendNullByte` is plain write of `0`.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_nonce_tcp.go`
- **Purpose:** `nonce-tcp` transport registration and dial/auth nonce prewrite.
- **Important symbols/configuration:** Requires `host`, `port`, `noncefile`; optional `family`.
- **Dependencies:** TCP dial, filesystem read of nonce file, `tcpFamily`.
- **Integration role:** Supports D-Bus addresses requiring nonce-based TCP handshake.
- **Risks:** Sensitive nonce file handling; missing/invalid nonce aborts connection.
- **Study notes:** Returns `NewConn(socket)` (generic transport behavior).

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_tcp.go`
- **Purpose:** Plain TCP transport registration and dial.
- **Important symbols/configuration:** `family` switch (`tcp/tcp4/tcp6`), mandatory `host` + `port`.
- **Dependencies:** `net.Dial`, address key parsing.
- **Integration role:** Enables remote/non-unix bus endpoints.
- **Risks:** No built-in TLS/auth hardening here beyond D-Bus-level auth.
- **Study notes:** Shares generic transport limitations (no FD passing).

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unix.go`
- **Purpose:** Unix domain transport with ancillary-data handling for Unix FDs.
- **Important symbols/configuration:** address selection (`abstract` vs `path`), `ReadMessage` custom OOB reader, `FieldUnixFDs` mapping, `SendMessage` with `WriteMsgUnix`.
- **Dependencies:** `net.UnixConn`, `syscall` control messages, encoder/decoder/message validation.
- **Integration role:** Primary Linux/Unix high-feature transport.
- **Risks:** Complex OOB parsing assumptions (single SCM message); potential FD/resource handling pitfalls if upstream callers leak descriptors.
- **Study notes:** Reads header in two phases for performance and OOB completeness.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_dragonfly.go`
- **Purpose:** DragonFly BSD implementation for credentialed null-byte send.
- **Important symbols/configuration:** Local `Ucred`, manual CMSG alignment/packing, `SCM_CREDS`.
- **Dependencies:** cgo (`sys/ucred.h`), syscall unsafe operations.
- **Integration role:** Enables EXTERNAL auth identity conveyance on DragonFly.
- **Risks:** Unsafe/cgo portability sensitivity.
- **Study notes:** Mirrors old Go/Linux sockcmsg patterns.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_freebsd.go`
- **Purpose:** FreeBSD credentialed null-byte send path.
- **Important symbols/configuration:** FreeBSD `cmsgcred` sizing assumptions, custom `Ucred`, `SCM_CREDS`.
- **Dependencies:** `golang.org/x/sys/unix`, syscall/unsafe.
- **Integration role:** Required for proper peer credential auth on FreeBSD.
- **Risks:** Hard-coded struct size must stay correct across platforms/ABIs.
- **Study notes:** Comments document FreeBSD-specific cmsgcred layout nuance.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_linux.go`
- **Purpose:** Linux credentialed null-byte send.
- **Important symbols/configuration:** Uses `syscall.Ucred` + `syscall.UnixCredentials`.
- **Dependencies:** syscall APIs, process uid/gid/pid.
- **Integration role:** Standard Linux EXTERNAL auth precondition.
- **Risks:** Legacy `syscall` package usage; platform API stability considerations.
- **Study notes:** Minimal and straightforward compared to BSD implementations.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_netbsd.go`
- **Purpose:** NetBSD null-byte send without explicit credential control message.
- **Important symbols/configuration:** `WriteMsgUnix` data-only write; short-write check.
- **Dependencies:** UnixConn.
- **Integration role:** Platform-specific auth prelude behavior.
- **Risks:** Relies on OS behavior for credential handling.
- **Study notes:** Simpler than Linux/FreeBSD credential paths.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_unixcred_openbsd.go`
- **Purpose:** OpenBSD null-byte send without explicit credential control message.
- **Important symbols/configuration:** Same pattern as NetBSD.
- **Dependencies:** UnixConn.
- **Integration role:** Platform auth prelude.
- **Risks:** Same implicit credential assumptions as NetBSD.
- **Study notes:** Nearly identical implementation.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/transport_zos.go`
- **Purpose:** z/OS-specific null-byte send implementation.
- **Important symbols/configuration:** Simple single-byte write.
- **Dependencies:** unix transport write.
- **Integration role:** Platform compatibility shim.
- **Risks:** No credential ancillary message support shown.
- **Study notes:** Mirrors Darwin/generic behavior.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/variant.go`
- **Purpose:** `Variant` type, parsing from text, formatting, and typed extraction.
- **Important symbols/configuration:** `Variant{sig,value}`, `MakeVariant`, `ParseVariant`, `String/Signature/Store`.
- **Dependencies:** lexer/parser nodes, signature inference, reflection.
- **Integration role:** Central for dynamic D-Bus values and header fields.
- **Risks:** `MakeVariant` panics on unsupported types; formatting/inference can be ambiguous for empty containers.
- **Study notes:** String format follows GVariant text-like conventions.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/variant_lexer.go`
- **Purpose:** Tokenizer for variant text parser.
- **Important symbols/configuration:** token types (`tokNumber`, `tokType`, `tokByteString`, etc.), state-machine lexers, type alias map.
- **Dependencies:** unicode/utf8/string parsing, `ParseSignature` for `@sig`.
- **Integration role:** Front-end for `ParseVariant`.
- **Risks:** Lexer error messages are user-facing and can be cryptic for malformed mixed syntax.
- **Study notes:** Distinguishes bool/type/byte-string with context-sensitive logic.

## `sources/virtualization-containers/podman/vendor/github.com/godbus/dbus/v5/variant_parser.go`
- **Purpose:** AST + parser + type inference/evaluation for variant text.
- **Important symbols/configuration:** `varNode` hierarchy (`numNode`, `arrayNode`, `dictNode`, `variantNode`), signature-set intersection, `varInfer`.
- **Dependencies:** lexer tokens, reflection for container materialization, signature utilities.
- **Integration role:** Converts textual variant expressions into typed Go/D-Bus values.
- **Risks:** Complex inference for empty/mixed containers can fail with non-obvious errors; parser is strict on separators/annotations.
- **Study notes:** Supports explicit type annotations and recursive variant nesting.

