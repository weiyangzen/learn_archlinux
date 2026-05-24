# Research: sources/virtualization-containers/moby/vendor/github.com/miekg/dns/udp_no_control.go

Source group: `group-033523-707fc8eae89b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/scan_rr.go`
- **Purpose:** Zonefile RDATA parser implementations for many RR types (`parse` methods), plus shared token-to-string helpers.
- **Important symbols/config:**
  - `endingToString`, `endingToTxtSlice`: consume remaining lexer tokens into raw/base64/hex strings or TXT chunks.
  - RR-specific parsers (`(*A).parse`, `(*SOA).parse`, `(*SVCB).parse`-adjacent types elsewhere, etc.) enforce per-RR field syntax and convert strings to numeric/IP/domain forms.
  - `parseAddrHostUnion`: shared gateway parsing for `IPSECKEY`/`AMTRELAY`.
  - `escapedStringOffset`: TXT chunk splitting with escape-awareness (255-byte DNS TXT segment limit).
- **Dependencies:** `zlexer` token stream, `ParseError`, helpers like `toAbsoluteName`, `stringToTTL`, `stringToNodeID`, `typeToInt`, maps (`StringToType`, `StringToAlgorithm`), standard `net/strconv/strings/base64`.
- **Integration role:** Core input path from textual DNS records into typed RR structs used by packing, serving, and transfer code.
- **Risks/study notes:**
  - Large surface area: subtle grammar differences per RR are easy to regress.
  - Mixed strict/lenient behavior (e.g., unitful SOA fields, TXT splitting) affects compatibility.
  - Some parse paths rely on exact token ordering (`c.Next()` + expected `zBlank`), so lexer behavior is tightly coupled.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/serve_mux.go`
- **Purpose:** Thread-safe DNS handler multiplexer by zone suffix.
- **Important symbols/config:**
  - `ServeMux.z map[string]Handler` + `sync.RWMutex`.
  - `match(q, t)`: longest-suffix match via `NextLabel`; DS queries (`TypeDS`) prefer parent zone when available.
  - `DefaultServeMux` and package-level `Handle/HandleFunc/HandleRemove`.
- **Dependencies:** `CanonicalName`, `NextLabel`, `Handler`, `ResponseWriter`, `Msg`.
- **Integration role:** Default dispatch layer used by `Server` when `Handler` is nil.
- **Risks/study notes:** DS parent-redirection is security-relevant DNSSEC behavior; wildcard/root fallback (`"."`) can mask missing specific registrations.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/server.go`
- **Purpose:** DNS server runtime for UDP/TCP/TCP-TLS: listener lifecycle, per-request parsing/validation, dispatch, TSIG handling, graceful shutdown.
- **Important symbols/config:**
  - `Server` config fields: `Net`, `TLSConfig`, `ReadTimeout`/`WriteTimeout`, `IdleTimeout`, `MaxTCPQueries`, `ReusePort/ReuseAddr`, `DecorateReader/Writer`, `MsgAcceptFunc`, `MsgInvalidFunc`, TSIG provider/secret.
  - Lifecycle: `ListenAndServe`, `ActivateAndServe`, `ShutdownContext`.
  - I/O abstractions: `Reader`, `PacketConnReader`, `Writer`, `defaultReader`.
  - Request path: `serveUDP`/`serveTCP` → `serveDNS` (header unpack, accept/reject, unpack, TSIG verify, handler call).
  - `response` implements `ResponseWriter`.
- **Dependencies:** `net`, `tls`, wire helpers (`unpackMsgHdr`, `Msg.unpack`), TSIG functions, UDP session helpers, accept/reject policy types.
- **Integration role:** Main runtime engine used by callers embedding this library.
- **Risks/study notes:**
  - Concurrency-heavy shutdown/read-deadline coordination; race sensitivity.
  - Decorator hooks can break required interfaces (`PacketConnReader`) if misused.
  - UDP buffer pool reuse must stay consistent with allocation size/cap checks.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/sig0.go`
- **Purpose:** SIG(0) signing and verification for whole DNS messages (uses `SIG`/`KEY` records).
- **Important symbols/config:**
  - `(*SIG).Sign`: packs message + SIG skeleton, hashes canonical fields, signs via crypto signer, appends signature, updates AR count and RDLEN.
  - `(*SIG).Verify`: parses raw message sections, locates SIG RR, checks time window, signer name, verifies RSA/ECDSA/ED25519 signature.
- **Dependencies:** `hashFromAlgorithm`, `sign`, `PackRR`, unpack helpers, crypto stdlib.
- **Integration role:** Transaction-level auth mechanism separate from TSIG.
- **Risks/study notes:** Manual offset walking through wire message is brittle; verification depends on precise canonicalization and section counting.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/smimea.go`
- **Purpose:** SMIMEA convenience utilities for DANE S/MIME (`Sign`, `Verify`, owner-name derivation).
- **Important symbols/config:**
  - `(*SMIMEA).Sign`/`Verify` delegate digest/material extraction to `CertificateToDANE`.
  - `SMIMEAName(email, domain)`: SHA-256 local-part hash truncated to 28 bytes + `._smimecert.` label.
