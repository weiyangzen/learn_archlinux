# Research: sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/0d09cc4dfed9642fa5c3b9c27173dc02d14e931d

Source group: `group-026592-6536696576c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/00109d85aa404aac499510d6b08c8eec6bb1d074`
- **Purpose:** Seed for malformed PEM-certificate parsing in `gnutls_set_trust_file`.
- **Notable symbols/config:** Repeated/garbled `-----BEGIN CERTIFICATE-----` markers plus one partial Base64 body (yassl-like subject fields).
- **Dependencies/integration/risk:** Hits PEM boundary scanning + X.509 decode (GnuTLS/libtasn1); good for desync bugs where invalid prefixes still enter ASN.1 parsing.

### FILE `.../0015bf943cf168682593c54cb4bad8550e9a144a`
- Mixes binary noise, duplicate PEM starts, and one mostly valid EC cert block.
- Important pattern: valid payload embedded in hostile framing (`BEGIN CERTIFICATE`, `BEGIN X509 CERTIFICATE`, truncated end line).
- Exercises recovery from junk-to-valid transitions; risk area is over-read/state carryover between PEM blocks.

### FILE `.../0053d76b6073abede39a335370a5b5543374341d`
- Primarily a near-valid RSA cert with subtle field corruption.
- Uses clean PEM envelope, so parser proceeds deeper into ASN.1/certificate fields.
- Good structural seed for semantic validation paths (DN/time/extensions) rather than delimiter failures.

### FILE `.../00ec9f3efbf5b638d3f1d1987850b470a2b18b74`
- Heavy header mutation with repeated `BEGIN CERTIFICATE` fragments and one broken cert body.
- Key symbols: malformed `END` marker (`-----END 8KCE...`) and non-ASCII bytes.
- Targets resilience of PEM tokenizer and end-marker matching; risk is quadratic scanning or parser confusion.

### FILE `.../011199d1d18bd19fba21b3d113f5c01e805f46ec`
- Large hybrid corpus: garbage, fake CRL/cert headers, and a long near-valid cert payload.
- Includes CRL hints (`BEGIN X509 CRL`) and incomplete termination.
- Useful for cross-object confusion (CRL vs cert) and long-input stability (timeouts/memory pressure).

### FILE `.../01172396229ed82ab5f7ad246c16c3cc5678cf1e`
- Repetitive synthetic CRL stream with many near-identical blocks.
- Dominant symbols: `-----BEGIN X509 CRL-----` repeated thousands of chars, malformed close.
- Stresses loop behavior and duplicate-item handling; high risk for O(n²) parsing/runtime blowups.

### FILE `.../012286e9b567a1efeec0221c411a34374e46f344`
- Near-valid certificate with minor DN/text corruption and bad end marker (`END CEITE`).
- Preserves enough ASN.1 shape to drive deep cert decoding.
- Integration value: tests tolerant vs strict PEM trailer handling.

### FILE `.../025b57f7521e922ff9441d6aa74e8a7dd3b290fe`
- Very small CRL-like fragment with malformed base64 and abrupt `END`.
- Minimal seed focused on short-input edge handling.
- Good for early-exit correctness and avoiding undefined behavior on undersized buffers.

### FILE `.../037b071c3f824d65eb6d02e92b775b60f29b87e6`
- Composite of multiple mutated cert chunks and one embedded Akamai-style cert.
- Contains duplicated payload regions and broken PEM framing.
- Exercises parser re-entry and multi-block state reset.

### FILE `.../0476e635fb1ff980bc356490263ec1be59c50203`
- Long noisy prefix with one mostly valid EC cert and corrupted tail.
- Important marker: many fake `BEGIN CERTIFICATE` before real `BEGIN X509 CERTIFICATE`.
- Good for testing first-valid-block discovery amid extreme noise.

### FILE `.../053fe43c828432b9e3a0309924b8b268ca766b62`
- Mostly valid long RSA cert (TERENA chain style) with slight text corruption near URLs.
- Deep extension content (AIA/CRL/SAN) makes it a high-coverage semantic seed.
- Risks: extension parsing robustness, URL string handling, and long-field bounds.

