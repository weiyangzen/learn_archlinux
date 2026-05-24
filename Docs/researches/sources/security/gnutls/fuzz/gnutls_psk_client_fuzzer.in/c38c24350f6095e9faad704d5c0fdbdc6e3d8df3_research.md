# Research: sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/c38c24350f6095e9faad704d5c0fdbdc6e3d8df3

Source group: `group-026573-905ca5773c20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `bfa0d20263a526480f13e4ee5df2b2fddfacb770`
- **Purpose:** Repetitive TLS record stream seed for PSK client-state stress.
- **Important symbols/config:** Dominated by `16 03 03 00 01 <byte>` fragments; includes invalid version-like `16 03 fc`; repeated marker bytes (`Q/l/P/S`).
- **Dependencies / integration role:** Exercises `gnutls_psk_client_fuzzer` record framing, handshake dispatch, and alert handling loops.
- **Risks / study notes:** High risk of parser-state desync, infinite/near-infinite loop behavior, and O(n) tiny-record overhead.

### `bfc2593f568d1f3561cd20132e2ff36fc9cfef2a`
- **Purpose:** Minimal malformed ServerHello-like sample.
- **Important symbols/config:** Starts `16 03 03 00 3b 02...`; short extension block with inconsistent lengths.
- **Dependencies / integration role:** Hits early handshake decode and extension length checks.
- **Risks / study notes:** Good for boundary checks on short records and truncated extension parsing.

### `c01eed8c43b78fc9161f63ac18384e1685a2ee73`
- **Purpose:** Mixed valid-ish handshake plus long tail of tiny records.
- **Important symbols/config:** ServerHello frame, PSK-looking ASCII fragments, then many `16 03 03 00 01` records.
- **Dependencies / integration role:** Bridges normal parse path into error-recovery/alert paths.
- **Risks / study notes:** Useful for transition bugs after partial successful handshake parsing.

### `c0b868665557641bf4619ce4f7b030ce8e594c26`
- **Purpose:** Very short malformed control-path seed.
- **Important symbols/config:** Begins with invalid record version pattern (`16 03 fc`) and tiny payload including ASCII `51615`.
- **Dependencies / integration role:** Targets top-level record-header validation.
- **Risks / study notes:** Good for rejecting impossible versions/types without out-of-bounds reads.

### `c1867090c061dc719acd7cf90b33fa9b4b4effce`
- **Purpose:** Compact malformed ServerHello with odd extension sizing.
- **Important symbols/config:** `16 03 03 00 5d 02...` then sparse/zero-heavy extension content.
- **Dependencies / integration role:** Exercises ServerHello field-length accounting.
- **Risks / study notes:** Likely to expose off-by-one and short-read handling in extension loops.

### `c194ae90d1d32e3d8c9b5a3a3b9ce5856fe48e61`
- **Purpose:** Extremely large tiny-record storm corpus entry.
- **Important symbols/config:** Massive repetition of `16 03 03 00 01 <byte>` with periodic malformed inserts.
- **Dependencies / integration role:** Stress case for record iteration, buffering, and error unwinding.
- **Risks / study notes:** Primary risk is pathological runtime/memory behavior under fragmented input.

### `c1cbf712ceb33241ecb10de9d141362ba13c40f3`
- **Purpose:** Multi-stage handshake-like sample with repeated key-exchange blocks.
- **Important symbols/config:** Repeated `16 03 03 00 4b 0c...` segments and EC-point-like blobs.
- **Dependencies / integration role:** Drives deeper handshake subparsers before corruption tail.
- **Risks / study notes:** Good for state-machine rollback and duplicate-message handling bugs.

### `c27c421d8dff291db1211defd75806ac17a5b6eb`
- **Purpose:** Mega-size repetitive corpus entry for sustained parser stress.
- **Important symbols/config:** Heavy `]d`-pattern records (`16 03 03 00 02 5d 64`) and repeated record permutations.
- **Dependencies / integration role:** Exercises long-run record processing and repeated error recovery.
- **Risks / study notes:** Highest risk area for CPU blowups and latent integer-overflow in counters/accumulators.

### `c38c24350f6095e9faad704d5c0fdbdc6e3d8df3`
- **Purpose:** Duplicated short handshake sequence followed by micro-record tail.
- **Important symbols/config:** Two near-identical `00 3b` ServerHello chunks; later tiny records.
- **Dependencies / integration role:** Tests duplicate-message tolerance and re-entry behavior.
- **Risks / study notes:** Useful for idempotency checks in handshake state transitions.

### `c50f037dce0ba21e524458137b6a512872cb5c37`
- **Purpose:** Minimal malformed mixed-version sample.
- **Important symbols/config:** Starts with unusual `16 03 21` and short embedded fragments.
- **Dependencies / integration role:** Covers strict record-version/type validation gates.
- **Risks / study notes:** Good canary for rejecting malformed prefaces before deep parse.

### `c51243bfda48a95bee9db8d66e45aa1499c6cc0b`
- **Purpose:** Large composite handshake + long corruption tail.
- **Important symbols/config:** Repeated `00 4b` handshake blocks, then extensive tiny-record flood and malformed inserts.
- **Dependencies / integration role:** Integrates handshake parser, extension parser, and record loop robustness.
- **Risks / study notes:** Strong candidate for state confusion after partially valid parse paths.

### `c64e03d9f74f1605018fe193bcb5f8749f09b6ee`
- **Purpose:** Short ServerHello-ish sample with alert-like suffix.
- **Important symbols/config:** `16 03 03 00 59` frame then `15 03 03` style tail.
- **Dependencies / integration role:** Exercises handshake-to-alert transition path.
- **Risks / study notes:** Useful for validating teardown after malformed post-handshake data.

### `c85fe9aeec10342734ceab8a96242e40c74ed12a`
- **Purpose:** Mutated extension-table sample.
- **Important symbols/config:** ServerHello skeleton with repeated `#` (`0x23`) extension IDs/length fields.
- **Dependencies / integration role:** Targets extension iterator and duplicate/invalid extension handling.
- **Risks / study notes:** Likely to trigger extension deduplication and bounds-check edge cases.

