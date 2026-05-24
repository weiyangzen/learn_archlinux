# Research: sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ab0d213a81c23f2d1cff66fdb1577d11fad640b1

Source group: `group-026596-ae5efdb3f0df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `94bb689980a8dd1f0bbcba7e59342c9f3b04b7ca`
- **Purpose:** High-entropy corpus seed for malformed trust-file parsing (mostly CRL-oriented).
- **Important symbols/config:** Repeated `-----BEGIN X509 CRL-----`, corrupted labels (`X018`, `X510`), many NUL blocks, broken `END` markers.
- **Dependencies:** Exercises GnuTLS PEM/ASN.1/X.509-CRL decoding path used by `gnutls_set_trust_file_fuzzer`.
- **Integration role:** “Pathological size + mixed binary/text” seed to force parser state transitions and boundary handling.
- **Risks:** CPU/memory blowups from huge repeated blocks; parser desync between PEM scanner and ASN.1 decoder.
- **Study notes:** Good candidate for minimization to isolate which malformed marker variant actually triggers unique coverage.

### `94ef5c6362a39ee7f3c597ac125cb3cbbcc429dc`
- **Purpose:** Repetition-heavy malformed CRL seed.
- **Important symbols/config:** `BEGIN X509 CRL` loops, `BEGIN X5/X0/X8`, `END --X50...`, mixed delimiter corruption.
- **Dependencies:** GnuTLS trust-file PEM tokenizer and CRL import logic.
- **Integration role:** Stresses repeated malformed CRL block ingestion.
- **Risks:** Infinite/near-infinite loop style parser retry paths; quadratic scanning.
- **Study notes:** Compare with `a969...`/`9f19...` for dedup potential.

### `95db4c8a8762c653682d1911c7d4cad53646eaac`
- **Purpose:** Certificate-marker corruption seed with one embedded cert body.
- **Important symbols/config:** Flood of `BEGIN CERTIFICATE` variants, malformed tags, then a YaSSL-like PEM body.
- **Dependencies:** PEM header recognition + cert base64/ASN.1 decode.
- **Integration role:** Tests recovery when valid body appears after long invalid prologue.
- **Risks:** False-positive header sync; partial-cert acceptance bugs.
- **Study notes:** Useful for testing “first valid block after garbage” behavior.

### `96340fae1f30b88cc8cc3372093d4321b89adb22`
- **Purpose:** Mixed garbage + partial cert payload seed.
- **Important symbols/config:** Short junk lines (`GFub:4d`), broken `BEGIN CERTIFICATE`, one long Akamai-like cert body, `END CD`.
- **Dependencies:** PEM scanner, ASN.1 parser, trust-file block iteration.
- **Integration role:** Verifies parser robustness against interleaved short malformed fragments.
- **Risks:** Incorrect carryover between adjacent PEM blocks.
- **Study notes:** Similar pattern to `98bb...`; likely same mutation family.

### `963be85eea65eee78ee3b448a9c436cc36111233`
- **Purpose:** Hybrid cert+CRL fuzz seed with binary/control chars.
- **Important symbols/config:** Valid-looking YaSSL cert chunk, interspersed CRL markers and random bytes.
- **Dependencies:** Both cert and CRL decode paths.
- **Integration role:** Cross-type confusion testing in a single file.
- **Risks:** Type confusion (cert interpreted as CRL or vice versa), parser state leakage.
- **Study notes:** Good for checking block-type reset logic between imports.

### `971bbdd65c438c29d5425d3be6a1b69dc725b67e`
- **Purpose:** Very large CRL-loop stress seed.
- **Important symbols/config:** Repeated `BEGIN X509 CRL` + malformed `END CRLoE`, `END NC`, duplicated segments.
- **Dependencies:** CRL PEM scanning/import.
- **Integration role:** Throughput and termination stress for repeated malformed CRLs.
- **Risks:** Timeouts, excessive allocations, watchdog-triggered aborts.
- **Study notes:** Strong candidate for corpus trimming by block-count reduction.

### `971d3a13c0364ee409d3e68f18fdde91349206b0`
- **Purpose:** Reduced variant of the `971bb...` CRL-loop pattern.
- **Important symbols/config:** Same malformed CRL endings; fewer repetitions.
- **Dependencies:** Same CRL parsing path.
- **Integration role:** Smaller reproducer candidate for bugs found with `971bb...`.
- **Risks:** Same logical parser loops, lower resource pressure.
- **Study notes:** Prefer this as a starting point for reproducer minimization.

### `9739c0bb69e96f3d0956fea49d72f1bd7353540a`
- **Purpose:** Near-valid single-certificate mutation seed.
- **Important symbols/config:** Mostly coherent Akamai-like cert with subtle field/date corruption and truncated `END CER-----`.
- **Dependencies:** X.509 cert ASN.1 decode and field validation.
- **Integration role:** Semantic-validation fuzzing beyond pure syntax failures.
- **Risks:** Parser accepting structurally invalid cert fields.
- **Study notes:** Good for distinguishing decode errors vs. policy/semantic errors.

### `97a7bc9759e8f9199e1764e17ec5273f9dc20634`
- **Purpose:** Minimal malformed marker seed.
- **Important symbols/config:** Corrupted `BEGIN/END CERTIFICATE` tokens with non-ASCII bytes.
- **Dependencies:** PEM delimiter detection.
- **Integration role:** Fast-path rejection behavior.
- **Risks:** Unicode/control-byte handling bugs in scanner.
- **Study notes:** Useful as lightweight sanity seed.

### `98bb08b11a66e9301e0ba3fd1151b8562f9baf1d`
- **Purpose:** Mutated cert-body seed with inline junk tokens.
- **Important symbols/config:** Similar to `96340...` plus inserted token `String` inside base64-like body.
- **Dependencies:** PEM base64 normalizer + ASN.1 decode.
- **Integration role:** Tests body corruption handling after valid-looking headers.
- **Risks:** Decoder overread/mis-parse from unexpected ASCII words.
- **Study notes:** Same mutation cluster as `96340...`.

### `98f07684a577e110da68dd8799860327cf5457bf`
- **Purpose:** Header-flood + partial cert data seed.
- **Important symbols/config:** Many `BEGIN CERTIFICATE` variants, one long YaSSL-like chunk, broken `END B`.
- **Dependencies:** PEM block finder, cert parser.
- **Integration role:** Header storm resilience before parsing payload.
- **Risks:** Header parser performance degradation.
- **Study notes:** Compare coverage with `9baf...`/`a1b3...`.

### `99672e11dc542ace0abd385f638bc823a91d0c86`
- **Purpose:** Control-character stress seed.
- **Important symbols/config:** `BEGIN CERTIFICATE09`, `BEGIN X500 CRLTI`, long runs of control bytes (`0x13`, tabs).
- **Dependencies:** Input sanitation + PEM tokenization.
- **Integration role:** Non-printable-heavy rejection path coverage.
- **Risks:** Text-processing assumptions causing undefined behavior.
- **Study notes:** Good for UTF-8/ASCII boundary checks.

### `996fc18109c771a5c15904c1e93f4a7e9067d11a`
- **Purpose:** Heavily corrupted single-certificate seed.
- **Important symbols/config:** Akamai-like cert with many field/tag typos and appended fragment at end.
- **Dependencies:** ASN.1 field parsing and validation.
- **Integration role:** Deep parser traversal with frequent local corruption.
- **Risks:** Mis-indexed ASN.1 element handling.
- **Study notes:** Useful for triaging which field mutations still pass structural decode.

### `99c1b64f2ba4f53ab5dcf6e2f7921ed89a1fe5d4`
- **Purpose:** Mixed-marker seed with mostly valid ECC certificate payload.
- **Important symbols/config:** Prefix noise (`y5.43.7`), then coherent WolfSSL-style ECC cert, malformed trailer.
- **Dependencies:** PEM parser + ECDSA cert decoder.
- **Integration role:** Valid payload behind malformed prologue.
- **Risks:** Prefix skipping bugs, trailing garbage acceptance.
- **Study notes:** Good seed for cert import success/failure boundary tests.

### `9a39155173511cd7d614959cabf5c2f25301bb63`
- **Purpose:** Variant of `99c1...` with altered bytes in cert body.
- **Important symbols/config:** Same WolfSSL cert skeleton, slight base64/body corruption and trailer noise.
- **Dependencies:** Same cert decode path.
- **Integration role:** Mutation neighbor for regression confirmation.
- **Risks:** Flaky parse outcomes due to near-valid base64.
- **Study notes:** Keep both only if coverage differs.

### `9aa8eeae3c8b75e75628aba4beaf479e51a0c888`
- **Purpose:** Tiny malformed cert/CRL token seed.
- **Important symbols/config:** `BEGIN X509 CERTIFI`, `BEGIN CERTIFICATE09`, control-byte runs.
- **Dependencies:** PEM pre-parser.
- **Integration role:** Quick reject-path exercise.
- **Risks:** Token parser edge-case crashes on short malformed lines.
- **Study notes:** Good for fast fuzz iterations.

### `9ad1b9e0b178eb913057633ca81e7a2d242d2b19`
- **Purpose:** Minimal mixed-type delimiter confusion seed.
- **Important symbols/config:** Corrupt `BEGIN X509 CRL...END...BEGIN CERTIFICATE...`.
- **Dependencies:** Block-type dispatch logic.
- **Integration role:** Tests parser reset when marker types switch abruptly.
- **Risks:** Stale parser context across block boundaries.
- **Study notes:** Compact reproducer candidate for type-switch bugs.

### `9b8c4783b7a1097084a0c8184657a27e618e7010`
- **Purpose:** Near-valid Akamai-like cert mutation.
- **Important symbols/config:** Mostly full cert with moderate header/body mutations and `END -`.
- **Dependencies:** Cert ASN.1 parser.
- **Integration role:** Semantic and syntactic mixed corruption.
- **Risks:** Accepting invalid metadata fields.
- **Study notes:** Similar family to `9739...`/`9fdf...`.

### `9ba993f34420d1b65cf953272c78c129b602cab7`
- **Purpose:** Largely valid PEM certificate sample (Equifax/RapidSSL chain style).
- **Important symbols/config:** Clean `BEGIN/END CERTIFICATE`, complete base64 body.
- **Dependencies:** Standard cert import path.
- **Integration role:** Positive/near-positive control inside fuzz corpus.
- **Risks:** If this fails, indicates regression in nominal parsing.
- **Study notes:** Valuable baseline seed.

### `9bad993c3cf916cbb7f965bccfa20a91efe346bd`
- **Purpose:** Valid-looking cert with subtle corruption and custom tail tag.
- **Important symbols/config:** YaSSL-style cert body; `END C40:e7e...` malformed footer.
- **Dependencies:** PEM footer validation.
- **Integration role:** Tests strictness of end-marker and trailing annotation handling.
- **Risks:** Over-permissive footer matching.
- **Study notes:** Useful for header/footer strictness tests.

### `9baf58bba8dcdd98bb99444c82943e85b15c468f`
- **Purpose:** Large certificate-marker storm with embedded cert payload.
- **Important symbols/config:** Massive repeated `BEGIN CERTIFICATE` variants; one long cert body.
- **Dependencies:** PEM scanner + cert parser.
- **Integration role:** Parser endurance under marker noise.
- **Risks:** Performance degradation and memory churn.
- **Study notes:** Similar stress profile to `98f0...`/`a68e...`.

### `9bfe0f4b9be96135fc172c75e0c26154e8395ab8`
- **Purpose:** Compound seed: one cert plus long CRL corruption tail.
- **Important symbols/config:** Starts with cert body, then extensive `BEGIN X509 CRL` mutations.
- **Dependencies:** Both cert and CRL import routines.
- **Integration role:** Sequential multi-type parsing stress.
- **Risks:** Cross-block cleanup bugs; crash after successful first block.
- **Study notes:** High-value integration seed for “parse continues after failure.”

### `9dfa793c4da7824cf87ee6671c969d78c9dead5d`
- **Purpose:** Short CRL mutation chain.
- **Important symbols/config:** Repeated CRL blocks with date-like fragments (`xMzA0...`) and minor typos.
- **Dependencies:** CRL PEM/ASN.1 decode.
- **Integration role:** Focused CRL grammar mutation test.
- **Risks:** Incorrect tolerance of malformed CRL metadata.
- **Study notes:** Good compact CRL-focused reproducer.

### `9dfc6eb0e7154e37717c0a8e42d001040039897d`
- **Purpose:** Corrupted cert with noisy prefix/suffix.
- **Important symbols/config:** Non-ASCII prefix, Akamai-like cert body, malformed end `END CERTI----`.
- **Dependencies:** Cert parsing with stray bytes around PEM.
- **Integration role:** Tests robustness to surrounding binary garbage.
- **Risks:** Scanner out-of-sync before/after valid markers.
- **Study notes:** Similar to `a1f4...`/`9ed4...`.

### `9e03d14f3b5b16cb7017c27aa6f7449ca73cd570`
- **Purpose:** Compact CRL-only malformed seed.
- **Important symbols/config:** 2–3 CRL blocks, slight token/field changes (`lzax`/`lxax`), malformed end.
- **Dependencies:** CRL parser.
- **Integration role:** Fast CRL rejection path.
- **Risks:** Divergent behavior on tiny lexical changes.
- **Study notes:** Good for deterministic unit-style repro.

### `9e047fbd15ce1d8f05182e0b29d6c6d26dd69d76`
- **Purpose:** CRL mutation seed with encoding noise.
- **Important symbols/config:** Repeated CRL headers, altered mid-fields, Unicode replacement chars.
- **Dependencies:** CRL parser + byte handling.
- **Integration role:** Tests parser behavior with mixed encodings.
- **Risks:** Mis-handling of non-ASCII in token stream.
- **Study notes:** Pair with `9e03...` to isolate encoding effects.

### `9e1c81195cba29121554f171fbcdcc768adf2d4d`
- **Purpose:** Extremely repetitive CRL corpus entry.
- **Important symbols/config:** Many near-identical CRL blocks; tiny mutations (`vvvv` vs `vvnv`, `ww` variants).
- **Dependencies:** CRL parse loops.
- **Integration role:** Differential behavior from tiny byte flips across many repetitions.
- **Risks:** Path explosion and long runtimes.
- **Study notes:** Prime candidate for corpus dedup/minimization.

### `9e22f9f6ccd68d451101752ec5b3163cd8a42171`
- **Purpose:** Corrupted WolfSSL-like cert with duplicated internal chunks.
- **Important symbols/config:** Duplicated base64 segments, typoed OIDs/fields, truncated footer.
- **Dependencies:** Cert ASN.1 parser.
- **Integration role:** Tests parser recovery from internal duplication.
- **Risks:** Length/offset inconsistency handling bugs.
- **Study notes:** Useful for malformed-but-large cert path coverage.

### `9ed4a0e143abfa86edfae1b6cf302617df7d5fa3`
- **Purpose:** Mutated cert with trailing mixed marker text.
- **Important symbols/config:** Akamai-like cert body with field corruption + `END CTE...BEGIN X50`.
- **Dependencies:** Cert parse and post-block scanning.
- **Integration role:** Tests whether parser safely resumes after malformed footer.
- **Risks:** Footer parsing confusion leading to stale state.
- **Study notes:** Similar failure mode family to `95db...`.

### `9ef769fac2a5576eb3afdf6d0604d5d6b9d9dd12`
- **Purpose:** Very large noisy cert-marker stress seed with embedded cert body.
- **Important symbols/config:** Massive repeated `BEGIN CERTIFICATE` variants, binary zeros, one YaSSL-like body.
- **Dependencies:** PEM scanner and cert decoder.
- **Integration role:** Combined performance and correctness stress.
- **Risks:** O(n²) scanning, memory pressure, partial parse desynchronization.
- **Study notes:** Keep if it adds unique performance coverage.

### `9f1946221d7772ddc1652aa1aefd4bf6110284d8`
- **Purpose:** Short repeated CRL header chain.
- **Important symbols/config:** Multiple CRL blocks ending with bare `END`.
- **Dependencies:** CRL PEM import.
- **Integration role:** Basic malformed CRL sequence coverage.
- **Risks:** End-marker leniency.
- **Study notes:** Overlaps strongly with `a969...`.

### `9f45bcb4330bc3561c766faeea78f84522f18a12`
- **Purpose:** Mixed cert then huge CRL repetition seed.
- **Important symbols/config:** Full YaSSL-like cert, then repeated `BEGIN X509 CRL` fragments and malformed tags.
- **Dependencies:** Cert + CRL paths.
- **Integration role:** Transition testing from successful cert parse into malformed CRLs.
- **Risks:** Use-after-error state contamination.
- **Study notes:** Strong integration seed; high complexity.

### `9f9a56ef91acd652636ceaac6e46c9d0536464e3`
- **Purpose:** WolfSSL-like cert with noisy front/back matter.
- **Important symbols/config:** OID-like preface (`GFub:4d`, `MIIb:4d`) then mostly valid ECC cert and corrupted trailer.
- **Dependencies:** Cert parser with pre/post garbage.
- **Integration role:** Tests synchronization onto valid PEM amid noise.
- **Risks:** Scanner false starts on pseudo-markers.
- **Study notes:** Similar family to `ab64...`.

### `9fdff01ea22f2a379fb39409a7ce71d12c8c08f5`
- **Purpose:** Near-valid cert with duplicated subject fields and minor corruption.
- **Important symbols/config:** Repeated DN fragments, altered attribute tags, truncated `END CE`.
- **Dependencies:** Cert attribute parsing.
- **Integration role:** Semantic consistency checks during decode.
- **Risks:** Duplicate/malformed RDN handling bugs.
- **Study notes:** Useful for validation-layer edge cases.

### `a01f02de4416b6ea94a25957bb3e9f68e004498d`
- **Purpose:** Single near-valid Akamai-like cert mutation.
- **Important symbols/config:** Minor tag/value corruption; malformed final delimiter.
- **Dependencies:** Cert parser.
- **Integration role:** Baseline mutated-cert coverage.
- **Risks:** Acceptance of subtly invalid certs.
- **Study notes:** Good low-noise repro candidate.

### `a065ff0951d4cc09d26b6a4a1ec778e6d99cd908`
- **Purpose:** Large mixed binary seed with multiple partial cert/CRL regions.
- **Important symbols/config:** Embedded YaSSL/Akamai-like bodies, CRL snippets, many NUL runs.
- **Dependencies:** Entire trust-file ingestion stack.
- **Integration role:** End-to-end resilience stress for heterogeneous malformed content.
- **Risks:** Parser state leakage across distant segments; heavy resource use.
- **Study notes:** High-value but likely redundant; prioritize minimization.

### `a082d33dcaa75af1babaefeaf465cbf2e41741ec`
- **Purpose:** Hybrid WolfSSL cert + dense CRL mutation matrix.
- **Important symbols/config:** Alternating `BEGIN X509 CRL` with tiny byte tweaks and random cert fragments.
- **Dependencies:** Cert/CRL decoders, block iteration.
- **Integration role:** Cross-path stress with many near-duplicate malformed blocks.
- **Risks:** Loop/perf issues, inconsistent error unwinding.
- **Study notes:** Good for stress; likely dedup with `a68e...`.

### `a1913e7ed2b7a8801cedef0622869d202cd28a8b`
- **Purpose:** Mostly valid WolfSSL cert with small structural corruptions.
- **Important symbols/config:** Prefixed `C-----BEGIN X509 CRLert`, altered OID/extension lines, short `END C`.
- **Dependencies:** Cert parser extension handling.
- **Integration role:** Tests extension decoding tolerance.
- **Risks:** Mis-validated extensions; malformed SAN handling.
- **Study notes:** Nice medium-size mutation corpus entry.

### `a1b352ec904785c6b6cfb9208ac6a1159378efff`
- **Purpose:** Marker-noise cert seed with embedded YaSSL-like body.
- **Important symbols/config:** Repeated malformed `BEGIN CERTIFICATE` wrappers + one long payload.
- **Dependencies:** PEM sync and cert decode.
- **Integration role:** Noise-before-payload scenario.
- **Risks:** Inefficient scanning and false marker matches.
- **Study notes:** Overlaps with `9baf...`/`98f0...`.

### `a1cf32a71a0f2b7af67e1a6a9ce3818ba7feff1b`
- **Purpose:** CRL-focused seed with binary prefix and marker typos.
- **Important symbols/config:** NUL-prefixed text, repeated CRL blocks, typo `GVJvTTAVA`, truncated end.
- **Dependencies:** CRL parser.
- **Integration role:** Corrupted-token robustness.
- **Risks:** Parser behavior divergence on tiny token edits.
- **Study notes:** Compact but mutation-rich CRL sample.

### `a1f466c7315556fda9f69a8ffd31924a9cb03dc7`
- **Purpose:** Noisy near-valid cert mutation.
- **Important symbols/config:** Non-ASCII prefix; Akamai-like cert with moderate corruption; `END CERTIFICATE------`.
- **Dependencies:** Cert decode + footer handling.
- **Integration role:** Tests tolerance of extra delimiter dashes.
- **Risks:** Over-permissive PEM footer parsing.
- **Study notes:** Similar to `9dfc...`/`9ed4...`.

### `a2dad769d3b1f154a2d25d0824607f056350a484`
- **Purpose:** WolfSSL-style cert with subject/field mutations.
- **Important symbols/config:** Valid skeleton, altered org/country fragments, malformed end `END`.
- **Dependencies:** Cert parser and DN processing.
- **Integration role:** Semantic fuzzing of certificate subject fields.
- **Risks:** Incorrect normalization/validation of mutated DN values.
- **Study notes:** Useful for extension+DN validation checks.

### `a2e13e6276ac74989515e53018ad6b686d44633f`
- **Purpose:** Repeated CRL seed with evolving middle fields.
- **Important symbols/config:** `BEGIN X509 CRL` loops, mutations in date-like substrings (`2xMzA0`, `3xMzA0`), truncated end.
- **Dependencies:** CRL parser.
- **Integration role:** Differential parsing under small lexical shifts.
- **Risks:** Branch instability or hangs on specific mutated fields.
- **Study notes:** Good for bisecting CRL parser edge behavior.

### `a3dbeb34cb6497697d688c261c950abe272dfc8f`
- **Purpose:** Single long mutated Akamai-like cert seed.
- **Important symbols/config:** Many per-field mutations, wrong tags, slightly corrupted URLs/OIDs, malformed trailer.
- **Dependencies:** Cert ASN.1 and extension parsing.
- **Integration role:** Broad semantic corruption in one compact sample.
- **Risks:** Unexpected decode success with bad fields.
- **Study notes:** Strong candidate for targeted parser assertions.

### `a491deaddeaa9ab4c3a4c998470402a85936bc11`
- **Purpose:** Mixed header junk plus largely valid Equifax/RapidSSL cert body.
- **Important symbols/config:** Broken prefixes, then full PEM cert, corrupted trailing bytes.
- **Dependencies:** Cert parser with noisy prologue/epilogue.
- **Integration role:** Tests parser resync into valid cert after garbage.
- **Risks:** Incorrect start-of-block detection.
- **Study notes:** Useful positive/negative mixed scenario.

### `a4d0339d5f1e1b67274a5e1a7bd090acee51e179`
- **Purpose:** CRL repetition with punctuation corruption and abrupt cert token.
- **Important symbols/config:** Repeated CRLs, malformed `END C)`, stray binary, trailing `BEGIN CERTIFICATE`.
- **Dependencies:** CRL parser and next-block scanning.
- **Integration role:** Boundary-handling between malformed CRL and next token.
- **Risks:** Parser left in invalid state after malformed terminators.
- **Study notes:** Similar to `ac0e...`/`ab0d...`.

### `a58701d590b80ad9f0430fdc5070b404e0685cf9`
- **Purpose:** Minimal control-character fuzz seed.
- **Important symbols/config:** Sparse `BEGIN CERTIFICATE09`, long control-char runs, malformed end token.
- **Dependencies:** Pre-parse text handling.
- **Integration role:** Fast reject-path for non-printable-heavy input.
- **Risks:** Control-byte parsing assumptions.
- **Study notes:** Low-cost seed for sanitizer hardening.

### `a5d6c9c0c5cab7271a04aec0bc6b71f273e9b1d7`
- **Purpose:** Tiny delimiter-only corruption sample.
- **Important symbols/config:** `BEGIN X509 CRLC`, `END DDDD`, `BEGIN X509 CERTIFICATEDD`.
- **Dependencies:** PEM delimiter matcher.
- **Integration role:** Unit-size malformed marker handling.
- **Risks:** Accepting near-match tokens.
- **Study notes:** Good for strict token tests.

### `a684798708c7b84f8a5581be36c5ccd32a43aa77`
- **Purpose:** Sparse malformed marker seed with whitespace/control bulk.
- **Important symbols/config:** `BEGIN CERTIFICATE09 CER-----BEGIN X509`, large blank/control spans.
- **Dependencies:** Input scanning and token detection.
- **Integration role:** Tests behavior on mostly empty/whitespace corpus files.
- **Risks:** Inefficient scanning or unexpected EOF handling.
- **Study notes:** Likely low unique coverage unless scanner bug exists.

### `a68e452a668da9a98d2eaa5ed46470d8b6b47f12`
- **Purpose:** Extremely large certificate-marker storm with occasional structured fragments.
- **Important symbols/config:** Thousands of repeated `BEGIN CERTIFICATE`, OID-like injections (`2.5.29.15`), mixed noise.
- **Dependencies:** PEM scanner and block parser.
- **Integration role:** Maximum stress for tokenization throughput and robustness.
- **Risks:** Severe performance/path explosion; memory pressure.
- **Study notes:** Keep one such giant stress seed; dedup others.

### `a6ae0066ba8a27ddfaade1d57b9f8e309c20a57e`
- **Purpose:** Short malformed mixed-type seed.
- **Important symbols/config:** `BEGIN CERTIFICATE09`, `BEGIN X509 CRLTIFICATE`, heavy non-ASCII/control bytes.
- **Dependencies:** Token parser.
- **Integration role:** Quick malformed-header rejection coverage.
- **Risks:** Unicode/control handling bugs.
- **Study notes:** Similar utility to `9aa8...`/`a587...`.

### `a89dbb1ad1aa6c1369d4fd26c4012406cb1c550f`
- **Purpose:** Mixed CRL/cert seed with embedded YaSSL-like cert body.
- **Important symbols/config:** Prefixed `BEGIN X509 CRLTE`, then cert payload with mild corruption, malformed end.
- **Dependencies:** Type dispatch + cert decode.
- **Integration role:** Tests switching from CRL-like preface to cert parsing.
- **Risks:** Wrong parser selected from ambiguous markers.
- **Study notes:** Useful for marker disambiguation checks.

### `a9027d32a91fe58041c6e5715b555b173a4427a1`
- **Purpose:** Extreme length/token-run stress seed.
- **Important symbols/config:** Massive runs of `7`/`L`, occasional `BEGIN X509 CERTIFICATE/CRL` and `END`.
- **Dependencies:** Raw input scanning and delimiter search.
- **Integration role:** Performance and overflow-adjacent stress.
- **Risks:** Slow scanning, integer overflow in counters/offset math.
- **Study notes:** High perf value; low semantic value.

### `a96976783562ee52e7c66656ed2ee77b6ff05419`
- **Purpose:** Compact repeated malformed CRL sequence.
- **Important symbols/config:** Multiple `BEGIN X509 CRL`, `BEGIN X5`, malformed `END --X509L-`.
- **Dependencies:** CRL parser.
- **Integration role:** Standard malformed CRL corpus entry.
- **Risks:** Marker partial-match acceptance.
- **Study notes:** Likely overlap with `94ef...` and `9f19...`.

### `ab02f1f014d109135eeacaea6463c915812d0488`
- **Purpose:** Near-valid cert with date/header corruption.
- **Important symbols/config:** Full YaSSL-like body, slightly broken timestamps and headers, truncated end.
- **Dependencies:** Cert parser.
- **Integration role:** Medium-complexity cert mutation.
- **Risks:** Silent acceptance of invalid timestamps/fields.
- **Study notes:** Good semantic-failure seed.

### `ab0d213a81c23f2d1cff66fdb1577d11fad640b1`
- **Purpose:** CRL repetition with injected cert token and binary noise.
- **Important symbols/config:** Many CRL blocks, typoed marker (`CEIRQTCI...`), odd suffix with `BEGIN X509 CERTIFICATE`.
- **Dependencies:** CRL parser, marker switching logic.
- **Integration role:** Multi-marker corruption in one short file.
- **Risks:** State confusion at malformed block endings.
- **Study notes:** Strong targeted seed for tokenizer robustness.

### `ab64e3c3445b2f59a811bbe1c543b563d993b969`
- **Purpose:** WolfSSL-like cert with noisy prologue tokens.
- **Important symbols/config:** Prefix OID-like noise, mostly valid ECC cert, malformed footer.
- **Dependencies:** Cert parser.
- **Integration role:** Valid-ish cert after malformed front matter.
- **Risks:** Incorrect discard of valid block due to noisy preface.
- **Study notes:** Similar to `9f9a...`; keep one if redundant.

### `ac0efc9894b8c835155b38f45951fb93db423302`
- **Purpose:** CRL repetition seed with truncated/binary tail.
- **Important symbols/config:** Repeated malformed CRL headers, bad `END`, trailing `BEGIN CERTIFICATE--y...`.
- **Dependencies:** CRL parse + next-block scan.
- **Integration role:** End-of-file handling after malformed CRL.
- **Risks:** Tail parsing errors and incomplete-token handling.
- **Study notes:** Same mutation family as `ab0d...`/`a4d0...`.

### `ad5da6a4878f6092a380a9884755d54b3ffbf167`
- **Purpose:** Clean full certificate sample (baseline positive input).
- **Important symbols/config:** Proper PEM boundaries; complete RSA cert fields; no obvious fuzz junk.
- **Dependencies:** Normal certificate import path.
- **Integration role:** Control seed to ensure parser still handles valid certs.
- **Risks:** None intrinsic; mainly regression sentinel.
- **Study notes:** Keep as must-have baseline.

### `ad634bffbf15562c4bcb8d54f241af8217365e53`
- **Purpose:** Marker-noise + mostly valid WolfSSL cert + corrupted trailing stream.
- **Important symbols/config:** Long malformed `BEGIN CERTIFICATE` chain, coherent ECC cert body, extra appended garbage.
- **Dependencies:** PEM sync, cert decoding, continued scanning.
- **Integration role:** End-to-end robustness when valid cert is embedded in hostile stream.
- **Risks:** Parser desync and post-success corruption handling bugs.
- **Study notes:** High integration value; good candidate for crash repro if parser continues after success.

