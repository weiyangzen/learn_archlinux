# Research: sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/too-large-packet

Source group: `group-008910-a924cf6bd818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/discover`
- **Purpose:** Seed input representing a near-minimal DHCPDISCOVER message for the DHCP relay fuzz target.
- **Important symbols/config (inferred from bytes):** BOOTP-style header starts with `01 01 06 00` (request, Ethernet, MAC length 6), transaction ID field populated, client-hardware area includes ASCII `ABC123`, DHCP magic cookie appears as `63 82 53 63`, and DHCP message type option appears as `35 01 01` (DISCOVER), followed by end marker.
- **Dependencies:** Exercises DHCP/BOOTP header parser and DHCP option parser in the relay code path.
- **Integration role:** “Known-good-ish” baseline corpus item to keep nominal parse paths reachable during fuzz mutation.
- **Risks:** If parser assumes stricter field semantics than this seed provides, it may hide or overfit coverage; still useful as canonical protocol shape.
- **Study notes:** Good reference sample to compare against malformed seeds (`sample1/2`) when triaging crashes.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/offer`
- **Purpose:** Seed input representing a DHCPOFFER response packet.
- **Important symbols/config (inferred):** Starts `02 01 06 00` (reply), includes non-zero address fields, same visible `ABC123` client identifier area, cookie `63 82 53 63`, message type option `35 01 02` (OFFER), then option terminator.
- **Dependencies:** Same parser stack as `discover`, but hits server-reply/offer handling branches.
- **Integration role:** Complements `discover` to cover both request and reply semantics in relay parsing.
- **Risks:** Address-field interpretation bugs (endianness, bounds, relay-agent assumptions) are more likely here than in purely zeroed packets.
- **Study notes:** Pairing `discover` and `offer` likely anchors corpus minimization around two protocol-valid control paths.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/sample1`
- **Purpose:** Mutated malformed packet for robustness fuzzing beyond valid DHCP structure.
- **Important symbols/config (observed):** Mixed binary/noise payload, repeated filler patterns (`iiii...`), fragmented option-like sequences including repeated `35 01`, inconsistent spacing/length-like bytes, and truncated-looking tails.
- **Dependencies:** Stresses defensive parsing in option walkers, length checks, and state transitions after partial header decode.
- **Integration role:** Edge-case corpus member to trigger parser error paths not hit by valid `discover/offer`.
- **Risks:** High chance of provoking integer/offset misuse, unterminated option scans, or invalid read/write if bounds checks regress.
- **Study notes:** Treat as “structure-adjacent garbage”: useful for testing resilience to internally inconsistent option lengths.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/sample2`
- **Purpose:** Another malformed/degenerate seed emphasizing zero-heavy and repeated-byte regions.
- **Important symbols/config (observed/inferred):** Begins with request-like `01 01 06`, large zero blocks, repeated `03` bytes in hardware-address area, later cookie-like bytes near tail but with potentially corrupted/shifted option encoding.
- **Dependencies:** Targets parser behavior on sparse packets and late/ambiguous DHCP option blocks.
- **Integration role:** Expands coverage for “mostly empty + malformed trailer” cases that can expose parser state-machine assumptions.
- **Risks:** False positives in cookie detection, misaligned option parsing, and edge behavior when payload has minimal entropy.
- **Study notes:** Useful contrast to `sample1`: this one stresses under-populated inputs rather than dense noisy mutation.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-relay/too-large-packet`
- **Purpose:** Oversized stress corpus entry to test packet-size handling and parser robustness under extreme input length.
- **Important symbols/config (observed):** Very large concatenated/mutated binary with repeated DHCP-like fragments, repeated cookie/option motifs, long filler runs, duplicated substructures, and embedded anomalous numeric strings; appears intentionally beyond normal DHCP datagram size expectations.
- **Dependencies:** Exercises size guards, allocation paths, loop termination in option parsing, and any relay-side truncation/validation logic.
- **Integration role:** Critical for fuzzing DoS-style failure modes (CPU/memory blowups) and boundary bugs.
- **Risks:** Integer overflow in length arithmetic, pathological parse time, memory pressure, and repeated-fragment parser desynchronization.
- **Study notes:** High-value seed for sanitizers and timeout tuning; prioritize when validating hard limits and early-reject paths.