### `c93e7dcfae347ab48bc8ee353f6e7f18468e9798`
- **Purpose:** Deep handshake-like seed with repeated message blocks.
- **Important symbols/config:** Multiple `00 4b` handshake records and long tiny-record series.
- **Dependencies / integration role:** Covers handshake sub-message parse + fragmented record reassembly behavior.
- **Risks / study notes:** Good for testing parser resilience to repeated nearly-valid structures.

### `caa700f1d7a8b074d14be465a7e3aa291df87f74`
- **Purpose:** Oversized payload/certificate-style stress sample.
- **Important symbols/config:** Very large `16 03 03 01 dc`-like body with high-entropy bulk data.
- **Dependencies / integration role:** Exercises large-length handling, buffering, and certificate-ish decode paths.
- **Risks / study notes:** Focus on allocation limits and length-field trust.

### `cb16eef8790354a3b19bce3137c4d7a95d79fe90`
- **Purpose:** Multi-transcript mixed seed (handshake + huge blobs + repeats).
- **Important symbols/config:** Contains large random blocks, repeated handshake headers, and embedded malformed lengths.
- **Dependencies / integration role:** Hits record parser, handshake parser, and potentially ASN.1/X.509 code.
- **Risks / study notes:** High complexity input for cross-module state corruption hunting.

### `cb36b7e29d75f8d30e844866d25e50657e1ae8b0`
- **Purpose:** PSK string-mutation and alert-pattern testcase.
- **Important symbols/config:** ASCII `DHE-PSO`/`HE-PSO` mutations; repeated `15 03 03 00 03` alert-like chunks.
- **Dependencies / integration role:** Targets PSK identity parsing and alert handler.
- **Risks / study notes:** Useful for typo/magic-token robustness around PSK-related fields.

### `cbf530d16caec9ce93a5ed8f29cb3b629445cf5c`
- **Purpose:** Large tiny-record storm variant with subtle byte mutations.
- **Important symbols/config:** Repeated `00 01` records; occasional changed marker bytes and terminal alert record.
- **Dependencies / integration role:** Exercises long-run parser stability and malformed-record recovery.
- **Risks / study notes:** Good for detecting rare branch behavior caused by one-byte mutations.

### `cd0e94fc732348807f5fe0c60d93e9c0cb1d4dd4`
- **Purpose:** Repetition-heavy malformed stream with structural omissions.
- **Important symbols/config:** Tiny records with missing/shifted expected markers (`Q/S/l/P` patterns altered).
- **Dependencies / integration role:** Tests robustness when expected recurring structure is partially absent.
- **Risks / study notes:** Good for null/empty-path handling and parser assumptions on sequence regularity.

