# Research: sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in/eb87e3378ef5243a1013a0cb8eea08f7c5dc536e

Source group: `group-026604-0c897e49ead8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### 9f62b3243b1b911355f6e110057df8a5ea531ac6
- **Purpose:** Large stress seed for SRP client parsing with many concatenated TLS records.
- **Key symbols/config:** Repeated `0x16 0x03 0x03` handshake records, duplicated ClientHello/ServerHello-like blocks, long replayed transcript tails.
- **Dependencies & integration:** Exercises `gnutls_srp_client_fuzzer` path through record framing, handshake reassembly, SRP-related extension handling.
- **Risks / study notes:** High risk of pathological loops, quadratic parsing, and buffer/length-state drift from repeated stitched fragments.

### 9fe3ee9a5c72a1b186206bbb768b839b16fc46c0
- **Purpose:** Minimal/truncated ClientHello-like seed.
- **Key symbols/config:** Starts with TLS handshake header then abruptly short extension/body content.
- **Dependencies & integration:** Targets early handshake header + extension-length validation.
- **Risks / study notes:** Good for underflow/out-of-bounds checks at first parse stage.

### a1890084e398c6070d1f2e125d394796eb479c6b
- **Purpose:** Synthetic short malformed handshake with filler bytes.
- **Key symbols/config:** Repeated `b`/`bbb...` payload, mixed `0x03 0x02`/`0x03 0x03` style version bytes.
- **Dependencies & integration:** Hits version negotiation and fixed-field decoding.
- **Risks / study notes:** Useful for parser assumptions about random length/content and version coherence.

### a38d89094d5dc853383105bddf669e1c7b80d2c6
- **Purpose:** Repetitive tiny-record corpus entry.
- **Key symbols/config:** Many short records with recurring `]d` / `I` / `0x0002` motifs.
- **Dependencies & integration:** Stresses record dispatch/state-machine transitions.
- **Risks / study notes:** Good for state desynchronization and “record storm” handling.

### a5b45e40ee7b69b8678e3d313ecd8f22702044c7
- **Purpose:** Valid-looking prefix plus massive sparse/zero-padded body.
- **Key symbols/config:** Starts as normal SRP handshake then long zero-heavy region and mixed random blocks.
- **Dependencies & integration:** Exercises parser behavior after initial successful framing.
- **Risks / study notes:** High value for memory-boundary checks and slow-path behavior on huge mostly-empty inputs.

### a6e4780daeff9887e11782e21978c7f356cbbd88
- **Purpose:** Compact TLS1.1-style SRP hello seed.
- **Key symbols/config:** `0x16 0x03 0x02` header, short extension/cipher lists.
- **Dependencies & integration:** Targets legacy-version SRP client parsing path.
- **Risks / study notes:** Good for version-specific branches and short-list parsing.

### a770f975d5bab9e5eb9f348e30dc9c794cecf0f7
- **Purpose:** Near-complete transcript with extra appended records.
- **Key symbols/config:** Canonical long handshake flow followed by additional mutated blocks.
- **Dependencies & integration:** Drives deep handshake parsing beyond hello stage.
- **Risks / study notes:** Valuable for post-handshake/state cleanup correctness.

### a8216de0d3e6c57b2f54313a2bf498b066231a99
- **Purpose:** Corrupted canonical handshake variant.
- **Key symbols/config:** Similar SRP hello skeleton with multiple byte flips and truncated fields.
- **Dependencies & integration:** Exercises robustness of handshake field decoding.
- **Risks / study notes:** Useful for catching unchecked field trust and partial-structure reads.

### a9357507be693bcd83195c76110eca9b1137a12d
- **Purpose:** Short repetitive micro-record seed.
- **Key symbols/config:** Dense `]d` + tiny record lengths + repeated framing pattern.
- **Dependencies & integration:** Targets repeated record header parsing.
- **Risks / study notes:** Detects excessive CPU work on many tiny frames.

### aaf56ec18d621278f7dc39f7460cf7bafdb9adef
- **Purpose:** Mutated hello plus extra alert/application-like records.
- **Key symbols/config:** Canonical opening then injected short records (`0x15/0x16`-style mixes), odd lengths.
- **Dependencies & integration:** Exercises multi-record sequencing logic.
- **Risks / study notes:** Good for cross-record state confusion bugs.

### ab217a0cfd8235dbfc37a6d615c2eadef409bcb1
- **Purpose:** Very small repetitive state-machine seed.
- **Key symbols/config:** Reused tiny `]d` chunks with occasional length inconsistencies.
- **Dependencies & integration:** Stress-tests fast path for short records.
- **Risks / study notes:** Good candidate for detecting infinite/long loops in tiny-input handling.

### ab59ed35da516add88a20c683ccb425ad69f3ca0
- **Purpose:** Certificate-heavy handshake mutation.
- **Key symbols/config:** Contains X.509-like DER fragments and repeated certificate-chain payloads.
- **Dependencies & integration:** Exercises certificate parsing invoked from SRP transcript handling.
- **Risks / study notes:** High-value for cert-length, ASN.1 boundary, and duplicated-chain edge cases.

### ad2784dc118b7830edee649c69f7b705941bf92d
- **Purpose:** Long transcript variant with zero insertions.
- **Key symbols/config:** Canonical structure with null runs around handshake payload boundaries.
- **Dependencies & integration:** Deep-path parser plus boundary/offset checks.
- **Risks / study notes:** Good for detecting NUL-sensitive logic and reassembly mistakes.

### ad6495c64e82e3bac101171ac5088182e5ff3be7
- **Purpose:** Tiny synthetic malformed ClientHello.
- **Key symbols/config:** `###` marker bytes, short inconsistent record lengths.
- **Dependencies & integration:** Early-stage parser sanity checks.
- **Risks / study notes:** Useful as a quick rejection-path regression seed.

