# Research: sources/security/openssl/util/perl/TLSProxy/EncryptedExtensions.pm

Source group: `group-027233-c061c45f8e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/util/perl/TLSProxy/Alert.pm`
- **Purpose:** Tiny value object for TLS alert metadata extracted by `TLSProxy::Message`.
- **Important symbols/config:** `new(server, encrypted, level, description)` plus read-only accessors.
- **Dependencies:** None beyond Perl core; consumed by `TLSProxy::Message->alert`.
- **Integration role:** Carries final alert state (peer direction, encryption status, alert code) for test assertions.
- **Risks:** No validation of alert level/description; callers can create inconsistent objects.
- **Study notes:** Good anchor for understanding how alert outcomes propagate without parsing full record context.

## `sources/security/openssl/util/perl/TLSProxy/Certificate.pm`
- **Purpose:** Parses/rewrites `Certificate` handshake messages (TLS 1.2/1.3 and X.509 vs RPK modes).
- **Important symbols/config:** `TLSEXT_cert_type_x509`, `TLSEXT_cert_type_rpk`, class-global `client_type/server_type`, fields `context`, `first_certificate`, `remaining_certdata`, `extension_data`, `rpk`.
- **Dependencies:** `TLSProxy::Message` base; `TLSProxy::Proxy->is_tls13`; cert-type globals updated from `ServerHello`/`EncryptedExtensions`.
- **Integration role:** Central for certificate-chain mutation tests and cert-type negotiation behavior.
- **Risks:** Repack logic appears asymmetric: `set_message_contents` does not append `first_certificate` bytes (TLS1.3 and TLS<=1.2 paths), which can corrupt rebuilt messages. Extension iteration uses Perl hash order (non-deterministic ordering).
- **Study notes:** Verify parse/repack round-trip with fixtures; cert-type globals are process-wide and can leak across tests if reset paths are missed.

## `sources/security/openssl/util/perl/TLSProxy/CertificateRequest.pm`
- **Purpose:** Minimal parser/repacker for `CertificateRequest` (mainly TLS 1.3 extensions).
- **Important symbols/config:** `extension_data`, `set_extension`, `delete_extension`.
- **Dependencies:** `TLSProxy::Message`; TLS version gating through `TLSProxy::Proxy->is_tls13`.
- **Integration role:** Lets tests inspect or alter request extensions in client-auth flows.
- **Risks:** Parser reads request context but does not store it; repacker writes only `extensions_len + extensions` and omits TLS1.3 request context fields, so modified messages may be structurally invalid.
- **Study notes:** Treat as extension-focused helper, not full-fidelity serializer for TLS1.3 `CertificateRequest`.

## `sources/security/openssl/util/perl/TLSProxy/CertificateVerify.pm`
- **Purpose:** Parses/rewrites `CertificateVerify` signature algorithm and signature blob.
- **Important symbols/config:** `sigalg` default `-1` sentinel, `signature`.
- **Dependencies:** `TLSProxy::Message`; record version checks via first underlying `TLSProxy::Record`.
- **Integration role:** Used by tests that tamper with signature algorithm/signature length/content.
- **Risks:** Assumes message fully available and length-consistent; no deep semantic validation of signature scheme applicability.
- **Study notes:** Version-dependent `sigalg` presence is handled; good template for compact parse/repack message classes.

## `sources/security/openssl/util/perl/TLSProxy/ClientHello.pm`
- **Purpose:** Full parser/repacker for ClientHello (TLS + DTLS cookie variant) with extension map.
- **Important symbols/config:** Parsed fields (`client_version`, `random`, session/cookie/ciphers/compression/ext); `process_extensions` toggles `TLSProxy::Record->etm`; PSK forced-last behavior in repack; `dupext` support inherited from base.
- **Dependencies:** `TLSProxy::Message`, `TLSProxy::Record` constants/state.
- **Integration role:** Primary mutation surface for handshake-behavior tests (cipher lists, extensions, duplicated extensions).
- **Risks:** Extension output order from hash keys is unstable (except explicit PSK/force-last handling). Length fields are caller-managed; mismatches can be introduced by edits.
- **Study notes:** Extension handling patterns here are reused across modules; ETM state side effect matters for later record decryption logic.

