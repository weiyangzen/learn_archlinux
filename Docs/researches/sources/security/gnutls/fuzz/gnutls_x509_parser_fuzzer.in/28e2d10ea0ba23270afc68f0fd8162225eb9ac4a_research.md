# Research: sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.in/28e2d10ea0ba23270afc68f0fd8162225eb9ac4a

Source group: `group-026614-dc44576323e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `00071be65949a34b7b8d9d1099148da2e3d527e4`
- **Purpose:** Large WISeKey/ICC-CPI CA-like X.509 blob used as a high-complexity parser seed.
- **Important symbols/config:** Dense DN chains, many policy/AIA/CRL OIDs, repeated SAN/name-constraints-like blocks, mixed string encodings.
- **Dependencies/integration:** Exercises GnuTLS X.509 ASN.1, extension decoding, URI/general-name parsing in `gnutls_x509_parser_fuzzer`.
- **Risks/study notes:** High risk for length/accounting, duplicated extension handling, malformed IA5/Unicode normalization, and recursion/loop behavior on repeated subtrees.

### `000dc4d67116e50cd1b37fca1cb178bb1e94313a`
- **Purpose:** ECC cert with intentionally corrupted subject/issuer fields and extension payloads.
- **Important symbols/config:** Broken country strings, oversized serial-like text, SAN (`host1.com`), malformed key-usage/EKU, repeated extension fragments.
- **Dependencies/integration:** Hits DN parser + ECC SPKI + extension parser edge paths.
- **Risks/study notes:** Useful for robustness against mixed valid/invalid tagged strings and inconsistent extension lengths.

### `007f9fdc9d0eab442071106bb5d1db3928fb21f1`
- **Purpose:** iTrusChina test cert chain artifact with multilingual/UCS-2 names.
- **Important symbols/config:** UTF-16-ish issuer strings, CN/SAN with web domain, rich EKU/AIA/OCSP/CP blocks.
- **Dependencies/integration:** Stresses wide-char DN decoding and policy text parsing.
- **Risks/study notes:** Encoding confusion and long textual policy fields are likely fault surfaces.

### `009ee42787b56df76c4d23aa3f1f368a0f16e9e2`
- **Purpose:** Frank4DD demo cert variant with malformed OIDs/strings.
- **Important symbols/config:** Subject/issuer common-name mismatch patterns, atypical BIT STRING/SPKI region.
- **Dependencies/integration:** Baseline RSA parser path with light corruption.
- **Risks/study notes:** Good for validating graceful failure on near-valid small certs.

### `00a49426118660052adf9312ca5f0f86ff9d39e8`
- **Purpose:** Cyrillic-heavy RU GOST certificate seed.
- **Important symbols/config:** GOST algorithm OIDs, Russian UTF-8/legacy strings, CRL URL, role/title attributes.
- **Dependencies/integration:** Exercises GOST key/alg parser and non-ASCII DN handling.
- **Risks/study notes:** Charset conversions and GOST parameter decoding are primary risk areas.

### `00c8d49af8b515db69bcf19411b31533908c35d2`
- **Purpose:** Truncated/garbled ASA temporary self-signed ECC cert.
- **Important symbols/config:** Broken date fields, damaged subject CN, short tail.
- **Dependencies/integration:** Early-failure path for ASN.1 length/date parsing.
- **Risks/study notes:** Useful for checking parser bounds and short-read resilience.

### `00cee7fa7919a4d23e3cb580eb2bd391efb31602`
- **Purpose:** `securemail51.marsh.com` RSA cert with corruption.
- **Important symbols/config:** Basic constraints/key usage/SKI fragments with malformed bytes.
- **Dependencies/integration:** Standard RSA certificate decode + extension handling.
- **Risks/study notes:** Good for extension parser desync and signature block truncation testing.

### `0154ba711d4cefaf87e61a6943ebdf9b08f044d7`
- **Purpose:** IPSCA/GoPC corpus seed with heavy duplicated extension blocks.
- **Important symbols/config:** Massive repeated key-usage-ish extensions, mixed valid/invalid OIDs, OCSP URL.
- **Dependencies/integration:** Deep extension loop and duplicate OID handling paths.
- **Risks/study notes:** Strong candidate for O(n²) behavior and duplicate-extension logic bugs.

### `01865dcfe78cf1e2da38b79b4731b87c590492e1`
- **Purpose:** Minimal GOST example cert.
- **Important symbols/config:** Simple `Example` DN, long validity range, GOST public key and signature OIDs.
- **Dependencies/integration:** Cleaner GOST parser baseline.
- **Risks/study notes:** Useful control sample versus corrupted GOST cases.

### `01f84c1301021280a6d43476f0503287e66395f3`
- **Purpose:** Another ASA ECC malformed cert variant.
- **Important symbols/config:** Corrupted dates/CN text and payload bytes.
- **Dependencies/integration:** Repeats ASN.1 recovery paths.
- **Risks/study notes:** Helps detect non-deterministic failure behavior across similar malformed inputs.

### `03a9fe8b2547c8e0f6f31b970497e0aba0bc85ee`
- **Purpose:** `cassa` family cert with broken validity and extension timestamps.
- **Important symbols/config:** Repeated malformed validity extensions, partial PKIX policy fields.
- **Dependencies/integration:** Time parser and generalized-time edge handling.
- **Risks/study notes:** Date overflows/invalid separators are key fault targets.

### `03dd175ab69deaa477df7b3fe83aac0c8fab3a3b`
- **Purpose:** IPSCA/GoPC mutated cert with many duplicated AIA/CDP blocks.
- **Important symbols/config:** Corrupted email/CN fields, repeated CA CRL URLs, malformed extension OIDs.
- **Dependencies/integration:** URI parsing + repeated extension merge behavior.
- **Risks/study notes:** Good for memory growth/duplicate processing defects.

### `03f0ec45e094a841fb3fa0ab794aefcd6cd9a6bb`
- **Purpose:** Small self-issued RSA cert (`aussenstelle-scv1`) with data corruption.
- **Important symbols/config:** Serial-ish `FGL...`, repeated attribute fields, malformed payload bytes.
- **Dependencies/integration:** Subject attribute and RSA SPKI decode paths.
- **Risks/study notes:** Tests robustness on compact but structurally inconsistent certs.

### `04def7e1286fe74ac71e911496def075d4973792`
- **Purpose:** CN government-like cert with Chinese text fields.
- **Important symbols/config:** Non-ASCII issuer/subject, repeated EKU OIDs, CRL DNs.
- **Dependencies/integration:** Multibyte DN decoding + CRL distribution point parsing.
- **Risks/study notes:** Encoding and generalized-name parsing are primary hazards.

### `04f77a6cb75e8d519788815696763b56e449aa8f`
- **Purpose:** IPSCA/GoPC corrupted extension-heavy variant.
- **Important symbols/config:** Many repeated AKI/SKI/SAN blocks and malformed URLs.
- **Dependencies/integration:** Extension dedup and URI parsing stress.
- **Risks/study notes:** Potential parser state corruption from repetitive malformed extension chains.

### `05075a448cc1c60fdc5765ed4193cc9503d832dd`
- **Purpose:** RU GOST cert near-duplicate of other roskazna seeds.
- **Important symbols/config:** Cyrillic DN, GOST OIDs, CRL URI.
- **Dependencies/integration:** Reconfirms GOST + UTF string handling.
- **Risks/study notes:** Differential behavior across tiny content mutations should be compared.

### `05a490f2881307d1cbb37c971fd57f602b1aae80`
- **Purpose:** ECC cert with duplicated subject structures and malformed SAN strings.
- **Important symbols/config:** Repeated country/org blocks; SAN includes typo (`hreturnom`).
- **Dependencies/integration:** DN repetition handling and SAN parser.
- **Risks/study notes:** Parser should reject/handle duplicated RDN sequences consistently.

### `0619153bcf6095f2bb40feda82ff2274fea1e0ed`
- **Purpose:** HARICA/Aristotle chain-like cert with significant corruption.
- **Important symbols/config:** AIA/OCSP/CPS URLs, policy texts, malformed hostnames and dates.
- **Dependencies/integration:** Long extension text + URL + policy parser paths.
- **Risks/study notes:** Large mixed-validity extension trees may trigger boundary and normalization bugs.

### `070aa50a52dcb423d719da18b1e92a254ac8f2c3`
- **Purpose:** Highly damaged ASA temporary cert sample.
- **Important symbols/config:** Invalid date tokens, broken OIDs and subject text.
- **Dependencies/integration:** Early parser error handling.
- **Risks/study notes:** Useful for malformed tag/class decoding safety checks.

### `07e5c1fc71bb4de9da670208452b4a11aac0f000`
- **Purpose:** Large `postlunch` issuing CA sample with extensive SAN/name constraints.
- **Important symbols/config:** RSA 2048-like SPKI, OCSP/CRL URLs, SAN list with domains and corruption.
- **Dependencies/integration:** Exercises deep general-name arrays and extension interoperability.
- **Risks/study notes:** Good for performance and memory safety in long SAN/constraint lists.

### `0860aff223355cd701bb07e2e7213e464cbbd3be`
- **Purpose:** Tiny malformed RSA cert with empty-ish subject names.
- **Important symbols/config:** Broken validity and minimal extension set.
- **Dependencies/integration:** Minimal object decode and graceful rejection.
- **Risks/study notes:** Confirms no crash on very small malformed cert bodies.

### `08da259bc801bcb59c63019b69b8314d09f5e15d`
- **Purpose:** U.S. Government ECA Root CA 2-like cert with repeated extension corruption.
- **Important symbols/config:** Long policy OID chains, LDAP/HTTP AIA/CRL pointers, repeated chunks.
- **Dependencies/integration:** Heavy PKIX policy + URI parser path.
- **Risks/study notes:** Large repetitive extension blocks can expose parser loop/reentrancy bugs.

### `0953fdd45bb46478f2cbf7df2764d2c2b9433387`
- **Purpose:** RU PKCS#12 example cert with GOST keys.
- **Important symbols/config:** CA + end-entity linkage, key usage/EKU and authority references.
- **Dependencies/integration:** GOST algorithm decode plus chain-style AKI/SKI.
- **Risks/study notes:** Good baseline for PKCS#12-generated Russian cert style.

### `0995938435bb2d60b7442f8d11bf26a0f7963ffa`
- **Purpose:** Small malformed cert variant of the `q…<` serial family.
- **Important symbols/config:** Empty/invalid subject attributes, weak extension content.
- **Dependencies/integration:** Error path coverage.
- **Risks/study notes:** Targets resilience against malformed OID + empty DN combinations.

### `09bf4b87193aa5ee83a57d0b265baf4ca46e2654`
- **Purpose:** Fraunhofer service cert with realistic AIA/OCSP/CRL and slight corruption.
- **Important symbols/config:** Multiple CDP/AIA URLs and policy URL.
- **Dependencies/integration:** Real-world-style extension parsing.
- **Risks/study notes:** Valuable for URI parser robustness and certificate profile conformance checks.

### `09c76eaa42b7049985d230c3716f0cc1ac06207d`
- **Purpose:** Nearly empty issuer/subject self-signed-like cert.
- **Important symbols/config:** Minimal DN (`0`), AKI/SKI self-reference, RSA key block.
- **Dependencies/integration:** Tests parser behavior with degenerate DN sequences.
- **Risks/study notes:** Edge-case for empty names and self-referential extensions.

### `0ae42e41c35bfcfdc54541f37e98a18c45558d3c`
- **Purpose:** Heavily scrambled ASA cert with multiple broken dates/fields.
- **Important symbols/config:** Repeated partial validity fields and malformed subject attributes.
- **Dependencies/integration:** ASN.1 recovery and error unwind paths.
- **Risks/study notes:** Important for ensuring clean failure without stale state carryover.

### `0b8aa205a8c180b049163ac0aba02e2d51c00a6b`
- **Purpose:** Older U.S. regional cert (`Buehler Foods`) with corruption.
- **Important symbols/config:** Mixed issuer/subject inconsistencies and odd attribute substitutions.
- **Dependencies/integration:** Legacy DN parsing and RSA SPKI.
- **Risks/study notes:** Good for tolerant parsing of old/non-standard profiles.

### `0bede6a3c3e8fb86405be09551bd23851e62bc2f`
- **Purpose:** Extremely small malformed self-signed sample.
- **Important symbols/config:** Single-char CN, broken extension OIDs.
- **Dependencies/integration:** Minimal code path sanity test.
- **Risks/study notes:** Fast regression seed for parser crash checks.

### `0ccad410530099a9f214e8ddceabb1a3298166d0`
- **Purpose:** `Raijin CA` ECC cert with large zero-filled public key region.
- **Important symbols/config:** Corrupted DN fields, SAN-like extension fragment.
- **Dependencies/integration:** ECC SPKI validation + extension parser.
- **Risks/study notes:** Tests handling of impossible key material and malformed distinguished names.

### `0d599dd25fab3cdaf2512548b46d7655cb056f3d`
- **Purpose:** IPSCA/GoPC mutation with duplicated extension chains and malformed URLs.
- **Important symbols/config:** Repeated CA CRL/OCSP blocks, broken URI tokens.
- **Dependencies/integration:** AIA/CDP parser stress.
- **Risks/study notes:** High value for detecting infinite/long loops in extension iteration.

### `0dd153a4e452c4cbb6b9836ceef372a6ea9addb4`
- **Purpose:** COMODO ECC DV-style cert with duplicated policy/CRL chunks.
- **Important symbols/config:** Cloudflare-style SAN CN (`sni...`), repeated CPS/CRL URLs.
- **Dependencies/integration:** ECC cert + large repeated extension parsing.
- **Risks/study notes:** Duplicate extension semantics and URL parser fault tolerance.

### `0dedb1933abf8df5f168f7706da19c7009332f50`
- **Purpose:** Another COMODO ECC mutated variant with more textual corruption.
- **Important symbols/config:** Corrupted CPS URLs and extension OID bytes.
- **Dependencies/integration:** Same ECC DV path, emphasizing malformed IA5.
- **Risks/study notes:** Useful for URL canonicalization and invalid byte handling.

### `0ed020c00521eac46e4898f54c5a917623b42b4f`
- **Purpose:** `cassa` cert with malformed validity and CRL-related fields.
- **Important symbols/config:** Repeated validity extension entries, policy OID fragments.
- **Dependencies/integration:** Time parser + extension consistency checks.
- **Risks/study notes:** Date parsing and mixed UTCTime/GeneralizedTime handling.

### `0ef560a49562e3276ac0c10fb19e493ad518e6b4`
- **Purpose:** `KBG1-PRT...` cert with altered SAN-like data.
- **Important symbols/config:** Host-like strings embedded in extensions, inconsistent DN.
- **Dependencies/integration:** SubjectAltName and printable/unicode string handling.
- **Risks/study notes:** Good for malformed SAN payload parsing.

### `0f1a289397aaf361f2e5e7facef3ec44a041cceb`
- **Purpose:** RU ADG intermediate/signing cert with rich policy/AIA/CDP.
- **Important symbols/config:** Cyrillic attributes, ECC key, multiple policy statement blocks.
- **Dependencies/integration:** ECC + multilingual DN + policy text decoding.
- **Risks/study notes:** Text-encoding + long policy extension parsing reliability.

### `0f1e5c916904e24866155dda3923cccca817644f`
- **Purpose:** Italian government-service cert with long issuer chain metadata.
- **Important symbols/config:** Large subject/issuer blocks, email in SAN, policy/AKI/CRL data.
- **Dependencies/integration:** RSA parser with many legacy X.500 attributes.
- **Risks/study notes:** Good for old-profile compatibility and complex DN mapping.

### `1003b5c0071cbb72adc4dc506ffcdc8bb1af5c91`
- **Purpose:** Tiny malformed cert variant (same family as `q…<` seeds).
- **Important symbols/config:** Broken DN and repeated empty extensions.
- **Dependencies/integration:** Quick fail path coverage.
- **Risks/study notes:** Detects regressions in null/empty extension parsing.

### `1037a890fae80779ebd452d04da42eaecab083f9`
- **Purpose:** COMODO ECC DV cert with extreme extension duplication.
- **Important symbols/config:** Repeated AKI/SKI-like fragments, repeated key-usage entries.
- **Dependencies/integration:** Extension iteration and duplicate handling logic.
- **Risks/study notes:** High probability of parser state confusion from duplicated OIDs.

### `1185bb0f3aed7dfc21aeb8b951c2bc5344bc73e0`
- **Purpose:** GOST R 34.10-2012 (512-bit) example cert.
- **Important symbols/config:** GOST 2012 OIDs, self-signed AKI/SKI pattern.
- **Dependencies/integration:** Modern GOST branch coverage.
- **Risks/study notes:** Valuable baseline for correct GOST512 handling.

### `1195ae10aa57ff6893482551ec5201369d1aac45`
- **Purpose:** Minimal malformed self-signed cert with punycode-like SAN content.
- **Important symbols/config:** Corrupted SAN (`1.2.840...xn--`), single-char CN.
- **Dependencies/integration:** SAN parser on malformed IA5.
- **Risks/study notes:** IDN/punycode validation and string-length checks.

### `11cd83ce14870f70075d3e83871a93c9ab05b17d`
- **Purpose:** Very large Mitel ICP web-server cert with huge CN/SAN list.
- **Important symbols/config:** Many CN entries resembling IP/host/service values; long DN.
- **Dependencies/integration:** Large GeneralName arrays and legacy DN parser stress.
- **Risks/study notes:** Memory/perf hotspot; check for parser limits on SAN cardinality.

### `11d7056af92fb99c931673269078dd88ff5f6a7f`
- **Purpose:** Corrupted minimal self-signed-like cert in `sp` family.
- **Important symbols/config:** Broken signature tail and malformed extension bytes.
- **Dependencies/integration:** Error recovery around signature and AKI/SKI.
- **Risks/study notes:** Good for post-extension signature decode resilience.

### `11d71882ffd964ec4ebe880661330650bffacec9`
- **Purpose:** Buehler Foods legacy cert mutation.
- **Important symbols/config:** Slightly shifted attribute types and malformed issuer/subject linkage.
- **Dependencies/integration:** Legacy profile parser.
- **Risks/study notes:** Useful for tolerant decoding of historical bad certs.

### `126987a4764320a165d5c31137b0c864657e2b20`
- **Purpose:** StartCom EV-style server cert with broad extension coverage.
- **Important symbols/config:** EV policy text, CRL/OCSP/AIA URLs, organization attributes.
- **Dependencies/integration:** Realistic rich-profile parser exercise.
- **Risks/study notes:** Great for policy/URI parsing correctness and text length bounds.

### `127112d4e50ff726d6709a03f60da34c2f51f219`
- **Purpose:** Heavily malformed tiny cert with embedded null-like fields.
- **Important symbols/config:** Broken DN sequences, unusual extension encodings.
- **Dependencies/integration:** ASN.1 structural sanity checks.
- **Risks/study notes:** Tests robustness against malformed printable/universal strings.

### `1326f4848e6f962fd429393eb5d7253371f637d2`
- **Purpose:** COMODO ECC DV variant with extension duplication and SAN suffix corruption.
- **Important symbols/config:** Repeated AKI/SKI/EKU-like entries, malformed SAN endings.
- **Dependencies/integration:** Duplicate extension handling + SAN parser.
- **Risks/study notes:** Good for detecting inconsistent duplicate-resolution behavior.

### `148d8cc93a58784d00d9da18352780c136731cca`
- **Purpose:** COMODO ECC mutation with altered issuer fields and extension flags.
- **Important symbols/config:** Broken attribute OIDs and repeated malformed extension blocks.
- **Dependencies/integration:** Robustness of extension dispatch table.
- **Risks/study notes:** Useful to check unknown/invalid OID handling without crash.

### `152f4d903dc51d79cb864b56a037d631e9277deb`
- **Purpose:** RU PKCS#12 CA cert with duplicate serial markers.
- **Important symbols/config:** GOST OIDs, self-chain AKI/SKI references.
- **Dependencies/integration:** GOST + CA self-signed path.
- **Risks/study notes:** Confirms parser behavior on repeated/duplicated serial-like fields.

### `1543551b33f2ad5c75fc59abed42e14871b67e61`
- **Purpose:** COMODO ECC mutation with severe extension repetition/corruption.
- **Important symbols/config:** Repeated key usage and AKI/SKI fragments, malformed URIs.
- **Dependencies/integration:** Extension iteration and malformed IA5 path.
- **Risks/study notes:** Stress case for parser idempotence and memory safety.

### `1563f6e7b987b63264d89b041ee94305ee2975e5`
- **Purpose:** `cassa` cert variant with altered validity values.
- **Important symbols/config:** Multiple contradictory `notBefore/notAfter` encodings.
- **Dependencies/integration:** Time-validation parser edge cases.
- **Risks/study notes:** Date normalization and overflow checks.

### `1644c4bbcbd78b899d62d6de77a62215fa51b590`
- **Purpose:** COMODO ECC malformed extension-heavy sample.
- **Important symbols/config:** Repeated AKI/SKI-like bytes and malformed extension tags.
- **Dependencies/integration:** Re-entrancy and extension-state robustness.
- **Risks/study notes:** Detect parser drift after repeated malformed extension decoding.

### `16904a61b72681039ecae6fcf2e42a882101f005`
- **Purpose:** Small `Martilt/nsa` cert with mildly corrupted chain references.
- **Important symbols/config:** AKI/SKI pointers and short RSA key.
- **Dependencies/integration:** Compact RSA cert and chain linkage parser.
- **Risks/study notes:** Good mid-size sanity seed between tiny and large corpora.

### `16c5e160286c63d2bc752d39449f7aa8e4eed592`
- **Purpose:** IPSCA seed with many repeated key-usage-like extensions and malformed chars.
- **Important symbols/config:** Excessive duplicated extension entries, OCSP URL tail.
- **Dependencies/integration:** Extension scaling/perf behavior.
- **Risks/study notes:** Prime candidate for quadratic loops and extension dedup flaws.

### `16c905f8c5b74ce30fda12bcdcfcc14fb556fcd2`
- **Purpose:** IPSCA mutation with repeated CA URL/CRL extension blocks.
- **Important symbols/config:** Highly duplicated AIA/CDP and malformed OID bytes.
- **Dependencies/integration:** URI decoder + extension traversal.
- **Risks/study notes:** Similar family; compare crash signatures against sibling seeds.

### `18009605940de7760ba605d540905985562b15a1`
- **Purpose:** Tiny malformed self-signed sample with invalid extension OIDs.
- **Important symbols/config:** Minimal DN, broken date/extension tags.
- **Dependencies/integration:** Fast fail and cleanup path.
- **Risks/study notes:** Good smoke-test seed for no-leak/no-crash guarantees.

### `180b8e3fb048d794d83d324fc262cd7d3e4d2bc9`
- **Purpose:** ZeroShell example cert with huge SAN-like blob expansion.
- **Important symbols/config:** Massive repeated SAN entries, malformed values and duplicated blocks.
- **Dependencies/integration:** GeneralName list parsing under extreme volume.
- **Risks/study notes:** Strong memory pressure/performance and bounds-check test.

### `18c62dd6e2c188f17f9c07ae9f43dc911f9f1367`
- **Purpose:** Broken tiny cert in `q…<` family with altered type tags.
- **Important symbols/config:** Corrupted DN/OID tags and minimal extensions.
- **Dependencies/integration:** ASN.1 tag-class validation.
- **Risks/study notes:** Useful for malformed tag handling and decoder hardening.

### `19c4ff5b7bd2756ef6aa3f7333cb54b427bdfb5b`
- **Purpose:** Small GOST `Example` cert variant.
- **Important symbols/config:** Simple DN, GOST alg OIDs, short extensions.
- **Dependencies/integration:** Basic GOST success/failure comparison seed.
- **Risks/study notes:** Good control input for deterministic GOST parsing behavior.

### `1a3fa2bb07dc2d7ccaf440a483645732a5e6b110`
- **Purpose:** Very large CAcert-derived cert with huge SAN explosion and IDN-like forms.
- **Important symbols/config:** Many DNS names/IDN strings, policy/OCSP references.
- **Dependencies/integration:** Stresses SAN parser, punycode handling, memory growth limits.
- **Risks/study notes:** High-value stress seed for denial-of-service style parser paths.

### `1b073618f52592e3262e70a59f1c4bd063a275b6`
- **Purpose:** IPSCA variant with date typo and extensive duplicate extension chains.
- **Important symbols/config:** `1348F9Z`-style date mutation; repeated AIA/CDP/OID blocks.
- **Dependencies/integration:** Date parser + repeated extension logic.
- **Risks/study notes:** Detect date parse fallback bugs and duplicate-extension state leaks.

### `1b17ccad27de4d2fd9b0522f2be1ad6bfd8d19a9`
- **Purpose:** WISeKey/ICC-CPI seed mutation with additional DN/constraint corruption.
- **Important symbols/config:** Large policy/AIA matrix plus malformed ICC-CPI name tree.
- **Dependencies/integration:** Deep ASN.1 recursion and general-name handling.
- **Risks/study notes:** Important for stack-depth and malformed subtree handling.

### `1bb850dae4200cd5ddca2cb65113d1aacb672414`
- **Purpose:** VPN certificate with CRL URL extension and malformed validity pieces.
- **Important symbols/config:** `soc1..zbrin` naming, CDP URI, odd validity/update fields.
- **Dependencies/integration:** CRL DP and validity extension parsing.
- **Risks/study notes:** Great for testing CRL URI parsing and strange date tokens.

### `1cbb5aee2af39ee824e19724b2c686d9ded3e446`
- **Purpose:** `ihires` firewall cert with oversized SAN/IP list and corruption.
- **Important symbols/config:** Many SAN IP-like entries and malformed repeated data.
- **Dependencies/integration:** SAN/IP parser + legacy DN handling.
- **Risks/study notes:** Potential parser overflow/iteration issues on long SAN vectors.

### `1cf038009e16bb97ca7a975d1a23d71de313eb34`
- **Purpose:** `securemail51.marsh.com` mutated variant.
- **Important symbols/config:** Similar to `00cee7...` with slight truncation changes.
- **Dependencies/integration:** RSA extension path differential test.
- **Risks/study notes:** Compare failure location stability across near-duplicates.

### `1d6b8ddc0500a7666f8f67c339b0b874d028e104`
- **Purpose:** HARICA/Aristotle central CA with policy text and URL corruption.
- **Important symbols/config:** OCSP/CPS references, legal text in policy qualifiers.
- **Dependencies/integration:** Long-text policy parser + URL decoder.
- **Risks/study notes:** Excellent for validating text buffer limits and encoding handling.

### `1e0268b30d3fec32757f04efc6637c9b8d406f16`
- **Purpose:** EMA intermediate cert with malformed SAN host fragments.
- **Important symbols/config:** SAN entries include broken labels/punycode-like chunks.
- **Dependencies/integration:** DNS name decoder robustness.
- **Risks/study notes:** Good for hostname normalization and invalid label rejection.

### `1e13f5abec9e0ecf1aebab088b0c00bc8ef061cc`
- **Purpose:** Corrupted `KBG1-PRT` cert with damaged dates/subject.
- **Important symbols/config:** Broken UTCTime-like strings and SAN text corruption.
- **Dependencies/integration:** Time parser + SAN decoding.
- **Risks/study notes:** Useful for invalid-date rejection consistency.

### `1f19858338999954f4c60f518e357fb9b36ec77d`
- **Purpose:** Small malformed self-signed-like `sp` family variant.
- **Important symbols/config:** Corrupted signature tail and extension bytes.
- **Dependencies/integration:** Signature decode error-path.
- **Risks/study notes:** Regression seed for safe signature-block failure.

### `1f1e60c67f60d7ed8a39ae34d326818e33fb688c`
- **Purpose:** `Martilt/nsa221` cert variant with chain pointer anomalies.
- **Important symbols/config:** AKI/SKI and issuer-subject linkage fragments.
- **Dependencies/integration:** Chain reference decode.
- **Risks/study notes:** Checks that malformed chain metadata does not destabilize parse state.

### `1f589e904d9e5fcff87e831aa0ee3df4830cedde`
- **Purpose:** ASA cert with mostly zeroed key/signature regions.
- **Important symbols/config:** Empty ECC key material and repeated signature wrappers.
- **Dependencies/integration:** ECC key validation and empty-BIT-STRING handling.
- **Risks/study notes:** Key for rejecting structurally present but semantically null SPKI.

### `1ff0958c59e4a17c1d596f97bd642d2195eda6ee`
- **Purpose:** `cassa` cert with severely malformed validity timestamps.
- **Important symbols/config:** Contradictory/garbled generalized times.
- **Dependencies/integration:** Time parsing and extension sequencing.
- **Risks/study notes:** Time parser fuzz hotspot.

### `228a7e20450769ba0368c322163ff18dbc1c86d6`
- **Purpose:** Large `postlunch` cert variant with malformed SAN bytes.
- **Important symbols/config:** Long SAN set + OCSP/CRL + name constraints-like fragments.
- **Dependencies/integration:** Deep extension and general-name parser.
- **Risks/study notes:** Good for heap growth and malformed-name resilience.

### `2329cfe2f88103173aabf437dc5083a2336b7632`
- **Purpose:** Tiny cert with single-char CN and altered extension OIDs.
- **Important symbols/config:** Minimal structure, malformed key usage/basic constraints.
- **Dependencies/integration:** Small-input parser guardrails.
- **Risks/study notes:** Useful crash canary.

### `236a3b0af4499b6e4bdff8619128fbc73272ada1`
- **Purpose:** Minimal malformed cert with tiny extensions.
- **Important symbols/config:** Corrupt validity and extension tags.
- **Dependencies/integration:** ASN.1 sanity checks.
- **Risks/study notes:** Quick negative test for parser strictness.

### `23b81d2865783fbd72dc5f467ab85c02ad6e7674`
- **Purpose:** `Raijin CA` ECC cert mutation with mixed valid/invalid DN data.
- **Important symbols/config:** Broken country/org labels, odd ECC point and signatures.
- **Dependencies/integration:** ECC + DN decoder paths.
- **Risks/study notes:** Detects parser behavior under interleaved valid-invalid RDNs.

### `23d9737fb3952e37199e1d03cd930f455459a562`
- **Purpose:** Fraunhofer cert with malformed CRL URL (`fra:nhofer`) variant.
- **Important symbols/config:** Realistic AIA/CRL/OCSP metadata with subtle text corruption.
- **Dependencies/integration:** URI and extension parsing.
- **Risks/study notes:** Good for URL validation edge cases.

### `240d38d6b27427b56d2bf6fbb96a831e115041b3`
- **Purpose:** DSA-like `dev.matrixmatrix.com` cert with heavily corrupted body.
- **Important symbols/config:** DSA algorithm OIDs, malformed signature/extension fragments.
- **Dependencies/integration:** Non-RSA/ECC algorithm branch coverage.
- **Risks/study notes:** Important for DSA parser hardening and mixed-corruption resilience.

### `254f82a11ecab2703ae7ef8813866baec32ff002`
- **Purpose:** VISA root-like cert with fabricated policy qualifiers.
- **Important symbols/config:** Policy OID block includes fake qualifier text (`1.2.3.4.5`).
- **Dependencies/integration:** Policy extension parsing and root-profile handling.
- **Risks/study notes:** Ensures parser robustness to nonstandard but syntactically plausible policy data.

### `25a0e033d0d2dfb29155fcdcde9dfd8a7116af90`
- **Purpose:** ADG signing cert variant with slight textual corruption.
- **Important symbols/config:** Cyrillic DN, ECC key, AIA/CDP/policy text.
- **Dependencies/integration:** Same ADG path with mutation for differential fuzzing.
- **Risks/study notes:** Compare with sibling ADG seeds for deterministic error behavior.

### `26eb06b56f6bedbebdac3d5f4901dcae7b62b4b5`
- **Purpose:** `cassa` cert mutation with impossible future/ancient dates.
- **Important symbols/config:** Mixed zero/invalid date fields in validity extensions.
- **Dependencies/integration:** Date parser edge-case path.
- **Risks/study notes:** Good for overflow/underflow and format rejection checks.

### `2763ab6710c3acdf371bbc1a51e5469631a74054`
- **Purpose:** Minimal malformed cert in `q…<` family (duplicate of path class).
- **Important symbols/config:** Sparse DN and malformed extensions.
- **Dependencies/integration:** Baseline negative test.
- **Risks/study notes:** Useful for quick regression checks after parser refactors.

### `277b6a60532a1b7b7dab751aa4b19a556a4ed045`
- **Purpose:** ZeroShell cert with huge repeated SAN payload and corruption.
- **Important symbols/config:** Very large SAN block, repetitive host-like values.
- **Dependencies/integration:** Long-list general-name parser stress.
- **Risks/study notes:** Memory and CPU stress; potential unbounded loop risk.

### `27ac4884e8201347a2ccc84bd66856fbf6e538f2`
- **Purpose:** VPN cert variant with corrected `VPN` string but similar CRL structure.
- **Important symbols/config:** `soc1..zbrin` + CDP URL + ICA CRL naming.
- **Dependencies/integration:** CRL DP parser with legacy naming.
- **Risks/study notes:** Compare failure signatures with sibling `soc1` seeds.

### `27e18e280c5974ec75b85b5f9ebc5392f7e481e4`
- **Purpose:** ASA cert with long comma-run corruption in subject text.
- **Important symbols/config:** Repeated punctuation in CN and malformed dates.
- **Dependencies/integration:** String parser robustness.
- **Risks/study notes:** Tests resilience to unusual printable-string runs.

### `28e2d10ea0ba23270afc68f0fd8162225eb9ac4a`
- **Purpose:** Cleaner HARICA seed (less damaged than siblings).
- **Important symbols/config:** OCSP/CPS and legal policy text; root/central CA linkage.
- **Dependencies/integration:** Useful near-valid complex profile baseline.
- **Risks/study notes:** Good comparison input vs heavily corrupted HARICA variants.

### `2909cb7b562b158701329e5e4d69795f3d5062ac`
- **Purpose:** CAcert-derived cert with huge SAN/IDN dataset (variant).
- **Important symbols/config:** Massive DNS list, repeated hostnames and mixed IDN forms.
- **Dependencies/integration:** SAN parsing stress + punycode/UTF conversions.
- **Risks/study notes:** High-value for memory bounds and hostname normalization.

### `2a9574ad5c33afc06a40c1380df900e87c7bcc2b`
- **Purpose:** Sun/VeriSign server cert with realistic enterprise SAN/AIA/CRL.
- **Important symbols/config:** Multiple SAN aliases (`icsync`, `aim`), CPS/RPA URLs.
- **Dependencies/integration:** Real-world RSA profile parsing.
- **Risks/study notes:** Good for compatibility and extension semantic handling.

### `2ad9c9d411a96cd5091d906847d81f2f2487c16d`
- **Purpose:** SAFE-Biopharma/JNJ root-style cert with rich policy matrix.
- **Important symbols/config:** Extensive policy OIDs, LDAP/HTTP URIs, role qualifiers.
- **Dependencies/integration:** Complex policy parser and URI decoding.
- **Risks/study notes:** Strong seed for policy-tree logic and long-extension robustness.

### `2b0139a2af6091afebacc1296a1ce2bd8d47435d`
- **Purpose:** COMODO ECC corrupted sample with repeated bad key-usage blocks.
- **Important symbols/config:** Numerous duplicated key-usage/EKU-like extensions and malformed SAN.
- **Dependencies/integration:** Extension dispatch under repetitive corruption.
- **Risks/study notes:** Detects parser resilience against pathological extension multiplicity.

### `2b14b7c95925c2cd89dc5a6d676ca7739c5f5a83`
- **Purpose:** `postlunch` large cert variant with long tail corruption.
- **Important symbols/config:** Standard postlunch AIA/CRL/SAN structures plus noise.
- **Dependencies/integration:** Large-cert parse stability.
- **Risks/study notes:** Compare memory and runtime footprint with other postlunch seeds.

### `2bdc88c3da124301ca44a9ec1ca4b20265b7681a`
- **Purpose:** `cassa` sample with mixed impossible date values.
- **Important symbols/config:** Conflicting validity entries and malformed extension payloads.
- **Dependencies/integration:** Time parser and extension integrity checks.
- **Risks/study notes:** Useful for date parser hardening.

### `2c1b613de6e78dd076563f0d88ac81061ec9b490`
- **Purpose:** `cassa` mutation embedding OID text inside key material region.
- **Important symbols/config:** OID-like strings in SPKI body, malformed date tokens.
- **Dependencies/integration:** Robustness against semantic confusion in DER payload.
- **Risks/study notes:** Ensures parser doesn’t treat arbitrary bytes as nested ASN.1 unexpectedly.

### `2c2ca3ffe7f4ba21c89a5549b65510431729ec9f`
- **Purpose:** Synthetic “all-zero-ish” certificate fuzz seed.
- **Important symbols/config:** Repeated `000...` fields, placeholder OIDs, malformed duplicated extensions.
- **Dependencies/integration:** Stresses parser assumptions on meaningful values.
- **Risks/study notes:** Excellent for boundary checks, string length, and null-content handling.

### `2c3b59bf016f53f98e111cd7ef80d500f1b91cd9`
- **Purpose:** COMODO ECC variant with altered key-usage byte values.
- **Important symbols/config:** Same cloudflare-style CN with repeated extension corruption.
- **Dependencies/integration:** Key-usage parser robustness.
- **Risks/study notes:** Useful for bitmask validation and unexpected criticality behavior.

### `2d44109b9b5327bf57d3ec5a5001365a6ae6cee4`
- **Purpose:** U.S. Federal Common Policy CA cross-cert style seed.
- **Important symbols/config:** Huge policy set (`id-fpki`), LDAP/HTTP AIA+CRL, cross-CA note.
- **Dependencies/integration:** Long policy list and URI decoding paths.
- **Risks/study notes:** High-complexity reference for policy/OID performance and correctness.

### `2dbade24efe0628badea22fee3f30c898dddcf54`
- **Purpose:** ICP-Brasil/CertiSign sample with Portuguese DN and policy URLs.
- **Important symbols/config:** Multiple `U.5.29` style CA extensions, CRL URI.
- **Dependencies/integration:** Latin-1/UTF DN handling + URI parse.
- **Risks/study notes:** Good regional profile compatibility seed.

### `2dfc718dd4a7b7dda3b363c529eb8fa2e60c7192`
- **Purpose:** IPSCA duplicate-extension stress variant.
- **Important symbols/config:** Repeated CA URL extension blocks and malformed separators.
- **Dependencies/integration:** Extension loop handling.
- **Risks/study notes:** Compare against other IPSCA seeds for consistency.

### `2e7f64272570ecd01d749af546e83ca79fc335c6`
- **Purpose:** Another large `postlunch` CA sample (near-duplicate).
- **Important symbols/config:** Large SAN/constraint-like array and URL blocks.
- **Dependencies/integration:** Parser stability on large repetitive certificates.
- **Risks/study notes:** Useful for coverage continuity and differential crashes.

### `2fd5025acc8274dccc92e9d5c19f9e9758bd1ec6`
- **Purpose:** Disney commerce CA-like cert with realistic enterprise metadata.
- **Important symbols/config:** AD-style domain components, CDP URLs, CA chain refs.
- **Dependencies/integration:** Complex DN + enterprise extension parser paths.
- **Risks/study notes:** Good mid-to-large realistic profile seed.

### `3097ecdad570f65b19bbe47de37ca2339376867a`
- **Purpose:** ASA temporary cert with escaped/backslash corruption in CN.
- **Important symbols/config:** Subject text contains escape-like sequences.
- **Dependencies/integration:** String normalization path.
- **Risks/study notes:** Verifies safe handling of escaped/unexpected control-like bytes.

### `314677083d2c22c27614c3df64b12d2d56f00cbe`
- **Purpose:** HARICA corrupted variant with malformed host suffix.
- **Important symbols/config:** Similar extension set as other HARICA seeds, altered SAN tail.
- **Dependencies/integration:** Policy+URI decode with subtle textual mutations.
- **Risks/study notes:** Differential seed for semantic equivalence checking.

### `31591534ffb06e2874ba834197a47fd0bd620d72`
- **Purpose:** Extremely large SAN-heavy internal cert (`NGN.local`) stress sample.
- **Important symbols/config:** Hundreds of DNS entries, mixed IDN/punycode-like tokens, many malformed names.
- **Dependencies/integration:** GeneralName parser scalability and DNS label validation.
- **Risks/study notes:** Major memory/performance stressor; likely DoS-oriented coverage.

### `31872de2b833892a43684a07f9759d1658889b16`
- **Purpose:** ASA cert with plus-sign run corruption and truncation.
- **Important symbols/config:** Corrupted subject CN and short tail.
- **Dependencies/integration:** Minimal ECC decode + malformed string handling.
- **Risks/study notes:** Quick crash seed for malformed UTF/printable data.

### `319a3ca3c7bba4776227f2c0450e04f23eb089dd`
- **Purpose:** HARICA near-valid variant with `auth.gr` entries.
- **Important symbols/config:** Policy text, OCSP/AIA URLs, legal qualifiers.
- **Dependencies/integration:** Complex extension parser baseline.
- **Risks/study notes:** Compare to harsher HARICA mutations for parser stability window.

### `32e515790ffbc7706499a6751f17745d61071fe8`
- **Purpose:** ASA cert with extreme repeated plus corruption in CN.
- **Important symbols/config:** Corrupted notAfter and subject blocks.
- **Dependencies/integration:** String/date error path.
- **Risks/study notes:** Useful for parser rejection speed and deterministic error code.

### `32f877acb23f33a2cd476682727374824a312a49`
- **Purpose:** Very large aDog/IDS cert with repeated extension blocks copied multiple times.
- **Important symbols/config:** Repeated cert sections, many duplicated proprietary Microsoft-like extensions.
- **Dependencies/integration:** Deep extension recursion/duplication stress.
- **Risks/study notes:** High risk for parser blow-up, duplicate handling errors, and state contamination.

### `338b51a41f6314b5e79a0343ebe2b20fa5878f76`
- **Purpose:** Tiny malformed cert with minimal extension triplet.
- **Important symbols/config:** Nearly empty/zeroed fields.
- **Dependencies/integration:** Small-object rejection path.
- **Risks/study notes:** Baseline guard against trivial malformed inputs.

### `3399de0770467a07b3a2bdd0cdd6874d5d9391be`
- **Purpose:** GOST TK26 cert (`ORIGINATOR`) sample.
- **Important symbols/config:** GOST 34.10-12 256-bit OIDs, long validity.
- **Dependencies/integration:** GOST signature/public key decode.
- **Risks/study notes:** Good baseline for modern Russian crypto profile parsing.

### `3468bd815ee73f18afe27e7b66cf59629895d000`
- **Purpose:** VISA root-style variant with deliberate text corruption.
- **Important symbols/config:** Distorted organization/common-name text and policy chunk.
- **Dependencies/integration:** Policy parser + legacy RSA root decode.
- **Risks/study notes:** Tests resilience to near-valid but typo-injected DN fields.

### `352ddb934f494b4c0b20630709ed985547e97435`
- **Purpose:** RU roskazna cert variant with punctuation mutation in Cyrillic DN.
- **Important symbols/config:** GOST OIDs, role strings, CRL URL.
- **Dependencies/integration:** GOST + UTF string pipeline.
- **Risks/study notes:** Good for punctuation/quote handling in non-ASCII DN attributes.

### `354914b350bc31ab1a7575ced33ddc050b774baf`
- **Purpose:** COMODO ECC mutation with repeated AKI and extension blocks.
- **Important symbols/config:** Multipath duplicate `U.29` entries.
- **Dependencies/integration:** Duplicate extension consistency checks.
- **Risks/study notes:** Detects inconsistent handling of repeated critical extensions.

### `354ad535f3e1989636660154a3fdf5b03c22e3fa`
- **Purpose:** ASA cert with mostly zeroed SPKI and malformed subject chars.
- **Important symbols/config:** Null-like key bytes and broken CN.
- **Dependencies/integration:** ECC key validity checks.
- **Risks/study notes:** Ensures parser rejects nonsensical keys cleanly.

### `354f3b17468786196e27b4fc2f11b21f929632f3`
- **Purpose:** ADG cert variant with damaged policy statement text.
- **Important symbols/config:** Corrupted policy URLs and statements.
- **Dependencies/integration:** Policy qualifier text parser.
- **Risks/study notes:** Great for malformed UTF/text length checks inside policy extensions.

### `3594e4a17dbe05024407d8819f96e07e0891d6c3`
- **Purpose:** `teemind.org` self-issued RSA cert.
- **Important symbols/config:** Broad validity, simple DN, standard RSA signature.
- **Dependencies/integration:** Mid-size near-valid cert baseline.
- **Risks/study notes:** Useful as non-heavily-corrupted control sample.

### `369041a1dc45bbf8486ed4e4f464669a507670e1`
- **Purpose:** Another huge aDog/IDS duplicate-extension stress seed.
- **Important symbols/config:** Extreme repeated extension blocks and malformed URLs.
- **Dependencies/integration:** Same high-load parser paths as other aDog giants.
- **Risks/study notes:** Critical for memory/time robustness testing.

### `3714f94dd8dd1150e075742f67726fa39a5e3be0`
- **Purpose:** COMODO ECC mutation with repeated key-usage and malformed AKI/SKI.
- **Important symbols/config:** Multiple repeated extension tuples.
- **Dependencies/integration:** Extension table and criticality handling.
- **Risks/study notes:** Helps uncover duplicate-handling logic divergence.

### `37bbbf656aaf196e8ab0237555acdf70bab9f22b`
- **Purpose:** Buehler Foods legacy cert variant.
- **Important symbols/config:** Slightly corrupted locality/org fields.
- **Dependencies/integration:** Legacy DN + RSA parser path.
- **Risks/study notes:** Good for backward compatibility regressions.

### `3824a9b632006af31f5919b3e475e418dbba3400`
- **Purpose:** IPSCA seed with extremely repeated key-usage/basic-constraints pattern.
- **Important symbols/config:** Long run of near-identical `U.29.15`/related entries.
- **Dependencies/integration:** Extension parser scaling.
- **Risks/study notes:** High value for perf/pathological loop detection.

### `3839d02ff685800c458c760a74f54b023b2364fa`
- **Purpose:** COMODO ECC variant with slight CN corruption (`cduolflaressl`).
- **Important symbols/config:** Duplicate AKI/SKI chunks, malformed extension bytes.
- **Dependencies/integration:** SAN/CN validation and extension dedup.
- **Risks/study notes:** Tests DNS label strictness and duplicate-extension robustness.

### `383cf0e265736f7c30b825826ea27c4e474294eb`
- **Purpose:** HARICA variant with altered CRL filename (`crlv1.der.crl`).
- **Important symbols/config:** Full policy/OCSP/AIA structure.
- **Dependencies/integration:** URI parser + policy qualifier decode.
- **Risks/study notes:** Useful for URL path edge cases within otherwise valid chain.

### `38c9942391b90719a7e6c798fb06e5fc495e9b60`
- **Purpose:** IPSCA mutation with altered key-usage bytes among repeated blocks.
- **Important symbols/config:** Repeated extension waves plus OCSP URL at tail.
- **Dependencies/integration:** Key usage bitmask decode.
- **Risks/study notes:** Catch bitmask validation bugs and extension-state drift.

### `39b8cb3d5bc8a19bb366aadd418658e2f0d75cc1`
- **Purpose:** `nsa221` cert with duplicated signature/AKI section corruption.
- **Important symbols/config:** Repeated trailing blocks and malformed self-linking.
- **Dependencies/integration:** Certificate tail parse robustness.
- **Risks/study notes:** Checks parser safety after unexpected repeated suffixes.

### `3a1db466fe76e00f4e96732c1e244bb10fca1e47`
- **Purpose:** GFA Trust Network root-like cert with custom policy URLs.
- **Important symbols/config:** CN/OU root fields, CRL URL, policy doc URL.
- **Dependencies/integration:** RSA root profile and policy parser.
- **Risks/study notes:** Useful for non-mainstream CA profile compatibility.

### `3a851b45b82a566d4025eee7ab6ecba228eae30c`
- **Purpose:** `cassa` cert with malformed year/day boundaries.
- **Important symbols/config:** Broken validity and extension timestamp tokens.
- **Dependencies/integration:** Time parser error branches.
- **Risks/study notes:** Targets parser stability under impossible date formatting.

### `3ae75e258f611848e9c22169b8887c4bef8672e1`
- **Purpose:** `ihires` firewall cert with oversized SAN/host list.
- **Important symbols/config:** Many SAN entries, old-style CA issuer fields.
- **Dependencies/integration:** SAN general-name parsing at scale.
- **Risks/study notes:** Useful for memory and list-iteration robustness.

### `3ba71f031616b68da8c9d67414148fcd62120649`
- **Purpose:** IPSCA realistic-ish cert with many extension corruptions.
- **Important symbols/config:** OCSP/CRL pointers and duplicated extension blocks.
- **Dependencies/integration:** URL parsing + extension semantics.
- **Risks/study notes:** Good mixed-validity profile for real-world robustness testing.

### `3c043551b240dfadc85403fcab582f3c8cb506a7`
- **Purpose:** Giant aDog/IDS repeated-extension mutation.
- **Important symbols/config:** Many reinserted proprietary extension blocks and altered DN chars.
- **Dependencies/integration:** Parser endurance under repeated extension forests.
- **Risks/study notes:** High probability for parser time/memory blowups.

### `3c1103a88b63a2c8bdf939a398a38c9c7218dc66`
- **Purpose:** Tiny malformed `q…<` family input with repeated null extensions.
- **Important symbols/config:** Duplicate empty CRL-related fields.
- **Dependencies/integration:** Degenerate extension parser path.
- **Risks/study notes:** Good for idempotent failure checks.

### `3c20650a1ee681b6d48da2ec6bc9459d0975e5ed`
- **Purpose:** Large `postlunch` cert variant with mostly intact structure.
- **Important symbols/config:** Big SAN/constraint set + OCSP/CRL URLs.
- **Dependencies/integration:** High-coverage large-profile parse.
- **Risks/study notes:** Useful performance baseline across postlunch cluster.

### `3cf366b1bd17fc45524f198bc9046558a4b1f672`
- **Purpose:** `postlunch` near-duplicate with minor field mutations.
- **Important symbols/config:** Same extension-heavy layout, slight encoding drift.
- **Dependencies/integration:** Differential fuzzing within same structural family.
- **Risks/study notes:** Compare parser paths and error points vs sibling seeds.

### `3daedebb27c033775945d7e1f344012d63fe05d9`
- **Purpose:** VPN cert variant (`soc1..zbrin`) with standard CRL DP block.
- **Important symbols/config:** CDP URL and ICA CRL naming fields.
- **Dependencies/integration:** CRL distribution point parsing.
- **Risks/study notes:** Legacy-profile regression seed.

### `3db5f1d0bbb02a7b700c3522e8398ae7bd161a92`
- **Purpose:** Another huge aDog/IDS repetition stress sample.
- **Important symbols/config:** Multiple duplicated cert extension sequences.
- **Dependencies/integration:** Parser resilience under repeated large extension chunks.
- **Risks/study notes:** Critical for detecting cumulative-state bugs.

### `3e6b7d1d08d59fede54140ce40ad7c87b267e765`
- **Purpose:** Q_CA_2 cert with IP-as-CN and email fields.
- **Important symbols/config:** CN `183.181...`, email SAN-like field, CA reference.
- **Dependencies/integration:** Mixed IP/DNS/email name decoding.
- **Risks/study notes:** Useful for GeneralName type discrimination correctness.

### `3fbeb98e3b02afcb71c0592a5f3ba70951720936`
- **Purpose:** COMODO ECC duplicated-extension mutation.
- **Important symbols/config:** Multiple AKI/SKI/keyUsage repeats, malformed SAN tail.
- **Dependencies/integration:** Duplicate extension handling.
- **Risks/study notes:** Good for validating deterministic handling of repeated critical OIDs.

### `3fcf359cfa267171feacc97f0e62451ddb04ec97`
- **Purpose:** ADG variant with policy text corruption.
- **Important symbols/config:** Broken policy URLs and statement strings.
- **Dependencies/integration:** Policy text parser and UTF handling.
- **Risks/study notes:** Useful for malformed textual qualifier boundaries.

### `3fd2132dfa9bd8b9d61160eb2234e3c26d65c111`
- **Purpose:** Small malformed cert with broken AKI/SAN components.
- **Important symbols/config:** Mixed random bytes in extension values.
- **Dependencies/integration:** Extension decode failure paths.
- **Risks/study notes:** Fast reproducer for extension bounds bugs.

### `400ea291958ee9263af508544d0df93def72cb34`
- **Purpose:** ADG signing cert with mostly valid structure and slight CDP corruption.
- **Important symbols/config:** ECC key, AIA/CDP URL, policy statements.
- **Dependencies/integration:** Balanced near-valid ADG parser path.
- **Risks/study notes:** Good baseline to compare against more damaged ADG seeds.

### `401908071b31cb72c5c0ff6ae17be8b7522acf67`
- **Purpose:** HARICA variant with slight SPKI marker corruption.
- **Important symbols/config:** Standard HARICA extension set with minor payload deviations.
- **Dependencies/integration:** Complex policy/url decoding.
- **Risks/study notes:** Useful for tolerance testing with near-valid crypto payload.

### `4082a53d831e53bf5fc9a113919a1e1b83d26923`
- **Purpose:** IPSCA sample with many repeated support@gopc and CRL entries.
- **Important symbols/config:** Duplicated SAN/email/CRL extension records.
- **Dependencies/integration:** GeneralName + URI + duplicate extension logic.
- **Risks/study notes:** High for parser state confusion on repeated semantically similar extensions.

### `40c2b9db082be129b5d8f491780c1c44e06a67cf`
- **Purpose:** ASA temporary cert with truncated/overwritten subject text.
- **Important symbols/config:** Corrupted CN and date fields.
- **Dependencies/integration:** Small malformed ECC path.
- **Risks/study notes:** Good quick-fail seed for string parser robustness.

### `4127e55f1d1c8b2da70daaf800e57b7bc982332e`
- **Purpose:** Minimal cert with malformed SAN `1.2.840...` style token.
- **Important symbols/config:** Tiny DN, damaged extension syntax.
- **Dependencies/integration:** Extension parser edge handling.
- **Risks/study notes:** Useful for OID-vs-IA5 confusion cases.

### `416492972006b8806f9564fb8bbfca5c88b97c94`
- **Purpose:** ASA cert with duplicated subject segment and misordered fields.
- **Important symbols/config:** Repeated CN/SPKI text fragments.
- **Dependencies/integration:** ASN.1 structural resilience.
- **Risks/study notes:** Tests parser behavior under duplicated contiguous substructures.

### `41b5fb659a1f381b2218a00726db1d320f7fc076`
- **Purpose:** SAFE-Biopharma/JNJ cert (cleaner variant).
- **Important symbols/config:** Policy OID matrix, LDAP/HTTP AIA/CDP.
- **Dependencies/integration:** Rich policy parser baseline.
- **Risks/study notes:** Useful reference to compare with corrupted SAFE variants.

### `427d6fe58a35f2803eeb594ed681dd0630cf94f9`
- **Purpose:** ASA cert with massive angle-bracket corruption in CN.
- **Important symbols/config:** Subject text floods and partly zeroed key area.
- **Dependencies/integration:** String and key parser hardening.
- **Risks/study notes:** Catches pathological character-run handling issues.

### `428e6e5042f8a04e74e1affb8dabd676563b0979`
- **Purpose:** GOST TK26 recipient cert (256-bit) sample.
- **Important symbols/config:** Recipient role text, GOST OIDs, AKI/SKI linkage.
- **Dependencies/integration:** GOST cert role/profile decoding.
- **Risks/study notes:** Useful counterpart to ORIGINATOR and 512-bit variants.

### `442e31d1f9532a4e6f0d4a7a49c99eac1a59dc8b`
- **Purpose:** aDog/IDS giant repetition seed (variant with additional corruption).
- **Important symbols/config:** Reused extension blocks with altered bytes/URLs.
- **Dependencies/integration:** Extreme extension parser stress.
- **Risks/study notes:** Should be monitored for CPU/memory spikes.

### `4478f06b54f1b1fdbf894d12968f793a86a37e4b`
- **Purpose:** `KBG1-PRT...` cert with malformed AKI/SAN text.
- **Important symbols/config:** Date-validity normal but textual extension corruption.
- **Dependencies/integration:** SAN and AKI decode branches.
- **Risks/study notes:** Good for malformed DNS label handling.

### `44ce7d110bc83c65d368e0ee17022c16eff518bc`
- **Purpose:** COMODO ECC variant with heavily broken issuer attributes.
- **Important symbols/config:** Mutated OIDs and repeated extension chains.
- **Dependencies/integration:** Attribute OID parser and extension dispatcher.
- **Risks/study notes:** Good for unknown/invalid OID fallback safety.

### `44f11c6d89d0698a74cb2375780b5dfe889e45b3`
- **Purpose:** COMODO ECC mutation with altered company/CA labels.
- **Important symbols/config:** Distorted DN + repetitive usage bits.
- **Dependencies/integration:** DN parser and keyUsage processing.
- **Risks/study notes:** Ensures parser remains stable on semantically absurd but syntactic certs.

### `4516fd70c14343d5bce08be330bd5379db608eaf`
- **Purpose:** `cassa` cert with wildly inconsistent chronology.
- **Important symbols/config:** Multiple time windows that conflict across extensions.
- **Dependencies/integration:** Time validation decode.
- **Risks/study notes:** Ideal for testing date parser hard-fail logic.

### `453ff47910e47be007f59565b47644c9728864dc`
- **Purpose:** DSA-like `ALEX Offener Kanal Berlin` self-issued cert.
- **Important symbols/config:** Legacy DSA OIDs, email-like attributes, standard KU/EKU.
- **Dependencies/integration:** DSA branch + German locale DN.
- **Risks/study notes:** Valuable non-RSA/ECC compatibility seed.

### `46651ee159d826074cae52d9ec04badc184072c3`
- **Purpose:** `Raijin` ECC mutation with date corruption and duplicate body fragments.
- **Important symbols/config:** Repeated cert segments, malformed timestamp.
- **Dependencies/integration:** Resynchronization after mid-stream corruption.
- **Risks/study notes:** Detects parser recovery path inconsistencies.

### `46a7cc35e47121aa3c71638b9c926277a6d35510`
- **Purpose:** COMODO ECC DV-like cert with realistic extension set and mild mutation.
- **Important symbols/config:** Valid-looking AIA/OCSP/CDP + SAN list.
- **Dependencies/integration:** Near-real-world ECC parser baseline.
- **Risks/study notes:** Good for comparing strict-vs-lenient parser behavior.

### `46d0f5a24084cb3cf5454df1ef1a93084eaca12c`
- **Purpose:** Synthetic zero-filled cert similar to `2c2ca...` with repeated chunks.
- **Important symbols/config:** Placeholder fields and repeated extension copies.
- **Dependencies/integration:** Degenerate-value handling.
- **Risks/study notes:** Detects assumptions that values are non-empty/meaningful.

### `46e563c2b0c65443b8054b32fed1d924b6c7640f`
- **Purpose:** Tiny malformed cert with unusual subject tag placement.
- **Important symbols/config:** Corrupted tag/class in subject and extension fields.
- **Dependencies/integration:** ASN.1 tag decode error paths.
- **Risks/study notes:** Good seed for malformed tag-type crash prevention.

### `470473f7bf059c5c2b5b5d5ace66378872899a61`
- **Purpose:** COMODO ECC variant with broken criticality/keyUsage sequences.
- **Important symbols/config:** Corrupted repeated `U.29.15` blocks and malformed issuer bytes.
- **Dependencies/integration:** Critical extension interpretation logic.
- **Risks/study notes:** Tests critical-flag handling under malformed extension payloads.

### `47189b7760b8639c433a6135fb6f37f4c8ed99d6`
- **Purpose:** Bracket Computing ELB hostname cert (small ECC).
- **Important symbols/config:** Long ELB DNS CN, short extension set.
- **Dependencies/integration:** ECC + long DNS label parsing.
- **Risks/study notes:** Useful for hostname length/character validation.

### `472b9388239e4788d2b497bea3d756a1a795b144`
- **Purpose:** Tiny malformed cert with corrupted header/type bytes.
- **Important symbols/config:** Broken tag classes and near-empty values.
- **Dependencies/integration:** Early ASN.1 structural rejection.
- **Risks/study notes:** Quick parser hardening canary.

### `474ab9dc2d79c4d1c80e511cfc8dacf22c3a7f8d`
- **Purpose:** `cassa` cert with severe validity-field mutation.
- **Important symbols/config:** Impossible dates and malformed CRL-related tags.
- **Dependencies/integration:** Time/extension parser edge paths.
- **Risks/study notes:** Strong date-parser negative case.

### `47a4849f57acfa69ec9279f04ada28bb5c7fe86d`
- **Purpose:** `cassa` variant with repeated malformed `notAfter` blocks.
- **Important symbols/config:** Multiple partial validity encodings.
- **Dependencies/integration:** Parser recovery after repeated corrupted time fields.
- **Risks/study notes:** Useful for ensuring no infinite retry loops in time decode.

### `47f3929a0856273a183624be179e7b382d0855c8`
- **Purpose:** IPSCA/GoPC cert with many corrupted URL extensions.
- **Important symbols/config:** Repeated malformed CRL/OCSP URLs and extension IDs.
- **Dependencies/integration:** URI parser and extension dedup path.
- **Risks/study notes:** Good for malformed URL character handling.

### `482e86a1b3367ce1e31149de8a7891b6eb7a7112`
- **Purpose:** Tiny malformed cert with punctuated SAN extension.
- **Important symbols/config:** Broken extension value formatting.
- **Dependencies/integration:** Extension decode minimal path.
- **Risks/study notes:** Quick negative case for strict ASN.1 length checks.

### `484f1b53114006d581e58e7ed2124f1dcedb64ae`
- **Purpose:** ASA cert with invalid universal-string marker corruption.
- **Important symbols/config:** Broken date + malformed algorithm/subject text.
- **Dependencies/integration:** String type parser and ECC decode.
- **Risks/study notes:** Validates safe handling of unexpected ASN.1 string types.

### `487cf2ace7ecd0d19bc82e2c046be92d1d2f3e3e`
- **Purpose:** Tiny malformed cert with partial extension zeroing.
- **Important symbols/config:** Cut-off extension payload and malformed OIDs.
- **Dependencies/integration:** Bounds checks on extension reads.
- **Risks/study notes:** Useful for detecting out-of-range reads.

### `49930350b19c72fa6138e3751f47d7c45ec84bbd`
- **Purpose:** IPSCA certificate with typo-injected issuer and extension URLs.
- **Important symbols/config:** Slight DN and URL text mutations.
- **Dependencies/integration:** URL parser tolerance and DN normalization.
- **Risks/study notes:** Good for subtle text mutation fuzz coverage.

### `4a3cdc0e9ef4db124353664830baaf641142944b`
- **Purpose:** Extremely tiny mostly-zero seed.
- **Important symbols/config:** Zeroed key area and placeholder extension bytes.
- **Dependencies/integration:** Parser startup and minimal object handling.
- **Risks/study notes:** Ensures parser exits safely on effectively empty cert body.

### `4a3f6e08e7294028d9711047955fca268b4fb989`
- **Purpose:** aDog/IDS giant duplicate-extension variant.
- **Important symbols/config:** Repeated blocks and mixed minor textual corruption.
- **Dependencies/integration:** Maximum extension-duplication stress path.
- **Risks/study notes:** Strong candidate for memory pressure regression testing.

### `4bc5e9f1ccbbcbc0c2621cad2ac67723d968f45c`
- **Purpose:** `postlunch` large cert variant with slight locality typo (`Du"lin`).
- **Important symbols/config:** Full postlunch extension suite.
- **Dependencies/integration:** Large cert parsing with subtle DN corruption.
- **Risks/study notes:** Good for tolerance to minor DN textual anomalies.