### ae41c346136a5ae8d53cec0b18498f3547c91c29
- **Purpose:** Repeated alert-record storm input.
- **Key symbols/config:** Many `0x15 0x03 0x3a 0x0002 ...` records.
- **Dependencies & integration:** Exercises alert handling loop and shutdown/error transitions.
- **Risks / study notes:** Good for watchdog/timeout/loop-safety validation.

### aef35c718762e9a9200ce3d67e4073fa6b89dd2a
- **Purpose:** Truncated canonical transcript fragment.
- **Key symbols/config:** Normal opening then abrupt mid-structure cutoff.
- **Dependencies & integration:** Tests incomplete transcript handling mid-parse.
- **Risks / study notes:** Checks for safe EOF behavior with partially decoded structures.

### b05c8829e51bdba076e1ce18e1fdb97a786ee631
- **Purpose:** Full certificate-bearing transcript seed.
- **Key symbols/config:** Includes long GnuTLS test cert chain blocks and subsequent handshake traffic.
- **Dependencies & integration:** Covers record parser + handshake parser + cert chain decode path.
- **Risks / study notes:** Critical for cert parser hardening and large nested-length handling.

### b38d78df805be4da550829de511e982e061a080f
- **Purpose:** Canonical prefix with huge tiny-record tail.
- **Key symbols/config:** Starts like SRP flow, then many repeated 3-byte-like subrecords with mutated bytes.
- **Dependencies & integration:** Stresses transition from handshake parsing to repeated record dispatch.
- **Risks / study notes:** Good for CPU blowup and parser-state drift analysis.

### b3b9e5355ad1c593b84f475dff62f6dec125dfe4
- **Purpose:** Small malformed handshake variant.
- **Key symbols/config:** Similar to ad649 with marker-like bytes and short payload.
- **Dependencies & integration:** Early reject-path coverage.
- **Risks / study notes:** Useful for branch coverage around malformed minimal hellos.

### b3d0a711c7f25a8b52ac8239aa1d74a465bd15f0
- **Purpose:** Version-mix corruption seed.
- **Key symbols/config:** Uses `0x03 0x01` style values in a mostly TLS1.2-like structure plus broken lengths.
- **Dependencies & integration:** Version/compatibility and parser consistency checks.
- **Risks / study notes:** Good for mismatch handling between outer record and inner handshake versions.

### b419c5164692a883788703916b28db5250f21f9b
- **Purpose:** Ultra-minimal record fragment.
- **Key symbols/config:** Almost empty header fragment.
- **Dependencies & integration:** Earliest framing validation path.
- **Risks / study notes:** Essential for guarding against tiny-input crashes.

### b679048a571aaf8dee4f43c349071e0551e5cef8
- **Purpose:** Record-storm seed with string-like markers.
- **Key symbols/config:** Repeated `ISUITEB19`, `I*`, and short record fragments.
- **Dependencies & integration:** Exercises handling of many short records and repeated suite-like tokens.
- **Risks / study notes:** Useful for record-loop and small-length parser hardening.

