# Research: sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/57fda97bea3df3d8db8c74a69afe499047f18b07

Source group: `group-026603-ff7de0febded`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/43775dbb5d6232899c90c58436e6dfbd386e890f`
- **Purpose:** Maximal stress seed: very long, repeated TLS 1.2-style SRP handshake blobs.
- **Important symbols/config:** Recurrent `16 03 03` records, repeated ClientHello/ServerHello-like chunks, large duplication and tail truncations.
- **Dependencies/integration:** Consumed by `gnutls_srp_client_fuzzer`; targets record parser, handshake decoder, SRP client state machine.
- **Risks/study notes:** High risk of loop/path explosion, state desync, length/accounting bugs; good for timeout and OOM guard validation.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/43c8fd66c9e445cc0431c2e3838de7f934702124`
- **Purpose:** Mixed “mostly-valid then noisy tail” transcript.
- **Important symbols/config:** Starts with standard `16 03 03` flow, later injects random high-entropy blocks and short terminal records.
- **Dependencies/integration:** Exercises parser transitions from structured handshake into malformed payload.
- **Risks/study notes:** Useful for post-handshake boundary checks and “continue parsing after corruption” behavior.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/444c04c03364fccd12a5b2fb624a5c3d240ca62e`
- **Purpose:** Tiny-record flood seed.
- **Important symbols/config:** Heavy repetition of `16 03 3a 00 01 15`-style 1-byte handshake records with invalid version `0x3a`.
- **Dependencies/integration:** Targets record framing logic more than semantic handshake parsing.
- **Risks/study notes:** Prime for CPU-heavy loops, off-by-one in record iteration, and version-gating bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4471e8ded6c6764fe5377bff6151710120c53f81`
- **Purpose:** Alert/handshake alternation seed.
- **Important symbols/config:** Repeated `15 03 3a` alert records, then a short `16 03 03` handshake fragment.
- **Dependencies/integration:** Exercises alert handling and re-entry into handshake parser.
- **Risks/study notes:** Good for state-reset correctness and unexpected alert storms.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/44f5f6a34fe9d135ba3f9fe8784c34bf03fa85d7`
- **Purpose:** Mutated SRP handshake with corrupted field blocks.
- **Important symbols/config:** Normal-looking prologue, then zeroed/shifted fields and repeated tiny `15 03 03 00 02 16 69` alerts.
- **Dependencies/integration:** Hits SRP parameter decode plus alert processing.
- **Risks/study notes:** Candidate for malformed extension parsing and bad state after partial server messages.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/454210ef21febf56032f14185d2d76fce9895415`
- **Purpose:** Multi-branch transcript seed (handshake + large record storm).
- **Important symbols/config:** Starts valid-ish, inserts altered `ServerHello` segment, then long runs of short `16 03 03 00 03 ...`.
- **Dependencies/integration:** Exercises deep state transitions and repeated record handling.
- **Risks/study notes:** Useful for parser recovery, integer accumulation bugs, and repeated-small-record performance.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/454de1303e131cc9a81b30904257cef1d790c67d`
- **Purpose:** Compact loop seed for repeated tiny records.
- **Important symbols/config:** `16 03 00/3a` tiny-record pattern; abrupt truncation.
- **Dependencies/integration:** Record-size/path handling in fuzz harness.
- **Risks/study notes:** Good off-by-one and early-EOF case.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4a02f8df17b685e010a898f8a2f7e3299a8e87e6`
- **Purpose:** Handshake with huge zero padding and mixed payloads.
- **Important symbols/config:** Large zero run inside handshake message; later normal-like tail and terminal records.
- **Dependencies/integration:** Tests length-vs-content assumptions in handshake body parsing.
- **Risks/study notes:** Good for sparse-input handling and checks that parse logic does not trust semantic non-zero content.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4ba67a6e16fe6c0d23303c2d73fd64b362c6f519`
- **Purpose:** Composite/concatenated seed with duplicated handshake fragments.
- **Important symbols/config:** Multiple repeated ClientHello-like blocks; inserted long repeated-byte noise.
- **Dependencies/integration:** Drives concatenated-session behavior in one input buffer.
- **Risks/study notes:** Targets parser restart assumptions and stale-state reuse bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4c337c3f6889e6ef4a6bb0472dc21eecfcdb4eea`
- **Purpose:** Variant of multi-stage handshake + short-record flood.
- **Important symbols/config:** Valid-like opening, altered middle records, long `16 03 03 00 03 ...` series.
- **Dependencies/integration:** Deep SRP client path plus record-loop logic.
- **Risks/study notes:** Good for cumulative-length overflows and timeout behavior.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4d1e95a705e3a169c52f69d8a0d8609ab2c3a265`
- **Purpose:** Corrupted short-handshake mutation.
- **Important symbols/config:** Similar to `44f5...` style with modified identity/random fields and short alert tail.
- **Dependencies/integration:** SRP credential/extension parser pathways.
- **Risks/study notes:** Useful for malformed-name and extension-length validation.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4db66cc5fa9621746ce394601d04c3462537ed8f`
- **Purpose:** “SUITEB” themed stress seed.
- **Important symbols/config:** Repeating ASCII `ISUITEB19`, `I*`, `G\x06_`, duplicated sessions and truncated joins.
- **Dependencies/integration:** Handshake parser plus cipher-suite / extension text-like mutation paths.
- **Risks/study notes:** Good for parser robustness under repetitive semistructured garbage.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4f5eead9acc579856f695f44af5b1b64c344a247`
- **Purpose:** Minimal hello seed.
- **Important symbols/config:** Single short `16 03 03` handshake record with sparse fields.
- **Dependencies/integration:** Fast path for minimal parse acceptance/rejection.
- **Risks/study notes:** Great for base-case coverage and quick crash triage.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/4fe500cc4bc453c7f38ed7b06cd57396cb58f279`
- **Purpose:** Compact alert-loop mutation.
- **Important symbols/config:** Repeating `15 03 3a 00 02 ...` pattern.
- **Dependencies/integration:** Alert record decode loop.
- **Risks/study notes:** Detects alert-loop denial patterns and broken termination conditions.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/502e097cfa7245648678c410b0570948de3c2cc6`
- **Purpose:** Extended tiny-record flood corpus element.
- **Important symbols/config:** Very long `16 03 3a/00` one-byte record chain.
- **Dependencies/integration:** Record iterator, per-record dispatch, and limits.
- **Risks/study notes:** Important for performance bounds and anti-hang protections.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/529b9373e0a20c82381d208f5b8ebc75e1d7289c`
- **Purpose:** SRP-tag mutation (`"SRP"` appears in payload).
- **Important symbols/config:** Standard opening then altered SRP/identity-like bytes and short alert loop.
- **Dependencies/integration:** SRP-specific parser/state transitions.
- **Risks/study notes:** Good for semantic SRP edge cases under mostly-handshake framing.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/5332746b2cf62eca48eccbcd8376da7bbbe780f5`
- **Purpose:** Long-form tiny-record flood variant.
- **Important symbols/config:** Similar to other `03 3a` floods but with occasional different lengths (`d`, `K`, `2`, etc).
- **Dependencies/integration:** Same record-framing stress path.
- **Risks/study notes:** Variation helps bypass dedup and explore distinct loop counters/branches.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/5339d13839a2891295087935cf7f7724c0e368c8`
- **Purpose:** Large concatenated mixed-valid/mixed-corrupt transcript.
- **Important symbols/config:** Multiple full handshake blocks, duplicated chunks, inserted zero runs, altered headers.
- **Dependencies/integration:** End-to-end harness behavior on multi-session concatenation.
- **Risks/study notes:** High value for stale-state carryover and parser resynchronization flaws.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/55020a5f8241b3caca1206cb619fcd89925ccf29`
- **Purpose:** Near-complete transcript with a midstream corruption.
- **Important symbols/config:** Valid-ish sequence with one chunk splice around key-exchange/random area.
- **Dependencies/integration:** Handshake parser continuity checks.
- **Risks/study notes:** Finds “accept then fail late” bugs and miscomputed handshake transcript hashes.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/563edf2fd6f6846d6147bbbda8dedb7da174f5d7`
- **Purpose:** Another SUITEB-heavy repetitive seed.
- **Important symbols/config:** Repeated `ISUITEB19`, `I*`, `G\x06_`, duplicated blocks and partial joins.
- **Dependencies/integration:** Cipher-suite/extension and record parser stress.
- **Risks/study notes:** Useful for detecting quadratic behavior on repetitive near-token streams.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/57fda97bea3df3d8db8c74a69afe499047f18b07`
- **Purpose:** Full transcript with altered early handshake-type byte (`02 10 00...`).
- **Important symbols/config:** Mostly complete flow then valid-like tail.
- **Dependencies/integration:** Handshake type dispatch and strictness checks.
- **Risks/study notes:** Good for incorrect message-type acceptance and state machine bypass.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/5d0edcbe4d17d5f6b29bb35ca87b9c691a4287ec`
- **Purpose:** TLS 1.1-ish (`03 02`) mutation with split branches.
- **Important symbols/config:** Version downgrades plus altered lengths and abrupt ending.
- **Dependencies/integration:** Version negotiation and backward-compat parsing paths.
- **Risks/study notes:** Targets version-specific assumptions and legacy path bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/5f4c350b7da3e77a6443c3e3051197f0003a7279`
- **Purpose:** Small extension/repetition seed.
- **Important symbols/config:** Repeats short tuples (`) 00 17`, `# 00 03`) in a compact frame.
- **Dependencies/integration:** Extension list iteration and duplicate-key handling.
- **Risks/study notes:** Good for duplicate extension handling and minimal input path coverage.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/626a43a8438a69579ab6d3a3cbe404025fcd5193`
- **Purpose:** Multi-copy full transcript with minor per-copy mutations.
- **Important symbols/config:** Repeated full blocks; slight header/byte shifts between copies.
- **Dependencies/integration:** Re-entrant parse behavior in one buffer.
- **Risks/study notes:** Can reveal state leakage across logically separate conversations.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/62ddd655f6c6578074b14e95b70c4362def6d0b0`
- **Purpose:** Corrupted full transcript transitioning into tiny-record storm.
- **Important symbols/config:** Early handshake corruption, then many `16 03 03 00 03` fragments.
- **Dependencies/integration:** Mixed semantic + framing fuzz path.
- **Risks/study notes:** Good for “error then continue” stability and branch explosion controls.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/634480085d63b57bc2a4b80e52324bf070fbda8e`
- **Purpose:** Long tiny-record flood variant.
- **Important symbols/config:** Same `03 3a` one-byte flood with varying repeated lengths.
- **Dependencies/integration:** Record dispatch loop.
- **Risks/study notes:** CPU starvation and loop termination correctness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/642c4bedb13cdde6f650ade25910ef9ec5057802`
- **Purpose:** Minimal two-record version edge.
- **Important symbols/config:** `16 03 02 00 5d` then truncated `16 03 02`.
- **Dependencies/integration:** Short read / EOF handling in record parser.
- **Risks/study notes:** Strong off-by-one and partial-header test.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/647ad57a4c23ef5bc285a3c38e0b1f2ba97bed89`
- **Purpose:** SUTI tokenized tiny-record mutation.
- **Important symbols/config:** ASCII `SUTI`, repeated `]d` fragments, inconsistent record headers.
- **Dependencies/integration:** Header parser tolerance to garbage interleaving.
- **Risks/study notes:** Good for desync recovery tests.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/64be6318ec5ae395a0f8f0ec64026b8499eab121`
- **Purpose:** Very short malformed hello.
- **Important symbols/config:** Invalid version `03 5f`, short ext block.
- **Dependencies/integration:** Early rejection path.
- **Risks/study notes:** Ensures parser fails cleanly on impossible versions.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/64d9e22534097455b774b6b93d9c635717c2b820`
- **Purpose:** Alert-loop micro-seed.
- **Important symbols/config:** Repeated `15 03 3a` two-byte payload alerts.
- **Dependencies/integration:** Alert decode path.
- **Risks/study notes:** Same anti-loop/time budget relevance as sibling seeds.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/667f69ae5f17b4f38ca5de3963d93ec0c0d9585b`
- **Purpose:** Handshake -> SUITEB mixed stream.
- **Important symbols/config:** Starts as normal SRP flow then transitions to `ISUITEB...` pattern.
- **Dependencies/integration:** Cross-path behavior between standard and mutated suite-like blocks.
- **Risks/study notes:** Can catch parser confusion when payload dialect changes midstream.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/675126b1d654daf8e5dceb7b22a9cabe7ced7a6a`
- **Purpose:** Tiny alert sample.
- **Important symbols/config:** Two `15 03 03 00 02 16 64`-style records.
- **Dependencies/integration:** Minimal alert parsing.
- **Risks/study notes:** Useful as a reducer endpoint and sanity seed.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/6922d1e329c33c291b927a0ef3b338775a2d8d92`
- **Purpose:** Corrupted SRP handshake with repeated alert tail.
- **Important symbols/config:** Similar to `44f5/79f5/8a82` family; mutated identity/random and many `16i` alerts.
- **Dependencies/integration:** SRP parsing + repeated short records.
- **Risks/study notes:** Good family seed for differential behavior across small byte deltas.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/6ab488d5b3abac1d66052f2780ac94a674c0f73c`
- **Purpose:** Extension-list corruption stress.
- **Important symbols/config:** Excessive repeated `#` blocks and malformed lists after handshake header.
- **Dependencies/integration:** Extension decoding and bounds checks.
- **Risks/study notes:** High probability for length-mismatch and iterator errors.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/6f231526771c3c702856acd763ea24f556978dfa`
- **Purpose:** Out-of-order record-type seed.
- **Important symbols/config:** Begins with `17 03 03` (application data) while carrying handshake-like bytes.
- **Dependencies/integration:** Record-type dispatch correctness.
- **Risks/study notes:** Detects assumptions that first record is always handshake.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7035b3d77c102e1895124ce462411d66d515045e`
- **Purpose:** Full transcript with duplicated completion chunks.
- **Important symbols/config:** Normal large block followed by extra tail duplications.
- **Dependencies/integration:** Transcript finalization and “extra bytes after finish” handling.
- **Risks/study notes:** Good for strict EOF semantics and post-finish parser behavior.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/718a8549e44bee6e9f6eed75ef8a2efb0ae7e927`
- **Purpose:** Corrupted handshake + pseudo-finished records.
- **Important symbols/config:** Altered random/version bytes, injected short records and partial structures.
- **Dependencies/integration:** Mixed happy-path/error-path transitions.
- **Risks/study notes:** Useful for catching inconsistent cleanup on partial success.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7507aa860da2e3f602feff6791c1c53a6efa1769`
- **Purpose:** Full-ish transcript ending with dense short-record section.
- **Important symbols/config:** Valid opening, then long chain of `16 03 03 00 03...`/`15` variants.
- **Dependencies/integration:** Deep handshake then flood path.
- **Risks/study notes:** Tests resource handling after significant prior state allocation.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/75c17bf8e13128afcf3cbba9ce242aba1590d07d`
- **Purpose:** Massive SUTI/`]d` tiny-record flood.
- **Important symbols/config:** Highly repetitive small records with repeated header permutations.
- **Dependencies/integration:** Record framing loop and malformed-header resilience.
- **Risks/study notes:** High timeout risk; strong candidate for iteration caps.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7681db5ad2678fb6c4bcfa13ff2f786f1b8d48c7`
- **Purpose:** Large hello with oversized repeated extension entries.
- **Important symbols/config:** Many repeated empty/near-empty extension vectors.
- **Dependencies/integration:** Extension table parsing and dedup logic.
- **Risks/study notes:** Good for memory growth and extension-count limits.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/76d24aa92cab7458a495a7ec0d9f5b72ac3f798f`
- **Purpose:** Short malformed TLS 1.1-like hello.
- **Important symbols/config:** `16 03 03 00 3b` then compressed noisy payload and abrupt end.
- **Dependencies/integration:** Early handshake parse path.
- **Risks/study notes:** Useful for quick parser rejection correctness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/76e93e31b1006cd67c445fa119982736da91a84b`
- **Purpose:** Minimal alert-only input.
- **Important symbols/config:** `15 03 03 00 01 16`.
- **Dependencies/integration:** Alert parser entry.
- **Risks/study notes:** Baseline for shortest non-empty failing case.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/77389dd6eadc4cde9280a9c12443d3b754800ae0`
- **Purpose:** Tiny ServerHello-like seed.
- **Important symbols/config:** Single short handshake with minimal ciphers/exts.
- **Dependencies/integration:** Fast path field extraction.
- **Risks/study notes:** Good for reducer and deterministic reproduction.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/777ccf05c016d0ce365a8a248c8dce0b8b8a2732`
- **Purpose:** Corrupted SRP + branch-injected alternative paths.
- **Important symbols/config:** Normal start, then inserted mini-hello blocks with altered lengths/IDs.
- **Dependencies/integration:** SRP parser with branchy malformed alternatives.
- **Risks/study notes:** Targets mis-merge of partially parsed fields.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/789b2eb9628673d66ee5029dc5b7e31b478e2b71`
- **Purpose:** Multi-stage flow with many post-handshake tiny records.
- **Important symbols/config:** Standard-like opening + long chain of `15/16 03 03 00 02`.
- **Dependencies/integration:** End-of-handshake behavior under repeated alerts.
- **Risks/study notes:** Good for termination-state hardening.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/79f558e2bee6d214c85a8e0f97831e2047b5c4e1`
- **Purpose:** Corrupted client hello variant (close to `6922...` family).
- **Important symbols/config:** Extension fields set to atypical zeros; repeated tiny alerts at tail.
- **Dependencies/integration:** ClientHello extension parsing.
- **Risks/study notes:** Tests tolerant parsing vs strict rejection boundaries.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7a5f9b2339a600e9d93fd4f6b47aa16f98b8f0ef`
- **Purpose:** Full transcript with mid-block corruption and shortened finished segment.
- **Important symbols/config:** Normal headers but injected invalid bytes around transcript tail.
- **Dependencies/integration:** Handshake transcript and finished-message parser.
- **Risks/study notes:** Useful for hash/state mismatch and partial tail acceptance bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7a737683c46a14ca8dd305fa16de168315a1752c`
- **Purpose:** Very large concatenated multi-session seed.
- **Important symbols/config:** Multiple complete handshake copies, type/version drifts, inserted zero runs.
- **Dependencies/integration:** Robustness of sequential parse in one input.
- **Risks/study notes:** High-value for stale context reuse and parser reset correctness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7b55ca54d4de64c9d80db3295b66ff9b30496f2f`
- **Purpose:** Short malformed header with partial extension bytes.
- **Important symbols/config:** Handshake-like start then immediate truncation.
- **Dependencies/integration:** Header length checks.
- **Risks/study notes:** Excellent off-by-few-byte guard test.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7d32c86d4bce3aef80b38d5b80fd40620f1747c1`
- **Purpose:** Duplicate-handshake splice seed.
- **Important symbols/config:** ClientHello-like block repeated with shifted boundary markers.
- **Dependencies/integration:** Reparse handling after partial duplicated frame.
- **Risks/study notes:** Can expose double-consume and stale-pointer issues.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7e51a8b2d8af683ef9e2fffeabe50efd3f6de776`
- **Purpose:** Corrupted SRP transcript variant.
- **Important symbols/config:** Similar to `6922/79f5` but with distinct corruption points in identity/hash area.
- **Dependencies/integration:** SRP parameter and extension decode.
- **Risks/study notes:** Differential seed for pinpointing fragile offsets.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7ef684e6544a9b75b1caa33ff5cb5733ad523b0d`
- **Purpose:** Full transcript with targeted byte flips in middle and near tail.
- **Important symbols/config:** Keeps structure mostly intact; injects altered bytes in encrypted-like segments.
- **Dependencies/integration:** Late-stage parser and integrity/error paths.
- **Risks/study notes:** Good for finding subtle state corruption rather than immediate parse failure.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/7f3fa2b369c457ead781f392f72553f72da3b7dc`
- **Purpose:** Hybrid seed: tiny-record flood + alert micro-loop.
- **Important symbols/config:** Long `16 03 3a` pattern with interleaved `15 03 3a 00 02` subsequences.
- **Dependencies/integration:** Record-iteration code under mixed types.
- **Risks/study notes:** Useful for transition bugs between handshake and alert loops.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/8061705cb7b18013dda4485e4da07f9aa9695741`
- **Purpose:** Corrupted hello family variant.
- **Important symbols/config:** Normal shell + altered short fields; ends in `16i` alert sequence.
- **Dependencies/integration:** SRP hello + alert handling.
- **Risks/study notes:** Reinforces coverage of mutation neighborhood around same base seed.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/80ae66ca63128a5f3682a81e86bc01e52d25f3a6`
- **Purpose:** Certificate-heavy seed with embedded DER/X.509 data.
- **Important symbols/config:** Contains long ASN.1 certificate blob (`GnuTLS Test CA`, server cert text visible), then regular handshake records.
- **Dependencies/integration:** Exercises certificate parsing paths, not only SRP framing.
- **Risks/study notes:** High-value for ASN.1 length parsing, allocation bounds, and cert-chain handling.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/82bbd562e2079aa9b58c5150b28f2938cc629b3e`
- **Purpose:** Full transcript with single-byte perturbations.
- **Important symbols/config:** Near-canonical block; one altered byte in late payload.
- **Dependencies/integration:** Deep path regression/fragility detection.
- **Risks/study notes:** Good for semantic edge crashes that only happen after long valid prefix.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/830dbd99c3d040628f514c1edaee564e832eb099`
- **Purpose:** Tiny malformed message-length seed.
- **Important symbols/config:** Very short `16 03 03 00 1d ...` with inconsistent nested lengths.
- **Dependencies/integration:** Length-field sanity checks.
- **Risks/study notes:** Good for parser bail-out correctness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/832381a9beaee52a52bc3f74c366ac96f9a3ce64`
- **Purpose:** Repeated short-fragment mutation with invalid inter-record sequencing.
- **Important symbols/config:** Mixed `16/15` tiny records and repeated `d[`/`d``-like chunks.
- **Dependencies/integration:** Fragment aggregation and parser resync logic.
- **Risks/study notes:** Targets split-message handling assumptions.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/8403a3283754b68ba134aef0742bdece86e9472f`
- **Purpose:** Short SUTI token variant.
- **Important symbols/config:** `SUTI` plus repeated `]d` tiny records, ends quickly.
- **Dependencies/integration:** Minimal malformed-record routing.
- **Risks/study notes:** Fast reproducer for tiny-record bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/846b0c05d35729444726522bbf2a3d2a8b9ea90f`
- **Purpose:** Corrupted handshake branch seed.
- **Important symbols/config:** Normal prologue then alternate malformed handshake records (`00W`, `00P` sections).
- **Dependencies/integration:** Branch handling after initial successful parse.
- **Risks/study notes:** Useful for catching state-machine divergence and bad rollback.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/85fdadbf4da9a7a403e7f4f189873e6ce5bc6cd6`
- **Purpose:** Long duplicated transcript with heavy zero insertion.
- **Important symbols/config:** Multiple copies of full handshake payload, added zero regions and altered small fields.
- **Dependencies/integration:** End-to-end parser with repeated long buffers.
- **Risks/study notes:** Good for memory churn, dedup limits, and path explosion control.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/890d50e1c13f17a9cf6722c7260bff770df869e6`
- **Purpose:** Full transcript plus mini alert chain appended.
- **Important symbols/config:** Standard handshake body, then short `15 03 03 00 02 16 64` pattern.
- **Dependencies/integration:** Post-handshake alert handling.
- **Risks/study notes:** Checks cleanup path after successful/near-successful parse.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/895552ea43cc4c5d60ab4cb8a764e1cbf217db04`
- **Purpose:** Truncated short-handshake seed.
- **Important symbols/config:** Starts like ClientHello then cuts around extension list.
- **Dependencies/integration:** Early EOF and short-buffer handling.
- **Risks/study notes:** Useful minimal crash reproducer if parser trusts announced lengths.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/8a822a1d757edbb043efa413a99a30b37488f021`
- **Purpose:** Another corrupted SRP hello + alert tail variant.
- **Important symbols/config:** Same family structure as `44f5/6922/79f5`, with slightly different terminal record chain.
- **Dependencies/integration:** SRP path mutation neighborhood coverage.
- **Risks/study notes:** Good for triaging mutation-sensitive crashes.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/8b81123f1dce78c3a459d7df339a5d824dba3688`
- **Purpose:** Minimal malformed 5-byte seed.
- **Important symbols/config:** `16 00 03 00 02 08 00 00` style incomplete header/body.
- **Dependencies/integration:** Earliest parser entry guards.
- **Risks/study notes:** Ensures no assumptions on minimum TLS header completeness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/8f9e164a91f5832eb8748fb7be2cd66571362387`
- **Purpose:** Alert-loop + tiny handshake splice variant.
- **Important symbols/config:** Repeated `15 03 3a` blocks and short `16 03 03` hello fragment.
- **Dependencies/integration:** Alert-to-handshake transition.
- **Risks/study notes:** Similar risk profile to `4471...` but with slightly different payload bytes.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/916b707366f5dad3da3d501ab3eef6abb1f580fd`
- **Purpose:** Very short malformed ClientHello-like sample.
- **Important symbols/config:** `16 03 03 00 34` with sparse list fields and abrupt stop.
- **Dependencies/integration:** Short-path handshake field parsing.
- **Risks/study notes:** Good for fast coverage of extension count/length checks.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/937fcf31a54a1789c5617177ab302e90bf606a58`
- **Purpose:** Very long tiny-record flood (continuous).
- **Important symbols/config:** Repeating one-byte handshake records with invalid versioning.
- **Dependencies/integration:** Record iterator robustness.
- **Risks/study notes:** Key seed for hang/time-budget protections.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9718e8ff346d1e260dd3d55d7c38df4ae4e83500`
- **Purpose:** Long tiny-record flood variant (alternate pattern distribution).
- **Important symbols/config:** Similar to `937f...` with additional long-run structure changes.
- **Dependencies/integration:** Same record-loop dependency path.
- **Risks/study notes:** Variation helps uncover counter-dependent bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9718fb3a289dc909abfddc5ad0f079f4d08f9b1b`
- **Purpose:** Compact malformed ServerHello with odd cipher/ext list.
- **Important symbols/config:** Short frame with inconsistent extension lengths (`00 23`, `00 0a` style fragments).
- **Dependencies/integration:** Nested list parsing.
- **Risks/study notes:** Good for extension boundary correctness.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9732d0bc9a25981d714d7478a5ad8fbd510c8afc`
- **Purpose:** Full transcript plus altered mid-phase server block.
- **Important symbols/config:** Standard opening; mutated subsequent `ServerHello`-like record and short-record chain.
- **Dependencies/integration:** Multi-phase handshake semantics.
- **Risks/study notes:** Good for late-failure cleanup and state integrity.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/988adae93793511214633c9e7592f56688f7c845`
- **Purpose:** Extreme tiny-record repetition with unusual version bytes.
- **Important symbols/config:** Massive repeats of `16 03 28 00 08 ...`; frequent duplicate 8-byte blocks.
- **Dependencies/integration:** Record parser under nonstandard versions and high repetition.
- **Risks/study notes:** Strong stressor for throughput, loop bounds, and version dispatch tables.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/99e7e9578302154ebbcce0f5a31b70cff9e7cdec`
- **Purpose:** Small malformed hello with sparse cipher list.
- **Important symbols/config:** `16 03 03 00 32` then short nested list with inconsistent lengths.
- **Dependencies/integration:** Handshake list parsing.
- **Risks/study notes:** Useful for fast fail-path coverage.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9b5d4d369cf1a3c7e05bec28ce17c0c7168faf8c`
- **Purpose:** Composite duplicated transcript with inserted noisy region.
- **Important symbols/config:** Full block + repeated corrupted copies; large repeated-noise sequence in middle.
- **Dependencies/integration:** Sequential parse and recovery.
- **Risks/study notes:** Good for parser resync and stale-state bugs.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9b9ebf860e1000cc11232fe6e8a9022c0aeb91cf`
- **Purpose:** Full transcript with subtle header corruption (`16 03 03 40 ...`).
- **Important symbols/config:** Mostly canonical bytes except malformed record length/header in late phase.
- **Dependencies/integration:** Record header validation after deep parse.
- **Risks/study notes:** Targets late-stage robustness and header sanity checks.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9d766d63ab262149c5e75b3988adb2272181d1a0`
- **Purpose:** Minimal malformed 5-byte-ish seed.
- **Important symbols/config:** `16 03 02 00 05 09 00 30 28...` partial content.
- **Dependencies/integration:** Initial record header/body minimum checks.
- **Risks/study notes:** Ensures graceful handling of tiny incomplete records.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9e482f97cbbc8ce79b604aa76468e63803a76ed9`
- **Purpose:** Corrupted SRP hello family variant.
- **Important symbols/config:** Same structural pattern as `44f5/6922`; one altered mid-field and changed tail bytes.
- **Dependencies/integration:** SRP hello parsing and alert handling.
- **Risks/study notes:** Useful for mutation cluster analysis around a common crashing base.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/9f454572c0d2a022c2636778ed5027c897230741`
- **Purpose:** Large mixed flood seed (handshake + alert loops).
- **Important symbols/config:** Long `16 03 3a` chains with inserted `15 03 3a` chunks and size drifts.
- **Dependencies/integration:** Record-loop dispatch under mixed types.
- **Risks/study notes:** High-value for denial-style hangs and loop termination correctness.