### `4cab4c263ef3ef8d78eceba2d79fee175c20044f`
- **Purpose:** Tiny malformed sample with slight date mutation.
- **Important symbols/config:** Minimal extensions, broken validity.
- **Dependencies/integration:** Fast parse-fail path.
- **Risks/study notes:** Useful micro-regression seed.

### `4decf9cfcad926f9f3cf71da7a4e891d86e86288`
- **Purpose:** Small `aussenstelle-scv1` cert variant.
- **Important symbols/config:** Repeated subject attributes and modest corruption.
- **Dependencies/integration:** RSA SPKI and subject attribute parsing.
- **Risks/study notes:** Baseline for mid-size malformed-but-readable cert.

### `4e00787f96bb46ed85aab861cb1a293cfaa56ba3`
- **Purpose:** WISeKey/ICC-CPI large corpus variant with altered constraint subtree.
- **Important symbols/config:** Dense OID matrix and malformed alternative names.
- **Dependencies/integration:** Deep extension + general-name recursion.
- **Risks/study notes:** High-depth parse stack and duplicate subtree handling.

### `5060ee9ad941fdd9b412783d9bde0b1b35aa4091`
- **Purpose:** aDog/IDS giant variant with slight admin email mutation.
- **Important symbols/config:** Huge repeated extension sequences.
- **Dependencies/integration:** Endurance test for extension parser.
- **Risks/study notes:** Useful for reproducible stress/perf benchmarking.