### b88d0e684a38f0ad974b8d7d6ff4fc96766b3330
- **Purpose:** Tiny malformed hello variant.
- **Key symbols/config:** `###` filler and short malformed continuation.
- **Dependencies & integration:** Early parse rejection logic.
- **Risks / study notes:** Good for negative test coverage of malformed header/body pairs.

### b95eed73114fe3478fefa9a14f8e4955a5b96a4c
- **Purpose:** Extremely large repeated micro-record corpus item.
- **Key symbols/config:** Massive repetition of `]d`-pattern short records.
- **Dependencies & integration:** Stresses sustained record parsing over huge input.
- **Risks / study notes:** High risk of performance regressions and loop invariants breaking.

### ba6dedadb836666a15dbf7b57ad825627574a317
- **Purpose:** Short malformed handshake with inconsistent counters.
- **Key symbols/config:** Odd list lengths and compact random tail.
- **Dependencies & integration:** Hits handshake-length and extension-count checks.
- **Risks / study notes:** Useful for integer-boundary and malformed-length defenses.

### bb04a41f4877529f9c8d8961033a94b295c4045b
- **Purpose:** Compact TLS1.1-like seed (similar family to a6e...).
- **Key symbols/config:** Short hello with minimal extension block.
- **Dependencies & integration:** Legacy-version SRP parse path.
- **Risks / study notes:** Good for compact-structure assumptions.

### bb22cfd4acee02a97bf0cf5102d8e9ca8f3dfbd1
- **Purpose:** Two-byte junk input.
- **Key symbols/config:** No valid TLS record framing.
- **Dependencies & integration:** Directly tests top-level input guard.
- **Risks / study notes:** Must never crash; pure reject-path seed.

### bb6530c10071193191114100f76ebdd1e245846f
- **Purpose:** Tiny alert-sequence fragment.
- **Key symbols/config:** Two short alert records.
- **Dependencies & integration:** Alert parser entry + minimal sequencing.
- **Risks / study notes:** Confirms safe handling of tiny repeated alerts.

### bc975092832f9ab87edf40af956c66c813c0082b
- **Purpose:** Canonical handshake with alert flood tail.
- **Key symbols/config:** Normal SRP hello skeleton plus many `0x15 0x03 0x03 0x0002` records.
- **Dependencies & integration:** Handshake path then repeated alert-state handling.
- **Risks / study notes:** Good for teardown path robustness after partial/failed handshake.

### bce22482e91ef51d69c818204d00776a13749a32
- **Purpose:** Invalid-version/misaligned header seed.
- **Key symbols/config:** Starts with `0x03 0x08`, mixed length/counter fields and repeated IDs.
- **Dependencies & integration:** Record version filtering and defensive parsing.
- **Risks / study notes:** Targets strictness of record-layer version checks.

### bd5369907463df276ac48d23bb327c56c9d98278
- **Purpose:** Minimal incomplete record.
- **Key symbols/config:** `0x16 0x03 ...` with too-short payload.
- **Dependencies & integration:** Framing pre-check.
- **Risks / study notes:** Underflow/short-read guard coverage.

### c09af72191cfe405e6d868e1a5aa731a6379caf4
- **Purpose:** Tiny 4-byte fragment.
- **Key symbols/config:** Partial TLS-like header only.
- **Dependencies & integration:** Earliest length guard.
- **Risks / study notes:** Crash-resistance regression seed.

### c2f945507239449dccc8cde64cf415086362b847
- **Purpose:** Canonical handshake with injected long repeated payload (`8...`).
- **Key symbols/config:** Base SRP structure plus oversized repeated byte run and duplicated sub-blocks.
- **Dependencies & integration:** Handshake decode plus unusually long contiguous field data.
- **Risks / study notes:** Good for parser assumptions about entropy/field variability.

### c3b2a58973323f3de5942101f5ed6282906fdf7c
- **Purpose:** Corrupted canonical variant with repeated alerts.
- **Key symbols/config:** Normal opener, byte-flipped internals, trailing short-alert-like frames.
- **Dependencies & integration:** Mixed handshake + alert handling.
- **Risks / study notes:** Targets mid-stream state recovery from malformed handshake data.