### `cde315e62291eddb43af3d682cb7f26f1b10767a`
- **Purpose:** Handshake sample with suspicious key-share/group payload.
- **Important symbols/config:** Contains extension `0x001d` with mostly zero bytes.
- **Dependencies / integration role:** Exercises group/key-share parsing in ServerKeyExchange/extension paths.
- **Risks / study notes:** Targets zero-filled key material and length-accounting correctness.

### `ceba1e5c0b8c832c25aa750635c62dbfd6a2d4d9`
- **Purpose:** TLS downgrade-sentinel scenario seed.
- **Important symbols/config:** Contains `DOWNGRD` marker in random field and mixed record types (`14/17`).
- **Dependencies / integration role:** Covers downgrade detection logic and TLS1.3/TLS1.2 compatibility paths.
- **Risks / study notes:** Key for correctness of downgrade checks and mixed-protocol transition handling.

### `cfd98907ae7ef0dfc2ece182f510de7d735607d0`
- **Purpose:** Large high-entropy blob with filler regions.
- **Important symbols/config:** Very long record body, long `}` runs and zero padding.
- **Dependencies / integration role:** Stresses bulk record ingestion and potential compression/decompression assumptions.
- **Risks / study notes:** Watch for decompression-like loops, large-copy hotspots, and memory pressure.

### `d07f7c0e2a4425b42f382f9482b430b7675390f8`
- **Purpose:** Short malformed handshake with truncated continuation.
- **Important symbols/config:** `00 3b` ServerHello-like start then abrupt tiny-record sequence.
- **Dependencies / integration role:** Exercises early abort handling.
- **Risks / study notes:** Useful for truncation-safe cleanup and state reset.

### `d0afde634b3c89dcd758f431bcb7c0f14c9c06b6`
- **Purpose:** Alert-prefixed mixed-protocol seed with oversized payload tail.
- **Important symbols/config:** Starts `15 03 03`; includes `+PSK` ASCII and large binary block.
- **Dependencies / integration role:** Crosses alert parser, handshake parser, and large-payload handling.
- **Risks / study notes:** Good for ensuring alert-first inputs do not poison later state.

### `d12cbcdb850d28f891410f839b6418c405f10893`
- **Purpose:** Compact handshake-plus-alert mutation.
- **Important symbols/config:** Short ServerHello-like start, repeated `15 03 03` mini-alerts.
- **Dependencies / integration role:** Exercises mixed content-type sequencing.
- **Risks / study notes:** Targets small-record recursion and malformed alert payload checks.

### `d211e7450d4a6beda37425c2fef6f60975b71932`
- **Purpose:** Short ServerHello mutation with extension-table corruption.
- **Important symbols/config:** Repeated `#` (`0x23`) extension entries and odd trailer bytes.
- **Dependencies / integration role:** Extension parser robustness test.
- **Risks / study notes:** Useful for duplicate extension handling and parser termination conditions.

### `d23fd78ca4353093ffe661a7d93b14efe2b8127b`
- **Purpose:** Alert-flood testcase on top of ServerHello skeleton.
- **Important symbols/config:** Many repeated `15 03 03 00 03` records.
- **Dependencies / integration role:** Focuses alert loop handling and repeated-failure behavior.
- **Risks / study notes:** Detects alert processing DoS-style hotspots.

### `d24c4bac5d503ed6dedd009195645577fed3fe08`
- **Purpose:** Handshake header mutation with repeated tiny alerts.
- **Important symbols/config:** Multiple `15 03 03 00 02` records toggling payload bytes.
- **Dependencies / integration role:** Validates alert parser and record-length sanity checks.
- **Risks / study notes:** Good for two-byte payload edge cases.

### `d38339ac1d41a2302a958cd96d3e69f406727809`
- **Purpose:** Short ServerHello variant with altered cipher/extension metadata.
- **Important symbols/config:** Mutated fields around extension list (`00 0a`/`00 0b`-style positions changed).
- **Dependencies / integration role:** Exercises strict structure validation.
- **Risks / study notes:** Helpful for malformed extension-count handling.

### `d39c428889b4fa5464c59a771578e17cddd4dcfe`
- **Purpose:** Pure alert-record minimal corpus seed.
- **Important symbols/config:** Only `15 03 3b 00 02 ...` style repeats.
- **Dependencies / integration role:** Isolates alert parser from handshake parser.
- **Risks / study notes:** Good baseline for early-exit correctness.

