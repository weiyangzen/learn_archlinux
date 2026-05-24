### `43775dbb5d6232899c90c58436e6dfbd386e890f`
- Purpose: Large stress corpus input for `gnutls_psk_client_fuzzer`, built from repeated TLS-like record sequences.
- Important symbols/configuration: Recurrent TLS record headers (`0x16 0x03 0x03`), handshake type `0x02` blocks, repeated extension-looking regions (`0x00 0x17`, `0x00 0x23`), and many duplicated fragments.
- Dependencies: Parsed by GnuTLS record/handshake decoding paths under PSK-client fuzz target; relies on fuzzer harness buffering and state transitions.
- Integration role: Exercises long-session parsing, replayed handshake fragments, and parser behavior when valid-looking records are concatenated excessively.
- Risks: High CPU/time consumption, quadratic parsing paths, state desynchronization bugs, and potential OOB/length-handling faults under repeated partial structures.
- Study notes: Treat this as a “state exhaustion + repeated transcript” seed, not a minimal reproducer.

### `43b09acee035991e16c04ef7d87d1c3e05d00d92`
- Purpose: Very small malformed handshake-like sample for early-path parser checks.
- Important symbols/configuration: Starts with `0x16 0x03 0x03` and short `ServerHello`-like body (`0x02`), then truncated extension/cipher fields.
- Dependencies: Initial TLS record header parsing, handshake length validation, extension bounds checks.
- Integration role: Fast-fail seed for header/length sanity branches.
- Risks: Off-by-one in short-length parsing and underflow/overread on extension loops.
- Study notes: Useful for isolating first-failure behavior before deep cryptographic paths.

### `441ff4bf0cd3553b008cd373190387786d5d0e37`
- Purpose: Medium-large high-entropy transcript-like seed with mixed normal-looking and corrupted regions.
- Important symbols/configuration: Starts with `0x16 0x03 0x03 0x00 0x5f`; later includes short control-like records (`...00 01 01`) and encrypted-looking payload.
- Dependencies: Record fragmentation logic, handshake-body parsers, post-handshake/control record handling.
- Integration role: Bridges “plausible handshake” into noisy tail data to test recovery and state robustness.
- Risks: Mis-synced state machine after one malformed inner field; incorrect carry-over across record boundaries.
- Study notes: Good candidate for differential minimization around transition from structured to random bytes.

### `449f5922c1776ee33981f39ef55ffe6caf2561a9`
- Purpose: Variant of prior transcript with repeated short handshake subrecords.
- Important symbols/configuration: Repeated `0x16 0x03 0x03 0x00 0x4b` chunks and `0x0c` handshake-type-looking blocks; EC-point-like `0x04...` payload appears.
- Dependencies: Server-key-exchange-like message parsing, repeated-message handling, extension loops.
- Integration role: Tests duplicate/looped handshake message acceptance and parser re-entry behavior.
- Risks: Infinite/long loops, duplicate-state confusion, and stale-pointer reuse between repeated submessages.
- Study notes: Compare against `441ff...` to identify which extra short records trigger divergent paths.

### `456c42f6139c6af9bceeb8d19e06d93d1159608f`
- Purpose: Complex long seed mixing large handshake records and additional record types.
- Important symbols/configuration: Includes `0x16 0x03 0x03 0x02 0x0a`, `0x16 ... 0x03 0xd2`, plus `0x18 0x03 0x03 0x00 0x04` (heartbeat-type record shape).
- Dependencies: Large-length record allocation/copy paths, multi-record sequencing, heartbeat/control record dispatch.
- Integration role: Deep-path stress of length accounting and cross-record state transitions.
- Risks: Memory pressure, integer overflow in length math, and parser confusion when switching record content types mid-flow.
- Study notes: High-value for sanitizer runs (ASan/UBSan) due to diverse record types and large declared lengths.

### `470a7d6e41fb4507a93d35902496ce0a8832cd98`
- Purpose: Repetition-heavy tiny-record corpus entry.
- Important symbols/configuration: Many `0x16 0x03 0x03 0x00 0x01 <byte>` records; occasional odd-version forms (`0x16 0x03 0x80`).
- Dependencies: Record loop driver, per-record minimal payload handling.
- Integration role: Stresses hot loops and state updates under thousands of near-empty records.
- Risks: Performance pathologies, unexpected state transitions from invalid version bytes, and edge-case counters.
- Study notes: Useful for profiling parser throughput and detecting non-linear per-record overhead.

### `48a854525d8528d3e44c648178180edac60506bc`
- Purpose: Extended version of repetitive one-byte-record stress pattern.
- Important symbols/configuration: Same repetitive `0x16 0x03 0x03 ... 0x00 0x01` structure but substantially longer and with more mutation drift.
- Dependencies: Same as `470a...` with stronger emphasis on sustained loop stability.
- Integration role: Long-run fuzz seed for timeout/perf regression detection.
- Risks: Hang/slowdown without crashing; hidden integer wrap in cumulative counters.
- Study notes: Pair with execution-time limits and coverage diffing versus `470a...`.