### c5e6a6b27fa156e5d5e6056506c3fadf4832545d
- **Purpose:** Mutated canonical flow with small field drifts.
- **Key symbols/config:** Similar to c2f9 but lighter mutations in header/body values.
- **Dependencies & integration:** Handshake parser robustness to near-valid noise.
- **Risks / study notes:** Useful for differential behavior between strict and permissive branches.

### c708a591a8637994b3f17b2fec86b3a74d6a5bd5
- **Purpose:** Alert-storm variant.
- **Key symbols/config:** Repeated `0x15 0x03 0x3a ...` with one-byte mutations (`]` vs `^`).
- **Dependencies & integration:** Alert parser loop and error transitions.
- **Risks / study notes:** Good for branch coverage in alert-code validation.

### c7c8794c8f593aff47d60fa6c0e8fc68d8d10807
- **Purpose:** Tiny malformed hello with null-heavy middle.
- **Key symbols/config:** Short header + `###` + null cluster.
- **Dependencies & integration:** Early parser sanity checks.
- **Risks / study notes:** Useful for malformed field-length edge cases.

### c81650b47b6ea38c3f45aad77552de271b23e48a
- **Purpose:** Oversized extension-list stress input.
- **Key symbols/config:** Long run of repeated `#` extension-like entries after short handshake prefix.
- **Dependencies & integration:** Extension vector parsing and list iteration.
- **Risks / study notes:** High-value for count/length mismatch and loop bounds.

### c865acd2df196f4c7f9302d920734406ea6a45ba
- **Purpose:** Very short malformed ClientHello fragment.
- **Key symbols/config:** Small record + random-like short tail.
- **Dependencies & integration:** Record and handshake minimal decode path.
- **Risks / study notes:** Fast reject-path stability seed.

### c936beb3d516c3688843745f7698ff1cd403620f
- **Purpose:** Long repeated alert mini-record sequence.
- **Key symbols/config:** Many `0x15 0x03 0x3a 0x0001`-style records.
- **Dependencies & integration:** Alert processing loop under high repetition.
- **Risks / study notes:** Detects runaway loops and poor per-record amortized cost.

### c96f79c701548d22fe569fa757bad908e59c5e11
- **Purpose:** Canonical long transcript with splice duplication.
- **Key symbols/config:** Valid-looking SRP flow, duplicated mid/tail fragments, continued records.
- **Dependencies & integration:** Deep parser path + transcript continuity assumptions.
- **Risks / study notes:** Good for reassembly/offset bugs and double-processing logic.

### ca30312762ad01e32ad7dd97471a159a8efc4d72
- **Purpose:** Tiny malformed record/alert fragment.
- **Key symbols/config:** Very short non-self-consistent bytes.
- **Dependencies & integration:** Entry-level length/version guards.
- **Risks / study notes:** Minimal crash-resistance seed.

### cba71d850a85b38ea809cd424ed4000d4827bbd6
- **Purpose:** Duplicated handshake prefix with truncation.
- **Key symbols/config:** Two adjacent ClientHello-like starts and abrupt cutoff.
- **Dependencies & integration:** Record boundary recovery and parser reset behavior.
- **Risks / study notes:** Useful for “new handshake starts before old completed” handling.

### cbe641d0b6804f054e904ad3fb503a54fd84582e
- **Purpose:** Repeated short alert pattern (dense).
- **Key symbols/config:** Alternating `0x15 0x03 0x3a` / short payload loops.
- **Dependencies & integration:** Alert state transitions at scale.
- **Risks / study notes:** Good for flood-like alert handling and bounded iteration.

### cc7cb53bbeccbe714f710d885f039086cc6d0436
- **Purpose:** Compact malformed hello.
- **Key symbols/config:** Very short client random/suite fields with odd length values.
- **Dependencies & integration:** Quick-path handshake header parser.
- **Risks / study notes:** Targets malformed-length robustness.

### ccafa5944eb5e09080455c556c994caa60b5f20a
- **Purpose:** Alert-loop variant (shorter than c936).
- **Key symbols/config:** Repeating small alert records with minor byte shifts.
- **Dependencies & integration:** Alert parser + loop control.
- **Risks / study notes:** Good for branch coverage of slightly different alert payloads.