### FILE `.../05887368cd24899548a89e19a5c4307dab570ebd`
- Near-valid cert with Korean DN fields and minor corruption.
- Keeps full-size body, useful for non-ASCII/locale-ish subject content paths.
- Integration role: charset/field parsing resilience under imperfect DER text fields.

### FILE `.../05a5330b0cce8d3a9934c9fcde1baf6aab522e21`
- Corrupted wrapper around a near-valid EC cert.
- Symbol highlights: binary bytes before headers and malformed SAN/extension lines.
- Good bridge seed from header fuzz into deep DER decode.

### FILE `.../06f865e2b6abf085a2eb3dc80c06de58f0ed5adb`
- Repeating synthetic CRL blocks with date-like mutations (`...DTE0MTE...`).
- Focuses on CRL parser’s tolerance to malformed but patterned base64.
- Risk: repetitive parsing loops and inconsistent CRL object lifecycle.

### FILE `.../07a06a3d0a67bcd0a37c2597af0df74350640797`
- Multi-repeat CRL corpus, includes slight per-block perturbations.
- Useful symbols: alternating `BEGIN/END C` fragments and duplicated sections.
- Study note: good candidate for dedup minimization; high structural redundancy.

### FILE `.../07c63f24b19f46a0e4b61415fa9e94808380d987`
- Tiny malformed sample with broken `X500 CRL` token and control chars.
- Pure syntax-failure seed (no meaningful DER payload).
- Valuable for front-end parser hardening and fast rejection logic.

### FILE `.../092de110d5a08eaea08a5bdb413ab24d14757b09`
- CRL-focused repeated pattern with altered `END CRLoE`.
- Emphasizes malformed trailers and token boundary ambiguity.
- Risk surface: incorrect termination detection and stale buffer reads.

### FILE `.../0959caef06a0a66670096f7a862483b5195072e4`
- Extremely long repetitive CRL noise with many near-duplicate blocks.
- Includes random token mutations (`X790067... CRL`, mixed `END --X509L`).
- Strong stress seed for parser performance and memory safeguards.

### FILE `.../0994b79e2cd317c8d0cbccc34e0b4c25985e29d4`
- Near-valid wolfSSL-like cert with several field typos and truncated `END`.
- Drives deep cert parsing while checking graceful failure at close marker.
- Useful for semantic-field corruption handling.

### FILE `.../0a7983a16ef49a54c17d496cec007ec881f4622a`
- Repeated CRL pattern with timestamp-like mutations and malformed joins.
- Strongly patterned input for deterministic parser-state fuzzing.
- Risk: repeated partial matches causing expensive scanning.

### FILE `.../0afd2a7f75e8bff6b6b8edf2f50c4146421dd206`
- Mixed cert/CRL gibberish with one mostly valid EC cert block.
- Includes many fake headers and cross-contaminated payload fragments.
- Integration role: validates robustness when multiple object types collide in one blob.

### FILE `.../0c387e181ca8f3fe24ee3b3743236290dfa8aff4`
- Near-valid Akamai-style cert with corrupted subject/issuer fields.
- PEM framing mostly intact; DER field corruption is central.
- Useful for deep validation error paths and extension parser safety.

### FILE `.../0cb5d8fafa5a69cbce6afeced7819047e15b0618`
- Short repeated CRL sequence with slight payload mutations.
- Good for deterministic reproduction of CRL parse failure modes.
- Low complexity seed; good baseline for minimization suites.

### FILE `.../0cd32404738aa6e84a387e2d0eba548d3c6f05a2`
- Corrupted wrappers plus largely valid EC cert.
- Maintains enough structure for deep parse after noisy prefix.
- Exercises transition from invalid framing into valid ASN.1.