### `49711f362e73d887e65f943e26bba836b1b3e13e`
- Purpose: Short malformed transcript with unusual version/content bytes followed by longer encrypted-like segment.
- Important symbols/configuration: Starts `0x16 0x03 0x55 ...` (nonstandard version byte pattern), later returns to `0x16 0x03 0x03`.
- Dependencies: Version validation, fallback parsing behavior, record re-synchronization.
- Integration role: Tests whether parser can reject bad header then safely continue or terminate.
- Risks: Incorrect version handling causing undefined dispatch paths.
- Study notes: Good seed for checking strict-vs-lenient version acceptance in fuzz harness mode.

### `4b4612278c14bdc173442dcb4ecf681521e53676`
- Purpose: Handshake start followed by many short alert-like records.
- Important symbols/configuration: After initial `0x16 0x03 0x03 ...`, repeated `0x15 0x03 0x03 0x00 0x05/0x00 0x03` patterns dominate.
- Dependencies: Alert record parser, repeated-alert handling, state teardown logic.
- Integration role: Exercises error-path robustness and repeated-alert consumption.
- Risks: Re-entrant error handling bugs, double-free-like cleanup paths, and inconsistent connection-finalization state.
- Study notes: Valuable for validating idempotent teardown logic after fatal/nonfatal alert storms.

### `4bc75e0ef3bd4841549874108886ff5a78cdb588`
- Purpose: Extremely long mutated repetition corpus with periodic anomalies.
- Important symbols/configuration: Massive runs of minimal TLS records like `470a/48a`, with occasional header corruption and injected variant bytes.
- Dependencies: High-frequency record parser loop, malformed-header recovery code.
- Integration role: Broad “fuzz grinder” seed to keep parser in tight loops while intermittently forcing rare branches.
- Risks: Timeouts, edge-case state corruption after sporadic malformed injections, and coverage dilution from huge repetitive payload.
- Study notes: Prime candidate for testcase minimization into multiple focused seeds.

### `4c584e6aa373f9d3bdc570e4d72312f813fe3415`
- Purpose: Ultra-minimal malformed input.
- Important symbols/configuration: Tiny sequence `0x16 0x03 ...` with insufficient bytes for full record semantics.
- Dependencies: Earliest header-length guards.
- Integration role: Confirms robust handling of truncated buffers at parser entry.
- Risks: Read-before-length-check defects.
- Study notes: Keep as a canary seed for fast regression checks.

### `4c8fe96a6586b979c6402c7036d6ded9f0aab72f`
- Purpose: Repetition-heavy seed with additional corruption/control-record injections.
- Important symbols/configuration: Mostly one-byte `0x16 0x03 0x03` records; later includes mixed record types and odd fragments (`0x15`, `0x17`, malformed lengths).
- Dependencies: Record-type switch logic and malformed-length checks in long-running sessions.
- Integration role: Tests parser resilience when a stable repetitive stream abruptly changes format.
- Risks: State machine drift and mishandled parser resets on type changes.
- Study notes: Compare coverage with `4bc75...` to isolate value of injected non-handshake records.

### `4d81e4ee7d9fcb549a46c748610365e8ffebe199`
- Purpose: Short malformed legacy-version-like sample with duplicated motifs.
- Important symbols/configuration: Starts `0x16 0x03 0x21`, repeats similar byte groups, ends abruptly.
- Dependencies: Protocol version checks and malformed record rejection paths.
- Integration role: Edge case for nonstandard version bytes plus partial duplication.
- Risks: Misclassification as SSLv2/legacy path and incorrect parser branch selection.
- Study notes: Useful for auditing version-normalization logic in fuzz target.

### `4dc71f2e074c6e9329520b0909cf3bcb2a25a600`
- Purpose: Compact handshake-like sample with repeated random/session fields.
- Important symbols/configuration: `0x16 0x03 0x03 0x00 0x59 0x02...`; duplicated random-like blocks and repeated extension markers (`0x00 0x17`).
- Dependencies: ServerHello/session parsing, extension list parsing.
- Integration role: Valid-looking skeleton with intentional internal duplication to probe semantic assumptions.
- Risks: Trusting duplicated fields without consistency checks.
- Study notes: Good for semantic validator hardening, not just structural bounds checking.

### `4dd412f729e7c6a364cb774094926eae93fc11a7`
- Purpose: Small malformed handshake with mixed short fields and suspicious extension lengths.
- Important symbols/configuration: Begins `0x16 0x03 0x03 0x00 0x3b 0x02...`, includes compact extension-like tail and abrupt termination.
- Dependencies: Short-record handshake decoding and extension-length validation.
- Integration role: Tests parser behavior near boundary-sized handshake messages.
- Risks: Length-field trust leading to overread in compact records.
- Study notes: Useful minimal seed for reproducing “small packet, deep parse” bugs.