### `510a0c7165a6792d765c1a2dd8217b5bfebeb55d`
- **Purpose:** Equifax Secure CA style legacy root cert.
- **Important symbols/config:** Old-style CRL DP and self-issued AKI/SKI.
- **Dependencies/integration:** Legacy PKIX root profile parser.
- **Risks/study notes:** Important compatibility reference for ancient cert formats.

### `514400ba18950a787e4e777edf3d088c8cc08a91`
- **Purpose:** Tiny malformed cert with random binary in extension values.
- **Important symbols/config:** Single-char CN and corrupted AKI/SAN.
- **Dependencies/integration:** Extension value bounds checking.
- **Risks/study notes:** Quick-fail seed for malformed OCTET STRING payloads.

### `515cb1fff290cdbc7c440bbb6712776ee999ff55`
- **Purpose:** `cassa` seed with severe date/value desynchronization.
- **Important symbols/config:** Corrupted validity strings and policy ext fragments.
- **Dependencies/integration:** Time parser + extension decode.
- **Risks/study notes:** Good for parser synchronization recovery checks.

### `5170f95d0af1e2475b11c4f9c9fa833b5013a672`
- **Purpose:** CN government-like cert with Chinese text, mixed valid/invalid extensions.
- **Important symbols/config:** Non-ASCII issuer/subject, repeated EKU-like entries.
- **Dependencies/integration:** Multi-encoding DN parser.
- **Risks/study notes:** Useful for encoding conversion robustness.