### FILE `.../0d09cc4dfed9642fa5c3b9c27173dc02d14e931d`
- Contains a mostly valid RSA cert (softwareplumbing-like) with prepended garbage.
- Tests parser ability to recover and parse legitimate cert after malformed lead-in.
- Risk focus: incorrect offset tracking and extension parsing post-recovery.

### FILE `.../0de800a5f61588596ef654ce1f913502b2066d62`
- Compact CRL repetition with minor character-level changes.
- Targets CRL entrypoint robustness for short malformed corpora.
- Good seed for quick front-path mutation expansion.

### FILE `.../0f789dcb05218640a79284e3617001a38b9c22b0`
- Hybrid: garbage + long near-valid Thawte-style cert.
- Multiple malformed `BEGIN/END CERTIFICATE` sequences before true payload.
- Good for testing parser synchronization under mixed-quality segments.

### FILE `.../0fc727d266eec9dcfb96cfa6c198937a67ad1e77`
- Repetitive CRL sample with encoding glitches and truncated separators.
- Patterned mutation around date-like substrings.
- Stresses robust CRL chunk boundaries and error unwinding.

### FILE `.../103b324054114ff723c39e979fcfbc0548e2c407`
- Repeats same certificate multiple times with hash-like textual separators.
- Includes one truncated tiny cert block (`M00=`) at end.
- Useful for multi-cert file semantics: repeated trust entries, duplicate detection, partial tail handling.

### FILE `.../1121988859983f7329ab0c6189593281eb5d7fa2`
- Long repetitive CRL stream with token drift (`GIN X5`, `TKAVL`, etc.).
- Designed to keep parser in repeated near-match cycles.
- High utility for performance regression detection.

### FILE `.../1168394b9c4adbcd3ad3b21a66701c061398552f`
- Moderate-size repeated CRL corpus with varied corruption per block.
- Exercises parser resilience to small delimiter/token perturbations.
- Good mutation base for CRL-only crash reproduction.

### FILE `.../12a23c054d8af0557c2fd3d409274177e1e712c5`
- Tiny mostly-binary malformed cert/CRL marker sample.
- No meaningful DER payload; pure syntax-edge case.
- Helps ensure immediate, safe rejection.

### FILE `.../1350dcae06a49a39d6731d86c1a15ff642492d2a`
- Near-valid cert with substantial DN/field corruption and mixed noise.
- Keeps deep ASN.1 shape while mutating semantic fields.
- Useful for robustness of name/extension decode paths.

### FILE `.../14084b8eab1d7492ef9cb59381ff0135a22d173a`
- Massive repeated fake-PEM stream with little coherent DER.
- Strong tokenizer stress input (delimiter floods, malformed prefixes).
- Risk: excessive CPU/memory during marker scanning.

### FILE `.../14e8657148e2e691b34578e67cb54cb1da9d208d`
- Valid-looking long cert body embedded with heavy noise and tail garbage.
- Combines extension-rich cert data with random binary fragments.
- Good for parser hardening against mixed trusted/untrusted segments.

### FILE `.../1566f3bcd349adbe658fcfe692fdbbe6db9386ad`
- Sparse content with huge whitespace/newline/control-character spans.
- Minimal semantic data; mostly malformed `BEGIN X509 CRL` text.
- Valuable for whitespace/control-char handling and allocation safety.

### FILE `.../15b19ab19c264d2723ccad974a6fa946d1606347`
- Ultra-short malformed combo (`BEGIN CERTIFICATE` + `BEGIN X509 CRL` + `END`).
- Focuses on parser behavior with almost no payload.
- Good canary for empty/near-empty crash regressions.

### FILE `.../162e402436de52302e09e36d52f3f2a3ad6ae58c`
- Near-valid wolfSSL-style cert with subtle corruption and truncated end.
- Deep path coverage from mostly correct ASN.1.
- Useful for detecting strictness regressions in cert validation frontend.

### FILE `.../17747955b65d0782af0707a420698c26304f50ae`
- Very mixed corpus: synthetic PEM noise plus embedded real cert chains (Equifax/Yahoo-like).
- Includes binary chunks and malformed repeated templates.
- High integration value: broad parser-state exploration across multiple cert objects.