- **Dependencies:** `crypto/x509`, `sha256`, `hex`.
- **Integration role:** Higher-level helper around SMIMEA RR fields defined in `types.go`.
- **Risks/study notes:** Name generation assumes caller supplies properly prepared local-part/domain per spec context.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/svcb.go`
- **Purpose:** SVCB/HTTPS RR model, parsing, packing/unpacking, and per-key value implementations.
- **Important symbols/config:**
  - `SVCBKey` constants and key-string maps (`mandatory`, `alpn`, `ech`, `dohpath`, `ohttp`, etc.).
  - `(*SVCB).parse`: priority + target + `key=value` parsing, quoted value handling, key factory dispatch.
  - `SVCBKeyValue` interface and concrete types (`SVCBMandatory`, `SVCBAlpn`, `SVCBPort`, hints, local/experimental keys).
  - Helpers: `svcbParamToStr`, `svcbParseParam`, `areSVCBPairArraysEqual`.
- **Dependencies:** `net`, `sort`, `encoding/binary`, string escape helpers.
- **Integration role:** Enables modern service binding DNS records and HTTPS RR support in pack/scan/duplicate flows.
- **Risks/study notes:**
  - Escaping/quoting logic is complex (especially ALPN double-escaping).
  - Some RFC semantic constraints intentionally left to caller (e.g., AliasMode + params, mandatory key consistency).

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/tlsa.go`
- **Purpose:** TLSA helper APIs for DANE TLS.
- **Important symbols/config:**
  - `(*TLSA).Sign`/`Verify` via `CertificateToDANE`.
  - `TLSAName(name, service, network)` builds `_port._network.name` after FQDN check and `LookupPort`.
- **Dependencies:** `crypto/x509`, `net`, `strconv`.
- **Integration role:** Convenience layer over TLSA RR fields.
- **Risks/study notes:** `LookupPort` means network/service interpretation depends on Go net database behavior.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/tools.go`
- **Purpose:** Track build-time tool dependency under `//go:build tools`.
- **Important symbols/config:** Blank import of `golang.org/x/tools/go/packages`.
- **Dependencies:** Go modules tooling convention.
- **Integration role:** No runtime impact; keeps `go generate` tool deps pinned.
- **Risks/study notes:** Build-tagged out in normal builds; easy to overlook when updating toolchain.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/tsig.go`
- **Purpose:** TSIG signing/verification implementation and provider abstraction.
- **Important symbols/config:**
  - Algorithms constants (`HmacSHA*`), `TsigProvider` interface.
  - Built-in providers: `tsigHMACProvider` (single secret), `tsigSecretProvider` (name→secret map).
  - `TsigGenerateWithProvider`, `TsigVerifyWithProvider`, internal `tsigVerify`.
  - Canonical MAC buffer construction via `tsigBuffer`; TSIG extraction via `stripTsig`.
  - Wire helper structs (`tsigWireFmt`, `macWireFmt`, `timerWireFmt`) and packers.
- **Dependencies:** HMAC/hash packages, wire pack/unpack helpers, message header manipulation.
- **Integration role:** Used by server request verification, response signing, and transfer code.
- **Risks/study notes:**
  - Mutates message header ID/ARCOUNT during processing; correctness depends on exact ordering.
  - Time-fudge validation uses post-signature verification (security hardening noted in comments).

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/types.go`
- **Purpose:** Central DNS type system: constants, RR struct definitions, string rendering, and low-level text helpers.
- **Important symbols/config:**
  - Global constants for RR types/classes/rcodes/opcodes and specialized enums.
  - Most RR struct definitions and `String()` methods.
  - Text/domain escaping utilities: `sprintName`, `sprintTxt`, `nextByte`, `escapeByte`.
  - Shared helpers: `cloneSlice`, `copyNet`, `splitN`, `TimeToString`/`StringToTime`.
