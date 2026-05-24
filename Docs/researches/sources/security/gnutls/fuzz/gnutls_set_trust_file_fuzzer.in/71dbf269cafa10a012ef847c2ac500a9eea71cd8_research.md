# Research: sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/71dbf269cafa10a012ef847c2ac500a9eea71cd8

Source group: `group-026595-7503de3ff09e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `64e552f86964a9ab40124970bf594947d575142a`
- **Purpose:** Mixed PEM-certificate seed with heavy header corruption to stress `gnutls_set_trust_file` PEM scanning/resync.
- **Important symbols/config:** Repeated `-----BEGIN CERTIFICATE-----`, `BEGIN X509 CRL`, malformed `END`, partial Base64 from a yassl-style cert body.
- **Dependencies/integration:** Exercises PEM tokenizer, Base64 decoder, X.509 DER parser in GnuTLS trust-file load path.
- **Risks/study notes:** Good for delimiter-recovery coverage; likely redundant with other yassl-corruption seeds.

### `6511b7e23cc3448ff9698b92df84027b25d7b0bc`
- **Purpose:** Near-valid Akamai-chain leaf cert with truncated footer.
- **Important symbols/config:** Proper PEM header, long RSA cert body, broken trailer `-----END CE`.
- **Dependencies/integration:** Hits normal cert parsing then error path at end-marker validation.
- **Risks/study notes:** Useful “almost-valid” boundary case for late-failure handling.

### `65a079dc971af7678336e07cfbba783eed85ea36`
- **Purpose:** Very noisy multi-certificate/CRL mashup to maximize parser state transitions.
- **Important symbols/config:** Many malformed `BEGIN` tokens, embedded NUL/non-UTF8 bytes, fragments of Google cert chain.
- **Dependencies/integration:** Drives PEM scanner, binary-safe input handling, ASN.1 parser robustness.
- **Risks/study notes:** High CPU/time potential due to repeated garbage sections.

### `65b22798a3815a32fa6fc0402339dd0e36facc7d`
- **Purpose:** Akamai cert mutation with random byte flips in subject fields and markers.
- **Important symbols/config:** Starts with binary junk, mostly intact PEM body, malformed suffix `-----END CTE-----BMGIN...`.
- **Dependencies/integration:** Cert parser + delimiter validation + post-parse trailing-garbage handling.
- **Risks/study notes:** Good for corrupted DN/extension parsing paths.

### `6609e19edea66818a5c8d713d2a8977c232b5fe9`
- **Purpose:** Single yassl-style cert with subtle field/data corruption.
- **Important symbols/config:** `BEGIN CERTIFICATE` + `BEGIN X509 CERTIFICATEF`, mismatched date-like fields, `-----END 4`.
- **Dependencies/integration:** PEM parser and DER semantic validation (time/field sanity).
- **Risks/study notes:** Targets “syntactically parseable, semantically bad” branch.

### `665ac26118b3f4d42e267642bd4e0440a52f36f2`
- **Purpose:** Minimal short malformed PEM seed.
- **Important symbols/config:** Tiny body `MIIAFz...`, abrupt `-----END`.
- **Dependencies/integration:** Early-reject path in PEM/body-length checks.
- **Risks/study notes:** Good cheap smoke seed for fast triage regressions.

### `66e210bf1932bcf7f7a7c46b5f068fa9c03c61f2`
- **Purpose:** Synthetic CRL repetition corpus for repeated partial parses.
- **Important symbols/config:** Many `BEGIN X509 CRL` blocks, repeated `MIIAQT...` payload, broken ends.
- **Dependencies/integration:** CRL PEM recognition in trust-file loader (even if unsupported for trust anchors).
- **Risks/study notes:** Potential quadratic behavior from repetitive near-matches.

### `67c2a6b84efe6527afa26105fa8a22ba2f8af99b`
- **Purpose:** Compact repeated-CRL malformed input.
- **Important symbols/config:** 3 repeated CRL entries, typo-heavy payload, malformed end token.
- **Dependencies/integration:** Fast path for multiple-object iteration in one file.
- **Risks/study notes:** Useful for loop termination and “continue after failure” logic.

### `682dd6240c9376c2154e377be9c6608dbeb6a40e`
- **Purpose:** Two-CRL malformed sequence with truncated ending.
- **Important symbols/config:** `BEGIN X509 CRL` repeated; incomplete final `-----END`.
- **Dependencies/integration:** Multi-object parse loop with EOF-in-object condition.
- **Risks/study notes:** Good EOF boundary case.

### `68419140112cf0dd1dc334fa85ed22e1feae53eb`
- **Purpose:** Extremely long CRL-repetition stress seed.
- **Important symbols/config:** Hundreds of repeated CRL-like blocks with minor token drift.
- **Dependencies/integration:** Input scanning and repeated decode attempts under large files.
- **Risks/study notes:** High runtime/memory pressure; dedup may be warranted if coverage overlaps.

### `689eeca9c6a3d203fff50ef2838954a4168c78c5`
- **Purpose:** Mostly valid Thawte-issued cert with malformed wrapper/footer.
- **Important symbols/config:** Legit-looking PEM body, prefixed noise, `-----END` truncated.
- **Dependencies/integration:** Deep cert parse + cleanup/error on trailer mismatch.
- **Risks/study notes:** Valuable for realistic cert extension handling paths.

### `68b07b111c5d90addd36f8cf9f421f3bbe861e35`
- **Purpose:** Short CRL mutation with date-like bytes injected.
- **Important symbols/config:** Two CRL blocks, altered middle tokens (`Fw0...`-like patterns), malformed end.
- **Dependencies/integration:** CRL payload parser and malformed date/field decoding.
- **Risks/study notes:** Good targeted mutation for time-field parsing edge cases.

### `694968c65188a1a917327ef220c747383fc48bff`
- **Purpose:** ECC cert seed with header noise and internal corruption.
- **Important symbols/config:** `BEGIN X509 CERTIFICATEFICATE`, valid-looking EC cert base64, corrupted email/subject segment.
- **Dependencies/integration:** ECDSA cert decode paths in ASN.1/X.509.
- **Risks/study notes:** Keeps algorithm-diversity vs RSA-heavy corpus.

### `697ff1281a7567d04717e754b37967711cedc74d`
- **Purpose:** Large realistic RSA cert chain leaf with rich extensions.
- **Important symbols/config:** Long PEM with many AIA/CRL/policy extension URLs; truncated `END CE`.
- **Dependencies/integration:** Deep extension parsing and long-field handling.
- **Risks/study notes:** Strong semantic coverage; expensive parse candidate.

### `69a4a04525c371f90bdcf4a59b168e80a5871ff0`
- **Purpose:** CRL repetition with inserted binary and mutated OID-ish chunks.
- **Important symbols/config:** Multiple `BEGIN X509 CRL`, non-ASCII bytes, malformed `END --END -`.
- **Dependencies/integration:** Binary-safe tokenization and repeated object recovery.
- **Risks/study notes:** Good for robustness against mixed encoding input.

### `6a21e7047ae01fd23be53afa7ffce1dd5bf71eaf`
- **Purpose:** Mega mixed seed combining cert flood + CRL + one Akamai cert body.
- **Important symbols/config:** Massive malformed `BEGIN CERTIFICATE` spam, embedded valid PEM fragment.
- **Dependencies/integration:** Long-file scanner, object boundary recovery, mixed object-type handling.
- **Risks/study notes:** High stress; likely useful for timeout/complexity checks.

### `6b2aa4cbaf9968e0b65bed5e43650e468b3b8caf`
- **Purpose:** Akamai cert with subtle mutated DN and end marker.
- **Important symbols/config:** Mostly valid PEM, field typos (`MO2Ds` etc.), `-----END ICATE-`.
- **Dependencies/integration:** Cert parser tolerance and precise error reporting branch.
- **Risks/study notes:** Useful differential against cleaner Akamai seeds.

### `6b33d2214763b2d0dddd4b14763257356a3368ef`
- **Purpose:** Binary-heavy malformed corpus stressing non-text handling.
- **Important symbols/config:** NUL-filled blocks, random punctuation, occasional `BEGIN X509 CRL/CERTIFICATE`.
- **Dependencies/integration:** Trust-file loader’s binary input path and defensive bounds checks.
- **Risks/study notes:** High crash-finding potential in string/length assumptions.

### `6b4f45d9e53cb5c13ffd20504197eb646d535666`
- **Purpose:** yassl cert fragment with leading/trailing random text.
- **Important symbols/config:** Partial base64 preamble, malformed headers, mostly parseable cert body, binary trailer.
- **Dependencies/integration:** Recover-from-noise before valid object extraction.
- **Risks/study notes:** Good for scanning robustness and false-positive delimiter detection.

### `6b9f231cc9117b389edf1bdd31f9ad9aa125a6d5`
- **Purpose:** Minimal entropy/noise marker fuzz case.
- **Important symbols/config:** Corrupted `BEGIN CERTIFICATE`, `BEGIN X509 CERTIFICATE`, mostly non-printable junk.
- **Dependencies/integration:** Early token mismatch handling.
- **Risks/study notes:** Very low semantic depth; mostly lexer hardening.

### `6bb3dbe397561f26fdc398e0b9c426c63f9c9aa3`
- **Purpose:** Mixed garbage with one embedded valid Equifax-style cert.
- **Important symbols/config:** Corrupted PEM prefixes + full `MIIDZz...` cert + trailing truncation.
- **Dependencies/integration:** Parser recovery to valid block after junk.
- **Risks/study notes:** Valuable “find-good-block amid garbage” scenario.

### `6c750ab37fdc9a2d892efe55059a10f7e1f608b3`
- **Purpose:** yassl cert mutation with header/footer damage.
- **Important symbols/config:** Valid-looking body with field corruption; broken trailer (`-----END C4...`).
- **Dependencies/integration:** Normal decode then failure on structural closure.
- **Risks/study notes:** Similar family to 6609/704f; possible dedup candidate if coverage overlaps.

### `6ebab7b96bce14b9b74e34335561f14ed3356d45`
- **Purpose:** Large CRL-repetition with moderate token mutation.
- **Important symbols/config:** Many `BEGIN X509 CRL`, variants like `BEGIN X5:9 CVL`, duplicated blocks.
- **Dependencies/integration:** Looping parse with malformed variant token checks.
- **Risks/study notes:** Good for parser state-machine drift tests.

### `6ee9a3fb07021f5050ad3c679d9c455b5bec2ad0`
- **Purpose:** yassl-like cert with slight date/subject corruption.
- **Important symbols/config:** Prefix has duplicate `BEGIN`, body mostly valid, truncated `-----END`.
- **Dependencies/integration:** Cert decode + malformed beginning token normalization.
- **Risks/study notes:** Useful for parser ambiguity around adjacent headers.

### `70041f442c38cb8da60328fdab01b85c3ad2720f`
- **Purpose:** Repeated CRL sequence with changed inner payload bytes.
- **Important symbols/config:** Several `BEGIN X509 CRL`, mutations in base64-like segment, incomplete final end.
- **Dependencies/integration:** Multi-record iteration and error isolation per record.
- **Risks/study notes:** Good for “continue-after-error” behavior.

### `70252ed61113a98aab285aa306002e48e7de276c`
- **Purpose:** ECC cert with prepended noise and field corruption.
- **Important symbols/config:** `BEGIN X509 CERTIFICATEE`, mostly valid EC cert, malformed trailing marker.
- **Dependencies/integration:** EC key/cert decode path with damaged DN/issuer fields.
- **Risks/study notes:** Maintains algorithm breadth and noisy-prefix handling.

### `704f4e3e26c567788989a8df0d615cd44702d6a8`
- **Purpose:** yassl cert mutation with moderate in-body byte errors.
- **Important symbols/config:** Dual `BEGIN CERTIFICATE`/`BEGIN X509 CERTIFICATEF`; malformed `END 711`.
- **Dependencies/integration:** Detects parser tolerance boundaries for minor base64 corruption.
- **Risks/study notes:** Another near-valid/fail-late sample.

### `71172579160ec93f47a941026853df54ced00090`
- **Purpose:** Extremely long CRL-pattern repetition stress file.
- **Important symbols/config:** Repeated `Ct--VvTJAVL-----BEGIN X509 CRL...` motifs many times.
- **Dependencies/integration:** Large-input scanning and repeated failure handling in a single file.
- **Risks/study notes:** Strong complexity stress; likely high redundancy.

### `71dbf269cafa10a012ef847c2ac500a9eea71cd8`
- **Purpose:** Tiny binary+junk seed with certificate/CRL keywords.
- **Important symbols/config:** Broken `BEGIN CERTIFICATE09 CER`, `BEGIN X509 CRLTI`, NULs.
- **Dependencies/integration:** Lexer hardening against mixed binary/control chars.
- **Risks/study notes:** Early parser reject path coverage.

### `71e721e166f7109e50126741cea0b76100b05d4b`
- **Purpose:** Short hybrid CRL corpus with one tiny Base64 terminator.
- **Important symbols/config:** Two malformed CRL blocks plus `MIEIMAAwAAMCAmM=`.
- **Dependencies/integration:** Handles switch from large-like to tiny ASN.1 blobs.
- **Risks/study notes:** Useful for short-DER edge-case behavior.

### `72622d9e312e7da9328889d3ef201b2752104d87`
- **Purpose:** Noise + mostly valid wolfSSL EC cert + broken trailer.
- **Important symbols/config:** Many fake `BEGIN CERTIFICATE...` prefixes then full `MIIDCT...` payload.
- **Dependencies/integration:** Recovery from corrupted preamble to valid cert parse.
- **Risks/study notes:** Good for token sync heuristics.

### `72d416aa52a46790f38479111776d630e49ab5d2`
- **Purpose:** Akamai cert mutation with injected junk in subject/URL bytes.
- **Important symbols/config:** Largely intact body, midstream weird token (`/new/7148`), end `-----END CE`.
- **Dependencies/integration:** Deep parse with corrupted extension text.
- **Risks/study notes:** Good for parser resilience to printable garbage insertions.

### `73fa842ca6735dd4fab2744a8d38b18c628d049e`
- **Purpose:** yassl cert with heavy field/time corruption and malformed wrappers.
- **Important symbols/config:** Broken headers, mixed date fragments, corrupted signature footer.
- **Dependencies/integration:** Semantic validation branches (dates/subject) post decoding.
- **Risks/study notes:** Useful for invalid-time handling.

### `741719df2de5ccb8e8f404b9d1c9886ffff594c1`
- **Purpose:** Compact 3-CRL malformed test.
- **Important symbols/config:** Similar `MIIAQT...` bodies with minor mutations; normal-ish final `END`.
- **Dependencies/integration:** Short repeated-object parse loop.
- **Risks/study notes:** Baseline CRL repetition case.

### `74776b1bc69d0a6f3e47aced919f01e6857167b0`
- **Purpose:** Very short corruption-only cert marker seed.
- **Important symbols/config:** Broken begin/end certificate markers, non-printable payload.
- **Dependencies/integration:** Header recognition failure path.
- **Risks/study notes:** Low depth; good for fast sanity fuzzing.

### `74e7b0089afd0e8f4c8b59da60e23ccf9f1d6e29`
- **Purpose:** Adversarial mixed-content seed including command-like strings and repeated empty cert blocks.
- **Important symbols/config:** Repeated `BEGIN/END CERTIFICATE`, injection-like text `xcalc`, one long Akamai cert fragment.
- **Dependencies/integration:** Parser should treat content as data only (no shell interpretation) while scanning PEM.
- **Risks/study notes:** Security-relevant for ensuring no unsafe external command interactions.

### `74faa7efa0cb133d697ae3e57966b04b5668e8d6`
- **Purpose:** Tiny malformed cert marker variant.
- **Important symbols/config:** Corrupted `END X09 CERTIFICATE`, broken begin/end sequencing.
- **Dependencies/integration:** Lexer/token normalization checks.
- **Risks/study notes:** Minimal semantic value; mostly delimiter fuzz.

### `75249892afc49da496faeb20cf226955a1f02f2d`
- **Purpose:** Large mostly valid TERENA-issued certificate.
- **Important symbols/config:** Full PEM with many standard extensions and correct-like structure; footer typo `CERTIFICA-----`.
- **Dependencies/integration:** Deep normal-path X.509 parsing with late footer mismatch.
- **Risks/study notes:** High value realistic seed for extension-heavy code paths.

### `755f7d086ba81c563ae8a5fe66ec21fd799fc17b`
- **Purpose:** yassl-style cert with altered validity and header noise.
- **Important symbols/config:** `BEGIN X509 CERTIFICATEF`, strange dates (`M2AMzADx...`), truncated end.
- **Dependencies/integration:** Date parsing and cert validation error paths.
- **Risks/study notes:** Helps catch overflow/format assumptions in time fields.

### `775382e3e3d2c7760323093fd1c98b7148b0a883`
- **Purpose:** Repeated malformed PEM wrappers with embedded yassl body.
- **Important symbols/config:** Multiple stacked `BEGIN` tokens and one near-valid cert.
- **Dependencies/integration:** Token resynchronization across repeated malformed starts.
- **Risks/study notes:** Strong scanner robustness case.

### `780bddfb8be4fa2c48ab7ac4c389023130688b99`
- **Purpose:** Small CRL corruption seed with sparse whitespace/noise.
- **Important symbols/config:** Two CRL entries, typo in OID-like stream, malformed end marker.
- **Dependencies/integration:** CRL parser early-fail behavior.
- **Risks/study notes:** Good low-cost mutation seed.

### `7831c0877d53b559eaf1739cfaf0bced96874247`
- **Purpose:** Very large mixed-seed (cert spam + Akamai cert body) similar to 6a21 family.
- **Important symbols/config:** Huge `BEGIN CERTIFICATE` flood, one long cert payload, corrupted tail.
- **Dependencies/integration:** Stresses long-input scanning and failure recovery.
- **Risks/study notes:** Runtime-heavy; likely partial redundancy with other mega seeds.

### `78f39e81ef7a72a4874bae1c2662d2989d1737b3`
- **Purpose:** Akamai cert mutation with moderate DN/key-body corruption.
- **Important symbols/config:** Starts with noise tokens, full cert body, malformed end.
- **Dependencies/integration:** Standard cert decode + integrity/error checks.
- **Risks/study notes:** Useful for bitflip tolerance boundary.

### `791e81975b47718075397af9e7a94d5cf29bfd91`
- **Purpose:** Cleaner full Equifax/RapidSSL-style cert sample.
- **Important symbols/config:** Proper `BEGIN/END CERTIFICATE`, rich extension set.
- **Dependencies/integration:** Baseline valid-ish parse path compared to malformed-heavy corpus.
- **Risks/study notes:** Important anchor for regression on normal handling.

### `79dc3ce158cea467eb47928cdfe511e37642c036`
- **Purpose:** Mixed binary + repeated cert markers + embedded yassl cert.
- **Important symbols/config:** NUL-prefixed blocks, many fake headers, one long cert body.
- **Dependencies/integration:** Binary-safe scanning and candidate object extraction.
- **Risks/study notes:** Good for memory-safety around string ops.

### `7a518d59adca24521135eaf9138438a5ad448d65`
- **Purpose:** Akamai cert with subject/extension corruption and wrong footer.
- **Important symbols/config:** Slightly altered serial/subject fields, malformed URL token.
- **Dependencies/integration:** Cert semantic parser and extension URI handling.
- **Risks/study notes:** Useful for malformed-but-structured cert fields.

### `7bac20fe9bb74af217ad5ce0303bb932f30f06e2`
- **Purpose:** Mixed cert/CRL garbage with embedded wolfSSL EC cert.
- **Important symbols/config:** Repeated malformed PEM tokens then valid-ish `MIIDCT...` block.
- **Dependencies/integration:** Object boundary detection amid interleaved object types.
- **Risks/study notes:** Good multi-type parsing stress.

### `7e9ed3e3e5081d78b86738d26556ac48c8a9b7f4`
- **Purpose:** Large repeated yassl cert concatenation with binary prefix.
- **Important symbols/config:** Many copies of same cert body; `END FICATE` variants.
- **Dependencies/integration:** Repeated-object parse loop on near-identical certs.
- **Risks/study notes:** Potential dedup; still useful for cumulative memory/leak checks.

### `7f201148dbe5d669feafdb7ed4009bc257acb9eb`
- **Purpose:** Akamai cert near-valid with minor DN corruption.
- **Important symbols/config:** Correct PEM envelope except small field mutations and `END CER-----`.
- **Dependencies/integration:** Late semantic validation path.
- **Risks/study notes:** Good pair with cleaner Akamai seeds.

### `7fcfdd456863f4e28438c7c6f814967fcd072aee`
- **Purpose:** Long repeated CRL malformed corpus (same family as 6ebab7).
- **Important symbols/config:** Alternating `Fw0DA2M5...`/`Fw03MDAD...` fragments; malformed `END JL--`.
- **Dependencies/integration:** CRL multi-block iteration robustness.
- **Risks/study notes:** Coverage likely overlaps with other CRL repetition seeds.

### `8034869b5f6d3fb828ce69922200e1fe065d8cab`
- **Purpose:** CRL repetition with subtle byte mutation (`ABv` vs `BAv`) and token shifts.
- **Important symbols/config:** Repeated `BEGIN X509 CRL`, mutated payload letters, odd end token.
- **Dependencies/integration:** Detects parser sensitivity to one-byte base64 drift.
- **Risks/study notes:** Good minimization candidate for mutation-effect isolation.

### `8094c0b408febca135efc2c752aa453b9b279c4b`
- **Purpose:** Hybrid certificate header plus CRL bodies.
- **Important symbols/config:** Starts `BEGIN CERTIFICATE`, then repeated CRL blobs with typos (`CEVCITRIIN...`).
- **Dependencies/integration:** Object-type dispatch logic from PEM label to content.
- **Risks/study notes:** Tests mismatch between declared object label and actual payload.

### `818b6f877a57802bdcbe279b11d7ea6440ad6aa3`
- **Purpose:** Mixed malformed wrappers with embedded wolfSSL cert and tiny cert fragment.
- **Important symbols/config:** Many broken markers; one full EC cert plus tiny `MIIAFz...` tail.
- **Dependencies/integration:** Multi-candidate extraction and parse continuation after failure.
- **Risks/study notes:** Useful for parser recovery sequencing.

### `81b23f453ed06f36fc90c8b101c777af55061862`
- **Purpose:** Repetitive CRL corpus with inserted splice points.
- **Important symbols/config:** Several `BEGIN X509 CRL` blocks, injected mid-token text, malformed endings.
- **Dependencies/integration:** Robustness to interrupted token streams.
- **Risks/study notes:** Good for boundary/off-by-one parsing bugs.

### `81bfae91097806694624f19cb330b1d8b2329995`
- **Purpose:** Short repeated CRL set with coherent structure but bad footer.
- **Important symbols/config:** 4 CRL-like entries, final `END CRLoE`.
- **Dependencies/integration:** Multi-object loop and final marker validation.
- **Risks/study notes:** Compact representative CRL-repetition seed.

### `824491528021130919359cb1cd983c03644dc3f1`
- **Purpose:** Highly mixed long seed with fragments of multiple cert families.
- **Important symbols/config:** Interleaved ASN.1-like blobs, repeated headers, embedded Akamai cert body.
- **Dependencies/integration:** Stress test for scanner and parser under fragmented multi-family content.
- **Risks/study notes:** Very noisy; likely high entropy coverage but hard to triage crashes.

### `828bea888d726c096c87cd79e106c3cfc4b3880a`
- **Purpose:** Akamai cert mutation sibling of 7a518d.
- **Important symbols/config:** Serial/subject key-value flips, malformed policy URL chars, truncated footer.
- **Dependencies/integration:** Cert field parser strictness checks.
- **Risks/study notes:** Good differential sample across nearly identical templates.

### `8361e04b1fea0578dfa021b494a6ec52d05f9eff`
- **Purpose:** Noisy wrapper spam with one substantial Akamai cert body.
- **Important symbols/config:** Many synthetic fragments, then full cert block and broken trailing text.
- **Dependencies/integration:** Scanning through garbage to deep cert decode.
- **Risks/study notes:** Useful for “first valid object after long junk prefix”.

### `83ba1c6be70a1bf83b63de83a77500cceefd057d`
- **Purpose:** Mostly valid self-signed-style cert with small corruption.
- **Important symbols/config:** Full PEM body (softwareplumbing-like DN), minor in-body mutation (`univerSsatlring`), broken suffix.
- **Dependencies/integration:** Deep parse of uncommon DN strings and SAN/email fields.
- **Risks/study notes:** Good semantic diversity beyond Akamai/yassl families.

### `84234ac1feb0bee5cb0de68580a2aaa3d27bc637`
- **Purpose:** Minimal malformed marker seed (same class as 74776b/8743cf).
- **Important symbols/config:** Corrupted `BEGIN/END CERTIFICATE` and `X509 CERTIF`.
- **Dependencies/integration:** Fast-fail token parsing.
- **Risks/study notes:** Low complexity, lexing-oriented.

### `842aa2e2aae2b93ee072a6cd471a29b2f54b07d1`
- **Purpose:** yassl cert with prefixed duplicate headers and time corruption.
- **Important symbols/config:** `BEGIN CERTIFICATE-----BEGIN CERTIFICATE` chain, near-valid base64, truncated end.
- **Dependencies/integration:** Header dedup/recovery + cert decode.
- **Risks/study notes:** Useful “duplicate header before payload” case.

### `847736f6cdae80cf060486d097488da85e6427b2`
- **Purpose:** Malformed-wrapper + embedded yassl cert (close to 775382).
- **Important symbols/config:** Repeated broken `BEGIN` tokens, one full cert body, broken footer.
- **Dependencies/integration:** Parser synchronization and exit handling.
- **Risks/study notes:** Likely overlaps with 775382/8d24.

### `84fc50946746b26f509a59f84b4dcd326f818ada`
- **Purpose:** Akamai cert with binary prefix and moderate field flips.
- **Important symbols/config:** Leading non-ASCII bytes, altered DN fields and extension bytes, `END CA`.
- **Dependencies/integration:** Binary prefix handling + semantic parse failures.
- **Risks/study notes:** Good candidate for fuzz-repro if parser assumes ASCII start.

### `8571e076e15a06577efe25c3f3b230025446e24b`
- **Purpose:** Binary-heavy pathological token soup with sparse PEM markers.
- **Important symbols/config:** Huge non-printable runs, broken `BEGIN X509`/`CERTIFICATE09 CER` fragments.
- **Dependencies/integration:** Robustness of input scanning under largely non-text data.
- **Risks/study notes:** High memory/CPU risk; useful for hardening against malformed blobs.

### `8743cf0b539707398ca1e8e93ecc5fd207e369c3`
- **Purpose:** Tiny malformed marker-only input.
- **Important symbols/config:** Corrupt certificate begin/end sequences.
- **Dependencies/integration:** Lexer early reject path.
- **Risks/study notes:** Minimal depth, fast regression check.

### `87d172d39590c2609f6eec1fc1c5d4893f66812a`
- **Purpose:** Akamai cert mutation with subject-field corruption.
- **Important symbols/config:** Mostly valid body, malformed mid-subject bytes, bad footer `END CEITE`.
- **Dependencies/integration:** DN parsing and string sanitization paths.
- **Risks/study notes:** Similar class to 72d416/9056ff.

### `891306f4ab323ebae41b1061a34e8662aaa7d44b`
- **Purpose:** yassl cert with line prefix (`Certificate50:1`) and subtle corruption.
- **Important symbols/config:** Mostly valid PEM, altered timestamps and signature bytes, broken end text.
- **Dependencies/integration:** Handles extra leading text before PEM start.
- **Risks/study notes:** Good non-PEM-prefix handling case.

### `8a4f3b6ab4323b10ace8fe5adf93e78ad8c88df9`
- **Purpose:** Mixed zero-filled data + cert/CRL fragments in one large blob.
- **Important symbols/config:** Long NUL sections, scattered CERT markers, embedded CRL repetition sequence.
- **Dependencies/integration:** Binary-safe scanning and robustness under sparse valid tokens.
- **Risks/study notes:** Strong stress for bounds-checking and skipping large zero regions.

### `8c652171eeca525ecea8ce1e76d80ccc0a10c3ad`
- **Purpose:** CRL repetition with fuzzed numeric label variants (`X-458`, huge numeric tags).
- **Important symbols/config:** Many CRL headers including absurd numeric insertions (`9223372036854775809`).
- **Dependencies/integration:** Header parser numeric/token handling; potential integer-conversion edge paths.
- **Risks/study notes:** High-value for overflow/strconv robustness.

### `8cbe2a67ee3284b9bdd416acf6034c38bc5e12cb`
- **Purpose:** Akamai cert mutation with stronger semantic corruption.
- **Important symbols/config:** Altered serial/issuer/subject fields, malformed extension values, truncated end.
- **Dependencies/integration:** Deeper semantic validation and ASN.1 consistency checks.
- **Risks/study notes:** Good for catching parser assumptions on required fields.

### `8cdfee5102219a3969d8ae9c7f1a2b9fc51983d8`
- **Purpose:** Extremely large adversarial mixed seed (CRL floods + cert snippets + massive repetition).
- **Important symbols/config:** Huge repeated `MIE...`/`BEGIN CERTIFICATE` segments and nested malformed wrappers.
- **Dependencies/integration:** End-to-end stress on tokenizer, object loop, memory management, and timeout handling.
- **Risks/study notes:** Prime complexity stress input; likely dominant runtime seed.

### `8cee0657601ea32482229df349c1e025693127e8`
- **Purpose:** Corrupted wrapper with embedded valid Equifax-style cert.
- **Important symbols/config:** Prefix junk then clean `MIIDZz...` cert, malformed trailing text.
- **Dependencies/integration:** Recovery to valid parse after malformed prefix.
- **Risks/study notes:** Good reproducible semi-realistic case.

### `8cf2aedd7a189b2d6ea7d5c2b2166ab36c802d49`
- **Purpose:** Marker-only malformed seed with heavy non-printable content.
- **Important symbols/config:** Broken `BEGIN X509 CERTIFICATE`, `BEGIN CERTIFICATE` fragments, many replacement chars.
- **Dependencies/integration:** Lexer and buffer handling for invalid byte sequences.
- **Risks/study notes:** Mostly lexical robustness, low semantic parse depth.

### `8d24a5deab69170d55364702a0181fccff3e022a`
- **Purpose:** yassl cert + malformed wrappers (compact variant).
- **Important symbols/config:** Repeated `BEGIN CERTIFICATE` wrappers around one cert body; bad trailer.
- **Dependencies/integration:** Wrapper recovery and object boundary finding.
- **Risks/study notes:** Representative medium-size malformed-wrapper case.

### `8e953204b4defa25661d0b32e16268e6ed5f7f4c`
- **Purpose:** Noise-heavy preamble followed by mostly valid wolfSSL EC cert.
- **Important symbols/config:** Fake version-like prefixes (`5.43.7`), repeated fake headers, full EC cert payload.
- **Dependencies/integration:** Sync from noisy prefix into real PEM decode.
- **Risks/study notes:** Good for parser desynchronization/recovery testing.

### `90047e57bc31ec1a8f437e0d24e470e1d2b6b308`
- **Purpose:** Akamai cert mutation with binary prefix and footer noise.
- **Important symbols/config:** Leading non-ASCII, altered DN/extension chars, `END CERTIFICATE------`.
- **Dependencies/integration:** Handles valid-ish cert amidst wrapper corruption.
- **Risks/study notes:** Similar to 84fc50; useful mutation diversity.

### `9056ff335dd584d2495084acd628a085a4bbfed8`
- **Purpose:** Akamai cert mutation, comparatively cleaner than siblings.
- **Important symbols/config:** Full PEM envelope present, moderate field typos, proper `END CERTIFICATE`.
- **Dependencies/integration:** Close-to-valid parse path with semantic field checks.
- **Risks/study notes:** Valuable near-baseline mutated Akamai input.

### `9093d07023bebd03633b8b1f6c03b5857e51a257`
- **Purpose:** Minimal mixed-label malformed seed.
- **Important symbols/config:** `BEGIN CERTIFICATE`, `BEGIN X509 CERTIFICATE`, `BEGIN X509 CRL` packed into one short line.
- **Dependencies/integration:** Multi-label detection and immediate failure branching.
- **Risks/study notes:** Tiny but useful parser dispatch sanity case.

### `9234b8c5b0b77ea6cbaad77827ea9092f96e852b`
- **Purpose:** One-line malformed CRL seed.
- **Important symbols/config:** Single CRL-like payload with typo `VvTRAV` and odd end `END o`.
- **Dependencies/integration:** Minimal CRL decode failure path.
- **Risks/study notes:** Good reduced testcase for CRL decoder crashes.

### `93464b5d190273df522767a59f48d9f85b071de5`
- **Purpose:** Large noisy wrapper spam + Akamai cert payload (family of 8361e0).
- **Important symbols/config:** Many fake cert headers and binary chunks, then substantial cert body.
- **Dependencies/integration:** Long-prefix scanning and parse continuation.
- **Risks/study notes:** Potential redundancy with 8361e0/939c34; still useful size variant.

### `939c34ec77d09e293e3ad12f77d4778f6ee7f15c`
- **Purpose:** Corrupted wrapper flood with embedded wolfSSL EC cert.
- **Important symbols/config:** Numerous broken `BEGIN CERTIFICATE` segments, one `MIIDCT...` cert, malformed tail.
- **Dependencies/integration:** Mixed-object and noisy-wrapper resilience.
- **Risks/study notes:** Good for state-machine stability across long malformed prefixes.

### `941b00f8d8944306b6b5a50bfcdc231c7f2ccab4`
- **Purpose:** Very large, realistic certificate with extensive extensions/SAN/policy fields.
- **Important symbols/config:** `MIIJOT...` long PEM, many OIDs, URLs, unicode-like textual fields, truncated footer `END CE`.
- **Dependencies/integration:** Deepest X.509 extension-parsing path in this batch.
- **Risks/study notes:** High semantic coverage and high parse cost; excellent regression seed for extension handling.