### `d3e339e0ad624bf96fa08f4d710e2f468eaa717a`
- **Purpose:** Large certificate-like payload with saturation bytes.
- **Important symbols/config:** Huge blob including long `0xff` runs and high-entropy content.
- **Dependencies / integration role:** Targets ASN.1/X.509 decode and large-handshake buffering.
- **Risks / study notes:** Check for integer-overflow and pathological cert parsing behavior.

### `d4056d37ab7bec271567d75fe8f6efc923c9cddd`
- **Purpose:** Long tiny-record stream with periodic corruption.
- **Important symbols/config:** Repeated one-byte payload records plus occasional malformed insertions.
- **Dependencies / integration role:** Sustained stress for record iterator and state machine.
- **Risks / study notes:** Good for detecting non-terminating error-retry loops.

### `d4e73e12c984268015175c467a945d942b218a6c`
- **Purpose:** Cross-version short handshake mutation.
- **Important symbols/config:** Mixes `03 02`/`03 03` semantics with tiny trailing structures.
- **Dependencies / integration role:** Hits protocol-version negotiation guards.
- **Risks / study notes:** Useful for downgrade/legacy-version edge paths.

### `d554814126fb2561aa78eddba2f99b78d6ddf6e2`
- **Purpose:** Oversized certificate-like stream variant.
- **Important symbols/config:** Large body after standard ServerHello prefix; dense random payload.
- **Dependencies / integration role:** Large allocation and parse-depth stress.
- **Risks / study notes:** Focus on memory caps and robust truncation handling.

### `d5bb0c6e0452f3c783bf4707bf8bea05ec056231`
- **Purpose:** Tiny malformed handshake/control sample.
- **Important symbols/config:** Short `16 03 03 00 30` then inconsistent internal lengths.
- **Dependencies / integration role:** Early decoder sanity checks.
- **Risks / study notes:** Good for verifying strict length preconditions.

### `d610c845d872874475fa722b52cadf27c59a35e3`
- **Purpose:** Invalid-version path seed.
- **Important symbols/config:** Starts `16 03 43`; includes repeated `15 03 03 00 02` alerts.
- **Dependencies / integration role:** Tests version rejection before deep parsing.
- **Risks / study notes:** Targets parser behavior on impossible TLS versions.

### `d6eb4883a0675d74d38afab80a31005ce7d713b8`
- **Purpose:** Short random ServerHello-like mutation.
- **Important symbols/config:** Compact frame with unusual cipher/extension bytes.
- **Dependencies / integration role:** Quick-path handshake parser fuzzing.
- **Risks / study notes:** Useful for small but non-trivial field permutations.

### `d8670bd2ae5ea2f8b57ce779262b02a69e1dec14`
- **Purpose:** Short malformed seed with ASCII marker.
- **Important symbols/config:** Contains `RIP` string inside handshake-like body.
- **Dependencies / integration role:** Exercises tolerant/non-tolerant parsing of random ASCII in binary fields.
- **Risks / study notes:** Good for ensuring string-like bytes do not alter parser control flow.

### `daa4657e8c354f1fafc74029eb6e201163fb4299`
- **Purpose:** PSK-themed short handshake mutation.
- **Important symbols/config:** Includes `DHE-PSO` and `SEIT`-like tail corruption.
- **Dependencies / integration role:** PSK extension/identity parsing coverage.
- **Risks / study notes:** Targets token corruption around PSK parameter handling.

### `db6c857ee08749e4495ce03bba7e2bb92ca007c2`
- **Purpose:** Minimal invalid-record test.
- **Important symbols/config:** Begins `16 03 21`; abrupt short payload and malformed continuation.
- **Dependencies / integration role:** Record header/length validation gate.
- **Risks / study notes:** Useful for rejecting malformed records without deeper allocation.

### `db7210583a381ac89a56bad9e048f6fddec86c19`
- **Purpose:** Very large multi-fragment composite seed.
- **Important symbols/config:** Mixes long random/cert-like blobs, repeated handshakes, duplicated sections.
- **Dependencies / integration role:** End-to-end stress across record, handshake, extension, and cert-parsing modules.
- **Risks / study notes:** Prime candidate for cross-module state corruption and memory-pressure failures.

### `dbc4b8a14f0aeaeeb34fd630c6667176cb7d4eed`
- **Purpose:** Long repetitive stream with localized corruptions.
- **Important symbols/config:** Tiny-record pattern interrupted by malformed bytes/versions.
- **Dependencies / integration role:** Exercises resilience under mostly-regular but occasionally-broken streams.
- **Risks / study notes:** Good for branch-coverage in rare error paths amid long normal-like loops.

