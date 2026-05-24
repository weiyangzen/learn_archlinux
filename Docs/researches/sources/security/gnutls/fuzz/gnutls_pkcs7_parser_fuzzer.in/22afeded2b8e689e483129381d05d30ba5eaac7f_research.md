# Research: sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/22afeded2b8e689e483129381d05d30ba5eaac7f

Source group: `group-026566-1204a8ff11c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/00cc5297825dbc3b283426a114f327c1bf13a8f9`
- **Purpose:** Tiny malformed CMS/PKCS#7 `signedData`-like seed with duplicated fragment.
- **Important symbols/config:** Starts with DER `SEQUENCE`; contains `1.2.840.113549.1.7.2`-style envelope bytes and repeated zero-heavy tail.
- **Dependencies:** ASN.1 DER decoder, PKCS#7 content-type dispatch.
- **Integration role:** Early-parse structure sanity seed.
- **Risks:** Length/offset handling on short duplicated payload.
- **Study notes:** Good baseline for parser behavior on near-empty signedData.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/01d9b2d133d59e14f8608938064e0727805d2949`
- **Purpose:** Truncated minimal PKCS#7 envelope.
- **Important symbols/config:** Very short DER object with content-type bytes but incomplete body.
- **Dependencies:** DER length parser.
- **Integration role:** Truncation robustness seed.
- **Risks:** Under-read / premature EOF logic bugs.
- **Study notes:** Useful for fast rejection-path coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/030e4f658ec4ed7393ec3f41f27ab4d644948e13`
- **Purpose:** Deeply repeated nested CMS-like blocks.
- **Important symbols/config:** Repetition of algorithm/OID-looking chunks and multiple near-identical sub-sequences.
- **Dependencies:** Recursive ASN.1 decoding, algorithm identifier parsing.
- **Integration role:** Recursion and loop-heavy parse path exercise.
- **Risks:** Stack depth, quadratic behavior, repeated-node memory pressure.
- **Study notes:** Compare with other “repeated block” seeds for dedup/minimization opportunities.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/0625a72e9140b5985510bb3499fb407637f82cf1`
- **Purpose:** Table-like, highly repetitive zero/byte-pattern corpus entry.
- **Important symbols/config:** Dense repeating small integer-like fields in DER container.
- **Dependencies:** ASN.1 integer/set parsing and bounds checks.
- **Integration role:** Stress on repeated field iteration.
- **Risks:** Loop counter overflow, large iteration costs.
- **Study notes:** Good for profiling parser hot loops.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/096bc72dea98b3aa51c607cb90ab64ded4decca8`
- **Purpose:** Complex mutated CMS with many algorithm sections.
- **Important symbols/config:** Alternation of RSA/GOST-like algorithm OIDs and malformed parameter blobs.
- **Dependencies:** PKCS#7 parser + AlgorithmIdentifier handling.
- **Integration role:** Mixed-algorithm dispatch robustness.
- **Risks:** OID-to-handler confusion, invalid parameter decode paths.
- **Study notes:** High-value for cross-branch coverage in signer-info parsing.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/09d844fe63ca873c7348138833e04f1f160651aa`
- **Purpose:** Semi-valid GOST signedData-style sample with subject fields.
- **Important symbols/config:** Human-readable `GostR3410-2012...` DN/email data and GOST OIDs.
- **Dependencies:** CMS + X.509 name/cert parser + GOST algorithm parser.
- **Integration role:** Realistic GOST path seed.
- **Risks:** Algorithm-specific parameter decoding bugs.
- **Study notes:** Anchor sample for “valid-ish GOST” behavior comparisons.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/09f357044a8ad65a369a245e703066d17c275b60`
- **Purpose:** Small `data`/`signedData`-adjacent GOST sample.
- **Important symbols/config:** `Test message`-style payload structure with GOST algorithm IDs.
- **Dependencies:** CMS content parser, octet string extraction.
- **Integration role:** Lightweight content extraction path.
- **Risks:** Incorrect data-length handling.
- **Study notes:** Useful for deterministic smoke tests.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/0c8a502444f6d1c190d5db45cc59f0e9638a5362`
- **Purpose:** Very large repeated/mutated CMS chain.
- **Important symbols/config:** Many repeated signer/algorithm blocks with occasional corruptions (`0x13` inserts, odd OIDs).
- **Dependencies:** Full PKCS#7 parser stack with deep nested sets/sequences.
- **Integration role:** Maximal stress seed.
- **Risks:** CPU/memory blowup, parser desynchronization.
- **Study notes:** Candidate for timeout-focused fuzz campaigns.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/12ff7b1de1db683139dd6acd7351cbf78a4a2071`
- **Purpose:** Extremely long repetition of same signed attribute block.
- **Important symbols/config:** Repeated AlgorithmIdentifier + tiny payload pattern.
- **Dependencies:** Repeated DER node processing.
- **Integration role:** Throughput/complexity stress.
- **Risks:** O(n²) behavior in attribute accumulation.
- **Study notes:** Great for parser complexity regression checks.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/142110fa52daf4019da49fe1a5c6174cc2f5a613`
- **Purpose:** Minimal malformed ASN.1 with tiny set/sequence nesting.
- **Important symbols/config:** Short top-level sequence; odd single-byte OID-like node.
- **Dependencies:** Primitive DER tag/length decode.
- **Integration role:** Base negative test.
- **Risks:** Tag-class mishandling.
- **Study notes:** Keep for fast parser guard validation.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/16eab262550ea4a553c31cf8b705dd82fbb420dd`
- **Purpose:** Large GOST 2012 key exchange / signed structure sample.
- **Important symbols/config:** `GostR3410-2012 512 bits exchange`, visible cert subject, encrypted-like blobs.
- **Dependencies:** CMS, X.509, GOST key/param parsers.
- **Integration role:** High-fidelity GOST integration path.
- **Risks:** Complex parameter parsing and big-integer edge handling.
- **Study notes:** Valuable for non-RSA algorithm coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/1757d44283041ae0830a78959dce13be127624df`
- **Purpose:** Repetitive integer/symbol mutation corpus.
- **Important symbols/config:** Dense `* ) 0 ] m` byte pattern in structured container.
- **Dependencies:** DER integer/set iteration logic.
- **Integration role:** Field-count and ordering stress.
- **Risks:** Infinite-like loops if malformed counters are trusted.
- **Study notes:** Pair with `6afe...`/`a645...` family.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/18903b94cab314fd8c502529b58fa0502fdea087`
- **Purpose:** Similar repetitive table seed with slight field-order corruption.
- **Important symbols/config:** Repeating mini-tuples; occasional tag substitutions.
- **Dependencies:** DER parser resilience to near-valid repetition.
- **Integration role:** Mutation neighborhood of `0625...`.
- **Risks:** Incorrect branch assumptions on expected tag sequences.
- **Study notes:** Good differential seed for parser strictness.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/198337d10286b07fc87e469ef43ed1a47a144351`
- **Purpose:** Huge GOST-heavy sample with large opaque payload tail.
- **Important symbols/config:** `GostR3410-2012 256 bits exchange`; very long random-like blob.
- **Dependencies:** CMS parser + cert parsing + large OCTET/BIT STRING handling.
- **Integration role:** Large-input and GOST combined stress.
- **Risks:** Memory allocation spikes, slow-path cryptographic metadata parsing.
- **Study notes:** High-value for max_len fuzz settings.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/1c9af21e2b948c52fa18108d9f75f4b38dd1788d`
- **Purpose:** GOST structure with mixed malformed and valid-looking subtrees.
- **Important symbols/config:** GOST OIDs, sample DN, embedded signature-like bytes.
- **Dependencies:** GOST AlgorithmIdentifier, Name parsing.
- **Integration role:** Error-recovery around partially valid cert/signer info.
- **Risks:** Parser state inconsistency after mid-structure failure.
- **Study notes:** Useful for robust “continue vs abort” semantics review.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/22afeded2b8e689e483129381d05d30ba5eaac7f`
- **Purpose:** Large repeated CMS mutation with altered null/zero slots.
- **Important symbols/config:** Multi-block repeated signer entries; malformed zeros in key places.
- **Dependencies:** SignedData parser loops.
- **Integration role:** Similar to `0c8a...` family with altered branch triggers.
- **Risks:** Null/empty parameter corner cases.
- **Study notes:** Good corpus sibling for dedupe clustering.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/22cc23413577e1b88e3b3a857f951e93a52636a9`
- **Purpose:** CMS data with fixed ASCII payload plus binary suffix.
- **Important symbols/config:** Payload contains long numeric string followed by random bytes.
- **Dependencies:** Content extraction and length accounting.
- **Integration role:** Transition from text-like content to binary parsing.
- **Risks:** Content length mismatch and trailing-data handling bugs.
- **Study notes:** Useful in parser that optionally interprets textual content.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/26c2403717eb4d17fe93653f0225bfd1a07c139e`
- **Purpose:** Massive certificate-chain-like CMS with repeated `Mget` cert material.
- **Important symbols/config:** Subject `Mget`, `rockdaboot`, `127.0.0.1/localhost`, X.509 extension-like fields.
- **Dependencies:** CMS certificates set parser + X.509 cert decoder.
- **Integration role:** Full cert-list ingestion stress.
- **Risks:** Cert list explosion, duplicate extension parse loops.
- **Study notes:** One of the highest-value chain-handling seeds.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/279d1aba7408daaae851a4decdbad29149a1e18f`
- **Purpose:** Repeated block seed with occasional malformed OID bytes.
- **Important symbols/config:** Same repeated pattern as long family; injected invalid tag/OID fragments.
- **Dependencies:** OID decode and attribute loop.
- **Integration role:** Negative variants for repeated-block family.
- **Risks:** OID parser out-of-range reads.
- **Study notes:** Good for mutation-driven OID parser hardening.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/286d819451984e6122e7b7edcea3ee878e8d548f`
- **Purpose:** Grammar-like token repetition inside DER shell.
- **Important symbols/config:** Frequent `09` bytes and bounded control values; near-table-driven structure.
- **Dependencies:** Generic ASN.1 node iteration.
- **Integration role:** Parser state-machine stress on repetitive tiny elements.
- **Risks:** Slow parse due to pathological small-node volume.
- **Study notes:** Useful for micro-optimization profiling.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/2932fad0500cb6e400c1ae122a50b7ee2d130a45`
- **Purpose:** Extended variant of `286d...` with larger repetition and corruption.
- **Important symbols/config:** Similar table but more rounds and malformed boundaries.
- **Dependencies:** DER length validation.
- **Integration role:** Boundary and throughput stress.
- **Risks:** Integer accumulation overflow.
- **Study notes:** Keep alongside `286d...` for regression pairing.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/2bdc96b34eb13982c67025bb1074bb9baff857fc`
- **Purpose:** Short malformed signedData with unusual algorithm OID path.
- **Important symbols/config:** Corrupts expected algorithm arc; abrupt end.
- **Dependencies:** AlgorithmIdentifier parse/validation.
- **Integration role:** Fast-fail algorithm branch.
- **Risks:** Missing null checks in optional parameters.
- **Study notes:** Small but high bug-density style seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/2d847a5ee0d02e9ce72be0847246d36307805f5f`
- **Purpose:** GOST 256-bit exchange sample (semi-valid).
- **Important symbols/config:** `GostR3410-2012 256 bits exchange` DN and key material blocks.
- **Dependencies:** GOST algorithm + cert parsing.
- **Integration role:** Positive-ish GOST path.
- **Risks:** ECC/GOST param cross-field inconsistencies.
- **Study notes:** Compare with `16eab...` (512-bit variant).

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/2ea706c403726bf86094113ed0bee33320fbfb6c`
- **Purpose:** Very long repetitive integer-field mutation corpus.
- **Important symbols/config:** Dense repeated tuples with occasional injected anomalies.
- **Dependencies:** Node iteration and set handling.
- **Integration role:** Bulk parse cost stress.
- **Risks:** Worst-case parser time / memory churn.
- **Study notes:** Strong candidate for corpus minimization.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/30db3dab55a65588b49f8169d0cae316d5cdb477`
- **Purpose:** Repeated-block CMS variant with one mutated length/value.
- **Important symbols/config:** Same long repeated `AlgorithmIdentifier+octet` pattern, one altered control field.
- **Dependencies:** Repetition-safe parsing.
- **Integration role:** Mutation neighbor for differential behavior.
- **Risks:** Single-byte mutation can expose hidden assumptions.
- **Study notes:** Keep as “one-bit off” regression sample.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/31133ee7f2b0868bd5b458d9dba00bb26a0a1a32`
- **Purpose:** Tiny malformed nested sequence/set.
- **Important symbols/config:** Minimal DER with invalid OID/integer arrangement.
- **Dependencies:** Primitive DER parser.
- **Integration role:** Quick negative parse test.
- **Risks:** Incorrect early-exit states.
- **Study notes:** Good for unit-level decoder tests.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/31372a884175fdeb22a96069512d453202bc132f`
- **Purpose:** Short signedData variant with malformed small control field.
- **Important symbols/config:** Corrupted integer near signer info.
- **Dependencies:** SignedData field validation.
- **Integration role:** Invalid signer metadata path.
- **Risks:** Bounds issues on tiny/zero values.
- **Study notes:** Compact, useful for sanitizer runs.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/32db93f0fd32bc572cf04f42fd522006f5f225d1`
- **Purpose:** Minimal CMS-like with content OID and tiny data.
- **Important symbols/config:** Includes canonical PKCS#7 content-type bytes but malformed structure around it.
- **Dependencies:** OID parser, sequence assembly.
- **Integration role:** Short path content-type handling.
- **Risks:** Accept/reject ambiguity on partial objects.
- **Study notes:** Nice reference for strict DER mode behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/37419e1d303f1b86d2cf86d7755d9d324d04abf9`
- **Purpose:** Massive repetitive table mutation (same family as `2ea...`).
- **Important symbols/config:** Repeated mini-fields with occasional altered control bytes.
- **Dependencies:** Loop-heavy ASN.1 node traversal.
- **Integration role:** Stress for performance and parser determinism.
- **Risks:** Timeouts and high branch entropy.
- **Study notes:** Merge-family minimization likely possible.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/3774405799495bb0e3be6564c3eaae01e455c450`
- **Purpose:** Repeated-block seed with altered scalar (`0x01F?`-style) near critical node.
- **Important symbols/config:** One unusual value where others use 0/1 patterns.
- **Dependencies:** Integer decode and semantic checks.
- **Integration role:** Value-boundary mutation.
- **Risks:** Signed/unsigned conversion edge case.
- **Study notes:** Good for integer constraint assertions.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/3f90edfe1212b4b1e267e59ac8f9ee8deffc9498`
- **Purpose:** Medium-long repeated algorithm-block seed.
- **Important symbols/config:** Many duplicate blocks, shorter than ultra-long family.
- **Dependencies:** ASN.1 recursion/iteration.
- **Integration role:** Mid-size stress case.
- **Risks:** Accumulated state leaks across repeated nodes.
- **Study notes:** Useful benchmark between short and huge corpus entries.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/40353ab994da13795984c04c8c380d7b339ace4b`
- **Purpose:** Injected long run of high bytes inside algorithm area.
- **Important symbols/config:** Large contiguous `0xFF`-like region replacing expected OID/params.
- **Dependencies:** OID and parameter parser hardening.
- **Integration role:** Corrupt-field robustness.
- **Risks:** parser misalignment and fallback logic abuse.
- **Study notes:** Good for hostile-byte-sequence tests.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/42989dc22a0c14423b5b295f18d5bc549c5dea03`
- **Purpose:** Ultra-long repeated CMS mutation corpus entry.
- **Important symbols/config:** Repeated signer/algorithm sections with occasional broken OID branch.
- **Dependencies:** Full signedData parser with deep repetition.
- **Integration role:** Endurance stress.
- **Risks:** Timeout/OOM, edge-state corruption.
- **Study notes:** Representative of “worst-case” family.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/446b5d2fd9c31356582540e8c0e5fd978afb4ee3`
- **Purpose:** Short seed with unexpected ASN.1 tag (`0x1b`-like) in place of expected set.
- **Important symbols/config:** Tag mutation in signer container.
- **Dependencies:** Tag-class/type validator.
- **Integration role:** Wrong-tag rejection path.
- **Risks:** Type confusion if tag checks are weak.
- **Study notes:** Small, precise negative test.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/44a4c4da513eea5d1546bc7561e7d5ca6fb2c9b7`
- **Purpose:** Mixed malformed signedData with abrupt binary tail.
- **Important symbols/config:** Corrupt length and random tail after partially valid sequence.
- **Dependencies:** Length and end-of-object validation.
- **Integration role:** Trailing-garbage handling.
- **Risks:** Over-read / improper acceptance of trailing data.
- **Study notes:** Useful for strict vs permissive parse policy checks.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/48ab8435233d793dbc8c96e77e569028a7a6d600`
- **Purpose:** Very long table-like tokenized mutation (expanded `286d` family).
- **Important symbols/config:** Heavy repetition of small-value fields, many local corruptions.
- **Dependencies:** Small-node DER processing.
- **Integration role:** High-iteration path stress.
- **Risks:** CPU-heavy parse and branch explosion.
- **Study notes:** Excellent for fuzzer energy calibration.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/4b7cd61b74296119670e86b37c4f2119cc540f8f`
- **Purpose:** Large repeated CMS stress sample.
- **Important symbols/config:** Same broad pattern as `42989...` with small placement differences.
- **Dependencies:** SignedData loops and nested parsing.
- **Integration role:** Redundant but mutation-diverse stress.
- **Risks:** Same as large-family (timeout/memory).
- **Study notes:** Candidate for corpus dedupe if coverage overlap is high.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/4d1ac74cf61692264b0f335eccd88643a824b250`
- **Purpose:** GOST 2001 example-style signed structure.
- **Important symbols/config:** `GostR3410-2001 example`, `CryptoPro`, RU country fields.
- **Dependencies:** CMS + X.509 + GOST-2001 algorithm support.
- **Integration role:** Legacy GOST path coverage.
- **Risks:** Legacy algorithm compatibility branches.
- **Study notes:** Important complement to GOST-2012 seeds.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/501e4ab27c6810fc52c568ce1e62a2afdf1f0b73`
- **Purpose:** Large repeated structure with specific local anomalies (`Al` and odd zero slots).
- **Important symbols/config:** Same long repetitive core plus a few malformed integers/lengths.
- **Dependencies:** Robust integer and optional-field parsing.
- **Integration role:** Edge mutation of large family.
- **Risks:** Silent parse divergence due to subtle field mutation.
- **Study notes:** Good mutation seed for targeted fuzzing around optional fields.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/511d71aab330b5a08d270601febd40995e8e23c7`
- **Purpose:** Another large-family repeated seed; near-duplicate of `501e...`.
- **Important symbols/config:** Similar structure, repeated algorithm/data blocks.
- **Dependencies:** Same full parser pipeline.
- **Integration role:** Coverage stability / corpus diversity.
- **Risks:** Redundant runtime cost if not minimized.
- **Study notes:** Check incremental coverage delta vs `501e...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/516a419fab465593d859be6fed68be30b6e7e842`
- **Purpose:** Small realistic GOST sample with “Test message”.
- **Important symbols/config:** GOST OIDs, readable payload, certificate-like metadata.
- **Dependencies:** CMS signer/data parser and GOST AlgorithmIdentifier.
- **Integration role:** Known-good-ish compact seed.
- **Risks:** Payload/metadata length mismatch edge cases.
- **Study notes:** Strong candidate for unit regression fixture.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/53a3cb4daa2d23a306c6cb3adcc40dd48de68324`
- **Purpose:** Short malformed signedData with unusual tag in signer set.
- **Important symbols/config:** Mutated set tag (`0xFF`-like) and truncated payload.
- **Dependencies:** Tag validation.
- **Integration role:** Wrong-tag negative case.
- **Risks:** Type confusion.
- **Study notes:** Good quick-check seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/587f1eb31bff66a6caabce639485e77d920b172d`
- **Purpose:** Medium repeated algorithm block chain.
- **Important symbols/config:** Several repeated signer blocks, fewer than huge variants.
- **Dependencies:** Repeated SignerInfo parse.
- **Integration role:** Mid-complexity stress.
- **Risks:** Cumulative parse state errors.
- **Study notes:** Useful for deterministic performance baselines.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/5a7e7e85e0487685609741eef373bba653c04492`
- **Purpose:** Short malformed input with unexpected primitive (`04 32`) in structural position.
- **Important symbols/config:** Octet string where sequence/set expected.
- **Dependencies:** Structural schema validation.
- **Integration role:** Type mismatch handling.
- **Risks:** Mis-cast data node handling.
- **Study notes:** Good for schema-enforcement tests.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/5bc499ba2ae964d3003639662ec4337c92d02f8e`
- **Purpose:** Corrupted OID bytes in algorithm section.
- **Important symbols/config:** Non-canonical OID prefix near signer algorithm.
- **Dependencies:** OID decoder.
- **Integration role:** Invalid OID parse path.
- **Risks:** OID parser fallback bugs.
- **Study notes:** Keep with OID-mutation cluster (`40353...`, `d670...`).

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/5c0135339bbba69530394d7057b919891c0ccfa0`
- **Purpose:** Repetitive integer-field stress with additional tuple corruption.
- **Important symbols/config:** Table-like repeated small fields with occasional broken rows.
- **Dependencies:** Iterative field decode.
- **Integration role:** Loop + malformed row handling.
- **Risks:** desync between expected field count and actual bytes.
- **Study notes:** Good parser recovery test.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/6065d2472cb2f87b8234ba5e0019836f9cce7868`
- **Purpose:** Very large repeated CMS mutation (canonical huge family).
- **Important symbols/config:** Many repeated signatures/algorithms and null-ish blobs.
- **Dependencies:** Full parser stack.
- **Integration role:** High-depth, high-volume stress.
- **Risks:** timeout/OOM, excessive recursion/iteration.
- **Study notes:** Should be profiled with sanitizer + timeout thresholds.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/60fce575fae1c4db9fbfd921db2b850707fcb07e`
- **Purpose:** Long repeated-block seed with alternating tiny value changes.
- **Important symbols/config:** Frequent toggles between similar small integers/tags.
- **Dependencies:** Integer decode and branch handling.
- **Integration role:** Differential branch activation.
- **Risks:** latent signedness bugs.
- **Study notes:** Good for mutation-guided exploration around branch guards.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/62de1fd9b7dbe68937d52f2097e795c7ad93630a`
- **Purpose:** Hybrid seed combining two mutation families (table + tokenized pattern).
- **Important symbols/config:** Includes slash runs (`////`), repetitive tuple patterns, and small token table.
- **Dependencies:** Robust parser sync across noisy data.
- **Integration role:** Cross-family corruption stress.
- **Risks:** Parser resync failures after garbage runs.
- **Study notes:** High entropy; likely useful despite redundancy.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/6458401ae23a0b0f5ef4644e8634ac7bd110b245`
- **Purpose:** Tiny malformed with invalid embedded OID node.
- **Important symbols/config:** Very short structure and abrupt termination.
- **Dependencies:** DER low-level decoder.
- **Integration role:** Fast fail seed.
- **Risks:** EOF handling.
- **Study notes:** Keep for fuzz startup corpus.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/69ec4160f65840ea1e25c4adf03a145fe1088a02`
- **Purpose:** Long token-table mutation entry.
- **Important symbols/config:** Repeated `09`/small-value fields with expanded loops.
- **Dependencies:** Small-node parse loops.
- **Integration role:** Throughput stress.
- **Risks:** parser CPU amplification.
- **Study notes:** Similar to `2932...`; compare coverage contribution.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/6ad3e59e8cf01081611a9a223bff3323af5ab152`
- **Purpose:** Injected ASCII/hex-like token into signedData.
- **Important symbols/config:** Contains `291ed5c73a...` string-like sequence inside binary structure.
- **Dependencies:** OID/integer vs string node handling.
- **Integration role:** Non-binary-token contamination case.
- **Risks:** Incorrect interpretation of printable bytes as structure.
- **Study notes:** Useful for parser strictness against accidental text payloads.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/6afe52baa491acad4c476066bd71dde5bbc50f91`
- **Purpose:** Repetitive tuple mutation (core family).
- **Important symbols/config:** Structured sequence of small symbols with minor corruption.
- **Dependencies:** Iterative node decoding.
- **Integration role:** Field-loop stress.
- **Risks:** counter/length mismatch.
- **Study notes:** Baseline sibling to `1757...` and `a645...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/6b43ce019983f745f509366ee919ab8eead581e1`
- **Purpose:** Minimal malformed envelope with almost-empty content.
- **Important symbols/config:** Tiny top-level wrapper and zero-heavy tail.
- **Dependencies:** DER parser.
- **Integration role:** sanity negative.
- **Risks:** empty-collection handling.
- **Study notes:** Cheap seed; keep.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/736736c47477316482d5b53a892484c4c6a08e6d`
- **Purpose:** Large repeated CMS seed, truncated vs full huge family.
- **Important symbols/config:** Repeated blocks end earlier with malformed tail.
- **Dependencies:** signedData iterative parse.
- **Integration role:** mid-large stress with abrupt ending.
- **Risks:** incomplete-final-block handling.
- **Study notes:** Good truncation-at-depth case.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/73e30982d888df489447885dacc03c7ce5a932d4`
- **Purpose:** Compact tuple mutation with short malformed branch.
- **Important symbols/config:** Repeated small-value tuples and one unusual high-value insert.
- **Dependencies:** Integer and set parse.
- **Integration role:** small but non-trivial structured corruption.
- **Risks:** branch misrouting due to invalid tuple.
- **Study notes:** Good “small structured” negative sample.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/78c8289220423940722eeb2dd49be3bf9420602b`
- **Purpose:** Same as `73e...` with explicit slash run injection.
- **Important symbols/config:** Long `////...` in tuple region.
- **Dependencies:** robust skip/reject logic.
- **Integration role:** garbage-in-structured-stream case.
- **Risks:** parser desync after repeated non-ASN.1 bytes.
- **Study notes:** Useful for recovery-path testing.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/79c96c55ccf8d51e717220302b658e561ae4abc7`
- **Purpose:** Large repeated CMS with occasional algorithm swaps (`2.5` vs `2.2` style mutations).
- **Important symbols/config:** Repeated algorithm blocks with mutated arc bytes.
- **Dependencies:** AlgorithmIdentifier parsing and validation.
- **Integration role:** mixed-validity algorithm branch stress.
- **Risks:** unsupported algorithm path bugs.
- **Study notes:** Keep with other huge-family algorithm variants.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/79ccd9b63d4eaaaa29f1cc19abbc1969bdeb69b9`
- **Purpose:** Extremely long token-table mutation (expanded `69ec...` style).
- **Important symbols/config:** Repeating short fields with many local anomalies.
- **Dependencies:** Tiny-node throughput.
- **Integration role:** parser endurance with non-cryptographic-like structure.
- **Risks:** parse-time amplification.
- **Study notes:** likely redundant; confirm coverage before keeping all variants.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/7a69ea9497770ec5d965b569ae7d7b70dce2a57a`
- **Purpose:** SignedData with corrupted content-type OID arc and malformed tag.
- **Important symbols/config:** `...11 07 02...` anomaly and odd semicolon-like byte in nested sequence.
- **Dependencies:** OID arc validation.
- **Integration role:** protocol-id corruption case.
- **Risks:** wrong content-type dispatch.
- **Study notes:** Good targeted OID dispatch negative.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/7e3c18c69fbd848aace45d911aa122f49bd9600a`
- **Purpose:** Very large mutated signedData with many repeated clusters and interleaved malformed middle.
- **Important symbols/config:** Several repeated full blocks, injected malformed `*` and OID segment changes.
- **Dependencies:** Parser resynchronization across nested structures.
- **Integration role:** long-run stability test.
- **Risks:** state corruption after mid-stream malformed node.
- **Study notes:** strong candidate for long-time fuzz runs.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/7ebeb4c91cfcef3a0a562b3acea42e4470047ab5`
- **Purpose:** Repetitive table seed with slight field loss in one row.
- **Important symbols/config:** Similar tuple matrix with one missing element.
- **Dependencies:** row/column-like field assumption handling.
- **Integration role:** structural incompleteness stress.
- **Risks:** out-of-sync loop index.
- **Study notes:** useful for parser recovery branch.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/80741d6beb99bdb61fc5bf2bf02eca7642890077`
- **Purpose:** Large repeated CMS with mostly zeroed payload blobs.
- **Important symbols/config:** Many repeated blocks where OCTET/BIT strings are all zeros.
- **Dependencies:** blob length handling across repeated nodes.
- **Integration role:** low-entropy large input stress.
- **Risks:** unnecessary heavy processing of empty-value nodes.
- **Study notes:** benchmark for parse overhead independent of entropy.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/80b02484e2ff722bedc42a24013681ae09e7feed`
- **Purpose:** Large semi-valid X.509 chain in CMS container (`Mget`/localhost certs).
- **Important symbols/config:** Full cert fields, extensions, repeated cert/signature data.
- **Dependencies:** CMS certificates + X.509 decoder + signature algorithm parser.
- **Integration role:** high-fidelity cert-chain parse path.
- **Risks:** extension parse edge cases, duplicate cert handling.
- **Study notes:** one of the richest real-structure seeds.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/84a438153661be87f7009ee9eaae40fe8adfd324`
- **Purpose:** Short malformed signedData with odd integer near algorithm field.
- **Important symbols/config:** suspicious `04 01 02 08` style scalar insertion.
- **Dependencies:** integer + AlgorithmIdentifier parsing.
- **Integration role:** value-format mismatch path.
- **Risks:** parameter type confusion.
- **Study notes:** concise targeted mutation.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/8528c4628d398b7369ba977a0cf15383b31aff53`
- **Purpose:** Corrupted OID arcs and duplicated block variant.
- **Important symbols/config:** mixed arc bytes (`* )`) and repeated malformed algorithm node.
- **Dependencies:** OID parser and signer info parser.
- **Integration role:** malformed-algorithm branch.
- **Risks:** invalid OID normalization behavior.
- **Study notes:** pair with `d670...` for same mutation style.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/8741d116615a51c2e7d5660889d08ce3a391b8e4`
- **Purpose:** Short malformed signedData using unexpected integer value in set cardinality area.
- **Important symbols/config:** `2` where `1` expected in repetitive family.
- **Dependencies:** set cardinality checks.
- **Integration role:** malformed cardinality path.
- **Risks:** assumptions of single signer.
- **Study notes:** good for multi-signer edge handling.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/8edc320a4e2530577ed357174bec680c9a7f17e1`
- **Purpose:** Long repeated-block seed (medium/long).
- **Important symbols/config:** repeated AlgorithmIdentifier blocks with uniform tiny payload.
- **Dependencies:** repeated node parsing.
- **Integration role:** stress repetitive signer attributes.
- **Risks:** parser performance and state reuse bugs.
- **Study notes:** another core member of repeated-block family.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/8fee466a52678fdcfd8614e76f50febdd8295904`
- **Purpose:** Minimal malformed tiny structure with odd integer pair.
- **Important symbols/config:** includes tiny `2` and null bytes near end.
- **Dependencies:** low-level integer decode.
- **Integration role:** compact invalid primitive test.
- **Risks:** integer length edge-case bugs.
- **Study notes:** keep for quick fuzz seed diversity.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9294dd95c75dc31083c4320e981c70d741cc0e55`
- **Purpose:** Repeated-block seed with occasional algorithm-ID mutation (`1.1.10` style byte changes).
- **Important symbols/config:** repeated attribute blocks with some swapped OID arcs.
- **Dependencies:** OID dispatch and algorithm parameter checks.
- **Integration role:** algorithm mismatch robustness.
- **Risks:** unsupported algorithm misrouting.
- **Study notes:** useful for ensuring clean error codes.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/92f16c7ee36fe50e602257d595034ef18710f266`
- **Purpose:** Large repeated CMS input with mixed valid/malformed repeated sections.
- **Important symbols/config:** repeats include both `2.2` and `2.5`-like algorithm branches.
- **Dependencies:** full signedData parser.
- **Integration role:** broad coverage stress.
- **Risks:** branch explosion and timeout.
- **Study notes:** high-value but likely overlapping with other huge entries.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/962a31be872b2903e5951abc926c44232e580dc4`
- **Purpose:** Huge mixed mutation with repeated malformed chunks and nested resets.
- **Important symbols/config:** interleaves near-duplicate sequences plus malformed insertions.
- **Dependencies:** parser state machine robustness.
- **Integration role:** long-run error-recovery stress.
- **Risks:** state carryover bugs between repeated siblings.
- **Study notes:** inspect sanitizer traces for post-error behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/991742d4aec2eb380380641c9a74aaaaffdf8b85`
- **Purpose:** Extremely long token-table mutation with many repetitions.
- **Important symbols/config:** repetitive short fields and occasional type changes.
- **Dependencies:** tiny-field parse performance.
- **Integration role:** stress for non-cryptographic repetitive inputs.
- **Risks:** CPU amplification.
- **Study notes:** verify whether this adds unique edges beyond `79ccd...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9a47ed4cb79564955a805eb8c38d8060a2633fa9`
- **Purpose:** Short malformed seed with suspicious big integer in signer area.
- **Important symbols/config:** unusual multi-byte scalar (`02 EB`-like) before algorithm node.
- **Dependencies:** integer bounds validation.
- **Integration role:** scalar-boundary negative case.
- **Risks:** integer conversion overflow.
- **Study notes:** compact targeted mutation.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9b1f89d1b1fcac2cb202e45803645a9e6a27004a`
- **Purpose:** Large repeated CMS seed with many zero blobs and periodic non-zero markers.
- **Important symbols/config:** repetitive structures, occasional `0x13` markers.
- **Dependencies:** repeated large-collection parse.
- **Integration role:** long-form stability case.
- **Risks:** branch unpredictability plus memory churn.
- **Study notes:** compare with `e959...` for near-duplicate behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9b9fe1b61d4af53b0551f15667a9998d1dbb2831`
- **Purpose:** Repetitive tuple/table mutation seed.
- **Important symbols/config:** long rows of tiny fields with periodic corruption.
- **Dependencies:** iteration and bounds checks.
- **Integration role:** structured-loop stress.
- **Risks:** desync and expensive backtracking.
- **Study notes:** same optimization/minimization candidate family.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9ca0925da9b8237234c4e03e99c3b55398184c02`
- **Purpose:** Table mutation with explicit malformed row segment and control-byte shifts.
- **Important symbols/config:** inserted null-like blocks and altered separators.
- **Dependencies:** robust tuple boundary recognition.
- **Integration role:** row-corruption recovery path.
- **Risks:** misinterpreted node boundaries.
- **Study notes:** good for parser resync testing.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9d7ad5e440f7935b1f3cd33de8ffaa411cb4f64f`
- **Purpose:** Huge `Mget` cert-chain CMS mutation with severe mid-stream corruption.
- **Important symbols/config:** realistic cert data mixed with malformed DN/OID bytes and repeated chunks.
- **Dependencies:** CMS + X.509 robust error handling.
- **Integration role:** mixed-validity real-structure stress.
- **Risks:** partial-object reuse and parser confusion.
- **Study notes:** strong high-value “real + corrupted” seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9db83b413d806e7fc09da30c16f903467691384f`
- **Purpose:** Medium repeated-block variant (shorter).
- **Important symbols/config:** several repeated AlgorithmIdentifier blocks with tiny payload.
- **Dependencies:** repeated signed attribute parsing.
- **Integration role:** smaller member of repeated-block family.
- **Risks:** cumulative state assumptions.
- **Study notes:** useful for faster reproduction than huge variants.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9f755ad63fb6e3600a031ccfc470a468e2d399d4`
- **Purpose:** Very large repeated mutation, near-canonical huge family.
- **Important symbols/config:** many repeated signer blocks and alternating malformed algorithm arcs.
- **Dependencies:** full parser.
- **Integration role:** deep stress.
- **Risks:** timeout/OOM and inconsistent error code paths.
- **Study notes:** keep if unique coverage proven.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/9fe6b0dcd0453dc043909ac104ea87503a5b966b`
- **Purpose:** Large mixed repeated seed with multiple nested reset points.
- **Important symbols/config:** repeats of same cluster with occasional malformed infix.
- **Dependencies:** parser re-entry/recovery inside same input.
- **Integration role:** robustness under repeated corruption.
- **Risks:** stale state reuse.
- **Study notes:** compare coverage with `962a...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/a2ca3f96b67f806e9e8d68aff2d05eab6fec11db`
- **Purpose:** Long repeated-block variant with periodic `1` vs `0` toggles.
- **Important symbols/config:** frequent small-value flips in repeated signer items.
- **Dependencies:** integer parse and logic branching.
- **Integration role:** semantic boundary exploration in repetitive family.
- **Risks:** logic bugs from assumed default values.
- **Study notes:** good for mutation-based branch diversity.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/a5fb65eb2bb5513ff0b6eb7c18397fdf5fb60da3`
- **Purpose:** Tiny malformed nested sequence with odd `31 31` tail.
- **Important symbols/config:** very short DER skeleton.
- **Dependencies:** low-level DER decode.
- **Integration role:** lightweight invalid case.
- **Risks:** tag/length mismatch handling.
- **Study notes:** fast triage seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/a6450db53ad9b51040110d4ed89c51890bbc12f0`
- **Purpose:** Repetitive tuple mutation (core family).
- **Important symbols/config:** stable tuple rows with periodic malformed branch.
- **Dependencies:** iterative parse.
- **Integration role:** consistency check across family variants.
- **Risks:** branch skew in malformed row handling.
- **Study notes:** near-duplicate; measure marginal coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/a6a122062544e1e3880ee755c58fde4b99c5dba3`
- **Purpose:** Large repeated CMS with extra malformed OID branch injections.
- **Important symbols/config:** includes unusual inserted OID bytes and malformed mid-structure nodes.
- **Dependencies:** parser recovery and OID validation.
- **Integration role:** aggressive corruption stress.
- **Risks:** parser desync + memory churn.
- **Study notes:** valuable for robustness, but expensive.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/aba68c903b41ee2cf63bc9dd51a1fa16d0d19220`
- **Purpose:** Short signedData mutation with repeated `0x08` bytes in scalar field.
- **Important symbols/config:** scalar fill pattern inserted before algorithm node.
- **Dependencies:** integer parameter checks.
- **Integration role:** repeated-byte integer edge case.
- **Risks:** numeric parser corner bugs.
- **Study notes:** concise and specific.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/ace195b78c2efe6b0c90809befe32bbb050d1677`
- **Purpose:** Tiny malformed object with invalid short nested nodes.
- **Important symbols/config:** minimal sequence containing odd single-byte elements.
- **Dependencies:** primitive tag parsing.
- **Integration role:** tiny negative case.
- **Risks:** malformed primitive handling.
- **Study notes:** good for fuzz corpus seed diversity.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/ae4fda57a54e5eef7f578b73d579b20ef371deaa`
- **Purpose:** Short malformed seed with extreme scalar value in signer region.
- **Important symbols/config:** abnormal multi-byte integer run (`FFFF...`) near algorithm slot.
- **Dependencies:** integer decoding and bounds checks.
- **Integration role:** extreme numeric input path.
- **Risks:** overflow and allocation miscalculation.
- **Study notes:** targeted numeric robustness seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b0f0bc9182ae1c71a0c83ba418eda1af19277eaa`
- **Purpose:** Huge repetitive tuple matrix with periodic row corruption.
- **Important symbols/config:** strongly repetitive rows and occasional tag substitutions.
- **Dependencies:** large-loop ASN.1 node handling.
- **Integration role:** performance and robustness stress.
- **Risks:** severe CPU amplification.
- **Study notes:** likely minimizable to fewer representatives.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b13437ea6d13c29642913ae62544979605e8f532`
- **Purpose:** Short malformed repeated-block with altered spacing and null bytes.
- **Important symbols/config:** corrupted OID region and simplified repeated payload.
- **Dependencies:** OID and length parser.
- **Integration role:** compact malformed variant.
- **Risks:** bad recovery after OID parse failure.
- **Study notes:** efficient reproducer candidate.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b19b983fa095e63af16b26963633713b5a3cbfaa`
- **Purpose:** Nearly empty input (`0x30` + partial length).
- **Important symbols/config:** single truncated ASN.1 sequence start.
- **Dependencies:** DER length parsing.
- **Integration role:** pure truncation guard.
- **Risks:** early parser crashes on incomplete header.
- **Study notes:** must-have minimal negative seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b5d932a0fef3464404b7f16d5b8e7a68f6366b3b`
- **Purpose:** Token-table mutation with extra short-cycle anomalies.
- **Important symbols/config:** repeated tiny tokens, some missing/zeroed entries.
- **Dependencies:** high-iteration tiny-node parse.
- **Integration role:** branch diversity in tokenized family.
- **Risks:** loop/path explosion.
- **Study notes:** compare against `48ab...` for redundancy.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b629054b1a97333a2fe8bb8034b93348198b3f3f`
- **Purpose:** Short malformed with run-length repeated `0x15` bytes in algorithm area.
- **Important symbols/config:** synthetic filler replacing expected OID/params.
- **Dependencies:** algorithm field parser.
- **Integration role:** malformed-algorithm rejection path.
- **Risks:** parser accepting invalid param blobs.
- **Study notes:** good for strict algorithm validation tests.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b78fbb191d94f4f5ebc4ca59f189381a7c2cde41`
- **Purpose:** Short malformed with repeated `0x08` bytes near critical node.
- **Important symbols/config:** scalar filler within repeated-block skeleton.
- **Dependencies:** integer parser.
- **Integration role:** numeric corruption case.
- **Risks:** overflow/semantic mismatch.
- **Study notes:** complements `aba68...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b858cb282617fb0956d960215c8e84d1ccf909c6`
- **Purpose:** Empty/whitespace input.
- **Important symbols/config:** effectively no ASN.1 data.
- **Dependencies:** input precheck.
- **Integration role:** zero-length handling.
- **Risks:** null-pointer/assumption of non-empty input.
- **Study notes:** critical baseline seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b8f5130c26fbbeca056a7d16eccc537bb778ae27`
- **Purpose:** Minimal malformed with oversized primitive length in tiny object.
- **Important symbols/config:** short wrapper with long zero run.
- **Dependencies:** length validation.
- **Integration role:** malformed primitive size case.
- **Risks:** excessive allocation attempt.
- **Study notes:** useful allocator-guard regression seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b9b44fdd7010114bf9d470ee74764f29c30e899b`
- **Purpose:** Tiny malformed sequence with odd constant near end.
- **Important symbols/config:** short structure and fixed small integer anomaly.
- **Dependencies:** DER primitive handling.
- **Integration role:** quick negative.
- **Risks:** short-input assumptions.
- **Study notes:** retain for startup corpus.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/b9bf71fd56b6805ae87d12bec38b6a5774e3d6ee`
- **Purpose:** Massive `Mget` cert-chain mutation with repeated chain blocks and corruption.
- **Important symbols/config:** real cert fields + malformed OID/name bytes + repeated cert segments.
- **Dependencies:** CMS cert list parser + X.509 parser.
- **Integration role:** deep realistic+corrupt stress.
- **Risks:** parser desync, cert-loop complexity.
- **Study notes:** high-value heavy seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/bd383251a4f658f1734b2e9a49b4d7e8e98cdf0f`
- **Purpose:** Small CMS data sample with binary payload.
- **Important symbols/config:** short encapsulated content (`data`) and random bytes.
- **Dependencies:** content extraction path.
- **Integration role:** lightweight payload decode.
- **Risks:** content-length mismatch.
- **Study notes:** good quick functional seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c0b6cd402992896a40947b3100c59ae8b8f3d662`
- **Purpose:** GOST 2001 signed structure with realistic cert metadata.
- **Important symbols/config:** `GostR3410-2001 example`, `CryptoPro`, RU fields.
- **Dependencies:** CMS + GOST-2001 + X.509.
- **Integration role:** realistic legacy algorithm path.
- **Risks:** legacy parameter handling bugs.
- **Study notes:** pair with `4d1ac...` and `fed888...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c1b45af4593ef9ac9f82585ebfe551b7c538b153`
- **Purpose:** Repetitive tuple mutation baseline.
- **Important symbols/config:** stable tuple matrix, small anomalies.
- **Dependencies:** iterative parser logic.
- **Integration role:** structured-loop fuzz stress.
- **Risks:** loop index and bounds issues.
- **Study notes:** likely near-duplicate to `a645...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c2aca547951760417c5fca2a33be0185d730f278`
- **Purpose:** Very long repeated-block seed (core family).
- **Important symbols/config:** many repeated signer/algorithm nodes, minor mutations.
- **Dependencies:** repeated nested parse.
- **Integration role:** endurance stress.
- **Risks:** parse-time explosion.
- **Study notes:** ensure corpus minimizer keeps only unique-edge members.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c33c152fd575ad5ae7d32aac7e342d3008718341`
- **Purpose:** Repeated-block seed with explicitly broken content-type/OID bytes.
- **Important symbols/config:** zeros in OID area and malformed algorithm subnode.
- **Dependencies:** OID decoding + structural validation.
- **Integration role:** corrupted content-type branch.
- **Risks:** wrong parser dispatch.
- **Study notes:** targeted OID corruption case.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c5938dfb856727691baf7a1fcc9fb92876b1fcdb`
- **Purpose:** Tiny malformed with odd small integer sequence.
- **Important symbols/config:** very small structure + unusual `1 0x08` placement.
- **Dependencies:** primitive integer handling.
- **Integration role:** minimal negative.
- **Risks:** malformed integer length handling.
- **Study notes:** keep as cheap seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c8f58d999f1436ee1e3940cfd7297cafa65dee7f`
- **Purpose:** Medium repeated-block with one shortened repeated segment.
- **Important symbols/config:** mostly repeated blocks; one block missing expected piece.
- **Dependencies:** repeated-structure parser robustness.
- **Integration role:** partial-block recovery.
- **Risks:** stale state after missing field.
- **Study notes:** good targeted variant.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/c9b8406eaf47d44638aa87e22ae4b82fcce911e0`
- **Purpose:** Massive realistic `Mget` cert-chain sample with mixed corruption.
- **Important symbols/config:** full certificate metadata and signatures, plus malformed chain continuation.
- **Dependencies:** CMS + X.509 + signature metadata parsers.
- **Integration role:** full-stack heavy integration seed.
- **Risks:** high complexity, parser sync bugs.
- **Study notes:** one of top high-value corpus entries.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/caaab6826405bc39a74a34452e1c64120af96da4`
- **Purpose:** Compact repeated-block with malformed spacing/tag arrangement.
- **Important symbols/config:** includes unusual short lengths and repeated tiny payload nodes.
- **Dependencies:** strict DER structural checks.
- **Integration role:** malformed short repeated-block.
- **Risks:** incorrect acceptance of structurally invalid DER.
- **Study notes:** useful strictness regression case.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/cb4ecdc576fef6380924c0b08eee7ff8a758e0e6`
- **Purpose:** Long repeated-block variant.
- **Important symbols/config:** many duplicate algorithm/payload nodes with minor branch changes.
- **Dependencies:** signer info repetition parsing.
- **Integration role:** endurance + branch diversity.
- **Risks:** cumulative parse-state bugs.
- **Study notes:** likely overlapping with `c2aca...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/cf18e9c71af803d27f19dc57a73a4c8e298e5b38`
- **Purpose:** Short malformed with large integer injection.
- **Important symbols/config:** unusual large scalar before algorithm OID.
- **Dependencies:** integer bound checks.
- **Integration role:** numeric edge-case branch.
- **Risks:** overflow or negative conversion bugs.
- **Study notes:** concise targeted seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/d133267e430ab0b952e03e6fa37197fcaef77e53`
- **Purpose:** Tiny malformed object with nonstandard primitive bytes.
- **Important symbols/config:** short sequence with invalid internal OID-like bytes.
- **Dependencies:** primitive/tag parser.
- **Integration role:** low-level reject path.
- **Risks:** malformed OID length processing.
- **Study notes:** fast crash reproducer candidate.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/d2deaa6c7f0d024340fceee592f171f3552e9e42`
- **Purpose:** Short repeated-block variant with malformed scalar near start.
- **Important symbols/config:** altered scalar (`0xE0`-like) replacing standard value.
- **Dependencies:** scalar validation.
- **Integration role:** parameter range case.
- **Risks:** integer semantics mismatch.
- **Study notes:** compact and specific.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/d3cbef15b5594dbc62c76362c6a26640b5834e73`
- **Purpose:** Long repeated-block with one tag class mutation (`2` vs `1`).
- **Important symbols/config:** altered container tag in signer set.
- **Dependencies:** set/sequence tag checks.
- **Integration role:** container-type mutation stress.
- **Risks:** type confusion / wrong branch.
- **Study notes:** good for schema strictness.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/d670e02f3786a005ca4571ede1d62ffe5b328362`
- **Purpose:** OID-corruption short seed.
- **Important symbols/config:** mutated OID arc bytes in algorithm area (`* )` mix).
- **Dependencies:** OID parser.
- **Integration role:** invalid OID rejection.
- **Risks:** fallback to wrong algorithm.
- **Study notes:** pairs with `8528...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/d7a9a18eec89d0984cbb44554a4211c16802810d`
- **Purpose:** Highly adversarial OID-string hybrid with textual dotted arcs, repeated chunks, and corruption.
- **Important symbols/config:** embeds strings like `1.2.840.113549...` alongside binary ASN.1 and repeated garbage blocks.
- **Dependencies:** OID decoder, string/byte boundary handling, parser resync.
- **Integration role:** worst-case malformed OID and mixed-content stress.
- **Risks:** parser confusion, excessive CPU, malformed-string handling bugs.
- **Study notes:** very high-value adversarial seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/daeb480a11a80d0402a9e9ce5c69a7c809fdc568`
- **Purpose:** Very large repeated CMS with one malformed internal section.
- **Important symbols/config:** huge-family pattern plus abrupt anomalous segment midstream.
- **Dependencies:** full parser with strong recovery.
- **Integration role:** resilience under deep corruption.
- **Risks:** state corruption causing later crashes.
- **Study notes:** monitor post-error continuation behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/de04d0a8f5571d6848d17075eac3864ed595123a`
- **Purpose:** Large repeated seed variant with altered algorithm branching.
- **Important symbols/config:** toggles between closely related repeated nodes; some `2.5`-style branch changes.
- **Dependencies:** algorithm dispatch.
- **Integration role:** branch-differential stress.
- **Risks:** inconsistent error paths.
- **Study notes:** useful with coverage-guided mutation around algorithm IDs.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/de2a036841537afce466f2d67e460d23b95b42c3`
- **Purpose:** Medium repeated-block chain.
- **Important symbols/config:** repeated AlgorithmIdentifier + tiny payload.
- **Dependencies:** repeated parsing loops.
- **Integration role:** moderate stress sample.
- **Risks:** repetitive-state bugs.
- **Study notes:** faster repro than largest family members.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/de6b0ac17082ebb5d0eaa13ee47af809274dca21`
- **Purpose:** Structured small-object repetition with simple numeric toggles.
- **Important symbols/config:** repeated `1` and small fields in short DER container.
- **Dependencies:** loop and integer parsing.
- **Integration role:** compact repetition stress.
- **Risks:** loop bound assumptions.
- **Study notes:** useful micro-benchmark seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/df166f43544f6ac00b875345193fbadab565e61e`
- **Purpose:** Corrupted content-type/algorithm OID with high-byte noise run.
- **Important symbols/config:** malformed OID arc and large high-byte blob in critical field.
- **Dependencies:** OID decode and length sanity checks.
- **Integration role:** hostile malformed metadata path.
- **Risks:** parser desync and slow error paths.
- **Study notes:** good for robust early validation.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/df93fe9b7e6d3a55b74206c815c6d73ccf8c6e55`
- **Purpose:** Massive cert-chain-like seed with severe corruption and repeated chain parts.
- **Important symbols/config:** `Mget`/localhost fragments mixed with random corruption.
- **Dependencies:** CMS + X.509 error recovery.
- **Integration role:** deep mixed-validity stress.
- **Risks:** state carryover after cert parse failure.
- **Study notes:** heavy but useful adversarial chain parser input.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e2f4547b95439fa67cf68f6b66954b73dfb3a472`
- **Purpose:** Short malformed seed with extreme byte run in algorithm area.
- **Important symbols/config:** high-entropy blob replacing expected OID/params.
- **Dependencies:** AlgorithmIdentifier and parameter decode.
- **Integration role:** malformed-algorithm robustness.
- **Risks:** unbounded scan or decode exceptions.
- **Study notes:** compact high-entropy negative case.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e3657bdbea427918258ee1d5d6258b7e2b6df21e`
- **Purpose:** Mixed malformed input with odd nested algorithm nodes and shortened fields.
- **Important symbols/config:** invalid nested OID path and unexpected scalar injection.
- **Dependencies:** nested AlgorithmIdentifier parser.
- **Integration role:** unusual nesting-edge path.
- **Risks:** parser assuming flat algorithm structure.
- **Study notes:** useful for defensive recursion checks.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e40e9b2059700d539b280f9a4d54567f507dc97f`
- **Purpose:** Large repeated CMS with recurring `2.5` algorithm mutation.
- **Important symbols/config:** repeated blocks plus periodic altered algorithm arc.
- **Dependencies:** algorithm dispatch under repetition.
- **Integration role:** long-form branch-mix stress.
- **Risks:** inconsistent algorithm error handling.
- **Study notes:** compare with `79c96...`/`de04...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e7a67bc2556af3589392bd60c74761d566003866`
- **Purpose:** Medium repeated-block with malformed algorithm OID and lengths.
- **Important symbols/config:** breaks expected OID/length bytes while preserving outer shape.
- **Dependencies:** strict length/OID parsing.
- **Integration role:** malformed-but-structured negative path.
- **Risks:** mis-sized length acceptance.
- **Study notes:** compact corruption reproducer.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e87dcad472f028647865ff6c7f36bdf4c0ac0abb`
- **Purpose:** Short malformed with repeated `0x10` run in scalar field.
- **Important symbols/config:** filler bytes in signer-related integer slot.
- **Dependencies:** integer decode.
- **Integration role:** repeated-byte numeric edge.
- **Risks:** big-int parser edge cases.
- **Study notes:** complements other scalar-fill seeds.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e959ca89fb57b3d83b2341d31cd8c9cd0ad28c08`
- **Purpose:** Large repeated CMS family member with heavy zero blobs.
- **Important symbols/config:** repeated blocks and occasional marker bytes.
- **Dependencies:** full signedData parser.
- **Integration role:** endurance stress.
- **Risks:** timeout/memory churn.
- **Study notes:** likely overlapping with `9b1f...`; measure unique coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/e9b6b7f030a41cb2acb0e3c3bb398281d425e609`
- **Purpose:** Very large repeated mutation, near-duplicate of huge family.
- **Important symbols/config:** repeated algorithm/data blocks with minor branch deltas.
- **Dependencies:** parser loops and algorithm handling.
- **Integration role:** stress + mutation diversity.
- **Risks:** heavy runtime with redundant coverage.
- **Study notes:** good minimization target candidate.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/eaa0a88e67d2b587a58f94ccb2f964363ff6a44b`
- **Purpose:** Large cert-chain CMS with both realistic cert material and malformed OID prefix.
- **Important symbols/config:** malformed initial OID segment then full `Mget` cert-like structure.
- **Dependencies:** parser recovery from bad preface into complex cert content.
- **Integration role:** preface-corruption + realistic payload stress.
- **Risks:** parser continuing in inconsistent state.
- **Study notes:** strong mixed-condition seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/edbb1a12c806c4c1b6de987a588d8d7478bd5d00`
- **Purpose:** Huge cert-chain-like seed with scattered nulls/corruption inside realistic structure.
- **Important symbols/config:** realistic cert metadata interrupted by malformed length/field bytes.
- **Dependencies:** CMS/X.509 robust parsing.
- **Integration role:** long real-world-ish error recovery test.
- **Risks:** partial object acceptance, memory safety risks.
- **Study notes:** high-value adversarial chain input.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/ee02610674f89a4fd3a538f25ee027de0d2456d1`
- **Purpose:** Short malformed with wrong OID root and odd scalar.
- **Important symbols/config:** OID root mutation and truncated end.
- **Dependencies:** OID root validation.
- **Integration role:** malformed content-type path.
- **Risks:** undefined behavior if root arcs unchecked.
- **Study notes:** compact invalid-OID sample.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f043d2cfc1d543df3904c1cd820cc0312b8fec2e`
- **Purpose:** Short malformed with altered OID bytes in envelope.
- **Important symbols/config:** OID mutation near top-level dispatch.
- **Dependencies:** content-type OID dispatch.
- **Integration role:** wrong-content-type rejection.
- **Risks:** handler selection confusion.
- **Study notes:** targeted dispatch robustness seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f058fe4edf5e22833b3570cbfd8fea4889a94a28`
- **Purpose:** Short malformed with null-sized payload and bad algorithm node.
- **Important symbols/config:** minimal payload field where structure expects richer node.
- **Dependencies:** payload and algorithm validation.
- **Integration role:** empty-content malformed path.
- **Risks:** null deref-like logic assumptions.
- **Study notes:** useful compact negative.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f59b221feeaabf27c49e5b546cb1cf99e8a35171`
- **Purpose:** Short malformed with top-level OID corruption and truncated repeated block.
- **Important symbols/config:** mutated content-type bytes and reduced inner structure.
- **Dependencies:** OID + length handling.
- **Integration role:** malformed top-level dispatch.
- **Risks:** desync from wrong content-type parse.
- **Study notes:** pair with `f043...`.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f62a8c5e536f3963e40df78f268ab3b405973a09`
- **Purpose:** CMS data with Cyrillic text payload and binary suffix.
- **Important symbols/config:** readable UTF-8/Cyrillic text block plus random bytes.
- **Dependencies:** ASN.1 string/octet extraction and encoding handling.
- **Integration role:** non-ASCII content handling path.
- **Risks:** encoding assumptions, text/binary boundary errors.
- **Study notes:** important i18n-like content seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f6549ce71764f5d807969fadf5ec962e8569ee2b`
- **Purpose:** Oversized repetitive primitive-value stress with long runs of `0x01`.
- **Important symbols/config:** huge run-length in small-field context.
- **Dependencies:** length parsing and allocation limits.
- **Integration role:** resource-limit stress.
- **Risks:** OOM/timeouts due to huge declared/repeated fields.
- **Study notes:** key seed for memory/CPU guardrails.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/f6ea8d387da2965b7acfeb3c72ba231f7b5c2ca8`
- **Purpose:** Large repeated structure with obvious ASCII `(` filler and mixed anomalies.
- **Important symbols/config:** repeated `0x28` run inside nested structure plus malformed value inserts.
- **Dependencies:** parser synchronization.
- **Integration role:** hostile filler-in-structure stress.
- **Risks:** field boundary confusion.
- **Study notes:** good adversarial mutation case.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/fab60f5057842621075b73e22b2f0dbd0caedebf`
- **Purpose:** Tiny malformed nested sequence with odd integer arrangement.
- **Important symbols/config:** small DER skeleton and invalid value placements.
- **Dependencies:** primitive decoder correctness.
- **Integration role:** minimal negative.
- **Risks:** malformed integer length handling.
- **Study notes:** cheap but useful startup seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/fc73012b77774ad8f1c54fc721195dff1571a190`
- **Purpose:** Short seed with extremely long repeated high-byte run in one field.
- **Important symbols/config:** giant filler where signer/algorithm bytes should be.
- **Dependencies:** length and bounds checks.
- **Integration role:** oversized-field robustness.
- **Risks:** allocation overflow / parser slowdown.
- **Study notes:** important for defensive size caps.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/fed888903b0e9af3d95b1904dbddf6cc88fdcea2`
- **Purpose:** Compact realistic GOST-2001 signedData sample (`sample text`).
- **Important symbols/config:** readable payload, `GostR3410-2001 example`, CryptoPro-related OIDs.
- **Dependencies:** CMS + GOST + X.509 Name parsing.
- **Integration role:** positive-ish compact real-data path.
- **Risks:** algorithm-specific parameter assumptions.
- **Study notes:** high-quality small regression fixture.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/ff88eff557c3a77d123f2d839c7bb5894d549c38`
- **Purpose:** Extremely adversarial mixed text/OID/garbage mega-seed.
- **Important symbols/config:** dotted OID strings, repeated symbolic fillers (`RRR`, `0x10` runs), binary corruption blocks.
- **Dependencies:** dispatch, OID parsing, recovery logic, bounds checks.
- **Integration role:** maximal malformed mixed-content stress.
- **Risks:** parser confusion, catastrophic backtracking-like behavior, resource exhaustion.
- **Study notes:** very high-value adversarial corpus member; expensive but important.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in/ffbe3d975b3dc72740c629d71c4fde8e6765957a`
- **Purpose:** Large repeated CMS entry with truncated ending.
- **Important symbols/config:** repeated signer/algorithm blocks then abrupt stop.
- **Dependencies:** deep parse + EOF handling.
- **Integration role:** truncation-at-depth stress.
- **Risks:** late-stage out-of-bounds/cleanup bugs.
- **Study notes:** useful final-stage failure-path seed.

---

**Cross-item study summary (from this group only):**
- Dominant families are: (1) repeated signedData block stressors, (2) tuple/table mutation stressors, (3) realistic GOST or `Mget` cert-chain seeds, and (4) minimal/truncated negatives.
- Highest-risk parser surfaces exercised here are DER length handling, OID dispatch, repeated nested iteration, and error recovery after partial success.
- This group likely contains substantial redundancy; coverage-guided corpus minimization should preserve a small set from each family plus all realistic GOST/chain exemplars.