### FILE `.../17ab056fa5dea5a7734cf27e6d7dac6ee15baead`
- Repeated malformed certificate wrappers around one mostly valid EC cert.
- Frequent control-char bursts and duplicated blocks.
- Good for stress-testing repeated recovery and dedup logic.

### FILE `.../17ee01a02d578ed543b2bc7a1cdea12880f74784`
- Near-valid Akamai-style cert with issuer/subject field corruption.
- Preserves coherent structure for deep decode.
- Useful for semantic field-validation and robust error reporting.

### FILE `.../1836ab981496bcf3bf36ac6693e5bd2d30924824`
- Composite sample with multiple cert species (wolfSSL-like + Akamai-like) and noisy separators.
- Contains interleaved malformed and near-valid segments.
- Strong for testing multi-certificate file parsing order and failure isolation.

### FILE `.../1846fba9c4cd58a58e8ed9f6989befe8c2c2e02e`
- Mostly valid yassl-like cert with minor date/field corruption and truncated end marker.
- Good deep ASN.1 seed with small perturbations.
- Risks: off-by-one in date parsing and trailing marker handling.

### FILE `.../18b51648e7762e127f7bb4c0444f8b363af5835c`
- Binary-heavy malformed data with cert/CRL keywords.
- Primarily non-decodable; tests robust rejection.
- Useful for preventing crashes in preprocessing/tokenization stages.

### FILE `.../18cf27ea17ac2382036fce9e5ca1422ed77c6331`
- Near-valid Akamai-style cert with several mid-field corruptions.
- ASN.1 body mostly intact; end marker partially corrupted.
- Good coverage of certificate semantic parsing error paths.

### FILE `.../18d73de47b9532d4158c7faa1ce75a3d775fd6f2`
- Near-valid EC cert with extension keyword mutations (`UdEg` etc.).
- Drives parse into extension decoding before failure.
- Useful for extension-specific robustness checks.

### FILE `.../18dc5b8cdf3882f212e256e9f8c58c54349c6d0d`
- Mixed sample containing an Equifax/GeoTrust-like cert block plus noise.
- Has abrupt transitions from random text to valid DER payload.
- Integration role: checks parser sync/unsync transitions and multi-block trust file behavior.

### FILE `.../18e7381c4e192420c75b8412eebb9bad4dcf833c`
- Short repeated CRL corpus with slightly altered token sequences.
- Good for CRL decoder front-path and malformed end handling.
- Low semantic complexity; high value for quick fuzz iterations.

### FILE `.../19c1fbe34286fbdeb692bbc095ace7081635d296`
- Valid-like cert body with extra hash-like suffix after `END`.
- Tests parser reaction to trailing garbage after successful cert parse.
- Important for trust-file line scanning and residual-buffer handling.

### FILE `.../1b23933309ca675dcbca70ad042344897ab5aacf`
- yassl-like cert under `BEGIN X509 CERTIFICATE` wrapper with malformed trailer text.
- Good hybrid of mostly-correct DER and wrong PEM envelope.
- Exercises envelope/object-type mismatch handling.

### FILE `.../1b2cdea73d82e0cbabe09fb9462a7f1420708c2c`
- Near-valid Akamai-like cert with slight CN/field mutation and wrong end marker.
- Deep decode likely reachable.
- Useful for strict parser behavior around DN syntax anomalies.

### FILE `.../1b803eb872e997b45fbe44753d2983d4eb693a45`
- Similar to 00109: dense fake PEM headers plus partial cert body.
- Key stressor: repeated malformed `BEGIN CERTIFICATE-Z...` tokens.
- Useful for delimiter parser hardening and avoiding pathological scans.

### FILE `.../1c144961ae0e7e780aa5c87a004175eaad296bcd`
- Extremely noisy/binary-heavy stream with occasional valid-like Akamai cert chunk.
- Many repeated micro-fragments of cert headers and base64.
- Good for resilience under fragmented token storms.

