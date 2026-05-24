# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/62a1676e5b756ea55fd6aceb50e2ea35015b0f7e

Source group: `group-026547-21809bbbab50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5eae85dea028bb7ca41fb0ee28c68de5088759f2`
- **Purpose:** Extreme stress seed: very long sequence of TLS records with highly repetitive small-fragment patterns.
- **Symbols/config + deps/integration:** Dominant `16 03 03`/`15 03 03` style record framing, recurring tiny lengths, repeated alert/handshake-like cadence; feeds GnuTLS client-side record + handshake state machine.
- **Risks/study notes:** High risk of parser-state desync, loop/path explosion, and bounds bugs in repeated short-record handling; useful for testing fragmentation resilience.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5fa0e5eff82440f711a43d7dd1b3a51cfc947dab`
- **Purpose:** Compact malformed handshake transcript (ServerHello-like start, abrupt truncation).
- **Symbols/config + deps/integration:** Starts with TLS handshake envelope and extension-like fields, then ends early; exercises minimal-parse paths before full cert processing.
- **Risks/study notes:** Good for early-exit validation, short-buffer handling, and extension-length sanity checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5fb7e4286ba80b2e19be28bff61ac09e7a598cbc`
- **Purpose:** Handshake + certificate chain seed with ECDSA material and trailing records.
- **Symbols/config + deps/integration:** ASN.1/X.509 structures (`*H*=`, cert DN fields), TLS `Certificate` block and follow-on record fragments; targets certificate decode + handshake progression.
- **Risks/study notes:** Mutated cert fields can trigger ASN.1 edge cases; valuable for cert parsing robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5fd9f63b787a92d9f6dc1ef6076b5bb840f284a1`
- **Purpose:** Tiny malformed record sequence with mixed record versions and abnormal lengths.
- **Symbols/config + deps/integration:** Contains `16 03 01` and short control-like blocks; likely focuses on record-layer parser only.
- **Risks/study notes:** Useful for version/length cross-check bugs and early parser assertions.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5fe5aaa4c58d8962a29440c7ffbd19d38c8924b1`
- **Purpose:** Corrupted RSA certificate handshake with dense nulls/garbage payload.
- **Symbols/config + deps/integration:** X.509 OIDs (`1.2.840.113549...`) and subject text (`rsa`) embedded in TLS handshake; directly hits cert decoding, signature verification setup, and handshake field validation.
- **Risks/study notes:** Strong candidate for integer/length confusion in ASN.1 and malformed RSA key material handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/60ff1e23d42ab3ce4521ebdd1e65a87e463ee1f7`
- **Purpose:** Large certificate transcript followed by large opaque encrypted-like blocks.
- **Symbols/config + deps/integration:** Standard cert DNs plus long post-cert record payload; integrates record parser, cert parser, and post-handshake/message dispatch.
- **Risks/study notes:** Stresses memory growth, large-buffer handling, and transitions between parsed and opaque handshake states.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6170c5e7cee013f3203e7c6041bbc1276fd03618`
- **Purpose:** ClientHello-style seed with `DOWNGRD` sentinel.
- **Symbols/config + deps/integration:** Includes `DOWNGRD` bytes and cipher/extension lists; targets anti-downgrade and extension processing.
- **Risks/study notes:** Useful for downgrade signal handling correctness and malformed extension boundary checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/617219a8441b074f565f16591ea443b1e5cda994`
- **Purpose:** Complex mixed transcript: mutated cert chain plus injected extra cert-like data.
- **Symbols/config + deps/integration:** X.509 chains (`Some-State`, `GeoTrust`, `Google` strings) and overlapping TLS records; exercises cross-message state integrity.
- **Risks/study notes:** High value for parser reentry/confusion bugs when one malformed certificate stream blends into another.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/61a84a8103295fc4b674de125d940755f2f6282d`
- **Purpose:** Short truncated cert-handshake fragment.
- **Symbols/config + deps/integration:** Looks like a clipped variant of larger cert seed; still includes handshake header and ASN.1/OID bytes.
- **Risks/study notes:** Good for truncation resilience in mid-certificate parsing.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/61ed24bbe3c1a89fd412e61e0b06535e43b84c21`
- **Purpose:** Corrupted cert chain plus large garbage tail and zero-heavy terminator.
- **Symbols/config + deps/integration:** TLS `Certificate` with altered DN/timestamp text and malformed extensions; then opaque/padded data.
- **Risks/study notes:** Useful for detecting parser recovery failures after cert parse exceptions.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6211748adfcb4ce80de7a27c268648d9feefa98d`
- **Purpose:** RSA cert transcript with extra small records appended.
- **Symbols/config + deps/integration:** Standard `rsa` cert OIDs, then repeated short TLS records (`15/14/16` types likely); spans cert parse into alert/change-cipher boundaries.
- **Risks/study notes:** Good at finding bugs in post-cert state cleanup and record-type transition handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/62343e475171a453e39b34ac3f9a69a4c34d7874`
- **Purpose:** Minimal malformed hello/cipher selection packet.
- **Symbols/config + deps/integration:** Very short handshake body with incomplete extension/cipher blocks.
- **Risks/study notes:** Targets strict length checks and minimal input hardening.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/62a1676e5b756ea55fd6aceb50e2ea35015b0f7e`
- **Purpose:** Duplicate/overlap-heavy malformed handshake stream.
- **Symbols/config + deps/integration:** Repeated hello/cert fragments, many zero-length-looking blocks, and repeated field restarts.
- **Risks/study notes:** Useful for idempotency and duplicate-fragment handling; potential state-machine oscillation trigger.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/62a9522f93c616586e25e83de9ec5622ab02f9a6`
- **Purpose:** Aggressive mixed corruption seed with concatenated cert transcripts.
- **Symbols/config + deps/integration:** Multiple malformed `Certificate` blocks, altered OIDs/DNs, and duplicated handshake starts.
- **Risks/study notes:** High chance of uncovering parser confusion between sequential malformed handshakes.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/62c905912d6aff106d05b771a9fc122dd1650910`
- **Purpose:** Cert-chain seed with injected noise and secondary transcript overlap.
- **Symbols/config + deps/integration:** RSA chain data + repeated hello/cert restarts + filler runs.
- **Risks/study notes:** Tests robustness against stream splicing and internal re-synchronization logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/63085abd506514b8fd7f4734d268fabb76721041`
- **Purpose:** Corrupted certificate metadata and numeric-boundary mutation seed.
- **Symbols/config + deps/integration:** Distorted DN fields and explicit huge-number text (`18446744073709551617`) inside cert-like context.
- **Risks/study notes:** Strong candidate for integer parsing/overflow edge paths in diagnostics or debug helpers.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/630901d80424aa20e0b7ae0f6d379818263a9a0c`
- **Purpose:** Large cert transcript plus padded/marker tails (`BBBB...` pattern).
- **Symbols/config + deps/integration:** Full TLS+X.509 then opaque blocks and fixed-pattern payload.
- **Risks/study notes:** Good for detecting fixed-pattern assumptions and padding-related parser bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/63453f6b9fd90ba3d87eb1d6d97cc5666f8dbe3b`
- **Purpose:** Near-duplicate of mixed cert/noise seed (similar to `62c905...`).
- **Symbols/config + deps/integration:** Same cert backbone with transcript overlaps and padded sections.
- **Risks/study notes:** Important for regression stability: similar seeds may cover slightly different mutation offsets.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6383a58e526e341ff4480bf5c35d7b8fa916b32e`
- **Purpose:** ECDSA cert handshake followed by long run of tiny records.
- **Symbols/config + deps/integration:** ECDSA OIDs and cert fields; post-cert includes many 1-byte-length TLS records.
- **Risks/study notes:** Excellent for record-fragmentation stress and repeated small-buffer parser loops.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/63bf2131c3daa3d6b9d67e5416e258a44777023a`
- **Purpose:** Cert chain + trailing alert/application record barrage.
- **Symbols/config + deps/integration:** Full cert parse path then small `15/17` style records.
- **Risks/study notes:** Exercises handshake teardown paths and alert flood behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/64a3b138905f1189a502ef7a2a3813f1d8e44179`
- **Purpose:** RSA cert transcript with malformed tail control records.
- **Symbols/config + deps/integration:** Similar to `621174...` family; cert plus short post-handshake frames.
- **Risks/study notes:** Good for transition bugs between cert processing and subsequent alerts.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/64c4c70baa4fdfc37a68592527e4e6177c80ddeb`
- **Purpose:** Cert transcript variant with marker padding (`@` runs) and terminal short records.
- **Symbols/config + deps/integration:** RSA cert path + synthetic filler payload.
- **Risks/study notes:** Useful for memory initialization assumptions and parsing across non-random filler.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/64e573fa3ec9b04780c5d804f8a285ef40a2cce9`
- **Purpose:** ECDSA cert plus mixed alternate handshake snippets.
- **Symbols/config + deps/integration:** Includes cert parsing and repeated short record patterns from other seeds.
- **Risks/study notes:** Cross-seed mashup can expose state carry-over issues.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/65cdee2cc2b4b11c6359bdf11c82b93fb29b7ecf`
- **Purpose:** Cert chain plus very long repeated tiny-record stream.
- **Symbols/config + deps/integration:** Full X.509 parse followed by hundreds of short TLS records.
- **Risks/study notes:** High coverage for repeated dispatch loops and potential O(n²) behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6761c9834549cb7edd1079e963efcb0dcd4fde15`
- **Purpose:** RSA cert seed with abnormal trailing spacing/padding.
- **Symbols/config + deps/integration:** Same cert backbone, modified terminal frame.
- **Risks/study notes:** Useful for end-of-input and padding-tolerant parser behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6801ebd22e598822cf9db488e58ce1962db5b9de`
- **Purpose:** Cert transcript with embedded short malformed sub-handshake.
- **Symbols/config + deps/integration:** RSA cert parse plus small record block inside tail.
- **Risks/study notes:** Good for nested/concatenated input resilience.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6850b4195ff812a0631d03109113472ac2dfe3c4`
- **Purpose:** Minimal malformed TLS record (very short).
- **Symbols/config + deps/integration:** Appears to be record header + few bytes only.
- **Risks/study notes:** Sanity-check seed for strict minimum-length guards.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/68688e1970e513800fc4726711b790dab230a13a`
- **Purpose:** Pure tiny-record storm without cert payload.
- **Symbols/config + deps/integration:** Repeated `16 03 03 00 01 xx`-style fragments.
- **Risks/study notes:** Isolates record-loop and state-transition handling from cert logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6868d6f42096423a3fabab99eaf797cd8bd43412`
- **Purpose:** Cert chain + mixed tiny control records.
- **Symbols/config + deps/integration:** RSA cert parse, then short-record series.
- **Risks/study notes:** Good combined coverage of heavy ASN.1 parse then fragment storm.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/68d685d8564a5a6b9ce2516fd033d64dff063e7e`
- **Purpose:** Tiny TLS1.0/SSLv3-like malformed packet.
- **Symbols/config + deps/integration:** Minimal headers with sparse payload and stray subject-field text.
- **Risks/study notes:** Tests version fallback and truncated-record rejection paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6900b30c031b74ac026cf1002482848ca2ef57ee`
- **Purpose:** Near-duplicate of numeric-boundary cert corruption family (`63085...`).
- **Symbols/config + deps/integration:** Distorted cert fields + long zero/filler regions.
- **Risks/study notes:** Useful for confirming deterministic handling across same bug class with shifted offsets.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/690bb110b27a2910abc65b163869b7ca3e339f8c`
- **Purpose:** Alert-focused tiny stream.
- **Symbols/config + deps/integration:** Mostly `15 03 03` short records; little/no cert content.
- **Risks/study notes:** Targets alert parser, repeated shutdown/error state transitions.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/693e5f09c45bdf085c3bcf70c4dfd7cc04311f83`
- **Purpose:** RSA cert seed with duplicated post-handshake alert blocks.
- **Symbols/config + deps/integration:** Repeated identical short TLS records after cert path.
- **Risks/study notes:** Good for idempotent alert handling and repeated-close edge cases.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/69b74b91f96a12e0576b57a742764f9129be9e3b`
- **Purpose:** Cert + small-record variant with injected malformed intermediate segment.
- **Symbols/config + deps/integration:** Standard cert start; tail contains short record list.
- **Risks/study notes:** Tests robust continuation after malformed embedded chunks.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6a3f35fb8cc2a6bf99aff1d0b4b17cf3ce5330ed`
- **Purpose:** ECDSA cert seed with extensive repeated tiny-record patterns.
- **Symbols/config + deps/integration:** Valid-looking cert OIDs plus long repeated 1-byte records.
- **Risks/study notes:** Strong for performance/path-explosion and record dispatch correctness.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6ab2c10cb3d85f8cbe95e84eee27da9fb1427ccf`
- **Purpose:** Length/structure mutation seed for extension vectors.
- **Symbols/config + deps/integration:** Dense runs of `#`-like extension chunks and alternating short fields.
- **Risks/study notes:** Useful for vector length mismatch and parser backtracking bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6abcfc39ebfce0e4bf9380193fca7f7ac9fe438d`
- **Purpose:** Cert + tiny-record combo, near `6868d6...`.
- **Symbols/config + deps/integration:** RSA cert with corrupted field tags and short control record tail.
- **Risks/study notes:** Confirms cert parser behavior under subtle tag mutations.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6b5fee997fe146ff2d480ef00d497660e8e2664d`
- **Purpose:** Cleaner ECDSA cert handshake (less noisy than neighboring seeds).
- **Symbols/config + deps/integration:** `Acme Co`, EC key/cert OIDs, completed cert+signature blocks.
- **Risks/study notes:** Good quasi-valid baseline to compare against heavily corrupted EC variants.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6bdde7df0416a17826c9f13999b0e1c09ba537f1`
- **Purpose:** Heavy cert corruption with large filler and mixed metadata.
- **Symbols/config + deps/integration:** Distorted DN/OID text and padded tails; combines cert and opaque record paths.
- **Risks/study notes:** Likely to hit error-reporting and malformed-string handling code.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6c1c19efda3110a0ff7aade83623907bc7323ef5`
- **Purpose:** Long pure tiny-record replay sequence.
- **Symbols/config + deps/integration:** Repeated short TLS records only, no heavy cert payload.
- **Risks/study notes:** Focused stress for record parser loops and state transitions under repeated fragments.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6cf78e3d94b375d4299621d3c6bcdefbc2e305c7`
- **Purpose:** ECDSA cert transcript with malformed extension OID/length region.
- **Symbols/config + deps/integration:** Cert parse path includes broken extension encodings near handshake tail.
- **Risks/study notes:** Good for extension parser hardening and malformed OID decoding.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6d70620e798ee5d6d92b43e16b55f0449300a6bd`
- **Purpose:** Very rich mixed chain seed with realistic Google/GeoTrust cert material plus mutations.
- **Symbols/config + deps/integration:** Multiple cert chains, OCSP/CRL URL text, OIDs, then extra handshake segments.
- **Risks/study notes:** High integration value: exercises deep X.509 parser paths and chain-validation-related parsing logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6e0ff7376b5f441be74254c2e888c1fd9376b7a4`
- **Purpose:** Corrupted cert chain with injected cipher-name text (`3DES-CBC` appears).
- **Symbols/config + deps/integration:** Mutated cert internals + abnormal text in ASN.1-like region.
- **Risks/study notes:** Useful for parser tolerance to semantic nonsense in structured fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6e8eb840b7f6ed90702f248b5d07a5d66984f9c0`
- **Purpose:** Cert transcript followed by long tiny-record repetition.
- **Symbols/config + deps/integration:** RSA cert then many short records; similar to small-record storm family.
- **Risks/study notes:** Good for combined deep-parse then high-iteration post-processing.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6eebdb85c85eeaab9dd9c412d7e6b4e28976e790`
- **Purpose:** Extension-list flood and fragmented field sequence.
- **Symbols/config + deps/integration:** Repeated `#`-length-like blocks and short vectors with little stable cert context.
- **Risks/study notes:** Targets extension vector parsing, count/length trust issues, and memory bounds.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6f08fcc09d030fb92d22d2f7b5c10c0aa1ec7e49`
- **Purpose:** Long synthetic tiny-record matrix.
- **Symbols/config + deps/integration:** High-volume repeated minimal TLS records.
- **Risks/study notes:** Detects parser performance cliffs and repeated-state corruption.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6f1a9af0d4b6c64157cf99003f0382e3ef65469e`
- **Purpose:** ECDSA cert transcript with heavily corrupted cert metadata.
- **Symbols/config + deps/integration:** Broken dates/fields and malformed OID sections amid cert flow.
- **Risks/study notes:** Strong candidate for malformed-time/string parser bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/6f2b76b36d5324f78ce0cd61a7635441bacd0ff1`
- **Purpose:** Short tiny-record sequence (smaller storm variant).
- **Symbols/config + deps/integration:** Limited set of repeated 1-byte records.
- **Risks/study notes:** Useful for quick-path fuzzing iterations and deterministic repros.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7019eb78193b72bcf303bb063b80c9074b4ea375`
- **Purpose:** RSA cert chain with mutated header fields and short termination.
- **Symbols/config + deps/integration:** Cert backbone present; some version/tag corruption in subject/issuer fields.
- **Risks/study notes:** Good for cert-field validation and fail-fast correctness.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/70215731bbd0de189174e6f5d35b52b8bcb87760`
- **Purpose:** Extension-count stress seed with repetitive vector entries.
- **Symbols/config + deps/integration:** Mostly repeated compact chunks; partial cert-like fragments.
- **Risks/study notes:** Tests parser robustness against oversized/duplicated extension lists.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7070d07d9a0c8e3dc7fa906b6e2f6896791975e5`
- **Purpose:** Compact tiny-record storm.
- **Symbols/config + deps/integration:** Repeated minimal TLS record headers with varying 1-byte payloads.
- **Risks/study notes:** Useful minimal reproducer set for record-loop bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/707622567a4170d08c6ea370f55fc7c8a4416b6f`
- **Purpose:** RSA cert + tiny-record tail hybrid.
- **Symbols/config + deps/integration:** Full cert parse then short alert/application fragments.
- **Risks/study notes:** Good for handshake-complete to alert-handling transitions.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7083ed671cae3b52fd530fd149eb9b5c6b8d9454`
- **Purpose:** Minimal TLS1.0 malformed record with short payload.
- **Symbols/config + deps/integration:** Record header + tiny body + stray cert attribute text.
- **Risks/study notes:** Tests strict lower-bound validation in legacy-version parsing.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/708f71677855acd003755e1a2cc941c2d34f5199`
- **Purpose:** Version-mix/record-type corruption micro-seed.
- **Symbols/config + deps/integration:** Unusual `16 03 01` + `16 03 00` style alternation with short alerts.
- **Risks/study notes:** Good for version negotiation parser invariants.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/70cc066771e42e19642414b5cf4c6d126b4b38fa`
- **Purpose:** Cert chain seed interleaved with alert-stream repetition.
- **Symbols/config + deps/integration:** Full RSA cert + long short-record list, including apparent `*`/length anomalies.
- **Risks/study notes:** Targets both cert parser and repetitive alert processing with malformed boundaries.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/71d110c0c486fb23382e8969c3fcfd91e566f592`
- **Purpose:** Ultra-short malformed record fragment.
- **Symbols/config + deps/integration:** Only a few compact TLS frames.
- **Risks/study notes:** Good for baseline crash triage and fast minimization tests.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/724e93c4410ca53462058569d17753a115e4dc99`
- **Purpose:** TLS1.1-style large cert payload with malformed date/text fields and large encrypted-like tail.
- **Symbols/config + deps/integration:** RSA cert OIDs, abnormal validity timestamps, long opaque data following handshake.
- **Risks/study notes:** High-value for X.509 validity/time parsing and large payload handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/73a186242b4539d1c42a4be1fea3e7ba7bf1ae5d`
- **Purpose:** ClientHello downgrade marker variant (close to `6170c5...`).
- **Symbols/config + deps/integration:** `DOWNGRD` marker in random field + compact cipher/extension list.
- **Risks/study notes:** Useful for anti-downgrade checks and malformed ClientHello handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7484a7e41dbe0ea279f242b3c32dea61c144ff79`
- **Purpose:** Very large cert transcript + large encrypted/application tail (`BBBB...` marker appears).
- **Symbols/config + deps/integration:** Standard cert chain scaffolding with large appended opaque blocks.
- **Risks/study notes:** Good for memory/buffer pressure and transition from cert parse to bulk data consume.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/749e9594d408196d118a9654b02ebbdb93b18c9e`
- **Purpose:** Corrupted cert-chain variant with duplicated malformed metadata.
- **Symbols/config + deps/integration:** Similar to `63085/6900` family with altered timestamps and text fields.
- **Risks/study notes:** Useful for differential triage across closely related corruption seeds.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/75756acfd88f697fedcd9c2508dc602a550f585f`
- **Purpose:** Cert + extremely long tiny-record continuation.
- **Symbols/config + deps/integration:** RSA chain followed by extended 1-byte record storm.
- **Risks/study notes:** Excellent for long-run state consistency and resource-leak detection.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7601b37df827ff699239b7bcfbd78503889336b2`
- **Purpose:** Large cert chain duplicated in-stream (same block repeated).
- **Symbols/config + deps/integration:** Full cert + large opaque chunk repeated twice before extra payload.
- **Risks/study notes:** Good for replay/re-parse handling and duplicate message robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7660abfde3a6cf0770cbc6d22acad480b5b8eef9`
- **Purpose:** Very large cert transcript + heavy mixed payload noise.
- **Symbols/config + deps/integration:** Full chain + large encrypted-like records + injected payload blobs.
- **Risks/study notes:** High complexity seed likely to cover broad parser surface and memory-management edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/76a54e7f7c56bd56bb8e3a2c93eaafd33397b61b`
- **Purpose:** Extension vector/count stress with many repeated tiny entries.
- **Symbols/config + deps/integration:** Mostly short `#`/`16` chunks and repeated lists.
- **Risks/study notes:** Targets vector parser bounds, duplicate entry handling, and parser throughput.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/76d7b2f7baeae04d9e1e5c02010ee2176d20323f`
- **Purpose:** ECDSA cert transcript with malformed extension/OID tail.
- **Symbols/config + deps/integration:** Cert parse followed by corrupted extension identifiers.
- **Risks/study notes:** Good at uncovering extension decoder trust assumptions.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/76e60e0122d75b023f06c06383a45dbc5d6e39b8`
- **Purpose:** Very large cert + huge padded tail (includes repeated character runs).
- **Symbols/config + deps/integration:** Full chain parse plus long opaque and repetitive payload sections.
- **Risks/study notes:** Useful for parser robustness under large noisy post-handshake data.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/773c01bb78c9bc845c58bbe928bf4f5916cb92ad`
- **Purpose:** RSA cert transcript with altered field tags/timestamps and short tail.
- **Symbols/config + deps/integration:** `rsa` cert OIDs present but with modified subject/version bytes.
- **Risks/study notes:** Good mutation for schema validation and malformed field recovery.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/775d5fd76d4b819a950f4dd461a2f23622b71d25`
- **Purpose:** Very short malformed hello/cipher block.
- **Symbols/config + deps/integration:** Minimal TLS headers with tiny extension/config bytes.
- **Risks/study notes:** Fast seed for early parse guard paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/77905fcb55de37627b2f14a5cda9597cf8ee4d85`
- **Purpose:** Cert chain + short alert sequence variant.
- **Symbols/config + deps/integration:** Standard RSA cert with terminal short control records.
- **Risks/study notes:** Helps validate proper cleanup on alert-after-cert flows.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/78318559acef5f34950cc55a4f887534eb93967d`
- **Purpose:** Large cert transcript with heavy trailing blob and marker patterns.
- **Symbols/config + deps/integration:** Full chain + long opaque section + embedded repeated payload blocks.
- **Risks/study notes:** Strong stress case for heap usage, record slicing, and crash reproducibility under large inputs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/7845c0346028a9e4fcb7c6fe0daa9c63c3778008`
- **Purpose:** Small malformed packet with unusual version/length fields.
- **Symbols/config + deps/integration:** Looks like clipped handshake with random cert-like text bytes.
- **Risks/study notes:** Useful for malformed-header and partial-payload error paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/787547d313ac63abf408c2579a9f6d3c3b70d349`
- **Purpose:** Very large cert-plus-noise seed, includes repeated alert-like tail values.
- **Symbols/config + deps/integration:** Full chain parse then many short `15 03 03`-style records with repeated payload bytes.
- **Risks/study notes:** Good for repeated alert dispatch and large-input stability.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/78d330c46e50c13cae9560065fa4cc7bcac8dcb3`
- **Purpose:** TLS1.3-style short handshake with key-share-like block and immediate finish.
- **Symbols/config + deps/integration:** Contains `03 03`, extension vector, and short encrypted-like payload.
- **Risks/study notes:** Good for modern-path handshake parser checks with minimal transcript length.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/79641d4a41612fa4485f3d1a8cd6985799107839`
- **Purpose:** Corrupted cert chain variant with modified cryptographic text fields.
- **Symbols/config + deps/integration:** Similar backbone to `6e0ff...`/`77905...` families; cert parse plus short trailer.
- **Risks/study notes:** Useful for cert decoder robustness under semantically invalid but structurally close inputs.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/79f04f8bd441c10c53c017040d6d3ba0f54575fd`
- **Purpose:** Large cert transcript + huge opaque tail with repeated marker patterns (`BBBB...` block appears).
- **Symbols/config + deps/integration:** Full TLS cert flow followed by large noisy data region and terminal short records.
- **Risks/study notes:** High-value end-to-end stress seed for record parser, cert parser, and memory/error recovery across very large malformed inputs.