### `524242191166095202482c46460ccf87e47a1014`
- **Purpose:** ASA temporary cert with punctuation mutation (`S>...`).
- **Important symbols/config:** Broken CN and normal ECC skeleton.
- **Dependencies/integration:** String handling path.
- **Risks/study notes:** Another short malformed control in ASA family.

### `52d31f39741f0c60e93accd4d1c0e7a9945c6d17`
- **Purpose:** Tiny malformed cert with altered SAN punycode-like token.
- **Important symbols/config:** Corrupted SAN OID/value.
- **Dependencies/integration:** SAN/IA5 parser robustness.
- **Risks/study notes:** IDN handling edge case.

### `5339cf0eea307937de606fc1873090a56f2ba246`
- **Purpose:** VPN cert variant with typo in cluster name.
- **Important symbols/config:** `us-fw-\luster` string corruption, CDP URL.
- **Dependencies/integration:** String sanitation and CRL URL parsing.
- **Risks/study notes:** Checks parser behavior with backslash/control-like chars in DN.

### `5358f49af342dd693d690d4c58703c950e411c75`
- **Purpose:** `gbconsite.de` cert with broad EKU and custom URL extensions.
- **Important symbols/config:** Rich EKU matrix, multiple organization URLs, CRL links.
- **Dependencies/integration:** EKU parser and URI handling.
- **Risks/study notes:** Good feature-rich non-mainstream profile seed.