## `sources/security/openssl/util/perl/TLSProxy/EncryptedExtensions.pm`
- **Purpose:** Parses/rewrites TLS 1.3 `EncryptedExtensions`.
- **Important symbols/config:** `extension_data` accessor has side effects: updates `TLSProxy::Certificate` client/server cert-type globals when related extensions exist.
- **Dependencies:** `TLSProxy::Message`; `TLSProxy::Certificate` for cert-type state.
- **Integration role:** Bridges extension parsing to later `Certificate` message interpretation (X.509 vs RPK).
- **Risks:** Accessor side effects make reads stateful; repeated calls can mutate global behavior. Hash-order extension serialization is non-deterministic.
- **Study notes:** Important to trace cert-type provenance: `ServerHello` and `EncryptedExtensions` both can set these globals.

## `sources/security/openssl/util/perl/TLSProxy/HelloVerifyRequest.pm`
- **Purpose:** DTLS `HelloVerifyRequest` parse/repack (version + cookie).
- **Important symbols/config:** `server_version`, `cookie_len`, `cookie`; `process_data` intentionally no-op hook.
- **Dependencies:** `TLSProxy::Message`, `TLSProxy::Record` version string map.
- **Integration role:** Supports DTLS cookie-challenge test scenarios.
- **Risks:** Minimal validation (e.g., cookie length vs remaining data robustness is limited).
- **Study notes:** Clean example of simple message class with potential extension hook via `process_data`.

## `sources/security/openssl/util/perl/TLSProxy/Message.pm`
- **Purpose:** Core handshake message framework: constants, parsing dispatch, global handshake/test status, and repacking into records.
- **Important symbols/config:** Message/alert/extension/signature/cipher constants; global parser state (`$payload`, `$messlen`, `$server`, `$success`, `$end`, etc.); `get_messages`, `create_message`, `repack`, `successondata`, `dupext`.
- **Dependencies:** `TLSProxy::Alert`; all message subclasses; `TLSProxy::Record`; `TLSProxy::Proxy->is_tls13`.
- **Integration role:** Central orchestrator between record parsing and typed message objects; manages fragmentation and alert-driven pass/fail semantics.
- **Risks:** Heavy class-global mutable state can leak across sessions without `clear()`. Some fragmentation bookkeeping is fragile. `repack` only supports TLS1.3 or ETM encryption paths.
- **Study notes:** Start here to understand end-to-end data flow; then follow `create_message` into subtype parse/repack symmetry.

## `sources/security/openssl/util/perl/TLSProxy/NewSessionTicket.pm`
- **Purpose:** Parses/rewrites `NewSessionTicket` (TLS/DTLS constructors share `init`).
- **Important symbols/config:** `new` vs `new_dtls`, fields `ticket_lifetime_hint`, `ticket`.
- **Dependencies:** `TLSProxy::Message`.
- **Integration role:** Used for session resumption and ticket timing tests; proxy loop tracks seeing this message.
- **Risks:** `parse` likely misreads `ticket_len` (`unpack('n', $self->data)` from offset 0, not after 4-byte lifetime), which can yield incorrect ticket extraction.
- **Study notes:** Recheck against wire format before relying on parsed ticket content in assertions.

## `sources/security/openssl/util/perl/TLSProxy/NextProto.pm`
- **Purpose:** Stub support for legacy NPN `NextProto` handshake message.
- **Important symbols/config:** `parse` no-op; `set_message_contents` emits fixed 32-byte placeholder.
- **Dependencies:** `TLSProxy::Message`.
- **Integration role:** Enables specific tests (notably NPN) to inject placeholder message bodies.
- **Risks:** Not a real parser/serializer; unsuitable for protocol-accurate mutation beyond intended test.
- **Study notes:** Treat as test scaffold, not protocol implementation.