### FILE `.../1db08a45b33568e471ef7e528239bb96cd69ac2d`
- Near-valid Akamai-like cert with strongly corrupted subject values.
- Preserves enough structure for deep parse + failure.
- Useful for semantic-field parser safety.

### FILE `.../1ddb448aaef9253f7c772135342dbcdffa2b9b00`
- Duplicate/concatenated cert with noisy wrappers and malformed times.
- Good for multi-certificate concatenation edge cases.
- Risks: parser state leakage between adjacent malformed certs.

### FILE `.../1eaab26d676c38e8f37f089f524d575f95dff1c4`
- Large repetitive CRL stream with inserted malformed control tokens.
- Dominated by near-identical `BEGIN X509 CRL` payloads.
- High value for performance and termination condition robustness.

### FILE `.../204640c10dd6795d716ade5669097b2a6068f731`
- Noisy prefix/suffix around mostly valid EC cert body.
- Includes many fake cert headers before real payload.
- Good for tokenizer resilience and deep decode transition tests.

### FILE `.../20692ca6ff8e65107175f5cbcbbc8899134b3080`
- Similar to 204640 but with different character-level mutations in body/headers.
- Keeps deep-parse capability through mostly intact cert body.
- Useful for differential behavior between close malformed variants.

### FILE `.../207778b5ae6e952acc48997ad00654f190f12e2e`
- Repeated synthetic CRL blocks with structured date-like mutations.
- Targets CRL parser on medium-length repetitive malformed inputs.
- Good for detecting parser branching instability.

### FILE `.../2078fb4d4838f04dcab5ed29de260f0dd7ae2051`
- Long noisy preamble and one mostly valid EC cert payload.
- Frequent bogus header forms (`BEGI&N`, `CERTIFICATEDD-:-`).
- Strong seed for robust header normalization and fallback parsing.

### FILE `.../20cfc5b99930b946c10d468ac63f2709621ce3e9`
- Extensive repeated CRL corpus with mutated chars and occasional null bytes.
- Useful for throughput and memory-safety tests in CRL path.
- Risk: long-loop behavior and malformed block boundary handling.

### FILE `.../2122881cefd89dc5dc3171f773a902329a732d11`
- Corrupted framing with one mostly valid EC cert block.
- Blends binary prefix bytes and truncated suffix.
- Good for fuzzing parser recovery from mixed binary/text boundaries.

### FILE `.../217c525d390d1ecd8ff44944a4216e3c81ecd20b`
- Near-valid Akamai-like cert with strong subject corruption.
- Maintains DER depth while violating field contents.
- Useful for semantic validation and error-path coverage.

### FILE `.../21aed14ae41f6bb541e1a3ecdabc98c656a6640a`
- Short CRL repeats with clean `BEGIN` and minimal trailing corruption.
- Good baseline CRL malformed seed (lower noise than others).
- Useful for stable reproductions when minimizing crashes.

### FILE `.../22a9483bdad55ad2a53c02f204c30d20fa22b757`
- Corrupted wrappers around near-valid Akamai-like cert.
- Includes malformed attribute encodings in subject/issuer.
- Exercises cert field parsing with semi-realistic chain-like structure.

### FILE `.../2387317377bfd8465f6a93186096135dff4db8f6`
- Near-valid wolfSSL-style EC cert with mild field mutations.
- Keeps extension-heavy content and mostly proper base64.
- Good for deep semantic parser coverage.

### FILE `.../26bc54dba1d3169a5ad0e283fa7c474cb511aa21`
- Starts as near-valid cert then devolves into massive delimiter-flood noise.
- Hybrid seed for deep parse followed by heavy tokenizer stress.
- Risks: parser not resetting after partial successful object.

### FILE `.../27212da0bb0d6ce71e043ba02577f663ad17e790`
- Repetitive CRL pattern with minor byte-level variants (`05Lzax`, `10Lzax`).
- Useful for deterministic CRL parse-edge exploration.
- Good candidate for corpus dedup/normalization studies.