### `53769fc6d0e5cbb1d614cd7a82fecff7631965e3`
- **Purpose:** VPN cert near-duplicate with mostly intact structure.
- **Important symbols/config:** CDP and ICA CRL references.
- **Dependencies/integration:** CRL DP parser.
- **Risks/study notes:** Differential seed for same profile stability.

### `5412e58ef8afd0997d376ff772443c94f450f3ca`
- **Purpose:** COMODO ECC variant with altered SAN domain (`sni72076...`).
- **Important symbols/config:** Repeated extension blocks and malformed tail names.
- **Dependencies/integration:** SAN + duplicate extension decode.
- **Risks/study notes:** DNS label parsing and extension-state robustness.

### `542940d8c9ac22975afe8e4cf05c44946408d1a5`
- **Purpose:** `cassa` cert with date scrambling.
- **Important symbols/config:** Contradictory `notBefore/notAfter`, malformed extension bytes.
- **Dependencies/integration:** Time and extension parsers.
- **Risks/study notes:** Strong negative test for chronological consistency checks.

### `547f94b9939c06d567e438796c9e48cf67961174`
- **Purpose:** Tiny malformed cert family sample.
- **Important symbols/config:** Minimal extensions with corrupted OID bytes.
- **Dependencies/integration:** Lightweight parser fail path.
- **Risks/study notes:** Fast crash guard seed.

