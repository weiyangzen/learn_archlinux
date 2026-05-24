# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/52bb5262df3cc3a2b678ce5b2a28f63f3ddd1c2b

Source group: `group-026546-08ad9f125d86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/43775dbb5d6232899c90c58436e6dfbd386e890f`
- **Purpose:** Large stress seed with heavily repeated TLS 1.2 handshake/certificate-like blocks to drive long-path parser behavior.
- **Important symbols/config:** Frequent `16 03 03` records, repeated `ServerHello`/certificate-shaped ASN.1 fragments, many duplicated length fields.
- **Dependencies & integration role:** Exercises `gnutls_client_fuzzer` input handling across record reassembly, handshake dispatch, X.509 decode, and state-machine transitions.
- **Risks & study notes:** High risk for loop/CPU blowups, state desync, and length accounting bugs; good candidate for coverage hot spots and timeout tuning.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/44f569676c313da4bd721a869d7a4a4567ed3645`
- **Purpose:** Fragmentation seed composed of many tiny TLS records.
- **Important symbols/config:** Repeated `16 03 03 00 01`-style frames and short payload variations.
- **Dependencies & integration role:** Targets record parser and incremental handshake buffering logic more than cryptographic validation.
- **Risks & study notes:** Useful for off-by-one and partial-record bugs; monitor for excessive recursion/record-loop behavior.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4520450321539eee9eab48ddc83026d011e9a62b`
- **Purpose:** Minimal synthetic handshake with short extension set.
- **Important symbols/config:** SSLv3/TLS-like header (`16 03 00`), simple random bytes (`"0"` runs), small extension vector.
- **Dependencies & integration role:** Probes version negotiation and minimal ServerHello parsing path.
- **Risks & study notes:** Good for legacy-version edge handling and short-vector bounds checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/45259a677528199643bd0a51e002817039cbd109`
- **Purpose:** Handshake seed with altered cipher/identity text content.
- **Important symbols/config:** Includes literal `ANON-ECDH` in random/handshake area; mixed TLS version bytes (`03 00`, `03 06`).
- **Dependencies & integration role:** Hits cipher-suite and extension parsing under malformed semantic content.
- **Risks & study notes:** Useful for robustness against text-like injections in binary fields and version confusion.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4538f154a662ab6305c73795de9bbca32ff5ae9a`
- **Purpose:** Full certificate-carrying handshake sample (RSA-style cert).
- **Important symbols/config:** ASN.1 certificate blobs, subject CN `rsa`, validity windows, trailing alert bytes.
- **Dependencies & integration role:** Drives handshake + X.509 chain decoding and cert extension parsing.
- **Risks & study notes:** Good baseline for cert-path coverage; watch for DER length handling and alert-after-handshake state transitions.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4546734af2f81c02e7b6417e7da5399d233dc384`
- **Purpose:** ECDSA-certificate handshake mutation.
- **Important symbols/config:** Acme-themed cert fields, EC key OIDs, malformed dates/strings.
- **Dependencies & integration role:** Exercises EC cert decode path and extension parsing with corrupted metadata.
- **Risks & study notes:** Targets ASN.1 strictness, date validation, and EC parameter handling.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/456bfd5ba42da815262381fb149e1769fe9afccd`
- **Purpose:** Corrupted RSA cert handshake with altered key/signature fields.
- **Important symbols/config:** `16 03 03` records, large cert vector, mutated signature material, odd extension bytes.
- **Dependencies & integration role:** Stresses certificate verification preconditions and handshake continuation on malformed certs.
- **Risks & study notes:** Likely to uncover parser acceptance/rejection inconsistencies and memory-safety around DER slices.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/457c3055d7d7c3f544499ee92de586f1cd1950bb`
- **Purpose:** Similar to prior RSA chain seed with different mutation points.
- **Important symbols/config:** Corrupted cert payload, small trailing record (`16 03 03 00 01`), altered random bytes.
- **Dependencies & integration role:** Tests recovery from near-valid chain failure and subsequent record handling.
- **Risks & study notes:** Good for state-machine correctness after cert parse errors.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/45982768f4e6d3555ca5ff1a9fefb62e60a0096c`
- **Purpose:** Short malformed handshake/alert-style sequence.
- **Important symbols/config:** Mixed content-type bytes and abrupt termination with tiny vectors.
- **Dependencies & integration role:** Exercises early reject paths in record header and message-type dispatch.
- **Risks & study notes:** Useful for malformed type/version filtering and short-read safety.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/45b19ade83094ab71c3a06fb512326a44dbda8a7`
- **Purpose:** Large synthetic cert payload dominated by `0` characters.
- **Important symbols/config:** Fake ASN.1-like structure, repeated `000...` fields, oversized body.
- **Dependencies & integration role:** Stress-tests DER parsing resilience to non-DER but length-plausible blobs.
- **Risks & study notes:** High value for parser hardening against pseudo-structured junk and allocation pressure.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/45c31558e62cd8b47b8ba140fafe89e23c739608`
- **Purpose:** Long realistic-ish TLS 1.2 handshake plus key-exchange-like follow-on.
- **Important symbols/config:** Large RSA cert, extension-rich handshake, additional record blocks.
- **Dependencies & integration role:** Covers deep handshake state + certificate + key-share/finished parsing.
- **Risks & study notes:** Good regression seed for multi-record sequencing and extension-length correctness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/468cf966faaf7408e1a576b867f4a9b1bedf6d91`
- **Purpose:** Highly corrupted long handshake with many zeroed regions and garbage padding.
- **Important symbols/config:** Broken cert fields, invalid timestamps/OIDs, long runs of nulls and repeated chars.
- **Dependencies & integration role:** Probes robustness of cert parser and extension scanners under severe corruption.
- **Risks & study notes:** Watch for pathological loops and integer wrap in DER length walking.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/47142a542e92bd0b9f7843df2a2fd1706111483a`
- **Purpose:** Massive repetition of tiny records to stress state-machine iteration.
- **Important symbols/config:** Repeating `]d` payload and `16 03 03 00 02`/small-length patterns.
- **Dependencies & integration role:** Focused on record consumption loop and buffering boundaries.
- **Risks & study notes:** Prime candidate for denial-of-service style CPU/path explosion.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/476d331b2164899718b97900c03c0fc330ad03cb`
- **Purpose:** Minimal malformed header seed.
- **Important symbols/config:** Odd version/content-type combos (`16 03 27`, truncated follow-up bytes).
- **Dependencies & integration role:** Early parser validation branch coverage.
- **Risks & study notes:** Good for strict header sanity checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/477088c2db053b4297715e104b5352d97521d89e`
- **Purpose:** Certificate-heavy handshake with substantial encrypted/finished-like continuation.
- **Important symbols/config:** Internet Widgits cert, long appended records beyond cert chain.
- **Dependencies & integration role:** Exercises handshake progression after cert parsing into later message handlers.
- **Risks & study notes:** Useful for state transition correctness when cert data is malformed but structurally complete.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4868ece29ab876ad05493debe94249d6e2635e88`
- **Purpose:** Composite corpus item combining cert chain and record-storm fragments.
- **Important symbols/config:** Starts with RSA cert handshake then injects many tiny repeated records.
- **Dependencies & integration role:** Cross-phase stress: deep parse then fragmentation handling.
- **Risks & study notes:** Good for discovering cleanup bugs between major parser phases.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/48e1f1654fa2433c3c06c3da69df5b77a7e670de`
- **Purpose:** TLS 1.0-style handshake featuring downgrade marker.
- **Important symbols/config:** Contains `DOWNGRD` sentinel in random field, version `16 03 01`.
- **Dependencies & integration role:** Targets downgrade-detection and legacy-version handling.
- **Risks & study notes:** Important for logic correctness around TLS_FALLBACK_SCSV / downgrade checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/49020ec86ea84b8653b65a2218639db03a18cf33`
- **Purpose:** Large corrupted certificate handshake with extensive malformed metadata.
- **Important symbols/config:** Broken subject strings, OID/value corruption, trailing zero blocks.
- **Dependencies & integration role:** Deep ASN.1 parser stress with mixed realistic/garbage fields.
- **Risks & study notes:** Good for malformed-certificate reject paths and bounds checks in extension decoding.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/497051016280d9adde7b4522522727316f306cae`
- **Purpose:** ECDSA cert handshake merged with repeated short-record corpus fragments.
- **Important symbols/config:** EC cert OIDs and many repeated tiny records appended.
- **Dependencies & integration role:** Validates interplay between cert parsing and subsequent fragmented input handling.
- **Risks & study notes:** Useful for parser re-entry behavior after partial failures.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/499e5fca9c0ceeca8ad1b4107a5d738388ff79a7`
- **Purpose:** Corrupted RSA cert sample with secondary malformed handshake trailer.
- **Important symbols/config:** `OOO`/junk tail, extra short record sequence after cert block.
- **Dependencies & integration role:** Exercises post-error control flow in handshake parser.
- **Risks & study notes:** Good for checking no use-after-failure on chained records.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4a55cd8a04cc22930164683192f760cad82bc0e9`
- **Purpose:** EC certificate handshake with zero-heavy public-key section.
- **Important symbols/config:** Acme cert fields, large zero runs inside key material.
- **Dependencies & integration role:** Targets EC key decoding and acceptance criteria for invalid points/keys.
- **Risks & study notes:** Useful for invalid EC point handling and defensive checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4ac0f196483b36b797ed08b27203d4fe7aef1f4b`
- **Purpose:** Another heavily corrupted long cert handshake.
- **Important symbols/config:** Broken issuer/subject bytes, invalid dates, large tail noise.
- **Dependencies & integration role:** Similar coverage to 49020/4d838 variants with different corruption loci.
- **Risks & study notes:** Valuable for differential behavior across near-duplicate malformed chains.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4b9668ddc9ad75d16d2cfd7fa065f13fb1305c94`
- **Purpose:** Mutated RSA certificate path with tampered signature and validity data.
- **Important symbols/config:** Altered OIDs/fields (`W` vs `U` in DN parts), short trailing record.
- **Dependencies & integration role:** Tests tolerance to subtle ASN.1 field corruption.
- **Risks & study notes:** Good for semantic-vs-syntactic validation boundaries.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4bb289b070e39c3efcf2a94be6edeca216cbd41b`
- **Purpose:** Cert-handshake seed with random padding tail.
- **Important symbols/config:** Widgits cert template plus non-certificate bytes appended.
- **Dependencies & integration role:** Exercises parser stop conditions at cert list boundaries.
- **Risks & study notes:** Detects over-read risks when extra trailing bytes follow DER blocks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4be09a6aef29668f9558cca48cfdab5cbf6640bc`
- **Purpose:** Repetitive tiny-record corpus item.
- **Important symbols/config:** Dense repetition of `16 03 03 00 01` and nearby small lengths.
- **Dependencies & integration role:** Concentrated coverage for record-loop and buffer append logic.
- **Risks & study notes:** Potential performance hotspot; useful for timeout and iteration guards.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4c2369673f89a69bd79ebef71b5775f9fb317e81`
- **Purpose:** Minimal SSLv3-format handshake stub.
- **Important symbols/config:** `16 03 00` headers, short fixed body with zeros.
- **Dependencies & integration role:** Tests legacy record acceptance/rejection and short-length behavior.
- **Risks & study notes:** Good smoke seed for parser strictness around SSLv3 remnants.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4cd3aeb73c3c120fa1e24f16c00bb752eff9eca8`
- **Purpose:** Very large mutated handshake + cert + random blob payload.
- **Important symbols/config:** RUN?/mixed text artifacts, huge binary tail sections, multiple record types.
- **Dependencies & integration role:** End-to-end stress across handshake, X.509, and arbitrary record consumers.
- **Risks & study notes:** High bug yield candidate for OOM/timeouts and parser-state corruption.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4d838d99ddda44217bbcc497987a2b9a4d2eef6c`
- **Purpose:** Variant of large corrupted cert handshake corpus.
- **Important symbols/config:** Similar structure to 49020/4ac0 with modified byte positions.
- **Dependencies & integration role:** Increases mutation diversity for same deep parsing path.
- **Risks & study notes:** Useful for confirming fixes aren’t overfit to a single malformed sample.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4dafd0c57c8243a0faafc6da88e2d2be06bf3076`
- **Purpose:** Complex modern-style sequence with multiple encrypted/handshake-like records.
- **Important symbols/config:** Includes `DOWNGRD`, many long ciphertext-looking records, varying lengths.
- **Dependencies & integration role:** Exercises record decryption path entry checks and TLS 1.3-style flow assumptions.
- **Risks & study notes:** Strong for state confusion, large-buffer handling, and error propagation robustness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4e0b8af73ed40ddf678e51f0c00940d8f62aedba`
- **Purpose:** Corrupted RSA cert with altered validity and structural bytes.
- **Important symbols/config:** Broken notAfter date (`5218...`), modified modulus area.
- **Dependencies & integration role:** Tests cert parser resilience to temporal/ASN.1 corruption.
- **Risks & study notes:** Useful for date parser hardening and cert sanity validation.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4ec06511c58171ce7cd09bac6599cfcd1ca1119b`
- **Purpose:** RSA cert seed followed by tiny-frame storm.
- **Important symbols/config:** Cert template plus long sequence of 1-byte record fragments.
- **Dependencies & integration role:** Combines deep cert decode and fragmented post-processing.
- **Risks & study notes:** Good for ensuring parser reset/cleanup before processing subsequent records.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4eec0f5723e77b3ea80eab32c30f20da2efac29f`
- **Purpose:** Heavily mutated cert chain with subject/issuer corruption and padding.
- **Important symbols/config:** Altered DN fields (`rse` etc.), signature area corruption.
- **Dependencies & integration role:** Stresses X.509 field parser tolerance and reject paths.
- **Risks & study notes:** Good for schema/constraint checking under nearly valid DER.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4f46ee4654b4e64c7e7069fec4986396f8fd606d`
- **Purpose:** Long realistic handshake flow with cert and key-exchange-like continuation.
- **Important symbols/config:** Large cert then additional records including key share / random payload.
- **Dependencies & integration role:** Covers multi-message handshake transitions after certificate validation attempt.
- **Risks & study notes:** Useful for state-machine and extension parser correctness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4fbeb45971e0563d9cf31313e7e8100b36597406`
- **Purpose:** Truncated TLS 1.0/1.2 mixed sample.
- **Important symbols/config:** Starts `16 03 01`, includes downgrade-like/random fields, abrupt cutoff.
- **Dependencies & integration role:** Targets truncated-message error handling.
- **Risks & study notes:** Good for EOF safety and partial-structure cleanup.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/50910b45374b99822713ffbec109a82ebc49c225`
- **Purpose:** EC certificate handshake with unusual validity dates.
- **Important symbols/config:** `Acme Co`, ECDSA OIDs, nonstandard date ranges.
- **Dependencies & integration role:** Exercises EC cert parse and policy checks.
- **Risks & study notes:** Candidate for date-boundary and cert-acceptance logic tests.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/50cd3d015f6b7f7b5e1d82d456925bec6c23c9b3`
- **Purpose:** RSA cert seed with injected plaintext token and duplicated certificate header fragments.
- **Important symbols/config:** Literal `NONE`, repeated `0x30 0x82...` patterns.
- **Dependencies & integration role:** Tests parser behavior with textual/junk interleaving in cert payloads.
- **Risks & study notes:** Good for detecting unexpected fallback parsing or content-type confusion.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/519115910ffff8c03e4bc990b53501c722d8e59b`
- **Purpose:** EC cert handshake with heavily zeroed public key and extension corruption.
- **Important symbols/config:** Many zero runs in key material and malformed extension OIDs.
- **Dependencies & integration role:** Targets strict EC key decoding plus extension parser robustness.
- **Risks & study notes:** Important for invalid-key rejection and null-data handling.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/51bf90d9e31ff39fca34a5e508b0ad6f35a6f339`
- **Purpose:** ECDSA certificate chain with large post-cert data block.
- **Important symbols/config:** Curve/signature OIDs, long appended handshake-like bytes.
- **Dependencies & integration role:** Exercises EC cert path and deeper handshake progression under malformed content.
- **Risks & study notes:** Good for parser depth/stability and malformed-extension robustness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5267bc50b4b40a2b6534413b75d24837a619add6`
- **Purpose:** Multi-corpus mashup: malformed certs + repeated records + foreign CA fragments.
- **Important symbols/config:** Widgits cert plus `GeoTrust`/`Google` text fragments and repeated short TLS records.
- **Dependencies & integration role:** Broad integration seed touching cert parser, string handling, and record loop logic.
- **Risks & study notes:** High-complexity seed for uncovering parser confusion and path explosion.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5273934a048d36b5658eeb378f1998bb187f74c7`
- **Purpose:** Corrupted RSA handshake with mid-stream fragment injection.
- **Important symbols/config:** Cert stream interrupted by unrelated handshake bytes and version transitions.
- **Dependencies & integration role:** Tests desynchronization recovery and nested parse failure handling.
- **Risks & study notes:** Useful for guarding against stale pointers/state after parse abort.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/52a4a908684553c648cecb1bc85476f72aec44e9`
- **Purpose:** Very short malformed handshake seed.
- **Important symbols/config:** Tiny `ServerHello`-like header and minimal extension data.
- **Dependencies & integration role:** Early error-path coverage for length checks.
- **Risks & study notes:** Good for boundary checks on minimal frames.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/52bb5262df3cc3a2b678ce5b2a28f63f3ddd1c2b`
- **Purpose:** RSA cert corpus with appended malformed second record.
- **Important symbols/config:** Valid-looking cert block then abrupt injected bytes.
- **Dependencies & integration role:** Validates parser cleanup between main cert and subsequent malformed inputs.
- **Risks & study notes:** Good for post-failure continuation safety.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/52e62e29fd72adf95dc69fe5ff19903baaf29330`
- **Purpose:** EC cert + very large repeated tiny-record continuation.
- **Important symbols/config:** ECDSA cert prelude followed by repetitive `16 03 03 00 01/00 07` patterns.
- **Dependencies & integration role:** Combines deep cert parsing and extreme fragmentation processing.
- **Risks & study notes:** High value for performance hardening and loop bounds.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/531ed85fd059e1edc4ec49b5283b85e4f8cefc7d`
- **Purpose:** EC cert handshake variant with trailing tiny record set.
- **Important symbols/config:** Similar to 5a72/4a55 family, small trailer with `i\``/short lengths.
- **Dependencies & integration role:** Tests handoff from cert parse to later short records.
- **Risks & study notes:** Useful for state continuity and truncated-trailer handling.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/533bc741889fcab1e238e59fa3b27392e6a8df0d`
- **Purpose:** Large corruption-heavy handshake and certificate payload.
- **Important symbols/config:** Invalid DN fields, long padding blocks, duplicated cert-like regions.
- **Dependencies & integration role:** Deep stress of ASN.1 decoder and handshake state code under noisy data.
- **Risks & study notes:** Candidate for memory pressure and parser divergence.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5354fca58329a03f0ccba7e3e0acb82d92535a72`
- **Purpose:** TLS 1.1 (`03 02`) sample with EdDSA/modern-key style cert content.
- **Important symbols/config:** Signature algorithm fields differ from RSA/ECDSA norm; includes extra finished-like block.
- **Dependencies & integration role:** Exercises alternate algorithm decode paths and TLS-version cross checks.
- **Risks & study notes:** Valuable for algorithm negotiation and signature parser robustness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/53ad80d7b46a8036be194cdb78ef8036a0ce0b50`
- **Purpose:** Tiny invalid-version handshake stub.
- **Important symbols/config:** `16 03 56` style impossible version byte and minimal payload.
- **Dependencies & integration role:** Hits strict version validation and fail-fast logic.
- **Risks & study notes:** Good sanity-case seed for rejecting nonsense versions.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/53dfd80476e29d5974e3ab8b42a85a3b87868c0f`
- **Purpose:** High-repetition small-record sequence.
- **Important symbols/config:** Patterns cycling through tiny lengths and repeated one-byte records.
- **Dependencies & integration role:** Targets record iterator and accumulator behavior.
- **Risks & study notes:** Monitor for CPU-heavy loops and buffer-growth anomalies.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/54e62966452d510ca14eaee7ee21beef04538632`
- **Purpose:** Mixed corpus with cert chain, short-record storms, and external cert fragments.
- **Important symbols/config:** Includes Widgits cert patterns and long repetitive frame tails.
- **Dependencies & integration role:** Broad integration stress over parser transitions and cert decoding.
- **Risks & study notes:** Useful for uncovering interaction bugs between unrelated malformed segments.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/551b3d3bb5272059e7b9fab37b9e9cf4b44a2d5e`
- **Purpose:** EC cert seed with field corruption in algorithm identifiers.
- **Important symbols/config:** ECDSA OIDs present but with altered bytes and date ranges.
- **Dependencies & integration role:** Exercises tolerant vs strict OID handling in cert parser.
- **Risks & study notes:** Good for rejecting subtly malformed algorithm metadata.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/557159b1afb78038e4bf25a2f6e5f90693ccc0f4`
- **Purpose:** Long malformed cert handshake variant with large trailing binary region.
- **Important symbols/config:** Corrupt subject fields and extensive high-entropy tail.
- **Dependencies & integration role:** Tests deep parser resilience and post-parse record handling.
- **Risks & study notes:** High chance of edge-case failures in bounds checking.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/558f848b541659a33f656e4f4e19da32be04dd3c`
- **Purpose:** Corrupted RSA cert with malformed DN and extension/signature regions.
- **Important symbols/config:** Altered `U`/`W` fields and signature truncation patterns.
- **Dependencies & integration role:** Drives X.509 DN parsing and signature blob validation paths.
- **Risks & study notes:** Useful for semantic validation robustness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/55ed6daa2fdcc99bf32a3259d7b390aa0fbee07d`
- **Purpose:** Large handshake with certificate + long repetitive extension-like trailers.
- **Important symbols/config:** Standard Widgits cert prelude then repeated `= 04 01...` style chunks.
- **Dependencies & integration role:** Stresses extension parser with repetitive malformed vectors.
- **Risks & study notes:** Good for detecting repetitive-parser DoS patterns.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/568e49aceec407cc95710700f6a5891d48e1ca53`
- **Purpose:** Synthetic all-zero ECDSA-like certificate structure.
- **Important symbols/config:** Fields dominated by ASCII `0`, mostly placeholder cert body.
- **Dependencies & integration role:** Tests parser behavior on structured-but-empty certificate content.
- **Risks & study notes:** Good for checking mandatory-field enforcement.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/569a8dc30bc910cfddefc85abb7dab06d84f1b87`
- **Purpose:** RSA cert mutation with subtle value flips and short record follow-up.
- **Important symbols/config:** Similar chain template; mixed valid/invalid cert extension values.
- **Dependencies & integration role:** Coverage for near-valid certificate rejection logic.
- **Risks & study notes:** Useful to catch logic bugs where malformed certs are incorrectly accepted.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/56facd99e146eb73a01481c2c4cec096d916adbd`
- **Purpose:** Extension-vector stress seed with repeated extension IDs and lengths.
- **Important symbols/config:** Many repeated `#`, ``, `` extension-like entries; minimal handshake skeleton.
- **Dependencies & integration role:** Targets extension list iteration and dedup/length validation.
- **Risks & study notes:** Good for extension parser overflow/underflow and duplicate-handling bugs.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5774df57908a8efc5c511725ad6c94a26c0ec58d`
- **Purpose:** Short repetitive record corpus for fragmentation behavior.
- **Important symbols/config:** Cyclic tiny TLS records with a small set of length values.
- **Dependencies & integration role:** Exercises low-level record read loop.
- **Risks & study notes:** Useful for performance and off-by-one testing.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/57ba124fd4be478cda5ea9cb609e38137912d2ed`
- **Purpose:** Non-TLS junk sample.
- **Important symbols/config:** Plain text-like bytes (`00AA`) without valid TLS framing.
- **Dependencies & integration role:** Ensures fuzzer target quickly rejects non-protocol inputs.
- **Risks & study notes:** Important for early-exit correctness and avoiding misparse of arbitrary data.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5870bf9c26f7387fff85edecc9059e2a9a20d7de`
- **Purpose:** EC cert seed with appended repeated short-record sequence.
- **Important symbols/config:** Acme EC cert fields; long duplicated micro-record patterns.
- **Dependencies & integration role:** Cross-tests cert parser and fragmentation loop.
- **Risks & study notes:** Useful for combined deep+wide fuzz coverage.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/589a7ce1e120d9bdb4d021a386a34f61e6aac38c`
- **Purpose:** Extension-list mutation with repetitive `#`/`0x05` vectors.
- **Important symbols/config:** Large run of similarly shaped extension entries with varying lengths.
- **Dependencies & integration role:** Targets extension count/length bookkeeping.
- **Risks & study notes:** Good for integer accounting bugs and parser complexity spikes.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/595b97c2190e98814175ae4f6034e712566391fc`
- **Purpose:** Very large mixed malformed handshake/cert corpus with repeated filler patterns.
- **Important symbols/config:** Extensive garbage padding, repeated characters (`B` runs), embedded cert fragments.
- **Dependencies & integration role:** Broad stress input for parser robustness and memory management.
- **Risks & study notes:** High-value for OOM/timeout paths and robust abort behavior.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/59bf6b22aede2a1c77a199db6b490c036bf26c19`
- **Purpose:** Large random-tail variant of corrupted RSA cert handshake.
- **Important symbols/config:** Similar header/cert template as 4cd3 with substantial random appended blocks.
- **Dependencies & integration role:** Deep cert parsing followed by opaque-data consumption paths.
- **Risks & study notes:** Useful for testing parser resilience when malformed content appears valid for long spans.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5a5737490e4ed95848e374d11819a436b4b2735a`
- **Purpose:** Corrupted long cert handshake with oversized random/padded trailer.
- **Important symbols/config:** Invalid dates/fields, long record chunks, repeated binary noise.
- **Dependencies & integration role:** Exercises error handling after partially successful parsing.
- **Risks & study notes:** Good for consistency of failure paths across deep parser states.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5a72f3bea1362201a54a0a9d272094f66757cd49`
- **Purpose:** EC cert handshake followed by repeated alert/application records.
- **Important symbols/config:** Includes many `15 03 03 00 03` style small records.
- **Dependencies & integration role:** Tests transition from handshake to alert-processing under malformed context.
- **Risks & study notes:** Useful for alert parser robustness and state teardown checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5aa7629bee20ac339dc33e5ba1f0475796d18345`
- **Purpose:** Compact repetitive TLS micro-record seed.
- **Important symbols/config:** Short record pattern with small length variety.
- **Dependencies & integration role:** Targets basic record parser and fragmentation branch coverage.
- **Risks & study notes:** Good quick seed for deterministic reproductions.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5ab4e98db7751437132bbda976fde3c5841200d3`
- **Purpose:** Larger repetitive short-record corpus.
- **Important symbols/config:** Extensive cycles across tiny payload sizes and repeated handshake byte values.
- **Dependencies & integration role:** Stresses repeated parse loops and internal buffering.
- **Risks & study notes:** Monitor for loop-count limits and CPU amplification.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5ad8dc0ab851015a2600fc62d79d3b66fe8f66a8`
- **Purpose:** Minimal alert-like TLS record (`close_notify`-style shape).
- **Important symbols/config:** `15 03 01 00 01 02` pattern.
- **Dependencies & integration role:** Covers alert decoder fast path.
- **Risks & study notes:** Useful baseline for alert handling correctness in early states.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5afa37e4cbd67137a8024f17b3ef4b024c5759ca`
- **Purpose:** Extremely large mixed seed with cert data plus repeated handshake storm.
- **Important symbols/config:** Starts with cert template then injects long repeated `16 03 03` sequences and large copied blocks.
- **Dependencies & integration role:** End-to-end stress of record parser, handshake state machine, X.509 decoder, and recovery logic.
- **Risks & study notes:** High-priority seed for performance hardening and memory safety.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5bd8c54a7e5005c3651a5a8eaa4bcf57a8ebb225`
- **Purpose:** Tiny malformed record with mostly zeros.
- **Important symbols/config:** Minimal header/body mismatch and short length values.
- **Dependencies & integration role:** Tests strict framing checks.
- **Risks & study notes:** Good for catching parser assumptions about non-empty fields.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5c213fa268b79209cc00f64e0e0aa38275c62e21`
- **Purpose:** SSLv3-style minimal handshake with `0`-filled payload.
- **Important symbols/config:** `16 03 00` framing and tiny extension-like tail.
- **Dependencies & integration role:** Legacy-version parser branch coverage.
- **Risks & study notes:** Useful for version-gated parsing and deprecated-path safety.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5c413f9a7f95910ccb494a3802218e307c71a63e`
- **Purpose:** Realistic long cert chain with later key-exchange/finished-style records.
- **Important symbols/config:** Standard Widgits cert block, long continuation records, modified OID fragments.
- **Dependencies & integration role:** Deep handshake progression across multiple message types.
- **Risks & study notes:** Good integration seed for state-machine and extension parsing correctness.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5c5f66a6105ab906eb453c46141f1bf0eed50a50`
- **Purpose:** Malformed cert with unusual directory-like/text insertions.
- **Important symbols/config:** DN field corruption (`rwa`/directory markers), broken timestamps.
- **Dependencies & integration role:** Exercises tolerant parsing of malformed cert metadata.
- **Risks & study notes:** Useful for rejecting nonconformant DN encodings and avoiding parser confusion.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5c7992ecf560bf124d95d360b3c3a012fd94ceba`
- **Purpose:** RSA cert seed with appended malformed short record block.
- **Important symbols/config:** Standard chain prelude followed by extra `16 03 03` short record noise.
- **Dependencies & integration role:** Tests parser behavior across cert completion into malformed next message.
- **Risks & study notes:** Good for cleanup and next-record boundary safety.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5c7f18db63c4c801e3a007c8365f7d448a0ae4f1`
- **Purpose:** Repeated tiny-record fuzz seed (shorter variant).
- **Important symbols/config:** Patterned `Q///` payload cycles with one-byte records.
- **Dependencies & integration role:** Targets record loop and fragmented message assembly.
- **Risks & study notes:** Useful for deterministic reproduction of micro-fragment bugs.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5cc8c7122b16bebf76388449fad83ecfcdc5a6d2`
- **Purpose:** Large cert + noisy trailer similar to 5a573/5ddb families.
- **Important symbols/config:** Corrupt cert fields and long binary tail.
- **Dependencies & integration role:** Stress-tests long-path error handling in handshake/cert parsing.
- **Risks & study notes:** Strong candidate for boundary and resource-usage regressions.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5cda9a1a271fc926c1efea78a3a19827c06786f0`
- **Purpose:** EC cert handshake with skewed validity values and field corruption.
- **Important symbols/config:** Mutated date strings and altered cert OID/value bytes.
- **Dependencies & integration role:** Exercises strict cert field validation in EC path.
- **Risks & study notes:** Useful for date parser and cert-policy validation tests.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5d142c5c53c8807f157306f09caaa2787786283f`
- **Purpose:** Malformed cert with zero/random-filled public key area.
- **Important symbols/config:** RSA-like cert skeleton but synthetic key bytes and noisy trailer.
- **Dependencies & integration role:** Targets key material parsing and signature/extension validation.
- **Risks & study notes:** Good for resilience against structurally valid but semantically invalid key blobs.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5d51673fcd018c52ba721df9519d9007eb506bfb`
- **Purpose:** Repetitive short-record corpus with accidental text/OID insertion.
- **Important symbols/config:** Tiny record loops plus embedded `1.2...` fragment midstream.
- **Dependencies & integration role:** Exercises parser robustness to mixed binary/text artifacts.
- **Risks & study notes:** Useful for ensuring parser does not drift into wrong decode context.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5dd27ea8b597bf4c963013fa5e820cb0baac4167`
- **Purpose:** Short malformed ServerHello-like record.
- **Important symbols/config:** Compact header and tiny extension vector with suspicious bytes.
- **Dependencies & integration role:** Early handshake parse validation coverage.
- **Risks & study notes:** Good for quick fail-path and bounds-check tests.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5ddb587edbdf1b1bb5fd54eed60ea3d7f910a3b3`
- **Purpose:** Very large malformed cert flow with heavy garbage padding.
- **Important symbols/config:** Broken fields and long trailing random/structured junk.
- **Dependencies & integration role:** Deep parser stress across cert + record continuation.
- **Risks & study notes:** Good for memory/CPU hardening and malformed-state rollback checks.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5e01781e6a39e51c34319256be1907baaacc4a09`
- **Purpose:** RSA cert mutation with subtle signature/field anomalies.
- **Important symbols/config:** Standard cert template with modified bytes in signature/extension zones.
- **Dependencies & integration role:** Tests near-valid certificate rejection and state continuation.
- **Risks & study notes:** Useful for detecting overly permissive cert parsing.

## `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/5e702858f464f2290b81bcd73924c95c21f1ba38`
- **Purpose:** Minimal SSLv3-like handshake record with placeholder data.
- **Important symbols/config:** `16 03 00` header, mostly ASCII `0` bytes, tiny follow-up.
- **Dependencies & integration role:** Exercises legacy parser branch and minimal-length handling.
- **Risks & study notes:** Good base seed for deprecated protocol path robustness.