### ce9228bc791811503dddabf2131f00a44ef0b17b
- **Purpose:** Extended alert-loop corpus case.
- **Key symbols/config:** Long repeated `0x15 0x03 0x3a` one-byte payload sequence.
- **Dependencies & integration:** Same alert path, high-iteration stress.
- **Risks / study notes:** Useful for timeout/iteration-bound checks.

### cf17892fcecad24a840a2b1490f7d44236c52b01
- **Purpose:** Short malformed ClientHello with inconsistent suite list.
- **Key symbols/config:** Small random/session/suite fields and mismatched declared sizes.
- **Dependencies & integration:** Handshake fixed-field + vector-length checks.
- **Risks / study notes:** Good for strict bounds checking in suite parsing.

### d06babbb3723f3568033d8cbd348facbc39094fd
- **Purpose:** Structured mutation with filler-token regions.
- **Key symbols/config:** `W`-filled areas, repeated tiny framed subrecords, mixed content types.
- **Dependencies & integration:** Stresses parser assumptions on byte classes/content regularity.
- **Risks / study notes:** Good for state-machine confusion and unusual-but-structured inputs.

### d0786412e5eaacc33599c5894eeb971b649eabd9
- **Purpose:** Compact repetitive micro-record seed.
- **Key symbols/config:** Recurrent `]d`/`I` segments with altered type/length bytes.
- **Dependencies & integration:** Record-layer dispatch path.
- **Risks / study notes:** Good for tiny-frame handling and malformed-type rejection.

### d2d3ad89ca94e4906ccb33105a96b3dac1e74dfe
- **Purpose:** Near-canonical long transcript with injected control/cut markers.
- **Key symbols/config:** Full flow plus inserted short anomalies and partial duplication.
- **Dependencies & integration:** Deep path across multiple handshake stages.
- **Risks / study notes:** Useful for resilience after mid-stream corruption.

### d4434c6aaa1bb44586a770207af2dd3a0549b1cd
- **Purpose:** Small mixed-type malformed sequence.
- **Key symbols/config:** Contradictory record types/lengths in a short byte budget.
- **Dependencies & integration:** Record framing and switch dispatch correctness.
- **Risks / study notes:** Good for malformed mixed-record edge behavior.

### d500479090c17795e4bce9785a400371b76b8f99
- **Purpose:** Very long alert-loop stress seed.
- **Key symbols/config:** Extensive repeated `0x15 0x03 0x3a 0x0001`-style pattern.
- **Dependencies & integration:** Alert handling under sustained high count.
- **Risks / study notes:** Performance and loop-safety regression detector.

### d54e60a8bb256d7e4a1b2a1c091e4ebe6c2ae6e2
- **Purpose:** Short repetitive malformed record set.
- **Key symbols/config:** `]d` pattern with tiny lengths; minimal body diversity.
- **Dependencies & integration:** Lightweight record parser path.
- **Risks / study notes:** Helps keep small malformed inputs covered.

### dca627aad79516ee0be333349dcc6033695edd51
- **Purpose:** Certificate-chain-heavy transcript variant (similar family to b05c).
- **Key symbols/config:** Long DSA/X.509-like blocks and subsequent handshake records.
- **Dependencies & integration:** Deep handshake + certificate parsing integration.
- **Risks / study notes:** High-value for ASN.1 and nested-length correctness.

### dd6c7e1f7796b2021910ee3049bb13d412ce3b79
- **Purpose:** Extremely large concatenated/mixed transcript corpus entry.
- **Key symbols/config:** Multiple canonical handshake blocks stitched with corruption and truncation.
- **Dependencies & integration:** End-to-end parser stress over very long, partially valid streams.
- **Risks / study notes:** Prime seed for memory, state-reset, and replay-related parser bugs.

### de18c12f8617869dd65c0e275e5c080ffa98a531
- **Purpose:** Aggressively malformed custom-structured SRP seed.
- **Key symbols/config:** Zeroed/randomized key handshake fields, repeated short control subrecords.
- **Dependencies & integration:** Exercises handshake parser error paths and SRP extension handling.
- **Risks / study notes:** Good for malformed control-flow and unusual field-combination bugs.

### e04799594c216c5781523ef9128197ba2714b59a
- **Purpose:** Tiny malformed “SUIT”-tagged hello.
- **Key symbols/config:** Short header with suite-marker bytes and abrupt ending.
- **Dependencies & integration:** Early suite/extension length validation.
- **Risks / study notes:** Useful for boundary checks in compact malformed inputs.

