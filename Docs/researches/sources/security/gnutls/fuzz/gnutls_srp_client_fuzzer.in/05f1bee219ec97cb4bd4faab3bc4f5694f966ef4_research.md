# Research: sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/05f1bee219ec97cb4bd4faab3bc4f5694f966ef4

Source group: `group-026602-1e3e019078cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `008f27dda83b42ecc0c9beac18f1b624df581d00`
- **Purpose/pattern:** Full multi-record TLS/SRP conversation seed with mostly coherent structure, then mutated trailing records.
- **Key symbols/config:** Repeated `16 03 03` handshake records, `14 03 03` change-cipher-spec, and large opaque encrypted payload blocks.
- **Dependencies/integration:** Consumed by `gnutls_srp_client_fuzzer` as raw input bytes; exercises GnuTLS record, handshake, and SRP-client state parsing.
- **Risks/study notes:** Good “baseline” corpus shape; useful for differential mutation studies because corruption appears late, not at first record.

### `00d92ad7191133bedade6b46ede3ace4d5230c8b`
- **Purpose/pattern:** Header/extension-list stress case with short transcript and many repeated tiny extension-like entries.
- **Key symbols/config:** Frequent `00 16`/`00 17`-style fields and repeated zero-length-ish blocks.
- **Dependencies/integration:** Targets extension decoder and bounds checking in ClientHello/ServerHello parsing paths.
- **Risks/study notes:** High risk of length/accounting bugs; useful for extension loop and deduplication logic review.

### `01f777253b481f4c64661101316f923368d5899e`
- **Purpose/pattern:** State-machine stress via long runs of tiny records.
- **Key symbols/config:** Repetition of short records like `16 03 03 00 02 5d 64`, mixed with odd version bytes (`03 49` etc.).
- **Dependencies/integration:** Hits per-record dispatch logic and version/content-type validation.
- **Risks/study notes:** Useful for detecting infinite loops or record-fragment handling issues.

### `02316b6e8c6cadb23602a36f8954a84b4560929f`
- **Purpose/pattern:** Alert-flood corpus.
- **Key symbols/config:** Repeated `15 03 3a 00 02 ...` alert records with minimal variation.
- **Dependencies/integration:** Exercises alert handling/teardown paths repeatedly.
- **Risks/study notes:** Good for checking alert-rate robustness and cleanup idempotency.

### `02378f485aae1857a5356c935d390ce290731206`
- **Purpose/pattern:** Mixed handshake + alert corruption with filler bytes.
- **Key symbols/config:** `WWWW...` filler runs, repeated short alert/handshake fragments, malformed interleaving.
- **Dependencies/integration:** Forces parser to recover across mixed valid/invalid records.
- **Risks/study notes:** Useful for resynchronization behavior after mid-stream corruption.

### `02f3111bcdfcb49f5ed7b1c117edbb7506b72508`
- **Purpose/pattern:** Near-baseline transcript with oversized/noisy payload segment.
- **Key symbols/config:** Normal early handshake framing; later long high-entropy/padded block.
- **Dependencies/integration:** Targets decrypt/opaque payload length handling after CCS.
- **Risks/study notes:** Good candidate for over-read/under-read checks in encrypted-record handling.

### `0415a254e82978a3d3b3ba9d3eaf700006aff375`
- **Purpose/pattern:** Baseline handshake plus duplicated second phase and alert tail.
- **Key symbols/config:** Repeated `15 03 03 00 02 16 69`-like alerts after larger records.
- **Dependencies/integration:** Stresses re-entry into handshake/alert processing after partial completion.
- **Risks/study notes:** Useful for teardown-vs-restart edge cases.

### `05f1bee219ec97cb4bd4faab3bc4f5694f966ef4`
- **Purpose/pattern:** Very long concatenated/mutated session stream.
- **Key symbols/config:** Multiple baseline-like handshakes spliced together; truncations and repeated opaque blocks.
- **Dependencies/integration:** Exercises long-input handling and cumulative state transitions.
- **Risks/study notes:** High value for memory growth/leak checks and parser reset correctness.

### `061eab56359d98f5a2927666d8bf5b2ae849d94b`
- **Purpose/pattern:** Mega-corpus combining many motifs (record storms, suite-name strings, malformed transitions).
- **Key symbols/config:** Strings like `ISUITEB18`, `ISUITEB19`, `ISRP-DSS9`; heavy `16 03 28 00 08` repetitions.
- **Dependencies/integration:** Broad-spectrum hit across record parser, SRP suite parsing, and text/binary boundary handling.
- **Risks/study notes:** Prime “kitchen sink” seed; isolate subregions when triaging crashes.

### `081e9b695bf7ee8482ac211d3fe018916b4bf0f4`
- **Purpose/pattern:** Certificate-heavy mutated handshake.
- **Key symbols/config:** Embedded ASN.1/X.509 structures, OIDs, and SAN-like `localhost`.
- **Dependencies/integration:** Exercises cert-chain decoding and handshake integration under corruption.
- **Risks/study notes:** Strong candidate for deep parser bugs in DER length/field recursion.

### `0a413c74127e8f4bced227a9e7c69711be2dcc55`
- **Purpose/pattern:** Near-canonical baseline fuzz seed.
- **Key symbols/config:** Standard TLS 1.2-looking sequencing with handshake, CCS, encrypted records.
- **Dependencies/integration:** Good control sample for SRP client handshake path.
- **Risks/study notes:** Useful baseline for mutation-diff attribution.

### `0a462b0bb312e0a4e3aef0c11bf0e89958982b97`
- **Purpose/pattern:** Baseline variant with minor front-field mutation and short/truncated ending.
- **Key symbols/config:** Similar `16 03 03` framing, altered initial random/version bytes.
- **Dependencies/integration:** Targets early validation and end-of-stream handling.
- **Risks/study notes:** Good for testing strictness of transcript termination checks.

### `0b46591a353bf4dfb079f4603a6ff74980de2067`
- **Purpose/pattern:** Compact malformed handshake with broken lengths and abrupt stops.
- **Key symbols/config:** Inconsistent handshake lengths, altered content bytes around session/cipher fields.
- **Dependencies/integration:** Exercises first-pass handshake parsing and bounds checks.
- **Risks/study notes:** Useful for quick crash reproduction due to small size.

### `0e3562a631b9eace738d3f4c346cbe9473aac0dd`
- **Purpose/pattern:** Tiny malformed multi-record fragment.
- **Key symbols/config:** Odd record types/versions (`03 08`, `03 49`, mixed tiny lengths).
- **Dependencies/integration:** Tests lightweight parser entry and rejection paths.
- **Risks/study notes:** Good for minimal failing-input reduction.

### `0ebce05c1077f4fbfcfb8e4c317cd4e190e4a108`
- **Purpose/pattern:** Baseline-like transcript with midstream corruption and truncation near finish.
- **Key symbols/config:** Normal start; altered payload around encrypted/finished-like records.
- **Dependencies/integration:** Exercises transition from cleartext handshake to encrypted record processing.
- **Risks/study notes:** Valuable for state desync bug hunting.

### `10a9bd558f452dd0cb2be4e856d9f4f74c0792a3`
- **Purpose/pattern:** Minimal header-only seed.
- **Key symbols/config:** Very short `16 03 ...` record with tiny payload.
- **Dependencies/integration:** Parser smoke test for tiny/partial inputs.
- **Risks/study notes:** Excellent for EOF/short-read handling verification.

### `11cb7fadaaaf75f473a9f9d357d96c446fa3408a`
- **Purpose/pattern:** Triple-alert micro corpus.
- **Key symbols/config:** Repeated `15 03 3a 00 02 ...`.
- **Dependencies/integration:** Alert parser and repeated shutdown path.
- **Risks/study notes:** Useful for idempotent close-path testing.

### `11d937da6bd2c6c4032479b198ab52495eb1dd23`
- **Purpose/pattern:** Baseline handshake with subtle field mutation.
- **Key symbols/config:** Mostly identical to canonical seed, minor byte changes in extension/payload area.
- **Dependencies/integration:** Regression-check seed for mutation sensitivity.
- **Risks/study notes:** Good for bisecting behavior changes from small input deltas.

### `1410b0284f34e435d843a68761c766308a84785c`
- **Purpose/pattern:** Baseline plus injected `SRP-DSS` text and duplicated transcript chunks.
- **Key symbols/config:** Visible suite text contamination and repeated handshake bodies.
- **Dependencies/integration:** Stresses tokenizer/parser assumptions around binary vs symbolic suite data.
- **Risks/study notes:** Candidate for parser confusion and unexpected string matching branches.

### `1569f3fe14ef1af8f881235e77f1725b033a63ba`
- **Purpose/pattern:** Large alert storm.
- **Key symbols/config:** Hundreds of `15 03 3a 00 01 15`-style tiny alerts.
- **Dependencies/integration:** High-iteration alert handling and loop control.
- **Risks/study notes:** Good for performance and watchdog timeout behavior.

### `15bae6ae0ba4417f950f2f670a5359e0496f7caa`
- **Purpose/pattern:** Baseline with malformed later records and high-entropy tail.
- **Key symbols/config:** Early coherent handshake, then corrupted lengths/data and all-`FF` style runs.
- **Dependencies/integration:** Exercises fallback/error path after partial successful parse.
- **Risks/study notes:** Useful for post-error cleanup/resource integrity checks.

### `19434bf16c22cc4386d1c517bb40f4bbc89c315d`
- **Purpose/pattern:** Baseline with duplicated mid-handshake segments.
- **Key symbols/config:** Repeated blocks after initial `ClientHello` path; slight version/random mutations.
- **Dependencies/integration:** Targets replayed message handling and state progression checks.
- **Risks/study notes:** Can expose “accept duplicate handshake message” bugs.

### `199ea22af05f0209f65997bdc2729af13f7ac4d3`
- **Purpose/pattern:** Extremely repetitive short-record stream with occasional byte flips.
- **Key symbols/config:** Dominant `... 00 02 5d 64` motif and repeated mini-record sequences.
- **Dependencies/integration:** Deep stress on record-loop logic and incremental parser state.
- **Risks/study notes:** Monitor CPU-time amplification and loop termination conditions.

### `19ba1ba4632ab21fc937757fccb6b6953c9e3f8d`
- **Purpose/pattern:** Mixed tiny handshake records with uncommon version/type fields.
- **Key symbols/config:** Starts with unusual `16 03 67`; repeated `00 03`-length microframes.
- **Dependencies/integration:** Exercises tolerant parsing for malformed early handshake records.
- **Risks/study notes:** Useful for protocol-version sanitization checks.

### `19edad94762633ddb4c23009509e42068b5511e0`
- **Purpose/pattern:** Alternating short cleartext and alert-like records in long repetition.
- **Key symbols/config:** Repeated `16 03 00 01` and `15 03 3a 00 01`.
- **Dependencies/integration:** Hits interleaved record-type handling and state reset logic.
- **Risks/study notes:** Good for ensuring parser doesn’t assume monotonic handshake flow.

### `1a677bb7c408b19c293e8bec8f4f88579ba03ae6`
- **Purpose/pattern:** Short malformed ClientHello-like fragment.
- **Key symbols/config:** Early TLS header plus abrupt truncation and odd length bytes.
- **Dependencies/integration:** Entry-path bounds and partial-structure decoding.
- **Risks/study notes:** Good minimal seed for first-packet rejection behavior.

### `1ae0fbc9ca2fdfcb7d70df9852415f5b81cb6750`
- **Purpose/pattern:** Tiny handshake skeleton with contradictory lengths.
- **Key symbols/config:** Small `16 03 03` block followed by fragmentary fields.
- **Dependencies/integration:** Tests parser response to structurally incomplete messages.
- **Risks/study notes:** Useful for short-input sanitization and no-crash guarantees.

### `1c5f363d0852e7fccf6d777041ea932aac87bd2b`
- **Purpose/pattern:** Baseline-like flow with swapped/malformed content-type bytes near end.
- **Key symbols/config:** Mixed `15/16/17` transitions and repeated alert fragments.
- **Dependencies/integration:** Exercises record-type dispatch robustness mid-session.
- **Risks/study notes:** Good for invalid-type error propagation checks.

### `1c9413972d0f6b7e92668f9d992d0ea21fb897fb`
- **Purpose/pattern:** Ultra-short textual suite-marker fragment.
- **Key symbols/config:** `ISUIETB19`-like typo string with truncated record wrapper.
- **Dependencies/integration:** Stresses string handling in suite parsing under corruption.
- **Risks/study notes:** Good for typo/unknown-suite handling paths.

### `1f786e09591f42c8d2f8f53dd52b97eebae94a22`
- **Purpose/pattern:** Compact malformed handshake transcript.
- **Key symbols/config:** Odd version combos (`03 02`, `03 00`) and repeated short fields.
- **Dependencies/integration:** Early protocol negotiation and message-size validation paths.
- **Risks/study notes:** Useful for version downgrade/invalid-negotiation rejection checks.

### `247dedfb607ec32f1b8e2454e14baf099cd16787`
- **Purpose/pattern:** Certificate parser stress with large DER-like payloads and repeats.
- **Key symbols/config:** Visible ASN.1/X.509 OIDs, subject fields, repeated certificate blocks.
- **Dependencies/integration:** Exercises handshake certificate chain parsing and memory safety.
- **Risks/study notes:** High-value for nested length parsing and duplicate-chain handling bugs.

### `251c2370c724aaa34cd36fcd3576bc46d00bc522`
- **Purpose/pattern:** Repeated alert records with occasional malformed insertions.
- **Key symbols/config:** Dominant `15 03 3a 00 02 ...` plus broken fragments.
- **Dependencies/integration:** Alert loop handling and invalid-record recovery.
- **Risks/study notes:** Good for robust error-path iteration.

### `27a48b07f6f26f7cba5c4a021994f579eb61de5a`
- **Purpose/pattern:** Massive repetitive record storm (likely perf-oriented seed).
- **Key symbols/config:** Endless `16 03 28 00 08 ...` variants and repeated micro patterns.
- **Dependencies/integration:** Parser throughput and repeated record handling.
- **Risks/study notes:** Strong candidate for CPU/memory amplification and loop inefficiency.

### `28353c4c3538dfe7aee608a4910029a495290d24`
- **Purpose/pattern:** Baseline plus short alert bursts and corrupted secondary records.
- **Key symbols/config:** Normal opening handshake, then repeated tiny `15 03 03 00 02 16 69` tails.
- **Dependencies/integration:** Transition handling from handshake to alert flood.
- **Risks/study notes:** Good for post-handshake error-path stability.

### `292144d18b481d1a17f495a4639ea05a3aac7220`
- **Purpose/pattern:** Baseline with oversized zero-filled encrypted record area.
- **Key symbols/config:** Long run of zero bytes in place of typical encrypted payload.
- **Dependencies/integration:** Tests ciphertext record length checks and decrypt-path assumptions.
- **Risks/study notes:** Useful for detecting “all-zero payload” corner-case bugs.

### `2a61d855e27bb016e4963992c1307b51a96228d4`
- **Purpose/pattern:** Baseline with injected repeated ASCII (`H`) in deeper payload.
- **Key symbols/config:** `HHHH...` run inside large record; otherwise baseline frame.
- **Dependencies/integration:** Exercises payload opacity assumptions and parser resilience to patterned data.
- **Risks/study notes:** Good for mutation reproducibility (highly visible marker).

### `2b0c8dccb0b9ce9c66e7fb5d985fe07c66aabac7`
- **Purpose/pattern:** Small malformed hello with compressed extension set.
- **Key symbols/config:** Short `16 03 03 00 3a` form, sparse extension bytes, odd host/port-like text.
- **Dependencies/integration:** Targets strict length/field validation in hello parsing.
- **Risks/study notes:** Good quick seed for parser sanity checks.

### `2ccdf36c9542d465f82d79f5c779a14f33097de5`
- **Purpose/pattern:** Single tiny alert/record fragment.
- **Key symbols/config:** `15 03 64 00 02 3b 64` minimal structure.
- **Dependencies/integration:** Minimal path through record header and alert handling.
- **Risks/study notes:** Useful as a shortest-path negative test.

### `2db1b9726d1a4abb4b10f2a8523f892ee3916618`
- **Purpose/pattern:** Shortened variant of `28353...` family.
- **Key symbols/config:** Baseline front, then small alert repetitions and truncated tail.
- **Dependencies/integration:** Entry+midstream corruption handling.
- **Risks/study notes:** Smaller repro candidate when larger sibling seeds trigger failures.

### `2e4a6c0ced1bc6c0f1053f22b73a0c511b463cda`
- **Purpose/pattern:** Another huge repetitive `03 28` record storm.
- **Key symbols/config:** Dense loops of near-identical micro records with minor byte drift.
- **Dependencies/integration:** Performance and loop correctness under massive repetition.
- **Risks/study notes:** Prioritize for timeouts, watchdog, and parser throughput profiling.

### `2f79841bee6aeee60652532a9bedf163202af719`
- **Purpose/pattern:** Repetitive short-record corpus with occasional corrupt headers.
- **Key symbols/config:** Frequent `00 02 5d64` motifs; sporadic altered length/version bytes.
- **Dependencies/integration:** Tests tolerant handling of repeated tiny records and malformed inserts.
- **Risks/study notes:** Good for discovering parser desync from one-byte corruption.

### `2f7b8f9bbf5cc1c6023c6d3d233e65ccad9048c0`
- **Purpose/pattern:** Compact hello with repeated mini extension tuples.
- **Key symbols/config:** Multiple repeated `00 17 ... # 00 03 00 3a`-like chunks.
- **Dependencies/integration:** Extension list walker and duplicate-entry handling.
- **Risks/study notes:** Useful for extension dedup/order assumptions.

