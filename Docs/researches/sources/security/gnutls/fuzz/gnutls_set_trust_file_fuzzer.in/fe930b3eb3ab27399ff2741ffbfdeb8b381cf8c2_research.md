# Research: sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fe930b3eb3ab27399ff2741ffbfdeb8b381cf8c2

Source group: `group-026600-a62b43e58c56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e423774b9e6196b73304c0c5be76b3e69844ddc1`
- **Purpose:** Extreme mixed corpus sample: huge repeated/corrupted PEM certificate text with occasional plausible DER payload.
- **Important symbols/config:** Repeated `BEGIN CERTIFICATE`, broken `END`, injected OID-like fragments (`2.5.29.15`), embedded valid-looking Akamai cert block.
- **Dependencies / integration / risks / study notes:** Exercises PEM boundary scanning + ASN.1 decoder recovery in `gnutls_set_trust_file_fuzzer`; high risk of pathological backtracking/state explosion and memory-safety bugs around delimiter resync.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e505bcb5dbfe2d1fe3a30222b2abd33267166497`
- **Purpose:** Short malformed CRL-focused seed.
- **Important symbols/config:** Repeated `BEGIN X509 CRL` headers with tiny, invalid Base64-like bodies.
- **Dependencies / integration / risks / study notes:** Targets CRL parsing path in trust-file loading; good for early-reject logic and malformed-length handling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e603661f8b3dcbb9baa5231cad65f129e5c544d7`
- **Purpose:** Hybrid noise + one mostly valid ECC certificate block.
- **Important symbols/config:** Corrupt PEM framing, random binary bytes, then wolfSSL-style cert payload.
- **Dependencies / integration / risks / study notes:** Stresses parser transition from garbage to valid block; check for stale parser state leakage between failed/successful imports.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e62c071f1ebca1b40c98af7461b790e15ccaa537`
- **Purpose:** Single-certificate mutant with mangled subject/issuer fields.
- **Important symbols/config:** `BEGIN X509 CERTIFICATE` variant, malformed ASN.1/base64 lines, truncated footer.
- **Dependencies / integration / risks / study notes:** Useful for field-level ASN.1 robustness (DN parsing, time fields); risk around partial object creation and cleanup.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e65acb1129f99a9cef5963f3fc8063190b7a2813`
- **Purpose:** Massive delimiter-flood sample with sparse cert payload.
- **Important symbols/config:** Highly repetitive `BEGIN CERTIFICATE`, mixed token corruption, occasional `X509` marker insertions.
- **Dependencies / integration / risks / study notes:** Primarily tests tokenizer/framing resilience under repetition; likely valuable for CPU/memory DoS profiling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e6c7fa5e70f57ace601ad0a2f3c4f81b94387e77`
- **Purpose:** Near-valid Akamai leaf cert with subtle corruption.
- **Important symbols/config:** Proper PEM envelope but wrong date/field bytes (`Fw1x...`), altered footer `END CER-----`.
- **Dependencies / integration / risks / study notes:** Exercises semantic validation after syntactic parse; useful for cert validity and extension parsing edge cases.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e721f5daa37932cc339c50280cad2a4f4f6f6ed1`
- **Purpose:** ECC certificate mutant (wolfSSL-like sample) with scattered DN corruption.
- **Important symbols/config:** Mostly coherent `MIIDCT...` block plus altered OIDs/attributes and truncated `END`.
- **Dependencies / integration / risks / study notes:** Good for extension decoding paths (`VR0*` lines) and robustness to near-valid certs.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e734e4ae0dbc4d02a59123e29bfd707fbe5b9c28`
- **Purpose:** Minimal mutation of known-valid Akamai cert.
- **Important symbols/config:** One-character/field perturbations in subject CN and footer.
- **Dependencies / integration / risks / study notes:** Regression-style seed for “almost valid” import behavior and strictness boundaries.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e73b00ad7a51310eed0c53f7d5ade526965b3ed5`
- **Purpose:** Tiny malformed CRL skeleton.
- **Important symbols/config:** `BEGIN X509 CRL` + control bytes + malformed `END /`.
- **Dependencies / integration / risks / study notes:** Tests shortest-input handling and line-oriented parser assumptions.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e789bdde9166d27b79b91d84ab11002ef8a90064`
- **Purpose:** Mixed cert/CRL confusion sample with valid ECC cert embedded.
- **Important symbols/config:** Garbage preamble, interleaved CRL headers, complete-ish cert body.
- **Dependencies / integration / risks / study notes:** Targets parser mode switching (CRL vs cert) and recovery from mixed object streams.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e8d305162ba866f20bb623bc77e87abd1db84dd3`
- **Purpose:** Short delimiter-mutant corpus entry.
- **Important symbols/config:** Overlapping `BEGIN CERTIFICATE` and `BEGIN X509 CRL`, invalid footer chain.
- **Dependencies / integration / risks / study notes:** Good for header classification and malformed block termination logic.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e916533a9e1a71b406f4d5a64719047a0a242c98`
- **Purpose:** Corrupt wrapper around valid-looking ECC cert.
- **Important symbols/config:** Random prefix bytes, malformed markers, full cert block, junk suffix.
- **Dependencies / integration / risks / study notes:** Exercises import when valid material is surrounded by hostile noise; potential parser desync risk.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e91917e8469ca4b33b1f99e0f113ef3b4615681f`
- **Purpose:** Certificate with CRL marker pollution in preamble.
- **Important symbols/config:** Repeated `BEGIN CERTIFICATE/CRL` fragments before a mostly coherent yassl cert.
- **Dependencies / integration / risks / study notes:** Useful for validating skip/scan logic before first acceptable PEM object.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e9873342decd8ceebb7440f7b2463a0929d85e26`
- **Purpose:** Akamai cert mutation with small DN/extension corruption.
- **Important symbols/config:** `BEGIN CERTIFICATE` intact; altered country/OU bytes and malformed `END CE`.
- **Dependencies / integration / risks / study notes:** Exercises tolerant parsing vs rejection in trust-anchor loading.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/e9bc8080ea8bfaa0f6f8214e223e8a6b8e4277b9`
- **Purpose:** Long repeated CRL template stress sample.
- **Important symbols/config:** Dozens of `BEGIN X509 CRL` blocks with near-identical payload and slight mutations.
- **Dependencies / integration / risks / study notes:** Strong for performance/iteration limits and cumulative memory growth checks.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ebab4b6132617b8e7d7e229cd0219071ed470112`
- **Purpose:** Mostly non-text/binary noise with fake cert markers.
- **Important symbols/config:** Broken `BEGIN X509 CERTIFIC...` and malformed terminators.
- **Dependencies / integration / risks / study notes:** Baseline negative test for binary-input rejection and non-UTF8-safe scanning.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ec0a1e15ea0950f6c0c7bfdb55aea759633b7f7b`
- **Purpose:** CRL chain with small per-block mutations.
- **Important symbols/config:** Repeated `MIIAQT...` bodies; incremental byte drift in middle fields.
- **Dependencies / integration / risks / study notes:** Useful for mutation sensitivity and ensuring parse failures don’t poison later block handling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ec80dfab5a3a28c26fe94374f71b7ba0ee8c4ce8`
- **Purpose:** Repeated CRL sample with marker corruption and duplication.
- **Important symbols/config:** `BEGIN X509 CRL` / `EGIN X509 CRL` variants; mixed typos in base64 stream.
- **Dependencies / integration / risks / study notes:** Tests robustness to malformed object count and partial-header acceptance.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ecd9935fcf834804bffe3f191c5f642f33774b76`
- **Purpose:** Single near-valid Akamai cert with typo in footer (`CRTIFICATE`).
- **Important symbols/config:** Mostly intact base64/fields; small DN mutation.
- **Dependencies / integration / risks / study notes:** Focused delimiter strictness test: whether bad footer is rejected safely.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ed7a88d47d3640702fd43d98aa5c0798bf3fe7e2`
- **Purpose:** Cert input with malformed nested header preface.
- **Important symbols/config:** Starts `BEGIN CERTIFICATE----BEGIN CERTIFICATE`; mutated subject/extension bytes.
- **Dependencies / integration / risks / study notes:** Good for duplicate-header handling and internal parser reset correctness.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ed9c550d5e5d21716f2dfabbdbc453949f59a974`
- **Purpose:** Composite sample containing multiple cert families and heavy noise.
- **Important symbols/config:** Corrupted ECC cert, additional RSA cert block, then giant delimiter-flood tail.
- **Dependencies / integration / risks / study notes:** High-value integration stress: mixed algorithms, mixed validity, long trailing garbage.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ee0de8aa33116ccbd8e439361c8018222e61889d`
- **Purpose:** Valid-ish ECC cert wrapped in malformed marker junk.
- **Important symbols/config:** Random prefix, altered attribute lines, truncated ending.
- **Dependencies / integration / risks / study notes:** Exercises parser resilience to prefixed garbage and terminal corruption.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ee9e3939437ca1cfec280f71986108e601d66210`
- **Purpose:** Delimiter storm leading into yassl-style cert body.
- **Important symbols/config:** Repetitive bad PEM markers then one coherent `MIICFD...` payload.
- **Dependencies / integration / risks / study notes:** Important for scanning efficiency and locating first parseable object.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ef235cee82422dc2892158a2cda475b217b111f2`
- **Purpose:** Akamai cert mutation with noisy opener.
- **Important symbols/config:** Multiple malformed header variants (`BEGIN X`, `BEGIN CERTIFICATE-Z`), one main cert block.
- **Dependencies / integration / risks / study notes:** Tests recovery across nested malformed headers before valid parse attempt.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ef2e565e5ba2653f7c8dda8fef3ec37cafbfc1c9`
- **Purpose:** ECC cert with repeated prefix probes and subtle field edits.
- **Important symbols/config:** Repeated `C-----BEGIN CERTIFICATE` fragments, one main cert with OID/DN perturbations.
- **Dependencies / integration / risks / study notes:** Good mutation seed for extension validation (`EwQF...`) and cert-policy strictness.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/efccf8d6ef6a7da291b2525974db06e6ce36238b`
- **Purpose:** Very large mixed-object stress corpus with one embedded Thawte-like cert.
- **Important symbols/config:** Dense malformed cert spam, CRL tags, then valid-ish RSA cert segment.
- **Dependencies / integration / risks / study notes:** Strong integration stress for object-loop limits, error unwinding, and allocator pressure.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f08830f7cd8ed8652d0b7575866948577a8286c3`
- **Purpose:** Repeated CRL triplet pattern duplicated many times.
- **Important symbols/config:** `Ct------BEGIN X509 CRL` pattern with slight per-triplet body variation.
- **Dependencies / integration / risks / study notes:** Primarily performance/loop-behavior seed; good for timeout and per-object cleanup checks.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f096e8c61a34684e06efd89c47b77f24bd6c5ce5`
- **Purpose:** Short CRL set with moderate byte mutations.
- **Important symbols/config:** Three to five CRL blocks; altered characters in base64-like content and footer.
- **Dependencies / integration / risks / study notes:** Useful for parser branch coverage near CRL field decoding.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f0c8f56cca97c669255b3ba4046c5abbe1b0aeb4`
- **Purpose:** High-noise cert sample with one yassl cert payload.
- **Important symbols/config:** Repeated text fragments (`EIDEY444...`) and damaged delimiters around a complete cert.
- **Dependencies / integration / risks / study notes:** Tests ability to avoid false-positive parsing of garbage tokens.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f109730a091bb219c40b0613830cf0beea2e9255`
- **Purpose:** Minimal malformed marker with mostly control chars.
- **Important symbols/config:** Corrupted `BEGIN CERTIFICATE` and broken `END`.
- **Dependencies / integration / risks / study notes:** Tiny-input negative case; verifies graceful early failure.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f12b9e099e80f75a8131851288b400ceda1edcf9`
- **Purpose:** Cert/CRL token confusion with one mostly valid yassl cert.
- **Important symbols/config:** Interleaved `BEGIN X509 CRL` and cert tokens; malformed footer.
- **Dependencies / integration / risks / study notes:** Tests classifier confusion and fallback from wrong object-type assumptions.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f252deccfa0ac8aea46cd4b303c2eb579f0be5d0`
- **Purpose:** Noisy wrapper with yassl certificate core.
- **Important symbols/config:** Multiple bogus cert delimiters, single coherent `MIICFD...` section.
- **Dependencies / integration / risks / study notes:** Good for testing scan-to-first-valid behavior and post-parse trailing garbage handling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f4bac256dff9f287c998eb3f04c2fb1728385ca7`
- **Purpose:** Compact malformed cert with tiny encoded body.
- **Important symbols/config:** Single-line pseudo-base64 payload (`MIEwMCIC...`), minimal header/footer.
- **Dependencies / integration / risks / study notes:** Useful for boundary checks on very short DER-like payloads.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f4f77be95febff54e1be64770c0b018200efcfac`
- **Purpose:** Multi-cert concatenation with severe structure corruption.
- **Important symbols/config:** Broken fragments from several cert families, mixed binary bytes, one large Thawte-like block.
- **Dependencies / integration / risks / study notes:** High-value for multi-object stream robustness and parser state reset across mixed failures.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f522892e722b21d8ecec39ca269c54f6a24cd0f3`
- **Purpose:** Akamai cert mutant with minor ASN.1 line edits.
- **Important symbols/config:** Nearly complete PEM; corrupted subject/OU bytes; malformed footer `END ICATE`.
- **Dependencies / integration / risks / study notes:** Regression candidate for semantic field validation and strict footer matching.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f529f4c498eb91b1d73622ccbf10639831c8ad48`
- **Purpose:** Delimiter noise + yassl cert.
- **Important symbols/config:** Prefix contains repeated malformed markers; central cert body mostly intact.
- **Dependencies / integration / risks / study notes:** Exercises resilience to leading parser junk and corrupted DN components.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f6f770198b06cdc87d44ce6cec2225dbb3856c18`
- **Purpose:** Large-scale delimiter-flood sample similar to `e423...`.
- **Important symbols/config:** Massive repeated `BEGIN CERTIFICATE`, OID fragments, embedded plausible cert chunks.
- **Dependencies / integration / risks / study notes:** Stresses scanning complexity and memory churn; useful for regression against CPU spikes.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f72adac0240fd8e011b3f0e0546655b3818affa7`
- **Purpose:** Near-valid Akamai cert with small DN/header mutations.
- **Important symbols/config:** Slight changes in issuer/subject bytes and final footer `END --`.
- **Dependencies / integration / risks / study notes:** Good for strict parser behavior around almost-correct trust anchors.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f749b063aae29215a0d005e4c50f8125f79437f6`
- **Purpose:** Adversarial text-injection sample with repeated fake cert wrappers.
- **Important symbols/config:** Contains literal shell-like payload strings (`$(xcalc)`, `;xcalc`) inside certificate noise.
- **Dependencies / integration / risks / study notes:** Important security check that parser treats content purely as data; verify no command execution paths in diagnostics/logging.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f781c783ab03ab938d95ba194d67f11e7261f871`
- **Purpose:** Control-character-heavy malformed CRL/cert marker blob.
- **Important symbols/config:** Large runs of `0x13` and broken `BEGIN X509 CRL`.
- **Dependencies / integration / risks / study notes:** Targets non-printable character handling and tokenizer robustness.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f7c832ff2d3b2da8cda41a256e50a952829d2a9b`
- **Purpose:** Short CRL mutation set with mild numeric drift.
- **Important symbols/config:** Three CRL blocks; small differences in middle fields and malformed trailing text.
- **Dependencies / integration / risks / study notes:** Good for CRL decode branch coverage and error-localization consistency.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f81850975c7c9027e3a8893dbd692c4046cc5cc9`
- **Purpose:** Mostly valid ECC cert with subtle extension corruption.
- **Important symbols/config:** Clean PEM body plus altered `VR0*` lines and truncated footer (`END C`).
- **Dependencies / integration / risks / study notes:** Useful for extension parser strictness and partial-footer acceptance behavior.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f84799a14c0f8ac3d95a0551d706a8f57cb0a62d`
- **Purpose:** Repeated malformed cert wrappers with embedded yassl cert.
- **Important symbols/config:** Multiple `BEGIN CERTIFICATE-Z` variants before one main payload.
- **Dependencies / integration / risks / study notes:** Scanner stress seed; validate no excessive recursion/iteration in header matching.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f91d4c9d84577edaeae6182bcc27a8931cec06ff`
- **Purpose:** Prefix-noise ECC cert mutant.
- **Important symbols/config:** Random binary prefix, partial markers, complete-ish cert body, mutated DN lines.
- **Dependencies / integration / risks / study notes:** Tests robustness to binary+text mixed streams and corrupted attribute OIDs.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/f9cc1d9de781836c60467188df2b1b6abc657e09`
- **Purpose:** Two-block CRL sample with field perturbations.
- **Important symbols/config:** Similar CRL headers but differences in timestamp-like middle segments and ending bytes.
- **Dependencies / integration / risks / study notes:** Useful for targeted CRL parser mutation testing, especially length/value mismatches.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fa26e7837c87583d944722887f61b81877526f85`
- **Purpose:** Akamai cert variant with altered `AwIB`/field bytes.
- **Important symbols/config:** Mostly valid structure; small corruption in serial/issuer lines and footer `END CER-----`.
- **Dependencies / integration / risks / study notes:** Regression seed for cert import strictness and resilience to subtle base64 changes.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/faf3eb8d916d2e902bbec214a6fb54f7ec4de973`
- **Purpose:** Near-valid cert with tampered subject and signature-area bytes.
- **Important symbols/config:** Mutations like `BPkFNSVM`, `6LVYL+Sx`; malformed footer `END CEFICATE`.
- **Dependencies / integration / risks / study notes:** Good for semantic validation and post-parse signature/error handling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fb5286241f24716e2e4031b1b6cdaa02df6f13b0`
- **Purpose:** ECC cert with extreme validity-date mutation (`XDTc0...`-like future year distortion).
- **Important symbols/config:** Mostly coherent body, altered date and some signature chars.
- **Dependencies / integration / risks / study notes:** Valuable for time-field parsing robustness and overflow/invalid-date handling.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fc10a65143810e47603f7a6687a826234c855daa`
- **Purpose:** Minimal CRL token sample.
- **Important symbols/config:** `BEGIN X509 CRL-----X42I-----END`.
- **Dependencies / integration / risks / study notes:** Tests parser’s shortest malformed-CRL path and guard conditions.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fc712ec893de61cd4648d3a41387f5b077b6a809`
- **Purpose:** 3-block CRL sequence with small body mutations.
- **Important symbols/config:** Slight differences in middle payload and `LTAkC` fields.
- **Dependencies / integration / risks / study notes:** Useful for differential behavior checks among near-identical invalid CRLs.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fcc357c058615126a27dabcfd4531873f9008c62`
- **Purpose:** Corrupted wrapper around one ECC cert.
- **Important symbols/config:** Mixed header garbage, altered DN/extension bytes, bad footer.
- **Dependencies / integration / risks / study notes:** Exercises cert parser recovery after malformed preamble and altered critical extensions.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fcca257ef1148badfd6665ce9eccf8e740f6d462`
- **Purpose:** Three malformed CRL blocks with varied internal offsets.
- **Important symbols/config:** Differences in midstream chunks (`xMLAz0...`, `xMg0i...`) and consistent CRL headers.
- **Dependencies / integration / risks / study notes:** Good for structural mutation coverage in CRL decoding.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fdc355db4d57caaadd2e8b79848e8765228bfa12`
- **Purpose:** Long corrupted cert sample with one mostly parseable Akamai payload.
- **Important symbols/config:** Mixed random wrappers (`X48`, `X509` variants), altered OIDs and extension lines, noisy trailer.
- **Dependencies / integration / risks / study notes:** Integration stress for parser recovery and certificate object lifecycle on partial success/failure.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fdc9973e3c690d89a9830f637601498c7b92bedb`
- **Purpose:** Repetitive malformed certificate prologues with embedded yassl cert.
- **Important symbols/config:** Flood of `BEGIN CERTIFICATE` tokens + one core PEM block + bad footer.
- **Dependencies / integration / risks / study notes:** Useful for scanning-loop performance and ensuring no token-count overflow.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fe908361d57d0337912b93372573959579d4f412`
- **Purpose:** Two CRL entries with slight numeric mutations.
- **Important symbols/config:** Similar base strings, one differing middle date-like segment and altered suffix.
- **Dependencies / integration / risks / study notes:** Focused differential test for CRL parse rejection consistency.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fe930b3eb3ab27399ff2741ffbfdeb8b381cf8c2`
- **Purpose:** Akamai cert with targeted DN/extension corruption.
- **Important symbols/config:** Mutated OU/state bytes (`SD6U`, `PkVX...`) and CRL URL typo (`.m0ldC`).
- **Dependencies / integration / risks / study notes:** Good for extension URL parsing and malformed DN normalization paths.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ff0100b68690f1bd56011c74cbe2e0ea721f2d12`
- **Purpose:** CRL template repeated with fixed malformed payload.
- **Important symbols/config:** Many identical `BEGIN X509 CRL` blocks with tiny header corruption (`CCXN X509A`).
- **Dependencies / integration / risks / study notes:** Tests repeated-object handling and potential quadratic behavior on duplicate invalid CRLs.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ff9e8d561f01206f07a2b29b82429da93f01f41b`
- **Purpose:** Very large mixed cert corpus combining multiple corrupted cert families and delimiter floods.
- **Important symbols/config:** Interleaved Akamai-like and ECC-like blocks, duplicated sections, heavy marker corruption.
- **Dependencies / integration / risks / study notes:** High-complexity seed for end-to-end trust-file parser hardening; strong candidate for timeout and memory-usage monitoring.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/ffb7296ee3fea97ffa4887c614f40da3b5fd68e3`
- **Purpose:** Long repeated CRL stream with uniform invalid template.
- **Important symbols/config:** Multiple contiguous `BEGIN X509 CRL` blocks with near-identical content and concatenation artifacts.
- **Dependencies / integration / risks / study notes:** Emphasizes parser throughput and repeated-error handling without state corruption.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in/fffe508a71cd953e749637a2a1ced677ede8aa42`
- **Purpose:** Corrupted cert wrapper with one largely coherent yassl cert payload.
- **Important symbols/config:** Broken `BEGIN CERTIFICATE` nesting, altered date lines, malformed `END`.
- **Dependencies / integration / risks / study notes:** Good final-stage seed for malformed framing + near-valid DER mix; check for leaks on partially decoded cert objects.