### `dc5335e8f23f36de55342166a2661a69ad800b10`
- **Purpose:** Medium-length tiny-record flood.
- **Important symbols/config:** `16 03 03 00 01` loops plus periodic malformed inserts and abrupt end.
- **Dependencies / integration role:** Record iteration and EOF handling.
- **Risks / study notes:** Targets truncation at high-iteration counts.

### `dc790b58c6ef9f8950e442077c3c00e6819b2645`
- **Purpose:** Extended flood with altered repeated markers.
- **Important symbols/config:** Similar to `dc5335...` but with additional duplicated/changed bytes.
- **Dependencies / integration role:** Differential stress on same parser branches with close-by mutations.
- **Risks / study notes:** Useful for finding mutation-sensitive state bugs.

### `dd58c39125ad0f244a35577fec662801d3f8f54e`
- **Purpose:** Downgrade-marker certificate path sample.
- **Important symbols/config:** Contains `DOWNGRD` and large cert-like records.
- **Dependencies / integration role:** TLS downgrade logic + X.509 parser interaction.
- **Risks / study notes:** Validate downgrade signaling even when cert payload is malformed.

### `de0ae7176f0cf37ba1f37a9c4dfabfc3c7d09057`
- **Purpose:** Short handshake with dense alert tail.
- **Important symbols/config:** ServerHello-like prefix then many `15 03 03 00 02` entries.
- **Dependencies / integration role:** Alert parser and repeated-failure handling.
- **Risks / study notes:** Good for timing/CPU checks under repetitive tiny alerts.

### `df9c9979a9e6f99a9022f2209c9094fa7f4cf88c`
- **Purpose:** Complex handshake + high-entropy payload hybrid.
- **Important symbols/config:** Valid-looking handshake headers mixed with huge random/cert-like blocks.
- **Dependencies / integration role:** Crosses handshake parsing, cert-like decoding, and post-handshake record handling.
- **Risks / study notes:** Strong input for latent heap/length bugs after deep parse progress.

### `dfbed5ada5dca0cf3c1a7040d938a5c122241b29`
- **Purpose:** Massive malformed transcript with long zero runs and repeated cert structures.
- **Important symbols/config:** Huge `16 03 03 02 xx/03 xx` records, oversized payload bodies.
- **Dependencies / integration role:** Full-stack stress (record + handshake + certificate + error recovery).
- **Risks / study notes:** Prioritize memory safety instrumentation and timeout caps for this seed.

### `e08437cc114c81e7e3e383f60d8db99ff2686494`
- **Purpose:** PSK-extension mutation with short follow-on record.
- **Important symbols/config:** ASCII `HE-PSO`/`DH*-PS` fragments and compact extension lists.
- **Dependencies / integration role:** Exercises PSK-related extension decoding.
- **Risks / study notes:** Good for malformed token handling near key exchange metadata.

### `e0a068de5c61cefac76e9f015207eef7efa8b26f`
- **Purpose:** Ultra-minimal truncated record preface.
- **Important symbols/config:** Only a few bytes (`16 03 ...`) with no full header/body.
- **Dependencies / integration role:** Early input-length guards.
- **Risks / study notes:** Baseline for zero/near-zero length robustness.

### `e17d3edf7bb77b2cf57baa95cc560db10794515e`
- **Purpose:** Very large repeated certificate-chain mutation corpus.
- **Important symbols/config:** ASN.1/X.509-like DER text fragments repeated many times.
- **Dependencies / integration role:** Heavy coverage of certificate parser under TLS handshake wrapper.
- **Risks / study notes:** Critical for detecting parser recursion-depth, allocation, and duplicate-chain issues.

### `e2345662edcd2d7bf15c3b9724de82c683d1edcf`
- **Purpose:** Small ServerHello mutation.
- **Important symbols/config:** Short `00 30` record with minimal extension bytes and abrupt end.
- **Dependencies / integration role:** Quick handshake field validation path.
- **Risks / study notes:** Useful for short-record boundary condition checks.

### `e37c5186640a589aea528a9f7b2d4996c25f247d`
- **Purpose:** Short handshake with extension ID/value perturbation.
- **Important symbols/config:** Similar to `d383...` family, modified extension counts and terminator bytes.
- **Dependencies / integration role:** Extension-table parser edge coverage.
- **Risks / study notes:** Good for duplicate/unknown extension handling.

