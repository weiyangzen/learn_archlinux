# Research: sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/81b45acecdf44e78ff346d4a6c905db0f654f4cf

Source group: `group-026588-84f587643d23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `74f07431a72bddc58ec75a409adce435d49f2227`
- **Purpose:** Stress seed for record-layer/state-machine handling via extreme repetition of short TLS records.
- **Important symbols/config:** Repeated `0x16 0x03 0x03` (Handshake/TLS1.2-looking) headers and recurring tiny length fields; effectively a long chain of near-identical fragments.
- **Dependencies / integration role:** Exercises `gnutls_server_fuzzer` input loop, TLS record framing, handshake message accumulation/reassembly, and alert/EOF transitions.
- **Risks / study notes:** High timeout/OOM risk; useful for detecting quadratic parsing and unbounded buffering.

### FILE: `74f58f40747d4ea94b4f2a3cf019ed2d1831fd06`
- **Purpose:** Short malformed handshake/record sample.
- **Important symbols/config:** Starts with `0x16 0x03 0x36` (nonsensical version), includes `NN`, small extension-like blobs.
- **Dependencies / integration role:** Record version checks, extension length validation, early reject paths.
- **Risks / study notes:** Good for “bad version + inconsistent lengths” branches.

### FILE: `74f932b80ecc717fb362577288724b55132de9b5`
- **Purpose:** Repeated tiny TLS1.0 record sequence.
- **Important symbols/config:** `16 03 01` + very short lengths; repeated `15 03 01` alert-ish records.
- **Dependencies / integration role:** Alert/handshake interleave logic and minimal record parsing.
- **Risks / study notes:** Detects state confusion between handshake continuation and alerts.

### FILE: `750b021ea9b3d47efe4f897f0dbc62181f88ec03`
- **Purpose:** Mutated ClientHello with realistic cipher/extension structure plus trailing extra records.
- **Important symbols/config:** Cipher suite lists, SNI-like text, extension vectors, followed by extra TLS records.
- **Dependencies / integration role:** ClientHello parser, extension dispatch, post-ClientHello state transition.
- **Risks / study notes:** Useful for extension length mismatch and multi-record sequencing bugs.

### FILE: `7558501bdaa488ab1a6f96621dde0f70aa9d7dc0`
- **Purpose:** Minimal malformed handshake with odd record version.
- **Important symbols/config:** `16 03 00`, embedded `NN`, tiny vectors.
- **Dependencies / integration role:** TLS version gating and fixed-field sanity checks.
- **Risks / study notes:** Good for legacy/invalid-version edge cases.

### FILE: `75e0017fbd884e77cfcf2ef7a9699813aa89e983`
- **Purpose:** Rich TLS1.2/1.3-ish ClientHello mutation with many common extensions.
- **Important symbols/config:** `test`/`localhost`-style names, supported groups/signature algs/key-share-like blobs, duplicate extension blocks.
- **Dependencies / integration role:** Deep extension parsing, key share parser, signature algorithm negotiation paths.
- **Risks / study notes:** High-value for parser desynchronization from duplicated/inconsistent extensions.

### FILE: `760450436c3f5d89e884549ebb66b833909f44b2`
- **Purpose:** Large structured ClientHello seed with TLS1.3 ciphers and key-share payloads.
- **Important symbols/config:** `VERS-TLS`, `localhost`, multiple cipher vectors, key-share-like opaque data.
- **Dependencies / integration role:** TLS1.3 capability negotiation, key exchange extension parsing, hostname extension.
- **Risks / study notes:** Targets boundary checks in long extension lists.

### FILE: `762bf7f030f7cf5f98b593a4dc2a298715dcce67`
- **Purpose:** Semi-structured ASCII-heavy malformed ClientHello.
- **Important symbols/config:** OID-like strings (`1.3.14.3.2.29`), repeated token `kesp`, long zero-padded fields.
- **Dependencies / integration role:** Parser behavior under text-in-binary fields; extension/value decoding robustness.
- **Risks / study notes:** Good for accidental string parsing assumptions.

### FILE: `76371950d3f559c613d2404b749b88253680793a`
- **Purpose:** Compact “all-zero-ish” malformed handshake skeleton.
- **Important symbols/config:** Lots of `0` padding, tiny extension placeholders.
- **Dependencies / integration role:** Length-derived reads and empty/zero vector handling.
- **Risks / study notes:** Validates no out-of-bounds on mostly-empty messages.

### FILE: `765cc6c2da9107a9441858e561fff15bfc9603a3`
- **Purpose:** TLS1.0 ClientHello mutation with sparse cipher list.
- **Important symbols/config:** Hostname-like `thst`, small extension set, signature algorithm block.
- **Dependencies / integration role:** Legacy handshake path + extension parser.
- **Risks / study notes:** Exercises weak/partial negotiation paths.

### FILE: `767d85ad919ae730ca0f014e8866d681f2bb774d`
- **Purpose:** Corrupted ClientHello with extreme extension-value anomalies.
- **Important symbols/config:** Long `0x01` runs in extension body, malformed tail records.
- **Dependencies / integration role:** Extension-specific parsers and bounds checks.
- **Risks / study notes:** Strong seed for integer-overflow/length-trust issues.

### FILE: `770981a6fe072d99314f1bcd6ef460436f7638e8`
- **Purpose:** Very short nonconformant fragment.
- **Important symbols/config:** Tiny bytes with no full TLS frame.
- **Dependencies / integration role:** Input prefilter, “insufficient data” fast-fail path.
- **Risks / study notes:** Ensures graceful reject of truncated garbage.

### FILE: `77274d5336ed12694190c96e1523e4188a986d02`
- **Purpose:** ASCII-template malformed ClientHello variant.
- **Important symbols/config:** Fake OID/version strings, long `z/o/g` filler.
- **Dependencies / integration role:** Handshake parser resilience when fields are syntactically present but semantically invalid.
- **Risks / study notes:** Targets parser state drift from token-like junk.

### FILE: `77c038879fde99e1acc4c3d5609483abe67127fd`
- **Purpose:** Oversized padded malformed handshake corpus entry.
- **Important symbols/config:** Huge `0/E` padded regions, repeated hash-like hex token.
- **Dependencies / integration role:** Memory handling of very large input and long extension/value blobs.
- **Risks / study notes:** Time/memory amplification; good for allocator-path fuzzing.

### FILE: `78089a26c62ef9f739dd93d68d9a5bebdbfe81bc`
- **Purpose:** High-entropy short garbage with TLS-looking bytes.
- **Important symbols/config:** Starts non-TLS then contains `16 03`-like sequence.
- **Dependencies / integration role:** Parser resynchronization and rejection.
- **Risks / study notes:** Checks that mixed binary noise does not trigger unsafe partial parses.

### FILE: `7882bfc08c687d6f2d26cfc8b0e77e90de73125f`
- **Purpose:** Numeric-boundary stress sample (e.g., `73709551615`-style large number text).
- **Important symbols/config:** Long decimal strings, repeated `u`, cert/OID-like placeholders.
- **Dependencies / integration role:** Any text-to-number or length interpretation in fuzz target wrappers/tooling.
- **Risks / study notes:** Useful for overflow and signed/unsigned confusion.

### FILE: `78fb488be7c26dfa4805c7808c7f0ae01dfbbf4e`
- **Purpose:** Compact TLS1.0 ClientHello-like malformed seed.
- **Important symbols/config:** `tA?t` hostname-like bytes, small extension vectors, trailing partial records.
- **Dependencies / integration role:** SNI/extension parser with truncation handling.
- **Risks / study notes:** Good truncated-tail regression case.

### FILE: `7905f3d07bc661c1dfdf6b45fe06364857eed785`
- **Purpose:** Very large, highly nested handshake/extension corpus seed.
- **Important symbols/config:** Massive repeated blocks (`:`-length entries, duplicated extension clusters), many TLS1.3 suites.
- **Dependencies / integration role:** Deep parser loops, duplicate extension logic, transcript/state updates.
- **Risks / study notes:** Prime candidate for quadratic loops, stack depth, and duplicate-handling bugs.

### FILE: `7978dd086cfa46925c815a421baae43b6f5d748c`
- **Purpose:** Mixed-content handshake with ALPN-like strings and odd extension map.
- **Important symbols/config:** Contains `foo...`, `h1`-like ALPN bytes, random option fields.
- **Dependencies / integration role:** ALPN parser, opaque extension routing, unknown-extension handling.
- **Risks / study notes:** Good for extension ordering and optional-field robustness.

### FILE: `7a05059e2bd6fa193bd7b3812e4a5b85e0471664`
- **Purpose:** Large multi-record mutated TLS1.3-heavy sample.
- **Important symbols/config:** Duplicated handshake blocks, repeated cipher vectors, altered key-share-like chunks.
- **Dependencies / integration role:** Record sequencing + handshake state transitions under duplicated messages.
- **Risks / study notes:** State machine divergence and transcript inconsistencies likely.

### FILE: `7a4e18a76dac771e55d8afd4d100c232b1536ae8`
- **Purpose:** Record-fragment flood with many tiny `16 03 01` records.
- **Important symbols/config:** Hundreds of 1-byte payload records; later includes pseudo-extension bytes.
- **Dependencies / integration role:** Fragment reassembly and per-record overhead handling.
- **Risks / study notes:** Detects per-record CPU blowup and reassembly corner cases.

### FILE: `7b5006ca8e30881ab3325202638601e221078d64`
- **Purpose:** ASCII-padded malformed handshake with embedded hex-like identifiers.
- **Important symbols/config:** `E/F` filler, token resembling `15785b...`, huge zero blocks.
- **Dependencies / integration role:** Length/path robustness for oversized mostly-constant payloads.
- **Risks / study notes:** Memory pressure and “slow parse of junk” behavior.

### FILE: `7b82943cb0968a2f7d392414f10e68c59b7fdd71`
- **Purpose:** Heavily corrupted TLS record/handshake mixture.
- **Important symbols/config:** Mixed `16 03`, `000...`, very long repeated `0x01` sequences in extension-like area.
- **Dependencies / integration role:** Version/length checks + extension decoding fallbacks.
- **Risks / study notes:** Good for malformed vector-length arithmetic.

### FILE: `7b87ec81be3e73b4285b3383e2f7da8c6586cc75`
- **Purpose:** Numeric-limit + duplicated extension corruption case.
- **Important symbols/config:** `8446744073709551615`, `1616`, malformed supported-groups/signature-like lists.
- **Dependencies / integration role:** Numeric handling, extension parser restart/recovery.
- **Risks / study notes:** Overflow-like literal + noisy vectors stress parser assumptions.

### FILE: `7b8e3c0de51b1d8099d43b741cfa1066184181a8`
- **Purpose:** Well-formed-looking TLS1.3 ClientHello mutation.
- **Important symbols/config:** Realistic cipher list, `localhost`, key share, supported groups.
- **Dependencies / integration role:** Mainline TLS1.3 negotiation path.
- **Risks / study notes:** High-coverage seed for “near-valid but slightly corrupted” behavior.

### FILE: `7b92f4cf9cdc02d9b1002bcee46d374e89fdece6`
- **Purpose:** Extension-repetition stress input.
- **Important symbols/config:** Many repeated tiny extension blocks (`0x15`-prefixed), repeated `localho1t` variants.
- **Dependencies / integration role:** Extension loop termination and duplicate-policy logic.
- **Risks / study notes:** Useful for infinite-loop/slow-loop detection.

### FILE: `7bfe05e0f95d4a1c2d9566b583a314ba3fb4334d`
- **Purpose:** TLS1.3 ClientHello variant with subtle field corruption.
- **Important symbols/config:** Altered cipher IDs/curve fields; realistic `localhost` SNI.
- **Dependencies / integration role:** Normal parser path with small semantic faults.
- **Risks / study notes:** Good for negative testing of accepted-but-invalid values.

### FILE: `7c035d09a5108a39b3445b5dd4c9af69ea6cf6f4`
- **Purpose:** ClientHello followed by extra records (multi-stage input).
- **Important symbols/config:** `tJst` SNI-like token, then additional `16 03 03` frames.
- **Dependencies / integration role:** Inter-record state continuity after initial parse.
- **Risks / study notes:** State desync after secondary records.

### FILE: `7c1af2c7aa9a8e688a7a1801637e7c667efd14e9`
- **Purpose:** Compact malformed TLS1.2 ClientHello + odd tail.
- **Important symbols/config:** Minimal ciphers, sparse extension map, corrupted final bytes.
- **Dependencies / integration role:** Early-handshake reject/alert path.
- **Risks / study notes:** Checks robustness of cleanup on short malformed handshakes.

### FILE: `7c4de20f9194fb5dc148fb8b85eac23ce38dfb82`
- **Purpose:** Large entropy-heavy ClientHello with big opaque blobs.
- **Important symbols/config:** TLS1.3 suites plus long random payload chunk.
- **Dependencies / integration role:** Parser bounds and opaque-extension handling.
- **Risks / study notes:** Strong for heap-boundary and memcpy-length bugs.

### FILE: `7c5d8f81191508b05f3de39e7ac98df2167d7b46`
- **Purpose:** Template-based malformed input with key/cert-like ASCII artifacts.
- **Important symbols/config:** `kesp`, long `c` runs, cert/OID-like fragments.
- **Dependencies / integration role:** Non-canonical field content through handshake parser.
- **Risks / study notes:** Good for accidental text processing interactions.

### FILE: `7c63dc34e692440428cff99443064d85ee59833d`
- **Purpose:** Variant of `7c035...` with reordered/invalid fields.
- **Important symbols/config:** `tJst`, altered extension values and record tail.
- **Dependencies / integration role:** Same handshake path, different branch coverage.
- **Risks / study notes:** Differential comparison seed for parser branch sensitivity.

### FILE: `7cc961a18fb437387c4c17caa44a56a08cc8fc49`
- **Purpose:** Two concatenated handshake-style structures with mixed TLS versions.
- **Important symbols/config:** Repeated cipher/group blocks, odd control bytes, second large record appended.
- **Dependencies / integration role:** Multi-message parse lifecycle, parser reset between structures.
- **Risks / study notes:** Good for “carry-over state” bugs across concatenated sessions.

### FILE: `7cfe3528ad6fcc549151d15b92ee0d271184170a`
- **Purpose:** Corrupted but realistic ClientHello followed by truncated continuation.
- **Important symbols/config:** Standard cipher list + malformed extension entries + abrupt tail.
- **Dependencies / integration role:** Extension parser error recovery.
- **Risks / study notes:** Detects invalid length propagation to later parsing stages.

### FILE: `7d814e02f0e39dea223948e19404fddb034d58d0`
- **Purpose:** Numeric/string hybrid malformed handshake with repeated markers.
- **Important symbols/config:** `73709551615`, `NORM`, `6edd...` tokens.
- **Dependencies / integration role:** Handshake parser under non-binary-semantic payloads.
- **Risks / study notes:** Overflow-ish literals plus long filler help explore edge rejects.

### FILE: `7d8650a84245a52fe7cbc0e8dc653d0704b47c69`
- **Purpose:** Very large padded template input with repeated `B`.
- **Important symbols/config:** Long cert-like identifier chunks surrounded by massive filler.
- **Dependencies / integration role:** Buffer management and parser skip logic.
- **Risks / study notes:** Memory/time stress with medium structural validity.

### FILE: `7dfbb4a8a2cfb5d48fd3657907f79e21569aa7a1`
- **Purpose:** Tiny non-handshake binary fragment.
- **Important symbols/config:** Repeated fixed 4-byte units and small counters.
- **Dependencies / integration role:** Fuzzer front-end robustness before full TLS parse.
- **Risks / study notes:** Ensures no crash on very short unrelated binary.

### FILE: `7ec281b33e62489eadfc3c4d7e830a3616a7b70b`
- **Purpose:** Multi-record mixed-version sample with two large handshake-like chunks.
- **Important symbols/config:** Starts with nonstandard prefix, includes repeated `16 03 03` + long random blocks.
- **Dependencies / integration role:** Record boundary tracking and version-state transitions.
- **Risks / study notes:** Good for parser resync after malformed leading record.

### FILE: `7ed7c9d9a4c4871c31a2ea14efcfcfac82ba95a6`
- **Purpose:** Extremely noisy, repetitive, multi-record stress case.
- **Important symbols/config:** Repeated cipher chunks and duplicated record motifs; large tail entropy.
- **Dependencies / integration role:** Long-run parser stability and repeated-branch behavior.
- **Risks / study notes:** High CPU amplification and parser loop robustness target.

### FILE: `8053f06b32efb2146000c42428cd4bef2c8f99c7`
- **Purpose:** Minimal garbage/control seed.
- **Important symbols/config:** Very short bytes with one small TLS-like token.
- **Dependencies / integration role:** Early-input validation.
- **Risks / study notes:** Truncation safety check.

### FILE: `806ae3df44e61962131404b5383ada823511f23f`
- **Purpose:** Odd TLS-like header with malformed handshake body.
- **Important symbols/config:** `16 03 04`, embedded `NN`, short vectors.
- **Dependencies / integration role:** Version field reject and body-length checks.
- **Risks / study notes:** Helps cover unsupported future-version branches.

### FILE: `80807d2ea40950eba2714b32180655119388f6ce`
- **Purpose:** ASCII-template malformed ClientHello with repeated symbolic runs (`o/g/W/X`).
- **Important symbols/config:** Fake OID/version strings; duplicate handshake skeleton appears mid-file.
- **Dependencies / integration role:** Parser handling of repeated start-of-handshake patterns in one input.
- **Risks / study notes:** Detects re-entry/state-reset defects.

### FILE: `812fddce50794c968f507703c12c6af7327c2693`
- **Purpose:** Structured malformed sample with long `i` runs and cert-like identifiers.
- **Important symbols/config:** OID-like text plus long numeric/hex placeholders.
- **Dependencies / integration role:** Extension and payload parsing under oversized filler.
- **Risks / study notes:** Exercises large contiguous token regions and post-token parsing.

### FILE: `8138796724189385667e6334943ad6eee336ef5e`
- **Purpose:** Two short back-to-back TLS record headers with zeros.
- **Important symbols/config:** Repeated `16 03 00` + short lengths.
- **Dependencies / integration role:** Multiple tiny-record handling.
- **Risks / study notes:** Useful for state persistence across tiny malformed records.

### FILE: `8159237fd41a78015d398a25dcceb55d31386cb6`
- **Purpose:** TLS1.0-like compact malformed ClientHello.
- **Important symbols/config:** `tes(t` hostname mutation and small extension list.
- **Dependencies / integration role:** SNI parser robustness with invalid UTF/bytes.
- **Risks / study notes:** Good for hostname validation edge cases.

### FILE: `8180036b50ed008f254db251f60fba01f67814bf`
- **Purpose:** Template sample containing credential-like marker text.
- **Important symbols/config:** Includes literal `DSAPrivateKey` inside handshake payload.
- **Dependencies / integration role:** Ensures parser treats such strings as opaque bytes.
- **Risks / study notes:** Detects accidental semantic handling of key-like substrings.

### FILE: `81a39fb2d28c035b41744a97f78447a733319382`
- **Purpose:** Hybrid of realistic ClientHello and long appended record-fragment stream.
- **Important symbols/config:** Normal suites/extensions then many small `16 03 01` single-byte records.
- **Dependencies / integration role:** Transition from normal parse to fragment flood.
- **Risks / study notes:** Good at exposing parser cleanup/reuse bugs.

### FILE: `81b45acecdf44e78ff346d4a6c905db0f654f4cf`
- **Purpose:** Malformed handshake with partially structured metadata-like trailer.
- **Important symbols/config:** `16 03 04`, sparse fields, short opaque suffix.
- **Dependencies / integration role:** Header-body consistency checks.
- **Risks / study notes:** Covers unusual branch where body looks partly coherent.

### FILE: `8207efef999986b238086a81102467bd69bc8e79`
- **Purpose:** Repetition bomb of near-identical tiny TLS records.
- **Important symbols/config:** Hundreds of `16 03 01 00 06`-style chunks and repeated bytes.
- **Dependencies / integration role:** Record loop, per-record allocation/parsing.
- **Risks / study notes:** Pure performance/timeout stress for record handler.

### FILE: `82b9e00642827fff53db5a22932077ea74c06b0a`
- **Purpose:** Two-stage malformed record with inserted ASCII-hex block.
- **Important symbols/config:** Contains `7434...`-like text and mixed alert/handshake bytes.
- **Dependencies / integration role:** Parser resilience across mixed binary/text subregions.
- **Risks / study notes:** Good for detecting accidental trust in inline textual numbers.

### FILE: `830e293007d61fd197ff33ddb858bd81a9c76a24`
- **Purpose:** Realistic TLS1.3 ClientHello + additional encrypted-looking follow-up records.
- **Important symbols/config:** Standard suites/extensions, key share, then extra `17 03 03` data.
- **Dependencies / integration role:** Full handshake initiation path plus post-CH record handling.
- **Risks / study notes:** Covers transition into encrypted/unknown application-data parsing states.

### FILE: `831b4553e40acfddc702b94669b5b02d397baf15`
- **Purpose:** ASCII-mutated handshake with invalid protocol identifiers.
- **Important symbols/config:** Broken version/OID strings, long symbolic runs (`M/s/X`), truncated tail.
- **Dependencies / integration role:** Fail-fast behavior in malformed ClientHello fields.
- **Risks / study notes:** Useful for strict parser validation coverage.

### FILE: `833b1521dba190bd087865accc8d5649f0981158`
- **Purpose:** Short malformed mixed alert/handshake sequence.
- **Important symbols/config:** Nonstandard start + repeated tiny `15 03 03` chunks.
- **Dependencies / integration role:** Alert parsing and short-message handling.
- **Risks / study notes:** Targets off-by-one in very small record bodies.

### FILE: `834b6a226f75d0a13d260b0a05b56c35932b17f8`
- **Purpose:** TLS record with impossible version (`03 08`) and extension anomalies.
- **Important symbols/config:** Random extension vectors and malformed names.
- **Dependencies / integration role:** Version rejection + extension-length checking.
- **Risks / study notes:** Ensures robust handling of unsupported-version inputs.

### FILE: `8375719cf43860f7c8cea90df86a30109c217172`
- **Purpose:** Numeric-boundary malformed template with repeated `P`.
- **Important symbols/config:** `73709551615`, `NORM406...` markers, long repeated payload blocks.
- **Dependencies / integration role:** Length/path stress in mostly-text payload.
- **Risks / study notes:** Good for large-value handling and parser endurance.

### FILE: `837e6c71439c904ea0bcf88e3bf49a800515e9f7`
- **Purpose:** Similar to previous template, with different large-number and repeated `3`.
- **Important symbols/config:** `73709503230`, duplicated trailing `00 12 00 00 30`.
- **Dependencies / integration role:** Parser behavior with repeated end markers and length noise.
- **Risks / study notes:** Excellent for malformed-tail and duplicate-terminator checks.

### FILE: `8384d6719508fbee5e2459c7761ec194f381cc54`
- **Purpose:** Template including literal `DSAPrivateKey`/OID-like fragments.
- **Important symbols/config:** Mixed binary + credential-like strings + large zero padding.
- **Dependencies / integration role:** Opaque payload handling in handshake parser.
- **Risks / study notes:** Prevent semantic overinterpretation of embedded textual artifacts.

### FILE: `839348ed7d11058f636f4cf18fe5fad829a096da`
- **Purpose:** Template with `NONE`/`NORM` markers and malformed numeric metadata.
- **Important symbols/config:** OID-like and hash-like substrings in fixed layout.
- **Dependencies / integration role:** Branches handling malformed extension and identifier fields.
- **Risks / study notes:** Good for parser assumptions around known-token presence.

### FILE: `83bfd9171936047c017d0e06a586eaa10188e7cf`
- **Purpose:** Similar template with long `R` blocks and corrupted numeric tails.
- **Important symbols/config:** `NONE`, repeated `R`, long zero segments.
- **Dependencies / integration role:** Stress on payload scanning and termination logic.
- **Risks / study notes:** Detects slow parsing of repetitive junk.

### FILE: `83dd787bac5b8b8634d3340dfc3537c62375e995`
- **Purpose:** Binary-heavy malformed record with many null/marker fields.
- **Important symbols/config:** Dense control-byte regions and sparse structured islands.
- **Dependencies / integration role:** Defensive parsing for highly nonconformant binary.
- **Risks / study notes:** Good for uninitialized-read / unchecked-index paths.

### FILE: `8464b801a2adb3841b55a15798f0d57f0688e512`
- **Purpose:** Composite sample: TLS-like template + embedded extra pseudo-record section.
- **Important symbols/config:** Long `F/C/2` fillers, secondary mini-structure in middle.
- **Dependencies / integration role:** Parser recovery when multiple incompatible subformats are concatenated.
- **Risks / study notes:** Useful for resync logic and multi-format contamination.

### FILE: `8575d5b798211828c6b0fa37770d1de2a1a6125d`
- **Purpose:** Huge “byte-by-byte fragmented” corpus entry (one-byte record payloads for long structured content).
- **Important symbols/config:** Repeated `16 03 01 00 01 xx`; reconstructs an entire ClientHello/cert-like payload bytewise.
- **Dependencies / integration role:** Record reassembly across thousands of tiny records, then deep extension/cert parsing.
- **Risks / study notes:** Extremely high value for fragmentation bugs and performance cliffs.

### FILE: `8597cb0685c75ef03719d80b0b1ba5b5732e2e58`
- **Purpose:** Near-valid TLS1.2 ClientHello + short follow-up record.
- **Important symbols/config:** Typical cipher list/extensions; includes `test` and signature/group extension.
- **Dependencies / integration role:** Mainline parser then tail handling.
- **Risks / study notes:** Good regression seed for realistic-but-mutated handshakes.

### FILE: `85c51fd61a324e67646c200e6e50b276286e24fc`
- **Purpose:** TLS1.3-like ClientHello with subtle field corruption.
- **Important symbols/config:** Mixed valid cipher list and damaged extension bytes (`localhost` present).
- **Dependencies / integration role:** Negotiation parser + extension decoding.
- **Risks / study notes:** Exercises partial-validity acceptance/rejection boundaries.

### FILE: `85d586fc375b17e29cf66f9d324ef694d483d81e`
- **Purpose:** Tiny malformed alert sequence.
- **Important symbols/config:** Repeated short `15 03 03` records with inconsistent length/payload.
- **Dependencies / integration role:** Alert parser strictness.
- **Risks / study notes:** Good for short-record bounds checks.

### FILE: `85e6a51e06198576e69a9a2b712538253a5c7ece`
- **Purpose:** Similar to above with many repeated tiny alerts and one corrupted chunk.
- **Important symbols/config:** Multiple identical mini-records plus malformed final bytes.
- **Dependencies / integration role:** Repetition handling in alert state.
- **Risks / study notes:** Detects loop/termination bugs with repetitive alert traffic.

### FILE: `865424250f3372fd80022ecbd3030371eb7484bb`
- **Purpose:** TLS1.2 ClientHello mutation with altered signature algorithm extension.
- **Important symbols/config:** `test` SNI and modified signature-scheme vector.
- **Dependencies / integration role:** Signature algorithm extension parser.
- **Risks / study notes:** Good for malformed signature-scheme list handling.

### FILE: `87d8c8a382cf24cd6b6ae2e8c7d0404272fb30c5`
- **Purpose:** TLS1.3-like ClientHello with duplicated/overlapping extension blocks.
- **Important symbols/config:** Repeated key-share/public-key-like data and corrupted tail.
- **Dependencies / integration role:** Duplicate extension resolution and state consistency.
- **Risks / study notes:** Strong candidate for duplicate-extension logic bugs.

### FILE: `8805275b3bad0cbc721d7d075b7aec4e5020a4d8`
- **Purpose:** Sparse malformed ClientHello emphasizing empty/zeroed vectors.
- **Important symbols/config:** `localhost`, many zero or absent lists, odd `0x7f`/control bytes.
- **Dependencies / integration role:** Empty-extension and default-path handling.
- **Risks / study notes:** Good for null/empty edge-path regressions.

### FILE: `88d1f619c2134113545bb9e5209d60429942847f`
- **Purpose:** Synthetic structured ClientHello with unusual signature/group options.
- **Important symbols/config:** Deterministic byte patterns (`01..20` style) and unusual extension data.
- **Dependencies / integration role:** Signature/group parser and strict semantic validation.
- **Risks / study notes:** Useful for parser acceptance criteria hardening.

### FILE: `88dc25c5c74c7921cc67a204684235d2b33a2c39`
- **Purpose:** Massive cipher-suite/extension mutation corpus stressor.
- **Important symbols/config:** Very long repeated cipher vectors, duplicated protocol blocks, mixed TLS1.2/1.3 identifiers.
- **Dependencies / integration role:** Cipher-list parsing, deduplication, handshake transcript bookkeeping.
- **Risks / study notes:** High-risk seed for O(n²) suite scanning and inconsistent negotiation state.

### FILE: `8939ebf1b7f776de9a90db6a72da4394f9be17d2`
- **Purpose:** Repetition-heavy tiny-record bomb with monotonous pattern.
- **Important symbols/config:** Endless repeated `...01 00 ...` motifs in TLS-like framing.
- **Dependencies / integration role:** Record parser throughput and loop controls.
- **Risks / study notes:** Excellent for timeout detection and parser throttling behavior.

### FILE: `8945ae4d30f664adbb5f6da5443898c0b9e42a41`
- **Purpose:** Template sample with giant numeric literals and block fillers (`J/C`).
- **Important symbols/config:** `18446744073709551615`-style text, long repeated runs.
- **Dependencies / integration role:** Any accidental numeric interpretation; large payload processing.
- **Risks / study notes:** Overflow-adjacent and memory-pressure coverage.

### FILE: `8953a3c7ba525148fc13e392e9d7b1b3027ea37b`
- **Purpose:** Corrupted structured handshake with unusual extension-loop artifacts.
- **Important symbols/config:** Large number literal, repeated small extension tuples, malformed loop-like tail.
- **Dependencies / integration role:** Extension iteration and vector bounds logic.
- **Risks / study notes:** Targets parser loop exits and malformed nested vectors.

### FILE: `895c39498e704e7782d60c79adb639b603287de5`
- **Purpose:** Extremely short handshake + single alert-ish tail.
- **Important symbols/config:** `16 03 01 ...` then `15 03 01 ...`.
- **Dependencies / integration role:** Minimal valid-prefix handling.
- **Risks / study notes:** Truncation and state-finalization edge case.

### FILE: `897b8f491b29f12349efb37682add3b513e9476d`
- **Purpose:** TLS1.2 ClientHello mutation containing OID text insertion.
- **Important symbols/config:** Embedded `1.2.840.113549.1.1.1` in cipher/extension region.
- **Dependencies / integration role:** Opaque field parsing versus semantic leakage.
- **Risks / study notes:** Good for detecting accidental parser crossover into cert/OID logic.

### FILE: `89e026f0113a659dd8d40df35e1e2c060f83e333`
- **Purpose:** Template with credential-like strings (`DSAPrivateKey`) and heavy padding.
- **Important symbols/config:** OID-like `2.5.29.19` text, repeated `H`, mixed placeholders.
- **Dependencies / integration role:** Robustness against misleading plaintext markers in binary protocol data.
- **Risks / study notes:** Useful for parser hardening against semantic confusion.

### FILE: `8b8302e4b62f0fed72e8158a96c0f048effed8b1`
- **Purpose:** Template malformed ClientHello with long repeated `y` data and altered options.
- **Important symbols/config:** Broken cipher/extension fields (`0x15` where expected `0x05`), huge filler.
- **Dependencies / integration role:** Strict field validation and large-buffer handling.
- **Risks / study notes:** Good final seed for “large malformed but parse-attempted” path coverage.