### `548a9bdb41e76c96ae26af700cca1d5afefc1caa`
- **Purpose:** `gbconsite` variant with altered keyUsage fields.
- **Important symbols/config:** Similar rich extension set as `5358f...` with minor corruption.
- **Dependencies/integration:** EKU/URL extension handling.
- **Risks/study notes:** Compare parser output against cleaner sibling.

### `54cb5cad9bf6567a185d7e79c831b97b9c735400`
- **Purpose:** Tiny malformed cert with altered date prefix.
- **Important symbols/config:** Minimal DN, small extension set.
- **Dependencies/integration:** UTCTime error handling.
- **Risks/study notes:** Date parser micro-edge.

### `54cd93447b2ce99a674e18039e1a67389152ba3e`
- **Purpose:** Tiny malformed cert with weird SAN token.
- **Important symbols/config:** Corrupted SAN IA5-like content.
- **Dependencies/integration:** SAN string validation.
- **Risks/study notes:** Detects lax SAN parsing.

### `54e3690d10932512b3d657230939d822466a1ddd`
- **Purpose:** Kansas Data server cert with realistic enterprise extensions.
- **Important symbols/config:** CA issuer links, CRL/AIA URLs, server EKU.
- **Dependencies/integration:** Realistic RSA EE profile parser.
- **Risks/study notes:** Good compatibility baseline with moderate corruption.