### `e58d0043600398b7d8c7bf7c8eb8457758df3f95`
- **Purpose:** Minimal handshake+tail corruption seed.
- **Important symbols/config:** Short ServerHello-like start, invalid trailing bytes.
- **Dependencies / integration role:** Early parse + truncation cleanup.
- **Risks / study notes:** Targets graceful failure after initially plausible headers.

### `e5c3c6dd535e4b8d4569bcc37b56db5d2c9666ac`
- **Purpose:** Large repeated cert-chain stress sample (variant).
- **Important symbols/config:** Multiple repeated DER-like certificate blocks and malformed repeats.
- **Dependencies / integration role:** Exercises repeated certificate parsing and state reset between chains.
- **Risks / study notes:** Strong for detecting parser reentrancy and duplicate-object handling bugs.

### `e60e85dcce66ef2ccf90f3aa03a422869b33affe`
- **Purpose:** PSK ciphersuite-name mutation sample.
- **Important symbols/config:** Contains `DHE-SSO`/`DHE-PSK` strings and altered extension layout.
- **Dependencies / integration role:** Targets ciphersuite/PSK name parsing and fallback logic.
- **Risks / study notes:** Good for typo-induced path divergence in PSK negotiation code.

### `e6acf32ce7add6e667ba91f102a1a98dec595d51`
- **Purpose:** Extremely large mixed transcript and payload stress test.
- **Important symbols/config:** Huge random blocks, repeated large records, and nested malformed structures.
- **Dependencies / integration role:** End-to-end stress of parser stack and memory management.
- **Risks / study notes:** High-value seed for sanitizer runs with strict timeout and RSS limits.

### `e6cb0a42c927f2cb9fb13490bc31b580ce6afa1d`
- **Purpose:** Handshake/extension length corruption with truncated large block.
- **Important symbols/config:** Odd extension lengths and abrupt cut in oversized record.
- **Dependencies / integration role:** Length accounting in extension and handshake body readers.
- **Risks / study notes:** Watch for partial-read and integer-underflow bugs.

### `e7d4eb9f2d6d1b78cf89c85db3b228915314c5f4`
- **Purpose:** Short handshake plus repetitive alert records.
- **Important symbols/config:** Many `15 03 03 00 02` with alternating payload bytes.
- **Dependencies / integration role:** Alert parser hot path.
- **Risks / study notes:** Measures robustness and performance of repetitive small alerts.

### `e7dc45e25ddc7f7d4f6a8a172ceeb585f5297434`
- **Purpose:** Heavily corrupted mixed-content transcript.
- **Important symbols/config:** Interleaves handshake fragments, alerts, and random byte flips.
- **Dependencies / integration role:** Exercises parser recovery when content types/lengths drift mid-stream.
- **Risks / study notes:** Good for finding state-machine corruption after mixed malformed frames.

### `e8caf122ffc2459e3f4d738d1028caee3619d731`
- **Purpose:** PSK/extension mutation with compact key-share-like block.
- **Important symbols/config:** `DH*-PS` strings, short `00 20` record, odd extension data.
- **Dependencies / integration role:** Targets extension and key-exchange parser entrypoints.
- **Risks / study notes:** Useful for short-but-structured malformed key material.

### `e9e9a22f52c52a4e25c807c534b141d29424696a`
- **Purpose:** Deep handshake repetition plus tiny-record storm.
- **Important symbols/config:** Multiple `00 4b` blocks, repeated EC-point-like payloads, long tail.
- **Dependencies / integration role:** Handshake parser depth + fragmented continuation handling.
- **Risks / study notes:** Good for parser-state reuse and duplicate-message semantics.

### `ea92325b0db1217efd94daabfca941ed2c79d1cf`
- **Purpose:** Very short malformed record header test.
- **Important symbols/config:** Starts with unusual `16 03 5b` and tiny inconsistent body.
- **Dependencies / integration role:** Strict header and length validation.
- **Risks / study notes:** Baseline malformed-version rejection case.

### `ebdc854ab152a1867ee753a48bfe50c94c00fa8d`
- **Purpose:** Alert repetition sample over minimal handshake frame.
- **Important symbols/config:** Repeated `15 03 03 00 03` blocks with similar payload.
- **Dependencies / integration role:** Alert loop parsing and termination.
- **Risks / study notes:** Good for repeated-error throttling behavior.

### `ecf0beed16c967fa674f73065291d320127d14de`
- **Purpose:** Large tiny-record stress pattern (fa3710-family).
- **Important symbols/config:** Long sequences of 1-byte TLS application/handshake-like records with occasional anomalies.
- **Dependencies / integration role:** Sustained record-processing and recovery paths.
- **Risks / study notes:** Check for pathological loop counts and stale state carryover.