### e35009acf925f8e129370417638fc7fc16728ace
- **Purpose:** Version-mixed SRP handshake corruption.
- **Key symbols/config:** Mixed `0x03 0x02/0x03 0x03` behavior, duplicated near-hello sections, abrupt cutoff.
- **Dependencies & integration:** Version branch handling and parser recovery.
- **Risks / study notes:** Good for mismatch handling between expected and mutated versions.

### e38d8c5a340ed0f5c6ee1639168648c1c152dee3
- **Purpose:** Legacy-version-mutated canonical variant.
- **Key symbols/config:** `0x03 0x01` inner fields with canonical-like outer scaffolding.
- **Dependencies & integration:** Compatibility parsing paths for older protocol versions.
- **Risks / study notes:** Useful for version downgrade/path confusion checks.

### e585e0a9db40295e88e5e1892edd305084194b70
- **Purpose:** Invalid record-version minimal seed.
- **Key symbols/config:** Starts with `0x16 0x03 0x06` and short truncated content.
- **Dependencies & integration:** Record-version validation and reject-path safety.
- **Risks / study notes:** Ensures strict handling of unknown protocol versions.

### e617748823524679fdc6cdff720ba4b79ed344c4
- **Purpose:** Highly mixed long-form mutation with many inserted mini-records.
- **Key symbols/config:** Includes suite-like tokens (`ISUITE...`, `NORMAL`), mixed content types, repeated fragments.
- **Dependencies & integration:** Crosses record framing, handshake, suite parsing, and repeated state transitions.
- **Risks / study notes:** Strong seed for parser-state desync, mixed-type transitions, and long-run stability.

### e8a56f5f93f0a1979bedfa14e671d0f096a76b17
- **Purpose:** Short mixed-control malformed sequence.
- **Key symbols/config:** Small records with contradictory type/length bytes.
- **Dependencies & integration:** Record parser fast-path + error handling.
- **Risks / study notes:** Good for compact mixed-type edge behavior.

### ea1f9eebe5200febefa9866ca5371c3f76fe92b2
- **Purpose:** Short malformed hello with inflated repeated extension headers.
- **Key symbols/config:** Many repeated empty `0x16`-like entries and inconsistent counters.
- **Dependencies & integration:** Extension vector and count parsing.
- **Risks / study notes:** Targets list-iteration bounds and count/length mismatch handling.

### eace9f7648f7d4d8bb0871cadf448c374e9dd19f
- **Purpose:** Tiny alert sequence fragment.
- **Key symbols/config:** Few repeated `0x15 0x03 0x3a 0x0002`-style records then cutoff.
- **Dependencies & integration:** Minimal alert parser path.
- **Risks / study notes:** Cheap regression seed for short alert handling.

### eb87e3378ef5243a1013a0cb8eea08f7c5dc536e
- **Purpose:** Corrupted handshake variant in e350 family.
- **Key symbols/config:** Mutated hello blocks with duplicated malformed sections and abrupt stop.
- **Dependencies & integration:** Version/length error paths in handshake parser.
- **Risks / study notes:** Good for branch coverage around near-valid corruption.

### ef6b8408004faa3c28d785239c4a10ccd9c95252
- **Purpose:** Canonical-like transcript with zeroed header fields and duplicated tails.
- **Key symbols/config:** Begins with malformed record header then enters familiar SRP transcript fragments.
- **Dependencies & integration:** Tests parser resynchronization after invalid opening bytes.
- **Risks / study notes:** Valuable for “recover vs reject” behavior and state cleanup.

### ef93a42968fd4f84ff87e1478712a1e8f19ec499
- **Purpose:** Truncated canonical handshake stub.
- **Key symbols/config:** SRP hello prefix with early termination.
- **Dependencies & integration:** Early handshake parsing and EOF handling.
- **Risks / study notes:** Checks safe behavior on cut-off after initial fixed fields.

### f0462c84b36dcd780f933b05c80fd47b84131475
- **Purpose:** Very long repeated alert-loop stress corpus item.
- **Key symbols/config:** Massive repetition of `0x15 0x03 0x3a` one-byte-payload patterns.
- **Dependencies & integration:** Alert processing loop, parser throughput under repetitive traffic.
- **Risks / study notes:** High-value for loop bounds, CPU usage, and denial-of-service-style robustness.