### `331ea011febe4f5fd50efc2131d4d5f02d6714d5`
- **Purpose/pattern:** Tiny handshake+alert fragment.
- **Key symbols/config:** Short `16 03 03` block and immediate `15 03 03` micro-alerts.
- **Dependencies/integration:** Entry parsing and early abort path.
- **Risks/study notes:** Good for low-overhead fuzz iterations.

### `33c957b6cc67c3e060b504671bba4f24241de4a1`
- **Purpose/pattern:** Medium repetitive short-record set.
- **Key symbols/config:** Repeated `16 03 03 00 02 5d64`/`03 49` patterns with minor noise.
- **Dependencies/integration:** Record-loop and partial-frame processing.
- **Risks/study notes:** Good middle ground between tiny and mega repetition seeds.

### `359f227b2ba95b68be09fe6e36616792db3e3a2b`
- **Purpose/pattern:** Baseline transcript with null-heavy mutation and text insertion.
- **Key symbols/config:** Zero-filled section in place of expected handshake bytes; `SRP-` text visible later.
- **Dependencies/integration:** Tests resilience when mandatory handshake substructures become null data.
- **Risks/study notes:** Strong for parser “must-have field” assumptions.

### `362ee3ae85a50cef1451f6be73bbc4657a800501`
- **Purpose/pattern:** Baseline variant with subtle one-byte/field perturbations.
- **Key symbols/config:** Mostly canonical structure; small anomalies in handshake payload bytes.
- **Dependencies/integration:** Regression-focused mutation for sensitive parser branches.
- **Risks/study notes:** Useful for pinpointing exact-byte crash triggers.