### `ed02800f4f985f31c5850bc401a99e6fabc3cacd`
- **Purpose:** Short malformed ServerHello with alert-ish continuation.
- **Important symbols/config:** `16 03 03 00 30` start, odd `15 03` tail.
- **Dependencies / integration role:** Early handshake decoder + malformed trailing content.
- **Risks / study notes:** Useful truncation/error-branch coverage.

### `ed16fc3b5e9b962e3e422688a6a1ef82625c8586`
- **Purpose:** Small handshake with repeated tiny alerts.
- **Important symbols/config:** Multiple `15 03 03 00 02` entries after short hello-like block.
- **Dependencies / integration role:** Alert parser robustness.
- **Risks / study notes:** Detect repeated-alert handling regressions.

### `ed80808c8f1b49486509d0194b00a67e3e4e9d5d`
- **Purpose:** Ultra-short invalid mixed-version sample.
- **Important symbols/config:** `16 03 21 ...` then abrupt malformed bytes.
- **Dependencies / integration role:** Record front-door validation.
- **Risks / study notes:** Good for fast-fail correctness.

### `ee675bb8467ecbaac562f43fa1fa10f3f9fe3e0d`
- **Purpose:** Highly heterogeneous malformed transcript.
- **Important symbols/config:** Mix of tiny/large records, `%` fillers, repeated malformed headers, and random payloads.
- **Dependencies / integration role:** Broad parser coverage across framing, handshake, alert, and teardown.
- **Risks / study notes:** Valuable for uncovering error-path interactions across modules.

### `f1c785da790f68e74191ba016326842e755bd62c`
- **Purpose:** Tiny control-message seed.
- **Important symbols/config:** Very short record with handshake type `06`-like payload.
- **Dependencies / integration role:** Hits uncommon handshake-type dispatch and minimal-length checks.
- **Risks / study notes:** Good for unsupported/rare message-type handling.

### `f2387ddc5dd169ef2e3b5bd3a4b0044e9e549289`
- **Purpose:** PSK-labeled short sample with alert chain.
- **Important symbols/config:** `PSK` in random-like field; repeated short alerts afterward.
- **Dependencies / integration role:** PSK handshake path plus alert processing.
- **Risks / study notes:** Useful for keyword-adjacent parsing assumptions.

### `f2766023edfc0da22330425f62a266d6cf488e98`
- **Purpose:** Mega repetitive `]d`-pattern stream (same family as `c27c...`).
- **Important symbols/config:** Extremely long repeats of `16 03 03 00 02 5d 64` variants and derivatives.
- **Dependencies / integration role:** Long-run stress for record scanner and error recovery.
- **Risks / study notes:** Critical DoS-style performance corpus entry; monitor timeouts.

### `f67b58bf8fa8537c6e5b3788714608cf6d525083`
- **Purpose:** Deep handshake seed with injected random corruption and long tail.
- **Important symbols/config:** `00 4b` handshake chunks + altered payload slices + micro-record flood.
- **Dependencies / integration role:** Handshake parser resilience under near-valid mutations.
- **Risks / study notes:** Good for detecting structural assumptions in sub-message parsing.

### `f68a180647b79cef746b0d382048d2a7ca73f7f3`
- **Purpose:** Truncated invalid-version ServerHello sample.
- **Important symbols/config:** Starts `16 03 fc` then abruptly ends after minimal fields.
- **Dependencies / integration role:** Header/version reject path.
- **Risks / study notes:** Ensures no deep parse on invalid preface.

### `f6a38000d221adc2b00ce979c099f6e87e254344`
- **Purpose:** Compact PSK-extension mutation (variant of `e8caf...`).
- **Important symbols/config:** `DH*-PS` text and short extension/key-share-like structure.
- **Dependencies / integration role:** PSK extension and group parser checks.
- **Risks / study notes:** Good for extension-length correctness under token mutation.

### `f734c6264d3ed8336471fce64ccd9bae5f895132`
- **Purpose:** Short fragmented transcript with mixed record types.
- **Important symbols/config:** Several small records, odd length fields, abrupt type changes.
- **Dependencies / integration role:** Exercises parser re-sync across brief malformed fragments.
- **Risks / study notes:** Useful for malformed mid-stream content-type transitions.

