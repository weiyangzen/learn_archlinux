# Research: sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/ffaab171bf1ebfc90bf950ea84e7564a92ce428e

Source group: `group-026605-1b8772a643e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/f0da315db9485bb7734e1b38d88a2d470b301212`
- **Purpose:** Large, highly-mutated TLS corpus input intended to drive deep SRP client handshake parsing paths and post-handshake record handling.
- **Important symbols/config:** Repeated TLS record framing bytes (`0x16 0x03 0x03`), many short records, recurring plaintext fragments like `ISUITEB19/20`, long runs of repeated bytes (`0x15`), and mixed record types (`0x14/0x15/0x16/0x17`-like patterns).
- **Dependencies:** Consumed by `gnutls_srp_client_fuzzer` harness; behavior depends on GnuTLS record layer + handshake/SRP state machine.
- **Integration role:** Stress seed for state explosion and parser resilience (record fragmentation, duplicated/looping handshake-like blocks, malformed sequencing).
- **Risks:** High chance of timeout/CPU-heavy paths, infinite-loop edge conditions, excessive allocation if length handling is weak.
- **Study notes:** Good candidate to map coverage around record reassembly and unexpected record-type transitions after partial handshakes.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/f22ddd0eef89a381a8f7ab2d4e48ba915aa9e4b7`
- **Purpose:** Mid-sized malformed TLS handshake sample with corrupted extension/certificate-like payload bytes.
- **Important symbols/config:** Starts with handshake record structure then shifts into irregular blocks and short `0x15 0x03 0x03 0x00 0x02`-style alert records.
- **Dependencies:** Same harness and GnuTLS handshake parser; likely targets extension parsing and error unwinding.
- **Integration role:** Negative test for robust rejection and safe teardown when records are partially valid then diverge.
- **Risks:** Error-path bugs (double free/state confusion) due to alternating valid-ish and invalid chunks.
- **Study notes:** Useful to inspect for coverage of alert handling immediately after malformed handshake body.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/f40d72317af98670a4468a5b8fced4245260c62b`
- **Purpose:** Extremely repetitive minimal-record stream designed to hammer record-loop logic.
- **Important symbols/config:** Dominant pattern of tiny TLS records with near-constant headers and lengths (`... 0x00 0x01 ...`), very long repetition chains.
- **Dependencies:** Record decoder and loop control in GnuTLS; fuzz harness input chunking.
- **Integration role:** Exercises parser throughput and boundary checks more than semantic handshake correctness.
- **Risks:** Performance/pathological loop behavior, counter overflow, watchdog-triggered timeouts.
- **Study notes:** Strong signal for evaluating “many tiny records” handling and anti-DoS guard behavior.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/f4919713f29616c52d07cd3bf53ca486c36e1df0`
- **Purpose:** Variant of repetitive tiny-record stress input, longer than `f40d...`, with small pattern mutations.
- **Important symbols/config:** Same repeated TLS-like short-record cadence, sporadic byte substitutions (`1`, `2`, `4`, `Z`, `N`-adjacent offsets in payload positions).
- **Dependencies:** Same record/state parser components.
- **Integration role:** Corpus diversification for loop/fragmentation paths so deduplication still keeps nearby but distinct edges.
- **Risks:** Same DoS-style parsing pressure; potential integer/state drift under prolonged malformed streams.
- **Study notes:** Compare against `f40d...` in minimization to identify which byte changes actually add unique coverage.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/f94228871802a3d8059cb8edb3717e0e24f88276`
- **Purpose:** Complex handshake-like sample with larger payload blocks and explicit follow-up records (including short CCS/alert/application-like records).
- **Important symbols/config:** Clear TLS 1.2-style headers, large blob after handshake framing, trailing block with repeated `X` bytes (padding/junk tail mutation signature).
- **Dependencies:** Handshake message parser, extension decoding, and record transition logic.
- **Integration role:** Drives deep parse before failure, then tests recovery across subsequent records.
- **Risks:** Large-length processing paths (bounds checks, memcpy limits), parser desync after oversized/mutated handshake vectors.
- **Study notes:** Prioritize for reproducing deep-stack crashes since it mixes realistic framing with heavy internal corruption.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/fea5071991e42e4f3ab6f5ebccae520885e946ae`
- **Purpose:** Handshake-plus-repetition hybrid input; begins plausible, then transitions into repeated short-record motifs.
- **Important symbols/config:** Starts with standard handshake header pattern, then many `ISUITEB19`-containing fragments and repeated tiny records.
- **Dependencies:** Both handshake and record-layer logic in SRP client context.
- **Integration role:** Bridges semantic parsing and stress parsing in one sample, good for state-transition robustness.
- **Risks:** Mid-stream mode switch can expose state machine assumptions (expecting consistent message class/phase).
- **Study notes:** Useful for checking whether parser correctly resets/aborts instead of continuing with stale handshake state.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/fee62e1d73b7e00aea45f60385329c639ec4862e`
- **Purpose:** Very short malformed ClientHello-like seed.
- **Important symbols/config:** Begins `0x16 0x03 0x03` with small declared length; includes minimal cipher/extension-like bytes but truncated overall.
- **Dependencies:** Early handshake decode path, especially minimum-length validation.
- **Integration role:** Fast-fail seed for sanity checks and parser front-door validation.
- **Risks:** Off-by-one and short-read bugs in initial structure parsing.
- **Study notes:** Good baseline for unit-style reproducer of “truncated handshake” handling.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/ffaab171bf1ebfc90bf950ea84e7564a92ce428e`
- **Purpose:** Tiny malformed record, likely corpus minimization artifact for a specific early reject path.
- **Important symbols/config:** Minimal TLS-like prefix with very short payload and little internal structure.
- **Dependencies:** Record header parsing and immediate validation/error path.
- **Integration role:** Ensures earliest-stage parser guards remain covered.
- **Risks:** None beyond classic short-buffer validation defects; mainly regression sentinel.
- **Study notes:** Keep as a smoke corpus entry; useful for catching accidental relaxation/tightening of first-pass checks.