### `374e97c834d3c7225ee185ce6950f6b4230cfe10`
- **Purpose/pattern:** Short front-loaded handshake corruption.
- **Key symbols/config:** Early fields corrupted; embedded text marker `PERF`.
- **Dependencies/integration:** Early parser and extension/token handling.
- **Risks/study notes:** May be intended as performance sentinel input; good for quick negative tests.

### `39095813a41aba9b61c8e19ab9c581d7dc3ea11b`
- **Purpose/pattern:** Very large repetitive storm, same family as `27a48...`/`2e4a...`.
- **Key symbols/config:** Long runs of tiny `16 03 28` records with patterned permutations.
- **Dependencies/integration:** Heavy stress on record iteration and memory/time behavior.
- **Risks/study notes:** High timeout potential; ideal for profiling pathological loops.

### `3a1bf480939fe7c384bb27ac1ef8d7f9e577971a`
- **Purpose/pattern:** Alert/short-record flood similar to `19edad...`.
- **Key symbols/config:** Alternating tiny cleartext and alert frames repeated many times.
- **Dependencies/integration:** Exercises repeated error-handling and state transitions.
- **Risks/study notes:** Validate that repeated faults do not accumulate invalid state.

### `3a4a75d55a2fd075359575b8c1980c048d3376ad`
- **Purpose/pattern:** Another mega repetitive storm corpus.
- **Key symbols/config:** Dense repeated `16 03 28 00 08` motifs and minor byte drift.
- **Dependencies/integration:** Same integration role as large perf-stress seeds.
- **Risks/study notes:** Useful for consistency checks across similar high-volume seeds.