### `54e5357f28b5e2872d4cb602a228f2e2cf5c30b4`
- **Purpose:** COMODO ECC variant with SAN `sni72076...`.
- **Important symbols/config:** Similar repeated extension corruption + wildcard names.
- **Dependencies/integration:** ECC parser and SAN list handling.
- **Risks/study notes:** Useful cross-check with other COMODO siblings.

### `5544919302159cb74b17f4a9f3dd1312cd2f0b0d`
- **Purpose:** Corrupted self-signed cert with `CAcert`-style DN.
- **Important symbols/config:** Broken serial/signature blocks and malformed SANs.
- **Dependencies/integration:** Root-like profile with heavy corruption.
- **Risks/study notes:** Ensures parser doesn’t trust root-profile assumptions.

### `569493294998a3a5f470f112fc44d3ba4c1e62cb`
- **Purpose:** Truncated seed (`0�`) for extreme short-input handling.
- **Important symbols/config:** No meaningful ASN.1 structure.
- **Dependencies/integration:** Earliest possible decoder entry failure.
- **Risks/study notes:** Critical for out-of-bounds prevention on tiny inputs.

### `574f95baad15be66b29733aa5fe65cef8b740c44`
- **Purpose:** COMODO ECC variant with one-second validity mutation.
- **Important symbols/config:** Slightly shifted dates and repeated malformed extensions.
- **Dependencies/integration:** Time parser + duplicated extension logic.
- **Risks/study notes:** Good for off-by-one date handling checks.

### `575c800aa1a640007c65d786469378ae5056e91a`
- **Purpose:** Large `postlunch` variant with minor SAN bytes corruption.
- **Important symbols/config:** Big extension set; mostly same as cluster.
- **Dependencies/integration:** Large-profile parse stability/perf.
- **Risks/study notes:** Use for differential testing vs other postlunch seeds.

### `577cca435b8ae19facf3feb4947862052460cafb`
- **Purpose:** Very large GlobalSign/Firebase wildcard SAN cert.
- **Important symbols/config:** Massive SAN list with many domains, OCSP/CRL, org validation chain.
- **Dependencies/integration:** Real-world extreme SAN cardinality and wildcard parser path.
- **Risks/study notes:** High-value stress seed for SAN memory usage, DNS validation, and performance.

### `57d2659a712caeab1b8b525203ce7a2c66b05e22`
- **Purpose:** CN government-like cert variant with encoding corruption.
- **Important symbols/config:** Non-ASCII fields and repeated EKU-like values.
- **Dependencies/integration:** Multibyte decoding + extension parser.
- **Risks/study notes:** Confirms robust handling of broken multibyte labels.

### `58c03903b68a371fa321f0102ebe563d5bcd6b79`
- **Purpose:** ZeroShell large SAN explosion variant.
- **Important symbols/config:** Huge repeated SAN values, malformed host tokens.
- **Dependencies/integration:** SAN parser stress and allocation behavior.
- **Risks/study notes:** Strong DoS-style corpus member.

### `58cd277e5d53a463fd838692a61947f53f040bdb`
- **Purpose:** Tiny malformed cert with inserted printable-string text.
- **Important symbols/config:** Mixed null bytes and text in extensions.
- **Dependencies/integration:** String decoding under malformed ASN.1.
- **Risks/study notes:** Good for mixed binary/text payload handling.

### `58fb953ce8f894d4f58d9000145214e6c1e119de`
- **Purpose:** RU PKCS12 receiver cert with GOST signature.
- **Important symbols/config:** Short validity and minimal extensions.
- **Dependencies/integration:** GOST EE certificate path.
- **Risks/study notes:** Baseline for PKCS12 receiver profile parsing.

### `58fbc4438d78bf96972f7a1d99b91abe65dd459e`
- **Purpose:** `cassa` variant with malformed date separators and CRL ref drift.
- **Important symbols/config:** Mixed punctuation inside times.
- **Dependencies/integration:** Time parser strictness.
- **Risks/study notes:** Good for rejecting loosely formatted time strings.

### `58ffa9a6222ea0c78bbe466e70895e8b652722ea`
- **Purpose:** `KBG1-PRT` variant with heavy extension corruption.
- **Important symbols/config:** Broken SAN/AKI text and malformed DN bytes.
- **Dependencies/integration:** SAN and extension decode.
- **Risks/study notes:** Tests parser safety on partially random extension content.

### `595c5e54f662c538635dd5b6e5bbdd068865db4e`
- **Purpose:** Sofid CA root-like cert with LDAP CRL URI.
- **Important symbols/config:** Italian DN, policy OID, LDAP CDP.
- **Dependencies/integration:** LDAP URI and legacy CA profile parsing.
- **Risks/study notes:** Useful compatibility seed for older European CA profiles.

### `597b1e86c87acd88e0f852be9db249996d6189b6`
- **Purpose:** Korea GPKI CA cert.
- **Important symbols/config:** Korean government DN, CRL/AKI/SKI and policy blocks.
- **Dependencies/integration:** Non-Latin DN handling + CA extension path.
- **Risks/study notes:** Important regional-encoding/interoperability case.

### `5a316b6a30bb34c603ec4efc56cec3e022ab738f`
- **Purpose:** Large `postlunch` variant with repeated tail blocks.
- **Important symbols/config:** Same large SAN/URI patterns with corruption.
- **Dependencies/integration:** High-load general-name parsing.
- **Risks/study notes:** Compare with other postlunch seeds for deterministic resource usage.

### `5a6f5fb5f107cd1f6678fff342ad4a3e4001c970`
- **Purpose:** ASA temporary cert with large null area in SPKI.
- **Important symbols/config:** Zeroed key bits and malformed CN.
- **Dependencies/integration:** ECC key validation path.
- **Risks/study notes:** Rejecting all-zero/low-entropy key data safely.

### `5aa3c8afa0c89038c509026d2a48d790521f92a5`
- **Purpose:** GeoTrust Global CA root cert sample.
- **Important symbols/config:** Standard root extensions (AKI/SKI, CRL DP, policy).
- **Dependencies/integration:** Trusted-root profile baseline.
- **Risks/study notes:** Good anchor for expected-success parsing compared to malformed peers.

### `5ac6cb24af48b9a3900b5bb1fd04b2dd16c16102`
- **Purpose:** ADG signing cert variant with truncated policy text.
- **Important symbols/config:** ECC key + AIA/CDP + partially corrupted statements.
- **Dependencies/integration:** Policy text decode with multibyte Cyrillic.
- **Risks/study notes:** Tests graceful handling of truncated text qualifiers.

### `5bf859ec9395b73f5ed5adfdfaa9c1add2ec23ff`
- **Purpose:** Synthetic cert with unusual attributes (`nounit,O=org`, `Dr.`).
- **Important symbols/config:** Long RSA key, sparse but valid-looking extension set.
- **Dependencies/integration:** Generic RSA parser with atypical DN attributes.
- **Risks/study notes:** Good for attribute type mapping edge cases.

### `5c47408aff8d62813ec87a31cd55dab95d67ccb4`
- **Purpose:** COMODO ECC variant with typo in org field (`CrMODO`).
- **Important symbols/config:** Repeated keyUsage-like sequences.
- **Dependencies/integration:** DN string parser and extension repetition handling.
- **Risks/study notes:** Tests tolerance to subtle DN corruption.

### `5d852ffb5cd4e69970da869570238fbdfe5ff29e`
- **Purpose:** COMODO ECC DV sample with duplicated CRL/CPS extension blocks.
- **Important symbols/config:** Repeated OCSP/CRL entries and malformed URL bytes.
- **Dependencies/integration:** URI parser and duplicate extension logic.
- **Risks/study notes:** Stress case for extension dedup and criticality consistency.

### `5d8f855c49e64b34b8af9f809f49b3559a12bfba`
- **Purpose:** CAcert-derived root cert with huge SAN set and corrupted content.
- **Important symbols/config:** Massive DNS list, policy/OCSP refs, text corruption.
- **Dependencies/integration:** Extreme SAN parser stress.
- **Risks/study notes:** High DoS relevance; track parse time/memory carefully.

### `5dda94adb6fd794a87e9837f5f52dc9608d364e6`
- **Purpose:** `aussenstelle-scv1` variant with modified attribute tags.
- **Important symbols/config:** Similar compact RSA structure with corruption in attribute OIDs.
- **Dependencies/integration:** Attribute tag parser resilience.
- **Risks/study notes:** Good for malformed attribute-type handling.

### `5de8f9db720d083b1e319ec8bb9223520ecc4bba`
- **Purpose:** Minimal GOST `Example` cert variant.
- **Important symbols/config:** Simple subject, GOST OIDs, short signature.
- **Dependencies/integration:** GOST minimal path baseline.
- **Risks/study notes:** Compare with bigger GOST seeds for branch coverage.

### `5e471c896ec63ccd08633b4ed7236a248b5d1d86`
- **Purpose:** ECC cert with duplicated subject blocks and malformed SPKI bytes.
- **Important symbols/config:** Repeated country/org fields and SAN host entries.
- **Dependencies/integration:** DN deduplication/handling and SAN parsing.
- **Risks/study notes:** Useful for repeated-RDN behavior checks.

### `5e7b431ca1d7e97d03b187685acde6a9d5f49393`
- **Purpose:** IPSCA seed with repeated keyUsage/basicConstraints waves.
- **Important symbols/config:** Massive extension duplication and malformed chars.
- **Dependencies/integration:** Extension parser stress/perf path.
- **Risks/study notes:** Strong candidate for extension loop/path explosion testing.

### `5f28f532f7d888c623367657d41ded7dc3f77384`
- **Purpose:** IPSCA sample with heavy duplicated AIA/CRL entries and malformed mail fields.
- **Important symbols/config:** Repeated `CLASASEA` CRL references.
- **Dependencies/integration:** URL + SAN email decoding.
- **Risks/study notes:** Good for malformed URL and duplicate extension behavior.

### `5f3db6dc31c51633bdad9934bbd455c0b57e4307`
- **Purpose:** Very large StartCom wildcard server cert (`*.klafka-hinz.de`).
- **Important symbols/config:** Huge RSA key block, policy/CRL/AIA and SAN entries.
- **Dependencies/integration:** Large real-world-ish wildcard profile parser.
- **Risks/study notes:** Valuable stress seed for big-key and long extension handling.

### `5ff7e337a34279a799120b6cb49c793bffb612b4`
- **Purpose:** IPSCA/GoPC variant with repeated malformed CRL entries.
- **Important symbols/config:** Duplicate `walCLASASEA` URL patterns.
- **Dependencies/integration:** Extension duplication and URI parser path.
- **Risks/study notes:** Good for detecting URL parser corner-case crashes.

### `607ff28d208bb557eda67ae13b410030b6bbf2e4`
- **Purpose:** ASA cert with substituted subject token (`Arary...`).
- **Important symbols/config:** Plus/truncation corruption in CN.
- **Dependencies/integration:** String decode and malformed subject handling.
- **Risks/study notes:** Quick malformed-string seed.

### `610e4385af6cab1fc24610bcc211b98673d4cf34`
- **Purpose:** ASA cert with partially zeroed key/signature and broken dates.
- **Important symbols/config:** Null bytes in SPKI and malformed date tags.
- **Dependencies/integration:** ECC parser guardrails.
- **Risks/study notes:** Key for bounds checking around zero-filled BIT STRINGs.