## `sources/security/openssl/util/perl/TLSProxy/Proxy.pm`
- **Purpose:** End-to-end MITM test harness: spawns `s_server`/`s_client`, relays packets, parses/mutates records/messages via filter callback.
- **Important symbols/config:** IPv4/IPv6 socket factory bootstrap; `new/new_dtls`; handshake loop (`start`, `clientstart`, `process_packet`); settings (`ciphers`, `ciphersuites*`, flags, `sessionfile`, `reneg`); globals `is_tls13`, `ciphersuite`.
- **Dependencies:** Perl socket/process modules; all TLSProxy Record/Message submodules.
- **Integration role:** Runtime backbone of OpenSSL TLSProxy tests; where user filter logic can inspect/modify handshake state before forwarding.
- **Risks:** Significant global/shared state across runs; process/pipes complexity; retries/timeout heuristics may produce flaky behavior. Depends on textual `s_server` output parsing (`ACCEPT ...`).
- **Study notes:** For debugging test failures, trace `process_packet` plus filter timing, then inspect `record_list/message_list` mutation and repack side effects.

## `sources/security/openssl/util/perl/TLSProxy/Record.pm`
- **Purpose:** Record-layer parser/decryptor/reconstructor for TLS/DTLS packets.
- **Important symbols/config:** Record/content/version constants; globals `server_encrypting`, `client_encrypting`, `etm`; `get_records`, `decrypt`, `decryptETM`, `reconstruct_record`.
- **Dependencies:** `TLSProxy::Proxy` TLS1.3 mode flag; `TLSProxy::Message->get_messages`.
- **Integration role:** Converts byte packets to record objects, handles pseudo-decryption for test predictability, feeds handshake message parsing.
- **Risks:** Decryption is intentionally synthetic (strip IV/MAC/TAG/padding assumptions), not cryptographically accurate; MAC/tag sizes are hard-coded; ETM/TLS1.3 assumptions can break with unexpected cipher modes.
- **Study notes:** Understand this as a structural decoder for tests, not a general TLS record implementation.

## `sources/security/openssl/util/perl/TLSProxy/ServerHello.pm`
- **Purpose:** Parses/rewrites `ServerHello`, detects TLS1.3/HRR, and applies handshake state side effects.
- **Important symbols/config:** HRR random constant; fields for version/random/session/cipher/compression/extensions; `process_extensions` updates cert-type globals; sets proxy ciphersuite/global TLS1.3 flags.
- **Dependencies:** `TLSProxy::Message`, `TLSProxy::Record`, `TLSProxy::Proxy`, `TLSProxy::Certificate`.
- **Integration role:** Key transition point: determines encryption-on state for both directions and cert-type interpretation for later messages.
- **Risks:** Global side effects are broad; extension serialization order non-deterministic; relies on extension parsing correctness for negotiated version detection.
- **Study notes:** Critical file for understanding why subsequent records are treated as encrypted and why certificate parsing mode changes.

## `sources/security/openssl/util/perl/TLSProxy/ServerKeyExchange.pm`
- **Purpose:** Minimal parser/repacker for DHE `ServerKeyExchange`.
- **Important symbols/config:** DHE params `p/g/pub_key`, optional `sigalg`, `signature`; parse gated by known ciphersuite constants.
- **Dependencies:** `TLSProxy::Message`; `TLSProxy::Proxy->ciphersuite` and TLS/version checks through underlying record.
- **Integration role:** Enables mutation/inspection of ephemeral DH and signature fields in selected TLS<=1.2 tests.
- **Risks:** Very narrow coverage (only known DHE suites); assumes signed structure in parse path; limited bounds/consistency checks.
- **Study notes:** If extending to ECDHE/other suites, this class needs format branching and stricter validation.