### `3a7b08860a6ae6a1526422699bbbb80af0e62ed0`
- **Purpose/pattern:** Baseline opening followed by long malformed tiny-record tail.
- **Key symbols/config:** Mixed content types/length anomalies and many repeated 3-byte record fragments.
- **Dependencies/integration:** Stresses parser recovery after initially valid handshake start.
- **Risks/study notes:** Good for detecting late-phase desync and error cascades.

### `3c5f77660e467f9e07fba1b69f0eb3e44b50f874`
- **Purpose/pattern:** Compact malformed ClientHello.
- **Key symbols/config:** Small frame with odd version/cipher values and shortened extension table.
- **Dependencies/integration:** Early hello validation path.
- **Risks/study notes:** Minimal repro candidate for front-end parser bugs.

### `3decb968dceb4d94e46b3ba607d39706f670a194`
- **Purpose/pattern:** Very short duplicated handshake fragment.
- **Key symbols/config:** Repeated tiny `16 03 03 ...` chunks with inconsistent lengths.
- **Dependencies/integration:** Bounds checks and duplicate-message handling.
- **Risks/study notes:** Good for tiny crash reproductions.

### `3e411d6f363a54d8fef83a79d23d77537ba03301`
- **Purpose/pattern:** Tiny malformed handshake seed, close to `1ae0...` family.
- **Key symbols/config:** Small header block + immediate short records/abrupt end.
- **Dependencies/integration:** Early parsing and EOF handling.
- **Risks/study notes:** Useful in minimization sets.