### `621f34c4fdd7e93f9b8f18224ba0bcd1c63a4771`
- **Purpose:** SuperPlat terminal cert (GOST) with CA linkage.
- **Important symbols/config:** RU DN, GOST OIDs, OpenSSL-generated note.
- **Dependencies/integration:** GOST EE + AKI/SKI/BasicConstraints parsing.
- **Risks/study notes:** Useful realistic GOST enterprise profile.

### `6247a4ddf4cb63c407a6590a9a067a6a6a73212b`
- **Purpose:** COMODO ECC cert with huge SAN list of many domains.
- **Important symbols/config:** Long SAN wildcard/domain set, CRL/OCSP pointers.
- **Dependencies/integration:** SAN parser scalability.
- **Risks/study notes:** Strong for memory/time stress in domain list decoding.

### `62ead2a13760d495cf2eb39e06c62caccd98c721`
- **Purpose:** Tiny malformed cert variant with date corruption.
- **Important symbols/config:** Minimal structure with broken extension tags.
- **Dependencies/integration:** Early parse failure.
- **Risks/study notes:** Micro-seed for regression quickly.

### `6350514d50ffa22435a5da4292a03877d5ad04d6`
- **Purpose:** Tiny malformed cert with altered algorithm bytes.
- **Important symbols/config:** Broken OID sequence in signature algorithm.
- **Dependencies/integration:** Algorithm identifier parser robustness.
- **Risks/study notes:** Ensures safe handling of unknown/invalid AlgorithmIdentifier.

### `635ff6d863c8cb5389368779e348ed8072d1713b`
- **Purpose:** StartCom class-1 server cert (`login.vha.no`) with rich policy/CRL/AIA.
- **Important symbols/config:** Wildcard-like SAN, StartCom policy qualifiers and URLs.
- **Dependencies/integration:** Realistic mid-large RSA EE profile.
- **Risks/study notes:** Good balance of realism and corruption for parser resilience.

### `636093db3fb3c99bdf800f0235483df541abd099`
- **Purpose:** COMODO ECC heavily corrupted with duplicated broken extensions.
- **Important symbols/config:** Invalid OID/value splicing and repeated extension blocks.
- **Dependencies/integration:** Extension decoder resilience.
- **Risks/study notes:** Strong fuzz seed for parser synchronization faults.

### `6363f1fb1b133edb52ce27f36e03022a869b5130`
- **Purpose:** Frank4DD small cert variant with altered subject fields.
- **Important symbols/config:** Date and DN mutations; compact RSA payload.
- **Dependencies/integration:** Small near-valid parser path.
- **Risks/study notes:** Good differential against other Frank4DD seeds.

### `6410bf8973c8c3a425be91d1c093ffcab87c21df`
- **Purpose:** IPSCA variant with repeated CA URL and CRL fragments.
- **Important symbols/config:** Duplicate extension chains and malformed URL text.
- **Dependencies/integration:** URI parser + extension dedup.
- **Risks/study notes:** Repetition-heavy profile for stability/perf checks.

### `6480227bfeb91067b425ede8c0ebc9e52d5d6e4a`
- **Purpose:** COMODO ECC cert variant with duplicated certificatePolicy/CDP chunks.
- **Important symbols/config:** Repeated CPS/CRL blocks and large SAN domain list.
- **Dependencies/integration:** Policy + SAN + URI parsing.
- **Risks/study notes:** High for parser state inconsistency under duplicate sections.

### `649bff6650435bbcf64f34435a4addb142fb4036`
- **Purpose:** HARICA variant with mostly intact data and mild corruption.
- **Important symbols/config:** Standard HARICA extension suite.
- **Dependencies/integration:** Complex CA profile parser baseline.
- **Risks/study notes:** Good for comparing strict vs lenient acceptance thresholds.

### `650831fb7da187ef0464be68a07cecbece459244`
- **Purpose:** U.S. ECA Root CA 2-like cert with repeated extension chunks.
- **Important symbols/config:** Policy OID matrix, LDAP/HTTP links, duplicated fragments.
- **Dependencies/integration:** Heavy policy/URI parsing.
- **Risks/study notes:** Important for checking parser stability on repeated large sections.

### `6516d6f92a993a9a6c2752df1b6c4cf739d4c7c9`
- **Purpose:** COMODO ECC DV variant with noisy duplicated CPS/CRL blocks.
- **Important symbols/config:** Same cloudflare-style CN and repeated extensions.
- **Dependencies/integration:** ECC extension-heavy path.
- **Risks/study notes:** Differential seed for duplicate-extension behavior.

### `655d50379e1854166164cb6de57eebeb58b5b73a`
- **Purpose:** RU PKCS12 issuer cert (GOST) sample.
- **Important symbols/config:** CA/issuer role, short extension list.
- **Dependencies/integration:** GOST CA cert parsing path.
- **Risks/study notes:** Useful baseline for issuer-style PKCS12 certs.

### `65e703b05136d9a7af06431a5e06ba0013fe6b72`
- **Purpose:** `cassa` cert with extreme timestamp corruption and partial struct damage.
- **Important symbols/config:** Invalid mixed-format times and malformed extension data.
- **Dependencies/integration:** Date parser and recovery logic.
- **Risks/study notes:** Strong negative coverage for temporal parsing.

### `65f889956a56091d12cb09d806c272b5998a0c4e`
- **Purpose:** WISeKey/ICC-CPI large mutation with added/altered subtrees.
- **Important symbols/config:** Dense OID forest, repeated constraints and malformed host-like values.
- **Dependencies/integration:** Deep recursion and repeated-extension processing.
- **Risks/study notes:** High-risk seed for parser stack/heap robustness.

### `66189961e3f0cd54235d02b9f09afca71cab9c80`
- **Purpose:** Frank4DD cert with major DN/date corruption.
- **Important symbols/config:** Distorted country/locality and broken validity.
- **Dependencies/integration:** Small-cert fallback/error paths.
- **Risks/study notes:** Good for validating robust diagnostics on malformed DN/time.

### `669b0c1c25add39bdbf14b9b7d564fd3e1d118a3`
- **Purpose:** `cassa` sample with modified serial/time fields.
- **Important symbols/config:** Damaged validity windows and CRL references.
- **Dependencies/integration:** Date parsing + extension continuity.
- **Risks/study notes:** Helps detect parser desync after invalid temporal fields.

### `670b4cc67c8ef563188e9f74d4bd8e5427c9d708`
- **Purpose:** ASA temporary cert with subject escape corruption.
- **Important symbols/config:** Backslash/escaped CN mutations.
- **Dependencies/integration:** Subject string parser.
- **Risks/study notes:** Quick negative test for escaped character handling.

### `671f8dcf2c6d3955dbc6df268ceac53d6464dd7d`
- **Purpose:** IPSCA variant with many malformed URL prefixes.
- **Important symbols/config:** Broken `http://ocsp...`/CRL text and repeated blocks.
- **Dependencies/integration:** URL parser hardening.
- **Risks/study notes:** Strong for malformed URI scheme/path handling.

### `67d5d500ab62a19aa26ec447748953be6d1fc914`
- **Purpose:** Large `postlunch` variant with small payload drift.
- **Important symbols/config:** Same heavy SAN and policy extensions.
- **Dependencies/integration:** Large-input stability/perf path.
- **Risks/study notes:** Differential seed for postlunch cluster.

### `67db357c506aa551a49ed5523b29ff70b34bbb8a`
- **Purpose:** COMODO ECC variant with duplicated extension segments.
- **Important symbols/config:** Repeated CPS/CRL blocks and malformed tokens.
- **Dependencies/integration:** Duplicate extension and URI parsing.
- **Risks/study notes:** Good for parser idempotence testing.

### `67e03b8d20bac31906798b5756d7bad3f6d02c16`
- **Purpose:** `Raijin` ECC sample with large zeroed sections and malformed OIDs.
- **Important symbols/config:** Invalid SPKI/body bytes, weak extension integrity.
- **Dependencies/integration:** ECC key and extension parser robustness.
- **Risks/study notes:** Useful for key-material sanity checks.

### `68a06d22fcd02410e1afa763645155d7d7239a27`
- **Purpose:** CAcert-derived root-style cert with gigantic SAN set and corruption.
- **Important symbols/config:** Huge DNS list and policy/OCSP metadata.
- **Dependencies/integration:** SAN explosion path.
- **Risks/study notes:** High DoS relevance and memory-pressure coverage.

### `68bf4f8afd848fe12794b6831d80d7935e8abb8f`
- **Purpose:** IPSCA cert with repeated extension storms and malformed URL entries.
- **Important symbols/config:** Multiple duplicated key-usage/CRL blocks.
- **Dependencies/integration:** Extension iterator stress.
- **Risks/study notes:** Targets performance and duplicate-handling correctness.

### `69c649502950061786ed66384924f339e4d8e444`
- **Purpose:** Tiny malformed cert with odd DN type bytes.
- **Important symbols/config:** Corrupted subject attribute tags and minimal extensions.
- **Dependencies/integration:** ASN.1 tag validation.
- **Risks/study notes:** Fast failure seed for malformed type handling.

### `69d815bd7fb9c11bb68963588509066bd36df61c`
- **Purpose:** COMODO ECC variant with malformed and repeated policy/CRL chunks.
- **Important symbols/config:** Heavy duplication and URL corruption.
- **Dependencies/integration:** URI/policy + extension duplication path.
- **Risks/study notes:** Good for sustained fuzz coverage of COMODO profile branches.

### `6a22faf6b5f7a3fda27f34f8e8d1f915c766a9c0`
- **Purpose:** CAcert root-like cert with huge SAN and mutated subject serial type.
- **Important symbols/config:** Massive IDN/SAN list and malformed DN fields.
- **Dependencies/integration:** Extreme SAN parser + root-profile path.
- **Risks/study notes:** Very high memory/CPU stress and normalization coverage.

### `6a89ec6f84c1e9475fdd7959e4b6db41b6c61fce`
- **Purpose:** `cassa` cert with malformed chronology and repeated extension payloads.
- **Important symbols/config:** Distorted validity times and duplicated extension blocks.
- **Dependencies/integration:** Date parser resilience.
- **Risks/study notes:** Strong date-related negative case.

### `6aa6d938b1acf4aca049dd8256c28e695e431ba8`
- **Purpose:** U.S. ECA root-like cert with repeated extension payload and corruption.
- **Important symbols/config:** Policy OIDs, LDAP/HTTP pointers, duplicated segments.
- **Dependencies/integration:** Heavy policy and URI decode path.
- **Risks/study notes:** Valuable for ensuring no parser overflow on repeated large blocks.

### `6b4646693e1b850152de0a02875e6491e7a2d986`
- **Purpose:** Fraunhofer service cert variant with malformed URI and text bytes.
- **Important symbols/config:** Realistic AIA/CRL/OCSP set with subtle corruption.
- **Dependencies/integration:** URI + extension parser.
- **Risks/study notes:** Good for URL validation and tolerance boundaries.

### `6bb1bc92d0efba1668e5bc5efb0f47edc6dc2148`
- **Purpose:** Bracket Computing ELB cert variant with altered serial/CN digits.
- **Important symbols/config:** Long ELB DNS CN and compact ECC structure.
- **Dependencies/integration:** DNS string length/character parser with ECC path.
- **Risks/study notes:** Good real-world hostname edge sample with light corruption.

**Cross-file study summary**
- This group is dominated by **X.509 DER mutation seeds** for `gnutls_x509_parser_fuzzer`, especially families: **IPSCA**, **COMODO ECC**, **HARICA**, **postlunch**, **cassa**, **aDog/IDS**, **CAcert SAN explosions**, and **GOST/RU profiles**.
- Key parser surfaces repeatedly targeted: **ASN.1 length/tag integrity, date parsing, duplicate extension handling, SAN/general-name explosion, URI/IA5 decoding, non-ASCII DN strings, and algorithm-specific branches (RSA/ECC/DSA/GOST)**.
- Highest-risk seeds for parser robustness/perf are the **very large repeated-extension corpora** and **massive SAN lists**; shortest crash-canary seeds are the **truncated/minimal malformed blobs**.