### FILE `.../274c0759ade7869c93d4f61761276fda1a1c5186`
- Mostly valid Akamai-like cert with multiple field substitutions.
- Preserves full cert length and extension presence.
- Useful for deep parse failures tied to DN/value corruption.

### FILE `.../277396d9747ae3eaa01cc15793a021aeff4498a3`
- Minimal malformed token trio (`BEGIN CERTIFICATE`, `BEGIN X509 CRL`, broken end).
- Pure tokenizer/front-end reject case.
- Important for fast-fail correctness and no-crash guarantees.

### FILE `.../27d354096ae30ab7f6842d83f3780e1d7ee973b5`
- Mostly valid yassl-like cert with targeted mutations in subject/pubkey/signature lines.
- Full-body seed suitable for deep decode.
- Risks: subtle acceptance differences from baseline valid cert.

### FILE `.../29cf5f97f686ffaa0c280e1606f9ff56ad658b3c`
- Mixed garbage plus long near-valid Thawte-style cert and trailing CRL hints.
- Cross-object contamination (cert content + CRL marker tail).
- Good for parser boundary confusion between object types.

### FILE `.../2a7c767bc73122a6f836ff75f6c99bd26752ed88`
- Very short binary-noise sample with partial cert markers only.
- No coherent DER; syntax-edge rejection test.
- Helps catch crashes in pre-parse normalization.

### FILE `.../2b275e0bb6afd01b38b95c5b415fa6fa0e3d80d2`
- yassl-like cert under `BEGIN X509 CERTIFICATE` with date/body mutations.
- Deep parse possible despite mild corruption.
- Good for mutation growth around cert validity/pubkey fields.

### FILE `.../2bab02926467db4f99dff56c986c5393e3552dd5`
- Repeated synthetic CRL blocks with structured offsets and token drift.
- Useful for CRL parser fuzzing with semi-regular malformed grammar.
- Risk: repetitive branches masking rare bugs unless diversified.

### FILE `.../2bc52243fb843be0a842ae20e9a694e9065e3744`
- One of the cleanest near-valid Akamai-like cert samples in this batch.
- Mostly intact PEM and DER, minimal corruption.
- Serves as anchor seed for deep semantic paths and mutation baselining.

### FILE `.../2c21af9397685cb7762cc4ab01660534b33dba11`
- Repetitive CRL data with small token mutations (`VvTZAV`, `--TAk`).
- Medium-size stress for CRL token parser.
- Useful for branch-coverage expansion around tolerant parsing logic.

### FILE `.../2e8d25a4b7e29d084149e60372baccb4e528e4c5`
- Cert/CRL prefix noise plus mostly valid yassl-like cert body.
- Key mutation: mixed separators (`/`, `-Z4`, `BEGIN X509 CERTIFICATEF`).
- Good for compatibility edge cases in PEM header recognition.

### FILE `.../2f853aa0eaf2a23b427607bf1fb3bfe87c53f31f`
- Tiny malformed binary sample with partial `X509 CERTIFICATE`.
- No meaningful payload; front-end rejection-only.
- Useful for guard-rail testing (no out-of-bounds on tiny buffers).

### FILE `.../2fe4f9190f6fa829d6fed370222a2e4e90a193c0`
- Mostly control characters and fragmented markers.
- Includes malformed `BEGIN CERTIFICATE`/`BEGIN X` segments and huge whitespace.
- Tests parser robustness under non-printable-heavy inputs.

### FILE `.../308780d9ded4cdb48bece4f4bb1cf25e9906d0aa`
- CRL-repeat sample with malformed start and repeated `END CRLoE`.
- Good for malformed trailer handling in CRL mode.
- Useful as smaller alternative to very large CRL floods.

### FILE `.../30a75ea599d61360fafbb84ac2151bcba33078c5`
- Short CRL input with one explicit mid-token corruption (`TJ7VL`).
- Focused on checksum-like random mutation in otherwise patterned body.
- Good for precise regression reproduction.