- **Dependencies:** `net`, `time`, `fmt/strconv/strings`.
- **Integration role:** Foundation for parser (`scan_rr.go`), pack/unpack, duplicate detection, and user API.
- **Risks/study notes:** Many compatibility-sensitive presentation-format details live here; changes can alter round-trip text behavior.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/udp.go`
- **Purpose:** Non-Windows/non-darwin UDP session/OOB handling to preserve destination/interface info for reply source selection.
- **Important symbols/config:**
  - `SessionUDP` with `raddr` + control-message `context`.
  - `ReadFromSessionUDP` / `WriteToSessionUDP`.
  - `setUDPSocketOptions` enabling pktinfo control messages (IPv4/IPv6).
  - `parseDstFromOOB`, `correctSource`.
- **Dependencies:** `golang.org/x/net/ipv4`, `ipv6`, `net`.
- **Integration role:** Used by server UDP path for correct multi-homed response routing.
- **Risks/study notes:** Platform-dependent control-message semantics; silent degradation if OOB parse fails (`correctSource` returns nil).

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/udp_no_control.go`
- **Purpose:** Windows/darwin fallback where advanced UDP control-message source selection is unavailable/disabled.
- **Important symbols/config:**
  - Simpler `SessionUDP` with only remote address.
  - Basic read/write wrappers; no socket options.
- **Dependencies:** `net`.
- **Integration role:** Build-tag alternate for `udp.go`.
- **Risks/study notes:** Cannot preserve destination/interface context; reply source-address behavior may differ on multi-address hosts.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/update.go`
- **Purpose:** Helpers to construct RFC 2136 dynamic update messages (prerequisites + updates).
- **Important symbols/config:**
  - `Msg` methods: `NameUsed`, `NameNotUsed`, `Used`, `RRsetUsed`, `RRsetNotUsed`, `Insert`, `RemoveRRset`, `RemoveName`, `Remove`.
  - Uses synthetic `ANY` records/class conventions (`ClassANY`, `ClassNONE`, `TypeANY`) and zero TTL.
- **Dependencies:** `Msg`, `RR`, `RR_Header`, constants.
- **Integration role:** Client-side ergonomics for generating correct update packet sections.
- **Risks/study notes:** Some methods mutate caller-provided RRs (`Used`, `Insert`, `Remove` alter header class/ttl), which can surprise shared-object usage.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/version.go`
- **Purpose:** Library version declaration.
- **Important symbols/config:** `Version = v{1,1,72}` with `String()`.
- **Dependencies:** `fmt`.
- **Integration role:** Exposes vendored library semantic version to callers/tooling.
- **Risks/study notes:** In vendored trees, value may lag upstream; useful for compatibility triage.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/xfr.go`
- **Purpose:** DNS zone transfer (AXFR/IXFR) client+server helpers over a `Conn`, including TSIG and optional TLS.
- **Important symbols/config:**
  - `Transfer` config: timeouts, TSIG provider/secret, TLS.
  - `In` dispatches to `inAxfr`/`inIxfr` goroutines emitting `Envelope` channel.
  - `Out` streams envelopes to client, maintaining TSIG timers-only chaining.
  - `ReadMsg`/`WriteMsg` integrate TSIG verification/generation.
- **Dependencies:** `Conn`, `Msg`, TSIG functions, SOA checks, timeouts.
- **Integration role:** Core for authoritative zone sync and transfer-serving workflows.
- **Risks/study notes:** Channel + connection lifecycle ordering is deliberate; IXFR state machine depends on SOA sequencing and can be fragile against nonconforming servers.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/zduplicate.go`
- **Purpose:** Generated per-RR deep equality (`isDuplicate`) used for duplicate detection/normalization logic.
- **Important symbols/config:**
  - Type-specific comparisons for all supported RRs.
  - Name comparisons via `isDuplicateName`; SVCB uses `areSVCBPairArraysEqual`.
- **Dependencies:** RR structs from `types.go`, helper comparators.
- **Integration role:** Performance-oriented, type-safe duplicate checks without reflection.
- **Risks/study notes:** Generated file must stay synchronized with RR model changes; manual edits are overwritten.