### `f8abead1cb57286b8fc8bca5b8d8c9243df06952`
- **Purpose:** Long tiny-record stress sample with additional corruption points.
- **Important symbols/config:** Mostly 1-byte TLS records; scattered malformed bytes and partial fields.
- **Dependencies / integration role:** Stresses record loop, branch coverage in error handling.
- **Risks / study notes:** Good for rare path exploration with high iteration count.

### `f9f8e660200eb7872152a21f74b9eace33447fe1`
- **Purpose:** PSK handshake mutation with compact malformed extension block.
- **Important symbols/config:** `DHE-PSO` text and suspicious extension lengths (`00 05 04`, etc.).
- **Dependencies / integration role:** Targets extension parser strictness in PSK path.
- **Risks / study notes:** Good for extension count/size mismatch behavior.

### `fa3710d2a6fc82f1521db40220479aa8c5865dea`
- **Purpose:** Canonical large tiny-record flood seed in this corpus set.
- **Important symbols/config:** Long repetitive `16 03 03 00 01` records with periodic malformed inserts.
- **Dependencies / integration role:** Core long-run stress for `gnutls_psk_client_fuzzer`.
- **Risks / study notes:** High value for performance regression and state-stability checks.

### `faa148f375aec2397ca98304ca09eceac5d46f31`
- **Purpose:** Compact malformed ServerHello/extension sample.
- **Important symbols/config:** Altered random bytes and unusual extension IDs/lengths.
- **Dependencies / integration role:** Exercises handshake header and extension validation.
- **Risks / study notes:** Good for malformed short-extension parser coverage.

### `fb426ef1f6296e2d98b2f1f512d758cdb8da6c71`
- **Purpose:** Small ServerHello-like mutation with inconsistent option fields.
- **Important symbols/config:** Short `00 35` frame, odd cipher/ext bytes.
- **Dependencies / integration role:** Early handshake field parsing.
- **Risks / study notes:** Useful for strict checking of compact hello frames.

### `fc48f4299ea67807af7acc70663c1ba34ffd254d`
- **Purpose:** Short hello seed with corrupted trailing record.
- **Important symbols/config:** Basic hello skeleton plus malformed alert-like tail.
- **Dependencies / integration role:** Tests post-hello error path handling.
- **Risks / study notes:** Good for cleanup correctness after partial parse success.

### `fc7c616476c60a1d9a85171280d26548644b3b90`
- **Purpose:** Handshake with large malformed extension payload.
- **Important symbols/config:** `00 4b` record then huge/odd data and abrupt end.
- **Dependencies / integration role:** Extension/key material parser depth under malformed lengths.
- **Risks / study notes:** Targets oversized-extension bounds and truncation safety.

### `fd3376261feb744dd9a416e77f113dcf6ea24891`
- **Purpose:** Short mutated hello with repeated abnormal length-like tokens.
- **Important symbols/config:** Multiple `... 01 00 ...` patterns and altered header bytes.
- **Dependencies / integration role:** Field-length validation in early handshake decode.
- **Risks / study notes:** Good for testing malformed length normalization logic.

### `fe3e92ed47b709d4238fc59a9d2762aea2c13710`
- **Purpose:** Long tiny-record stream plus corruption (same family as `dbc4...`).
- **Important symbols/config:** Repetitive one-byte records with intermittent malformed segments.
- **Dependencies / integration role:** Sustained parser-loop and state-reset coverage.
- **Risks / study notes:** Useful for long-run fuzz stability and micro-record performance profiling.

### `fedcd82ea2c3fc1dc7ef6b9bbdf076b89ca0a42a`
- **Purpose:** Minimal hello + alert mutation.
- **Important symbols/config:** Short `00 30` hello-like record followed by tiny alert-like records.
- **Dependencies / integration role:** Early handshake parsing with immediate error transitions.
- **Risks / study notes:** Good small regression seed for header/alert boundary checks.

---

### Cross-file study notes (group-level)
- Recurring structure strongly suggests **seed corpus for `gnutls_psk_client_fuzzer`**, emphasizing malformed TLS record framing around PSK-related handshake paths.
- Repeated families (`fa3710`/`ecf0be`/`dc...`, `c27c`/`f276`/`ed...`, and large cert-heavy `e17d`/`e5c3`/`dfbed5`) appear intentionally redundant to keep nearby coverage while mutating single bytes.
- Highest-risk clusters are:
  - **Tiny-record storms** (CPU/time complexity and state exhaustion).
  - **Oversized handshake/cert blobs** (allocation, integer overflow, recursion depth).
  - **Mixed valid/invalid transitions** (state-machine confusion after partial success).