### FILE `.../31382c11c587c05362ed4bfbddf35fc246eb3bd9`
- Near-valid Akamai-like cert; modest field corruption but coherent structure.
- Suitable for deep parse/extension handling.
- Important baseline for cert-path fuzzing in this corpus slice.

### FILE `.../314717c0ad6771b89cc543796a1e55c43b3c5631`
- Very short synthetic CRL-like payload with malformed base64.
- Minimal semantic data; exercises quick error exits.
- Useful to validate no-crash on malformed `MII...` stubs.

### FILE `.../31c8d22ff2eaaac27850237b65e29c595f6b0552`
- Highly mixed corpus with many fake cert stubs and one long valid-like cert chain.
- Contains certificate metadata-like text and binary null regions.
- Strong integration seed for parser-state churn across many pseudo-objects.

### FILE `.../332d59ff03ce5b0628bce953522ab3445928c90b`
- Repetitive CRL blocks with date/offset mutation variants.
- Good for deterministic branch coverage in CRL decode routines.
- Study note: structurally similar to other CRL repeats; dedup likely possible.

### FILE `.../3333e5475724242468a712339e84f9978053ebc7`
- Corrupted wrappers around near-valid EC cert plus extra noise suffix.
- Mixes high-noise prefix with deep-cert content.
- Useful for transition from junk scanning to deep ASN.1 parse.

### FILE `.../3377d980d315a49e6b0d6ce540ad1946a334ce81`
- Notable adversarial string injection payload (`$(xcalc)`/`;xcalc`) inside malformed cert text.
- Also contains near-valid Akamai-like cert body amid heavy corruption.
- Critical study point: ensure fuzzer target treats input purely as data (no shell/log command injection paths).

### FILE `.../33effd5a56b2d005db048efbc7008ce20126770f`
- Repeated CRL template with small token/value mutations.
- Focuses on CRL parser robustness over medium-sized repeated malformed inputs.
- Useful for targeted CRL path triage.

### FILE `.../345c329f42802af8db672a28eb315b5c47da8b4a`
- Corrupted prefix/suffix around a mostly valid wolfSSL-like EC cert.
- Preserves deep parse opportunities while adding boundary noise.
- Good seed for validating parser reset between malformed and valid segments.

### FILE `.../35915423817bc7f4e7820f478610bca318b7ece5`
- Very short CRL sample with abrupt transition into `MMg=` fragments.
- Minimal but useful for incomplete-base64 handling.
- Tests robustness of tiny malformed CRL parsing.

### FILE `.../36927ab563571d5bdd53d71d9a1fe07106c877c6`
- Extremely large control-character flood with sparse `BEGIN X509 CRL/CERTIFICATE` tokens.
- Primarily stress/performance and memory-safety seed.
- High-risk class: pathological scanning, allocator pressure, timeout potential.

### FILE `.../3802dcb5a5dbd4dc54a15a906f6fcf6d12b7d291`
- Corrupted framing + mostly valid EC cert body.
- Similar family to other wolfSSL-like seeds; useful for mutation neighborhoods.
- Good for deep parse while preserving delimiter mutation context.

### FILE `.../38fc93acaf0e56a4fe30a8963276430df93145c5`
- Repetitive CRL stream with alternating subtle mutations (`ABv`/`BAv`, token swaps).
- Medium-large stress sample for CRL token parser.
- Useful for identifying fragile assumptions in repeated malformed inputs.

### FILE `.../395ad8f5841aba1e0b7f3090952ceec25ce49418`
- Large mixed-object fuzz seed: cert floods, repeated headers, and embedded cert body.
- Crosses multiple corruption modes (delimiter storms, mid-body mutations, concatenations).
- Strong integration role for end-to-end trust-file parser hardening.

### FILE `.../39986161769ace29a218b977f68f8ea84e88d461`
- Tiny malformed terminator-focused sample (`BEGIN/END` clashes for cert/CRL).
- No usable DER payload; parser-front-end rejection case.
- Good smoke-test seed for safe handling of contradictory markers.

