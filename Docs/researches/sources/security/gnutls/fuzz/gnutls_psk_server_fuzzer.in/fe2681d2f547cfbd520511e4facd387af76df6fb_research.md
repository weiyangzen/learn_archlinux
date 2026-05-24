# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fe2681d2f547cfbd520511e4facd387af76df6fb

Source group: `group-026581-0fb68611d75d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fc7c0b45173c2a10d5e04eba54629a0d3e6ce2ca`
- **Purpose:** Mutated TLS-like client trace seed (starts with handshake record marker `0x16 0x03` but nonstandard version bytes), aimed at PSK server handshake parser robustness.
- **Important symbols/config:** Exercises `LLVMFuzzerTestOneInput()` through `gnutls_handshake()` under PSK-enabled priority (`+ECDHE-PSK:+DHE-PSK:+PSK:+RSA-PSK`), using static `psk_key16`.
- **Dependencies:** `gnutls_psk_server_fuzzer.c`, `psk.h`, `mem_pull`/`mem_push` transport emulation.
- **Integration role:** Corpus entry keyed by SHA1 filename; likely a structure-preserving but heavily corrupted ClientHello variant.
- **Risks:** Noncanonical length/version fields can trigger edge-case parsing, state desync, and extension walker bugs.
- **Study notes:** Contains repeated patterned payload regions (`o/g/X/W`) useful for tracking parser progress vs. raw random bytes.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fca8587fe299fae9f8aaa645887b6a92427415a8`
- **Purpose:** Similar malformed handshake seed with aggressive repetition (`v`, `C`, `2`) to stress compression-free parsers and bounds checks.
- **Important symbols/config:** Fed directly into server-side handshake path; PSK callback always returns a 16-byte key.
- **Dependencies:** Same harness path (`gnutls_init`, credentials setup, handshake loop).
- **Integration role:** Mutation corpus member likely derived from trace-guided seed then pattern-filled.
- **Risks:** Repeated-byte runs can expose quadratic behavior or off-by-one handling in extension/opaque vector parsing.
- **Study notes:** Includes plausible handshake framing plus long low-entropy tails; good candidate for “accept header / fail deep parser” coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fcbde523337a0e68573d2963b59ec6500219d68e`
- **Purpose:** Hybrid seed mixing handshake scaffolding with ASCII/hex-like token fragments.
- **Important symbols/config:** Reaches PSK KX negotiation branches due to fuzzer priority string enabling all PSK variants.
- **Dependencies:** GnuTLS record + handshake parsers, extension decoders, memory transport callbacks.
- **Integration role:** Likely targets parser behavior with semi-structured “field-looking” substrings embedded in invalid vectors.
- **Risks:** Potential integer parsing/length-consumption corner cases when token-like bytes appear where binary vectors are expected.
- **Study notes:** Notable embedded fragments (`517406...`, `c80!...`) suggest mutation from previously structured numeric content.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fcee2012a29610d93d02909b23129edde05abb31`
- **Purpose:** Corrupted handshake seed with OID-like text (`2.5.29.35`) inserted into binary stream.
- **Important symbols/config:** Input is still processed in PSK server mode despite certificate-related-looking bytes.
- **Dependencies:** Same harness; x509 credentials are loaded in the server even for PSK-capable negotiations.
- **Integration role:** Cross-protocol contamination seed (certificate-ish strings in PSK trace) to test parser isolation.
- **Risks:** Misrouted extension parsing, unexpected ASN.1-like payload handling, and tolerant-but-wrong state transitions.
- **Study notes:** Useful for studying whether certificate-related parser code is reachable from malformed PSK negotiation paths.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fcf46f6b290ee939f79d600048ee7496d1ca5704`
- **Purpose:** Very short, heavily malformed record sequence seed.
- **Important symbols/config:** Minimal data stresses early record framing checks before full handshake parse.
- **Dependencies:** `gnutls_handshake()` record intake; mem transport short-read behavior.
- **Integration role:** “Tiny input” corpus member for early reject and alert-path coverage.
- **Risks:** Short-buffer handling bugs, partial-header logic mistakes.
- **Study notes:** Ends with bytes resembling TLS alert record preamble (`15 03 03`), useful for alert parser edges.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd18ee7f1ca0436095d723df6d6d6b90a478c889`
- **Purpose:** Multi-fragment malformed handshake seed with appended secondary handshake-like block.
- **Important symbols/config:** Can drive multiple handshake iterations in the loop (`do { gnutls_handshake } while non-fatal`).
- **Dependencies:** Record reassembly and state machine progression logic.
- **Integration role:** Tests handling of concatenated/extra records and renegotiation-like junk.
- **Risks:** State confusion between first and trailing handshake fragments; potential parser overrun if lengths are inconsistent.
- **Study notes:** Presence of second `0x16 0x03...` segment makes it valuable for multi-record transition coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd34dc20b58dea9ab80391a3ad3fc16b7f9c7f44`
- **Purpose:** Extremely large, repetitive malformed corpus input likely aimed at deep-path and performance/stability stress.
- **Important symbols/config:** Large input size plus repeated structures can force many parser loops and allocation paths.
- **Dependencies:** Full handshake parser stack, extension iteration, and fatal/non-fatal error handling.
- **Integration role:** High-cost stress seed for timeout/CPU/memory behavior under malformed PSK handshake traffic.
- **Risks:** Worst-case parse complexity, excessive recursion/iteration, integer overflow in cumulative offsets, OOM-like pressure.
- **Study notes:** Repeated near-identical blocks indicate mutation from a valid trace into a “length bomb” style testcase.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd36ea6fb95dbc95d5ede6396c0b2634cbc0ce32`
- **Purpose:** Structured-looking mutated seed with long hex-like sequences and repeated chunks.
- **Important symbols/config:** Parsed under same PSK-enabled priority; may still traverse extension handling before failure.
- **Dependencies:** Handshake extension parser, opaque vector length consumers.
- **Integration role:** Mid-size “semi-structured corruption” seed between tiny reject cases and huge bomb cases.
- **Risks:** Length/value mismatches across repeated blocks can expose stale-offset or duplicate-field handling defects.
- **Study notes:** Contains apparently duplicated token regions, useful for studying duplicate-extension behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd43e0cc6f2fa716f083131bf46b3818080f164c`
- **Purpose:** Short binary seed with sparse TLS-like markers and invalid framing.
- **Important symbols/config:** Targets early handshake dispatch with malformed content-type/version/length combos.
- **Dependencies:** Record layer decoder and handshake type gating.
- **Integration role:** Fast-execution negative testcase for early parser branches.
- **Risks:** Boundary handling issues in short malformed records.
- **Study notes:** Contains isolated `0x16 0x03 0x03` sequence late in buffer, probing mid-stream resynchronization behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd6aeba8bd195a5d0610915638fdadfd8987c321`
- **Purpose:** Compact malformed handshake with mixed binary and ASCII digits.
- **Important symbols/config:** Exercises tolerant parsing around extension lists and compact ClientHello-like payloads.
- **Dependencies:** Record/handshake parser plus memory transport read boundaries.
- **Integration role:** Small corpus entry for quick branch exploration.
- **Risks:** Ambiguous vector lengths and truncated fields may trigger subtle EOF-state bugs.
- **Study notes:** Good candidate for minimizing to isolate specific short-path parser assertions.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fd8eed89f313f43f87d4a1e83ab70019ba86fd91`
- **Purpose:** High-fidelity TLS 1.3-style ClientHello seed with rich extensions (appears close to real trace).
- **Important symbols/config:** Includes SNI `localhost`, ALPN-like/extension-rich blocks, key share, and PSK identity `test`; matches README trace generation flow for PSK.
- **Dependencies:** Broadest dependency coverage: record layer, TLS 1.3 handshake parser, extension decoders, PSK binder/identity handling.
- **Integration role:** Likely baseline “valid-ish” seed from real client trace; anchor for mutation-based fuzzing.
- **Risks:** Complex extension interactions (PSK + keyshare + sigalgs) are classic bug surfaces.
- **Study notes:** Prioritize this seed for differential tracing; it likely reaches deepest pre-auth handshake states.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fddd4a42b764c85c9ec222dc8a0fb05ee410868b`
- **Purpose:** Large mostly-valid TLS1.2/1.3-looking handshake with PSK markers and subsequent records.
- **Important symbols/config:** Contains visible `DHE-PS` text fragment, `localhost`, and `test` identity-like bytes.
- **Dependencies:** Same full handshake pipeline; likely reaches later handshake stages than synthetic garbage.
- **Integration role:** Rich seed for near-valid negotiation plus malformed tail behavior.
- **Risks:** Post-ClientHello state handling and transition from handshake to encrypted/alert records.
- **Study notes:** Strong candidate for regression tracking when changing PSK extension parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fe2681d2f547cfbd520511e4facd387af76df6fb`
- **Purpose:** Mutated handshake with OID-like substrings (`1.2.840.10045`) and max-int text (`18446744073709551615`).
- **Important symbols/config:** Parsed as raw TLS input; textual numeric artifacts can mimic boundary values during mutation.
- **Dependencies:** Extension parsers and vector length consumers.
- **Integration role:** Edge-value mutation seed stressing numeric boundary interpretations.
- **Risks:** Integer conversion/overflow-adjacent logic if parser utilities ever treat tokenized numerics specially.
- **Study notes:** Useful for testing robustness against text-like contaminants inside binary handshake vectors.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fed11bcb5db651296b62e315bdf00518a357db1b`
- **Purpose:** Very short malformed record/handshake seed.
- **Important symbols/config:** Nonstandard version bytes (`0x03 0x34`-like) push version negotiation rejection paths.
- **Dependencies:** Early record validation and handshake header parsing.
- **Integration role:** Low-cost corpus seed for quick reject-path coverage.
- **Risks:** Truncation and short-length parsing bugs.
- **Study notes:** Pair with `ff757...` for A/B comparison of tiny-field perturbations.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fef42b3f647d0a64fce21764a943e469256b39f8`
- **Purpose:** Ultra-short, highly malformed binary seed.
- **Important symbols/config:** Barely enough structure to test content-type/version/length gatekeeping.
- **Dependencies:** Record framing only; unlikely to reach full handshake.
- **Integration role:** Sentinel input for parser hardening at minimal lengths.
- **Risks:** Early-exit robustness, avoiding undefined reads on undersized buffers.
- **Study notes:** Useful for fuzz corpus minimization baselines and sanitizer smoke checks.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/feff24b6f43c72176f86f7e1e706fd9274be177c`
- **Purpose:** Large near-valid handshake variant with deliberate string corruption (`oocalsoht`) and algorithm-name noise (`RIPEMD2`).
- **Important symbols/config:** Still follows TLS ClientHello-like structure with extension blocks.
- **Dependencies:** SNI parser, signature/hash extension parsing, general handshake decoder.
- **Integration role:** Mutation of realistic seed to exercise semantic validation beyond syntax.
- **Risks:** Name parsing corner cases and unsupported/garbled algorithm identifier handling.
- **Study notes:** Good for checking graceful handling of almost-correct extension content.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/ff06855a81f6157ddf5d7a486f1afbe64c22c1bf`
- **Purpose:** Extended variant of `fd18...`-style patterned malformed handshake with repeated trailing blocks.
- **Important symbols/config:** Multiple similar fragments can force repeated parse attempts within one input buffer.
- **Dependencies:** Handshake loop/retry behavior, record boundary logic.
- **Integration role:** Transition-stress seed for handling duplicate or appended malformed handshake chunks.
- **Risks:** Parser state carryover defects between adjacent malformed records.
- **Study notes:** Compare coverage deltas vs. `fd18...` to isolate impact of extra trailing repetitions.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/ff757de12cc88a7505b9396acf1ef6f995c14045`
- **Purpose:** Tiny malformed seed, close sibling of `fed11...` with altered terminal fields.
- **Important symbols/config:** Same early-handshake path; small byte changes likely target specific parser branches.
- **Dependencies:** Record header and minimal handshake parser logic.
- **Integration role:** Corpus diversity for short input class.
- **Risks:** Subtle short-path branch bugs not hit by fully random tiny inputs.
- **Study notes:** Keep both tiny siblings to preserve branch variety during minimization.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/ffd254f8c28b353fa17bd04ae1fed9eb86f216eb`
- **Purpose:** Massive malformed handshake/record payload with extreme repetition and high-bit byte runs.
- **Important symbols/config:** Stresses parser memory/time behavior under very large hostile inputs in PSK server mode.
- **Dependencies:** Full record ingestion, extension traversal, error unwinding paths.
- **Integration role:** “Heavyweight stress” corpus seed for complexity and resilience testing.
- **Risks:** CPU blowups, allocator pressure, overflow in size arithmetic, long error paths.
- **Study notes:** High value for sanitizer/ASan+UBSan runs; low value for functional protocol semantics.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fff79ab3eaa1c013103214fe1adc102895131555`
- **Purpose:** Structured malformed seed with many numeric ASCII fields and repeated extension-id-like sequences.
- **Important symbols/config:** Includes max-u64 text (`18446744073709551615`) and repeated group/sigalgs-style bytes (`0x17/0x18/0x19` patterns).
- **Dependencies:** Extension list parsing and length accounting.
- **Integration role:** Boundary-value flavored structured mutation seed.
- **Risks:** Duplicate/looped extension entries and length inconsistencies may expose parser loop control bugs.
- **Study notes:** Useful for targeted mutation around extension vector lengths and list cardinality checks.