### `3f73c7bc1e47e1287d3d36d2d95a87165966f50f`
- **Purpose/pattern:** Long mixed seed with duplicated handshakes, SRP text mutations, and inserted markers (`NULL`).
- **Key symbols/config:** Baseline structure repeated, visible `SRP-DSS`/`NULL` strings, concatenated transcripts.
- **Dependencies/integration:** Broadly stresses SRP suite parsing plus state-machine transitions.
- **Risks/study notes:** High triage complexity; split by major transcript boundaries when debugging.

### `42253e3d8b39f5b7d1fe4c2543c5694eafbc4cf7`
- **Purpose/pattern:** Baseline with injected short alert fragments in midstream.
- **Key symbols/config:** Normal handshake records interrupted by repeated `15 03 03 00 02 ...`.
- **Dependencies/integration:** Tests robustness to unexpected alerts before handshake completion.
- **Risks/study notes:** Good for checking teardown correctness from intermediate states.

### `42bacba3f1bd9f154669b198c2fae51213eb1705`
- **Purpose/pattern:** Extremely large composite corpus combining handshake baselines, suite-name strings, record storms, and long filler runs.
- **Key symbols/config:** Contains `ISUITEB*`, `ISRP-DSS9`, repeated `16 03 28` storms, large repeated byte blocks (`[[[[...`), and mixed transcript splicing.
- **Dependencies/integration:** Maximal integration seed for parser, state machine, SRP ciphersuite handling, and cert/extension parsing under heavy corruption.
- **Risks/study notes:** Highest complexity and likely highest bug yield; triage by extracting subregions (baseline chunk, suite-string chunk, storm chunk) to isolate failures.

