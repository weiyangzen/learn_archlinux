# Research: sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/16740e44d0e05f6f1fc0dd7b6751d1fbf19b2dcb

Source group: `group-026569-899634954a4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/01eda6f0d23832e4b05b57f96588118daa699e39`
- **Purpose:** Compact PSK handshake seed with slight string mutation (`DHE-PS…`) and short follow-up records.
- **Important symbols/config:** TLS record framing (`16 03 03`), PSK-related text, small extension blocks.
- **Dependencies / integration role / risks / study notes:** Exercises GnuTLS PSK ClientHello+record parser path in the fuzzer corpus; risk is parser acceptance of malformed extension lengths and state transitions after short/truncated records.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/043c23641d228b49f8109724b604335e02c537d8`
- **Purpose:** Large duplicated transcript variant to stress deep parsing and replayed record handling.
- **Important symbols/config:** Repeated long TLS blocks, duplicated handshake/ciphertext-like payloads, repeated tail alerts/records.
- **Dependencies / integration role / risks / study notes:** Targets record reassembly/state machine loops in PSK client path; high risk for OOM/timeouts, duplicate-processing bugs, and length-accounting errors.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/04765d237fc65da80b71ab4673725cb08930690e`
- **Purpose:** ServerHello-oriented seed with `DOWNGRD` marker and very long encrypted fragments.
- **Important symbols/config:** `DOWNGRD`, many `17 03 03`-style payload sections, long mixed records.
- **Dependencies / integration role / risks / study notes:** Exercises downgrade marker parsing and post-hello traffic handling; risk around oversized fragment handling and version/downgrade validation logic.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/05a5be48ac67f261144fd56bff656ca8ecc07348`
- **Purpose:** Minimal malformed framing case.
- **Important symbols/config:** Very short TLS header chain with mismatched lengths/content types.
- **Dependencies / integration role / risks / study notes:** Corpus entry for early reject paths in record decoder; good for bounds-check regressions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/05d90b78d4340f120c5e1a91ed53edd62af0a7a2`
- **Purpose:** Large repeated handshake/ciphertext corpus with duplicated blocks and corrupt tails.
- **Important symbols/config:** Reused ClientHello-like prefix, repeated long payloads, anomalous extension fields.
- **Dependencies / integration role / risks / study notes:** Stresses parser idempotence and state reset behavior; risk of double-parse, stale-state reuse, and length mismatch crashes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/06d3ff34b72b452cb5d1527f31079b3ec9973c23`
- **Purpose:** Version-mix and content-type confusion seed.
- **Important symbols/config:** `16/14/17`-like content types, mixed `03 01/03 02/03 03`, repeated `17` bytes.
- **Dependencies / integration role / risks / study notes:** Exercises compatibility and fallback branches in record parser; risk of incorrect cross-version state acceptance.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/08948ded5f3b217af53127b3e7c6afb3ae39c9ec`
- **Purpose:** Baseline PSK hello followed by many tiny records.
- **Important symbols/config:** Repeated 1-byte record pattern (`16 03 03 00 01 ...`), short length churn.
- **Dependencies / integration role / risks / study notes:** Targets state-machine churn and per-record overhead paths; risk for CPU blowups and off-by-one handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/090d5df0e595411cfb6138aeb067933e8302fae7`
- **Purpose:** Truncated/garbled handshake skeleton.
- **Important symbols/config:** Shortened extension list, malformed tail bytes.
- **Dependencies / integration role / risks / study notes:** Validates fail-fast behavior in PSK ClientHello parse; useful for extension-length sanity checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/09976819ddc2bd3088367a1246f35f96a6682109`
- **Purpose:** Extreme tiny-record flood corpus.
- **Important symbols/config:** Massive repeated sequence of minimal records and alert-like tail.
- **Dependencies / integration role / risks / study notes:** Stress test for loop control and record dispatch; risk of quadratic behavior and watchdog-triggering inputs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/09b281f20eaa6300dc82adc279863e4c61f5931a`
- **Purpose:** Small malformed ServerHello-like case.
- **Important symbols/config:** Short record, odd cipher/extension bytes, abrupt end.
- **Dependencies / integration role / risks / study notes:** Exercises strict length and mandatory-field checks in early handshake decode.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0a19518b0935c7f370f60a9b94a74753be17e767`
- **Purpose:** Short hello with `%` pattern payload and malformed continuation.
- **Important symbols/config:** Repeated `%` bytes, odd secondary record.
- **Dependencies / integration role / risks / study notes:** Probes parser behavior on patterned low-entropy data and malformed follow-up framing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0a368991dd291c94bc04c22d055a39538e398354`
- **Purpose:** Long transcript with extra appended handshake start.
- **Important symbols/config:** Replayed long block plus new `16 03 03` section near end.
- **Dependencies / integration role / risks / study notes:** Tests state continuation and re-entry after large payloads; risk of parser desync.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0b234dd8941a4e6e291c87c2a4d67e5e60cc70be`
- **Purpose:** Short malformed derivative of `%`-style hello.
- **Important symbols/config:** Null-heavy tail, tiny chained records.
- **Dependencies / integration role / risks / study notes:** Hits boundary checks around null-filled structured fields.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0c97bb613565a6c26b0f6833f176167d7c440086`
- **Purpose:** Very large mixed payload with zero padding and huge ciphertext-like segments.
- **Important symbols/config:** Extensive zeros, long `16/17 03 03` blocks, oversized structures.
- **Dependencies / integration role / risks / study notes:** Exercises memory management and long-path parsing; risk for OOM, integer overflow, and slow-path bugs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0cf1db466820dc2fcd687f604b625cc8e950a7cd`
- **Purpose:** Tiny malformed TLS header sample.
- **Important symbols/config:** Nonstandard version byte and minimal payload.
- **Dependencies / integration role / risks / study notes:** Coverage for earliest header-validation branches and reject logic.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0d586bc05f590768995933b70608c23ca79d6b30`
- **Purpose:** Large structure-heavy mutated transcript with long zero regions.
- **Important symbols/config:** Field-like zero blocks, duplicated chunks, truncated ending.
- **Dependencies / integration role / risks / study notes:** Targets parser assumptions about present substructures; risk of partial-structure dereference and stale offsets.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0da2bde85aae7394c2dbf987c1cfa7ed3bd46581`
- **Purpose:** Minimal malformed ClientHello-style record.
- **Important symbols/config:** `%` fill, null extension areas, short EOF.
- **Dependencies / integration role / risks / study notes:** Good negative case for strict extension parsing and early EOF safety.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/0debc9f7ad5cbfeba916a06d586362154cd9a25c`
- **Purpose:** Rich PSK handshake seed with key-exchange-like blob and encrypted payload.
- **Important symbols/config:** `DHE-PS...` text, structured middle block, trailing app-data style record.
- **Dependencies / integration role / risks / study notes:** High-value seed for deeper PSK client flow; risk around key exchange length parsing and transition to encrypted records.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/100946518b77f3f39647fcd73e743856a6a38e96`
- **Purpose:** Near-duplicate of rich handshake with altered PSK text (`DHE-PSKA`).
- **Important symbols/config:** Structured long blob plus text mutation in handshake area.
- **Dependencies / integration role / risks / study notes:** Differential mutation for string-dependent parsing paths; useful for robustness against near-valid identifiers.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/104a21bdd5da995dbd0f6e0768206bca6a104354`
- **Purpose:** Massive minimal-record flood with occasional corruption.
- **Important symbols/config:** Thousands of repeated tiny TLS records, sporadic invalid bytes.
- **Dependencies / integration role / risks / study notes:** Primarily loop/dispatch stress; risk is CPU amplification and path explosion.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/108fee7a30dca74357f99aede1cccb188e02b91c`
- **Purpose:** Tiny-record flood with explicit marker insertion.
- **Important symbols/config:** Includes literal `NORM`, mixed record type bytes.
- **Dependencies / integration role / risks / study notes:** Tests non-binary-token handling in binary parser and state recovery after odd marker bytes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/10b515eca9fedeb1daa218807408af9ea424778d`
- **Purpose:** Composite corpus mixing valid-looking handshakes and long repeated record floods.
- **Important symbols/config:** Repeated key-exchange blocks, long minimal-record tails, malformed inserts.
- **Dependencies / integration role / risks / study notes:** Broad integration seed for parser transitions; risk from multi-phase desynchronization.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/10c983a702e6dcbd52f52d9a8c848045a0ca323d`
- **Purpose:** Short PSK hello with altered cipher name (`DHE-PSO`) and malformed extension lengths.
- **Important symbols/config:** Compact structure, odd trailing version bytes.
- **Dependencies / integration role / risks / study notes:** Targets strict cipher-suite/extension-length validation.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/10f668d98525569b3ca1adfd6688cb4c3c1c51d3`
- **Purpose:** Very large replay-plus-flood case.
- **Important symbols/config:** Multiple repeated handshake blobs and long tiny-record trains.
- **Dependencies / integration role / risks / study notes:** Stresses state reset between quasi-duplicate handshakes; risk of cumulative parser state leakage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/10f6998ca493840cd3ba6f16589181a21f918af3`
- **Purpose:** Alert-only stress input.
- **Important symbols/config:** Repeated `15 03 xx` short alerts.
- **Dependencies / integration role / risks / study notes:** Exercises alert dispatch/termination behavior; risk of unexpected continuation after fatal alerts.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1108cd533a4362768d585050721c5dd6768bbe3c`
- **Purpose:** Rich handshake variant with malformed handshake-type/length region in long block.
- **Important symbols/config:** Similar to 0debc with altered middle bytes (`0e 05 ...` area).
- **Dependencies / integration role / risks / study notes:** Probes parser strictness in deep handshake payload parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1110f7a4c1cc5f3597aa320e218d2156426dd8ed`
- **Purpose:** Tiny malformed handshake frame.
- **Important symbols/config:** Short lengths, mixed control bytes, abrupt EOF.
- **Dependencies / integration role / risks / study notes:** Edge-case for early branch coverage in decoder.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/11ff8d8f4cd702dd1bfa96c7dffe1eb95abd2d4d`
- **Purpose:** Certificate-heavy corrupted corpus (ASN.1/X.509-like blobs) duplicated in transcript.
- **Important symbols/config:** DER-like sequences (`30 82...` motifs), repeated cert fields, injected tokens (`NORM`).
- **Dependencies / integration role / risks / study notes:** Pulls in certificate parser dependencies beyond pure PSK path; high risk for ASN.1 length/path bugs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/127d9197140f932204b86292ab7c58d9129c682c`
- **Purpose:** Large mixed transcript close to 0c97 class.
- **Important symbols/config:** Long structured payloads, zeros padding, encrypted tails.
- **Dependencies / integration role / risks / study notes:** Broad coverage of deep parsing plus large-buffer handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/13b80b80d97a2bf78b4635af5c19263835f0d8a2`
- **Purpose:** Version-confusion seed (`16 03 43 ...`) with mirrored random fields.
- **Important symbols/config:** Repeated `)}`/`%` patterns, nonstandard version bytes.
- **Dependencies / integration role / risks / study notes:** Tests robust version gating and rejection behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/14aecf2c745992c413767b97967b23d914ca6a54`
- **Purpose:** Minimal malformed control record.
- **Important symbols/config:** 6–8 byte payload only.
- **Dependencies / integration role / risks / study notes:** Targets shortest-path bounds checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/155035cc6644f2e5ab2c2182a8d0339c83ad571f`
- **Purpose:** Medium tiny-record sequence with abrupt corruption.
- **Important symbols/config:** Repeating one-byte records, anomalous mid-sequence length.
- **Dependencies / integration role / risks / study notes:** Useful for loop continuation and truncation handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/155261fd2aa49cc1a155c4b5379e5a6c84ed1490`
- **Purpose:** Extremely large mixed corpus combining repeated handshakes and huge record storms.
- **Important symbols/config:** Multiple replayed PSK blocks, extensive tiny-record trains, many malformed transitions.
- **Dependencies / integration role / risks / study notes:** Maximal stress for parser lifecycle and memory/time limits; high-value but high-cost seed.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/15b783e2a18eb7d01a1c2dca45f19df305d5b41d`
- **Purpose:** Shortened tiny-record flood.
- **Important symbols/config:** Repeating minimal records ending in broken tail bytes.
- **Dependencies / integration role / risks / study notes:** Lightweight loop stress and EOF safety check.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/16740e44d0e05f6f1fc0dd7b6751d1fbf19b2dcb`
- **Purpose:** Truncated hello with sparse fields and odd extension header.
- **Important symbols/config:** Zero-heavy field area, abrupt `*`-like terminator.
- **Dependencies / integration role / risks / study notes:** Good for partial-structure parsing robustness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/16d3547a319bd710bb58202956152bf4151a68a8`
- **Purpose:** Repetition of same short malformed handshake chunk.
- **Important symbols/config:** Repeated `16 03 03 00 20 ...` patterns and short endings.
- **Dependencies / integration role / risks / study notes:** Exercises idempotence and repeated-invalid-input state cleanup.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1805c62794d62b883fe6c1175a3868e4a1f9b149`
- **Purpose:** Duplicate long transcript with inserted long filler runs.
- **Important symbols/config:** Replayed rich handshake + large repeated garbage spans.
- **Dependencies / integration role / risks / study notes:** Targets resilience to long noise in encrypted payload regions and transcript replay behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/18292f1963d7e5e7a5c1126762f5771106b67374`
- **Purpose:** Small mutated hello with visible marker payload.
- **Important symbols/config:** `PPPP...` filler, altered extension/cipher segments.
- **Dependencies / integration role / risks / study notes:** Useful for low-entropy content handling and malformed extension parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/188c1c2360eff8d739f75e0802ebbf1d5998cdbd`
- **Purpose:** Short header-confusion case.
- **Important symbols/config:** Mixed content/version bytes, tiny body.
- **Dependencies / integration role / risks / study notes:** Covers strict TLS header validation branches.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/19f9474dade672c13eca8e4093c5e2348658d8eb`
- **Purpose:** Truncated hello with altered extension set.
- **Important symbols/config:** Missing expected blocks, short malformed tail.
- **Dependencies / integration role / risks / study notes:** Tests parser behavior on incomplete ClientHello structures.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1b0aa69fc1e0a011bf860fd4b59778eac4d3e245`
- **Purpose:** Minimal malformed packet.
- **Important symbols/config:** Bare record skeleton only.
- **Dependencies / integration role / risks / study notes:** Early reject-path coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1cdf084ab2d5455ac0b8f4c07704caf80f08505c`
- **Purpose:** Short PSK-like hello with corrupted session/cipher fields.
- **Important symbols/config:** Mutated IDs and abrupt cutoff.
- **Dependencies / integration role / risks / study notes:** Focuses on robust field-length and ID parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1ce36800b1e5f3dd354f9808d3f8e681c6f4ce25`
- **Purpose:** Tiny malformed handshake kickoff.
- **Important symbols/config:** Inconsistent lengths and trailing control bytes.
- **Dependencies / integration role / risks / study notes:** Exercises early framing checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1f660d7e34268885677552ac6156a1e8044a4028`
- **Purpose:** Short hello plus repeated alert records.
- **Important symbols/config:** `15 03 03 00 02`-style alerts chained after handshake.
- **Dependencies / integration role / risks / study notes:** Covers handshake-to-alert transition handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/1faeff7d627f81ec1b7c21b1a28a4bb3aeb2d1b9`
- **Purpose:** Variant of alert-chain corpus with different null/length bytes.
- **Important symbols/config:** Similar layout to `1f660d...`, changed internals.
- **Dependencies / integration role / risks / study notes:** Differential input for alert-processing edge paths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/20add2680730e5bc0ffa7b522fb586c366f2916a`
- **Purpose:** Tiny malformed record + extension-length anomaly.
- **Important symbols/config:** Short record sequence with inconsistent size fields.
- **Dependencies / integration role / risks / study notes:** Useful for strict length checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/21a6c1c57e1970324e7ea486bcf9e0e7891b45d4`
- **Purpose:** Two malformed short handshakes with version/content-type anomalies.
- **Important symbols/config:** `%`-filler fields, `03 0b` style version bytes.
- **Dependencies / integration role / risks / study notes:** Tests fallback/error branches for protocol version confusion.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/21d76c0f995ccb517454c76322971b5e685fc93c`
- **Purpose:** Single tiny alert packet.
- **Important symbols/config:** Minimal `15 03 xx` framing.
- **Dependencies / integration role / risks / study notes:** Verifies graceful handling of isolated alerts.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/22b58094d46d7d0455881a939528263b584c0101`
- **Purpose:** Short malformed hello with nonstandard version and repeated tiny alerts.
- **Important symbols/config:** `16 03 43`, duplicated `15 03 03 00 02` endings.
- **Dependencies / integration role / risks / study notes:** Version-check and post-hello alert handling coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/245323b00d3fd8497452db78c218d62f697ba9af`
- **Purpose:** Repetitive alert-loop corpus.
- **Important symbols/config:** Many repeated `15 03 3b ...` alert records.
- **Dependencies / integration role / risks / study notes:** Targets loop controls and repeated-alert processing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/247e15a99918b6d2ee5ab7688c5222ada41c75fa`
- **Purpose:** Long rich handshake truncated mid encrypted block.
- **Important symbols/config:** Structured PSK prefix with early cutoff in large payload.
- **Dependencies / integration role / risks / study notes:** Good for deep-path EOF safety and partial decrypt-record parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/265a98ea630ecbf0b25c593c1e7807a7fd06615e`
- **Purpose:** Large near-duplicate of long transcript with appended new hello start.
- **Important symbols/config:** Repeated long block + terminal `16 03 03 ...` restart bytes.
- **Dependencies / integration role / risks / study notes:** Probes parser re-entry and state carry-over after large inputs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/26660da01567f74cfaf18f9e89a5b0766d48460b`
- **Purpose:** Extreme record-flood corpus (very long).
- **Important symbols/config:** Repeated minimal records and occasional malformed inserts across huge size.
- **Dependencies / integration role / risks / study notes:** High CPU/memory stress seed for dispatcher and length accounting.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2751893270bee08f758d1f49a71dafceac2298db`
- **Purpose:** PSK handshake with mostly-zero key-share/parameter region.
- **Important symbols/config:** Large zero block in key-exchange-like section.
- **Dependencies / integration role / risks / study notes:** Tests assumptions on non-empty key material and zero-value handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/28d33b4d5e7ad312901c9f51023d2f7ab605f9fa`
- **Purpose:** ServerHello-style seed with `DOWNGRD` marker and short encrypted records.
- **Important symbols/config:** `DOWNGRD`, limited but structured post-hello traffic.
- **Dependencies / integration role / risks / study notes:** Exercises downgrade-marker and short fragment handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/299aefd014187633d364aa42facf4c8191211c37`
- **Purpose:** Highly synthetic mixed-text handshake mutation.
- **Important symbols/config:** Visible strings `ECDHE-PSK`, `EH+-DPSK`, many malformed length/version fields.
- **Dependencies / integration role / risks / study notes:** Broad fuzz target for parser robustness against semi-textual corruption and invalid combinatorics.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2a5449d0c939ee735d7b13234ae54b344a05cd98`
- **Purpose:** Short malformed server hello variant.
- **Important symbols/config:** Small payload, odd version/cipher bytes, sparse tail.
- **Dependencies / integration role / risks / study notes:** Good small negative case for handshake sanity checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2a58745d215f150503ff8cca478d84379704d745`
- **Purpose:** Compact malformed hello with tiny extension map.
- **Important symbols/config:** Short random/session bytes and abrupt extension terminator.
- **Dependencies / integration role / risks / study notes:** Field-length edge-case coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2c558f3fecf4e8d56135ed0ad15389586253760f`
- **Purpose:** Very short hello-like input ending in malformed trailer.
- **Important symbols/config:** Null-heavy middle, tiny final bytes.
- **Dependencies / integration role / risks / study notes:** Tests parser tolerance to sparse/empty fields.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2c712725fe80e07044f6dfdd1ef6bd273dafb8fa`
- **Purpose:** Long near-valid transcript with subtle corruption.
- **Important symbols/config:** Rich PSK structure, slight mutation in key-exchange/encrypted areas.
- **Dependencies / integration role / risks / study notes:** Differential seed for semantic parser bugs where structure mostly passes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2d7aad7024acba1633f984c8960bd25269e0127f`
- **Purpose:** Large replay/flood combo with repeated handshake segments.
- **Important symbols/config:** Multiple duplicated `16 03 03` handshake chunks plus long tiny-record runs.
- **Dependencies / integration role / risks / study notes:** Stresses state reset and duplicate transcript handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2e0afa7f7c2ac85a4a8b48b177d5e87c3e18b7a9`
- **Purpose:** Tiny-record flood with deliberate pattern shifts.
- **Important symbols/config:** Large counts of 1-byte records and occasional reordered motifs.
- **Dependencies / integration role / risks / study notes:** Dispatcher/loop hardening input; risk for unbounded iteration.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/2f1b0fe0c65dec6561789b1a80912b03f0fdfab6`
- **Purpose:** Short client/server hello hybrid with mixed versions and abrupt end.
- **Important symbols/config:** `03 01` and `03 03` mix, malformed extension section.
- **Dependencies / integration role / risks / study notes:** Version negotiation and partial-parse robustness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3251f1355c59f0a115788235d2c00c69e98c94fa`
- **Purpose:** Baseline PSK prefix plus repeated short record cluster and malformed appended hello.
- **Important symbols/config:** Repeated minimal records after normal-ish opening handshake.
- **Dependencies / integration role / risks / study notes:** Good transition fuzzing between deep and shallow parse branches.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3290ab0e92de696516cc57a0cc1799aba9df4077`
- **Purpose:** Long-form tiny-record stress corpus.
- **Important symbols/config:** Multi-cycle repeated one-byte TLS records with occasional corrupt bytes.
- **Dependencies / integration role / risks / study notes:** Targets throughput and loop-state correctness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/32ba496e9b29dbf1b18e4eb49fce1683f9bb233d`
- **Purpose:** Large server-side transcript with downgrade marker and long encrypted payloads.
- **Important symbols/config:** `DOWNGRD`, long structured sections, multiple record types.
- **Dependencies / integration role / risks / study notes:** Exercises deep post-handshake parse paths and large-buffer handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/33e4b5381783e2b74bc5117a1f63086968c643cd`
- **Purpose:** Medium-large key-exchange-focused mutation.
- **Important symbols/config:** Corrupted early key-exchange bytes and large encrypted follow-up.
- **Dependencies / integration role / risks / study notes:** Useful for key-exchange payload length/structure validation.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/345d97a8e8584ef87bfa03c1a1f7ba2d59c72a4e`
- **Purpose:** Small malformed hello containing token-like bytes (`CURZ2`).
- **Important symbols/config:** Short random, odd extension framing.
- **Dependencies / integration role / risks / study notes:** Low-cost parser branch coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/35a90f363a687cf7f73cdd41009e3450234427e3`
- **Purpose:** Short malformed hello variant with truncated tail.
- **Important symbols/config:** Abnormal length fields and tiny final record.
- **Dependencies / integration role / risks / study notes:** Useful regression case for short-input safety.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/370addea8a4b21cd137de1203f2474822962d538`
- **Purpose:** Very large repetitive tiny-record corpus.
- **Important symbols/config:** Long cyclical minimal-record motifs across many pages.
- **Dependencies / integration role / risks / study notes:** Primary stress for loop bounds and throughput.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3881c3e83ad6b3f34ffccc01ca44eb6b0bc4656a`
- **Purpose:** 5-byte malformed nonstandard record.
- **Important symbols/config:** Content-type/version combo outside normal TLS pattern.
- **Dependencies / integration role / risks / study notes:** Edge rejection path coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3897273a6b056315f53911aac3bb294b02795f74`
- **Purpose:** Short PSK hello with malformed tiny follow-up record.
- **Important symbols/config:** `DHE-PS...` marker, single-byte/short payload tail.
- **Dependencies / integration role / risks / study notes:** Tests transition from parsed hello to malformed continuation.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3a2f8b7c1ed7b5feedd5e75e5fda47c3f84474ff`
- **Purpose:** Multi-copy certificate-heavy corrupted transcript.
- **Important symbols/config:** Repeated DER/X.509-like blocks, multiple duplicated handshake chains.
- **Dependencies / integration role / risks / study notes:** Pulls ASN.1/certificate parser and long transcript logic; high-risk area for length and recursion bugs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3b6d9131ff71c3834db0e771f05588802e6d455d`
- **Purpose:** Record/alert oscillation seed.
- **Important symbols/config:** Repeating `00 53 00 15` patterns, mixed type bytes.
- **Dependencies / integration role / risks / study notes:** Targets finite-state handling of rapidly changing record semantics.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3c8ecc66334c1df6d093df793316cab90c25badd`
- **Purpose:** Huge mixed payload with long encrypted block and malformed internals.
- **Important symbols/config:** Large structured body plus corruption in deep segment.
- **Dependencies / integration role / risks / study notes:** Deep parser and memory stress; likely high coverage but expensive input.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3cc0cb370df3d9fb5ad55f1f2763ac1e54e9eaf5`
- **Purpose:** Repeated short alert-like records.
- **Important symbols/config:** Multiple `15 03 ... 00 04` chunks.
- **Dependencies / integration role / risks / study notes:** Simple alert processing robustness test.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3d4de497c970ca05e9da1c02e583e7ce4468ca3d`
- **Purpose:** Medium tiny-record flood with early corruption.
- **Important symbols/config:** Repetitive minimal records, malformed start bytes.
- **Dependencies / integration role / risks / study notes:** Useful for validating reject-and-continue behavior in loops.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3ed080198912e5f4a83e245cf0e34873ee7335cd`
- **Purpose:** Short PSK hello with textual mutation (`SEIT`) and truncated extensions.
- **Important symbols/config:** Altered PSK/cipher text region, early EOF.
- **Dependencies / integration role / risks / study notes:** Checks robustness to near-valid identifier corruption.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3f8372525bfebace3557dfa56f19937c18220e55`
- **Purpose:** Medium repetitive tiny-record corpus.
- **Important symbols/config:** Standard minimal-record motif repeated with minor variation.
- **Dependencies / integration role / risks / study notes:** Loop/dispatch stress with moderate size.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/3fb518002cc55679ca7ae6e0e540ecc9db4b1558`
- **Purpose:** Short hello with explicit `NULLPSO` marker and repeated empty extension fragments.
- **Important symbols/config:** Multiple zero-length extension-like fields.
- **Dependencies / integration role / risks / study notes:** Exercises null/empty handling and parser resilience to repeated empty blocks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/4052d54fbc65cdb6ea6b4560deb9597a84a51652`
- **Purpose:** Compact version-confusion + marker input.
- **Important symbols/config:** `16 03 43` plus literal `++:++`, short trailing alerts.
- **Dependencies / integration role / risks / study notes:** Good for nonstandard version and tokenized corruption handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/414e49360c24422a6aa3fa5a2d03f4e28ca52a8a`
- **Purpose:** Odd content-type/version handshake with extension list anomalies.
- **Important symbols/config:** `16 03 18`, repeated short extension headers with zeros.
- **Dependencies / integration role / risks / study notes:** Tests extension parser for repeated empty/duplicate entries and odd record versions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/4348e0c03a30b9ac7dcd7236ce3fc2793c9e7d4e`
- **Purpose:** Pathological mega-input dominated by repeated `]d` record blocks and occasional alerts.
- **Important symbols/config:** Very large repeated `16 03 03 00 02/00 04`-like motifs, sparse corruption points.
- **Dependencies / integration role / risks / study notes:** High-value for stress testing parser performance/state cleanup; main risk is extreme runtime/memory pressure and hidden infinite/near-infinite loops.

