# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/00e6dc8e9ca363c4fba4fc134c997f41b714e99f

Source group: `group-026575-5145c5482553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/002f49475e703160459fafbbb38a3cc81848dad3`
- **Purpose:** Mutated TLS-like ClientHello seed targeting PSK server parsing with malformed protocol/version and oversized textual fields.
- **Important symbols/config:** `16 03 30 ...` (nonstandard version), decimal max `18446744073709551615`, OID-like text `2.3.14.3.2.29`, long `8...`/`a...` runs.
- **Dependencies touched:** TLS record decoder, ClientHello field-length parsing, extension parsing, PSK identity/username handling.
- **Integration role:** Boundary/overflow-style corpus seed to push numeric/string edge cases early in handshake.
- **Risks:** Integer conversion overflow, excessive allocation from claimed lengths, parser desync from malformed version.
- **Study notes:** Compare behavior against strict TLS version gating and against any code that parses decimal substrings.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/007e68e1e4ba632954f33015ea1715d878b87fe6`
- **Purpose:** Near-valid TLS ClientHello with subtle extension/hostname corruption.
- **Important symbols/config:** Standard `16 03 01`/`03 03` handshake pattern, SNI-like `lo!alhost`, mixed extension blocks and trailing opaque bytes.
- **Dependencies touched:** SNI parser, extension length iterators, supported-groups/signature-algorithm decoders, PSK negotiation path selection.
- **Integration role:** Keeps parser on realistic path while perturbing metadata fields.
- **Risks:** Off-by-one in extension walks, invalid hostname character handling bugs, unexpected state continuation after malformed extension.
- **Study notes:** Useful for checking “recover vs abort” logic per-extension.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/00e6dc8e9ca363c4fba4fc134c997f41b714e99f`
- **Purpose:** Extreme stress seed with massive repeated records and oversized payloads.
- **Important symbols/config:** Repeated `16 03 01` fragments, very large decimal `340282366920938463463374607431768211456`, huge high-entropy/padding blocks.
- **Dependencies touched:** Record reassembly, handshake state machine, allocation/length validation paths, copy loops.
- **Integration role:** Memory-pressure and parser-throughput stressor in corpus.
- **Risks:** OOM, quadratic-time parsing, integer truncation in length arithmetic, watchdog timeouts.
- **Study notes:** Prioritize sanitizer runs for allocation failures and long-loop hotspots.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/0330c136f68ff7b9a32edcc4149c3378b41474d4`
- **Purpose:** Multi-record handshake transcript with mutated but structured follow-up records.
- **Important symbols/config:** ClientHello-like header, SNI `loealhost`, later `test` payload and additional TLS records (`14/15/16` style sequence patterns).
- **Dependencies touched:** Handshake parser, transition from hello to later handshake/application/alert processing.
- **Integration role:** Exercises state transitions beyond initial ClientHello parse.
- **Risks:** State confusion on unexpected record order, stale handshake context use, incomplete cleanup after parse error.
- **Study notes:** Good candidate for state-machine tracing instrumentation.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/04985118428b11a33ab1bab5c79527e7c09ccfb4`
- **Purpose:** Highly desynchronized mixed-protocol blob targeting record boundary robustness.
- **Important symbols/config:** Repeating malformed TLS headers, heavy `0x10` runs, embedded ASCII tokens like `PUT` and `CONNE`.
- **Dependencies touched:** Record framing, protocol discrimination, error recovery paths.
- **Integration role:** Cross-protocol confusion seed to test hard rejection and resync behavior.
- **Risks:** Parser lockups, accidental interpretation of non-TLS payload as structured TLS fields.
- **Study notes:** Inspect whether parser keeps consuming safely after first framing error.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/051b71cf0186fef98b2ccb01b63c778b0269a81a`
- **Purpose:** Text-heavy mutated ClientHello-like seed emphasizing long zero-padded identity/key-like regions.
- **Important symbols/config:** Long `0...`, repeated `E/k/F`, hex-looking substrings (`1578...`, `F28b...`), large null-filled tails.
- **Dependencies touched:** PSK username/key string handling, buffer length checks, extension parsing under noisy payloads.
- **Integration role:** Corpus diversity for structured-text-in-binary-field scenarios.
- **Risks:** Degenerate scans over long repeated bytes, boundary bugs when null-heavy payloads appear in text paths.
- **Study notes:** Check for hidden `strlen` assumptions on non-null-terminated fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/064af8cfc6c1e3be6f872321a671e6fcd21dc438`
- **Purpose:** Short malformed ClientHello variant with truncated tail.
- **Important symbols/config:** TLS-ish header, SNI-like `locilhoso`, altered extension values, abrupt end (`...q`).
- **Dependencies touched:** Extension list iteration, end-of-buffer checks, hostname extraction.
- **Integration role:** EOF/truncation edge case seed.
- **Risks:** Out-of-bounds reads on extension continuation, incorrect acceptance of partial handshake.
- **Study notes:** Useful for validating strict bounds checks at each nested length field.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/066a37ab094434dc5eb59ea675735a53a78d893b`
- **Purpose:** ClientHello-like seed with credential-related plaintext injections.
- **Important symbols/config:** Contains `DSAPrivateKey`, `PrivateAKey`, repeated key-like hex fragments plus padding.
- **Dependencies touched:** PSK identity parsing and any generic token scanners reached during diagnostics/logging.
- **Integration role:** Tests resilience when key-material-like strings appear in unexpected handshake fields.
- **Risks:** Misrouted parsing logic, over-trust in textual markers, logging/path confusion.
- **Study notes:** Verify no credential parser is accidentally invoked from handshake text blobs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/06b370a3d6fd5030769061da3b556c1d063e6d3f`
- **Purpose:** Mostly valid hello plus short follow-up records, with slight SNI corruption.
- **Important symbols/config:** `lo�alhost`, realistic cipher/extension scaffolding, small `test` record and final control records.
- **Dependencies touched:** SNI decoding with non-ASCII bytes, handshake continuation logic.
- **Integration role:** High-value “near-real traffic” seed with minimal corruption.
- **Risks:** Character-set assumptions in hostname validation, subtle state mismatch after malformed name.
- **Study notes:** Compare behavior to similar clean seed to isolate hostname-path coverage changes.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/07920896defcbe63b1c3eb717752c8cbff6883c6`
- **Purpose:** Template-derived seed emphasizing repeated marker characters and modified terminal lengths.
- **Important symbols/config:** Long zero runs with `J/E/T` blocks, key-like substring, end marker `... \x12\x00*\x000`.
- **Dependencies touched:** Vector-length parsing, padding handling, trailing-record checks.
- **Integration role:** Length-boundary mutation variant of baseline structured seed.
- **Risks:** Signed/unsigned confusion on small terminal fields; parser acceptance of malformed trailer.
- **Study notes:** Track exact failing offset to map which nested vector is being stressed.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/07bc6755bf79819fc2b3299fb574cf2c3b472a31`
- **Purpose:** Concatenated handshake fragments with deliberate extension corruption and appended junk.
- **Important symbols/config:** `localhost`, mutated extension bytes (`;'`, altered sig-alg data), embedded `RSA`, second ClientHello appended.
- **Dependencies touched:** Extension parser robustness, multi-message/session reset logic.
- **Integration role:** Tests parser behavior across failure + reparse in one input buffer.
- **Risks:** State leakage between parsed fragments, double-init/double-free patterns in restart paths.
- **Study notes:** Useful for checking whether parser resets completely after fatal alert.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/083faeee9c0b14e9f9196a80b1871502dd1473e3`
- **Purpose:** Numeric-overflow-focused text mutation within ClientHello-like structure.
- **Important symbols/config:** Injected huge decimal patterns (`...44073709551615...`), many `C/2/0` runs, malformed internal separators.
- **Dependencies touched:** Length and textual-field handling paths, extension decoding under polluted payloads.
- **Integration role:** Corpus seed for conversion/normalization edge cases.
- **Risks:** Overflow in decimal parsing helpers, runaway scans on long homogeneous data.
- **Study notes:** Check whether any debug/auxiliary conversion code is reachable during parse errors.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/085a80ebbc1951f91df24ceefc2c322b08c62d21`
- **Purpose:** Near-valid handshake with subtle extension-length/value corruption.
- **Important symbols/config:** Standard hello scaffold, hostname `localhost`, malformed extension segments (`  `, altered sig-alg bytes).
- **Dependencies touched:** Extension dispatcher, per-extension bounds checks, handshake continuation.
- **Integration role:** Good differential seed against cleaner hello samples.
- **Risks:** Extension parser reading past subvector end; inconsistent fatal/nonfatal error behavior.
- **Study notes:** Compare parser error codes with `06b370...` and `007e68...`.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/08c4873212303eefb97c4cdbdb12e57081e09057`
- **Purpose:** Max-integer and long-pattern mutation focused on PSK-related text zones.
- **Important symbols/config:** `18446744073709551615`, long `u/h/7` runs, hex-like ids (`3f255372fc0c23ca...`), nontrivial tail.
- **Dependencies touched:** Identity/key parsing paths, length-checked copies, record parser.
- **Integration role:** Variant of numeric/string stress seeds with different character classes.
- **Risks:** Allocation spikes from crafted lengths, parser slowdown on repeated chars.
- **Study notes:** Good for profiling worst-case parsing cost on repetitive low-entropy payloads.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/08f22ffec5dac7f9001ce36c2ae530504cdc5db2`
- **Purpose:** Record-flood seed with thousands of tiny repetitive TLS 1.2-like records.
- **Important symbols/config:** Repeated `16 03 03 00 0a ...` patterns, recurring short payload tags, embedded `PSK` token mid-stream.
- **Dependencies touched:** Record loop, per-record state updates, alert/application-data handling, throttling logic.
- **Integration role:** Throughput and state-stability stress case.
- **Risks:** High CPU loops, per-record resource leaks, cumulative state corruption over long sequences.
- **Study notes:** Instrument record-count limits and amortized per-record cost.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/097c119154a51de09f68a8b6ae35c6bf479a6243`
- **Purpose:** Large repeated-fragment corpus item for malformed handshake replay patterns.
- **Important symbols/config:** Repeated partial ClientHello segments, `loc` fragment, long padding regions, scattered control-like bytes.
- **Dependencies touched:** Resynchronization logic after malformed records, repeated parse/reject cycles.
- **Integration role:** Stresses robustness under long corrupted streams with recurring structure.
- **Risks:** Error-path memory leaks, inconsistent reset between repeated failures, timeout risk.
- **Study notes:** Check if reject path complexity grows with stream length.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/0a41d4020e25dc36a70f5f8737ca6ee1e162f617`
- **Purpose:** Noncanonical binary blob likely targeting low-level framing and table-driven parsing assumptions.
- **Important symbols/config:** Starts with nonstandard bytes, heavy repetition of `V` and quoted-byte motifs (`�"`), sparse zero islands.
- **Dependencies touched:** Initial record classification, generic bounds checks, fallback error handlers.
- **Integration role:** “Totally invalid input” anchor seed to keep rejection paths covered.
- **Risks:** Uninitialized reads in early classification, parser stuck in partial-frame loops.
- **Study notes:** Verify first-stage parser exits fast and deterministically.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/0ab980f0f6ecd30f7864688213ceb9dd6fd7509f`
- **Purpose:** Two-phase handshake-like seed mixing realistic and heavily corrupted hello records.
- **Important symbols/config:** First hello has unusual SNI `l9UITEB99`; second hello/random block is strongly mutated; ends with short control record bytes.
- **Dependencies touched:** Multiple ClientHello handling, extension parsing, state reset across back-to-back malformed handshakes.
- **Integration role:** Hybrid seed for coverage across both structured and chaotic parse paths in one input.
- **Risks:** Transition bugs when a second handshake appears after prior parse errors.
- **Study notes:** Useful for validating cleanup of partially initialized handshake/session objects.

