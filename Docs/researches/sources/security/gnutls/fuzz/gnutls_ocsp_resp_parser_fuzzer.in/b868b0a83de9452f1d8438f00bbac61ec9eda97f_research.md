# Research: sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.in/b868b0a83de9452f1d8438f00bbac61ec9eda97f

Source group: `group-026559-52cec76478f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `899e00ac2c89cb3806fadd36798284f16182ce8b`
- **Purpose / integration:** OCSP DER corpus seed for `gnutls_ocsp_resp_parser_fuzzer`, near-valid “Testing Authority” responder chain.
- **Notable symbols/config:** Standard OCSP OID (`1.3.6.1.5.5.7.48.1.1`), SHA1-like `CertID`, long cert/signature blocks.
- **Risk focus / study:** Baseline path for parser state; compare behavior against nearby corrupted variants.

### `8b93f296f933bed1e0d4c7b6a9a20f8aca87a9d7`
- **Purpose / integration:** Mutated sibling of the “Testing Authority” OCSP seed.
- **Notable symbols/config:** Subject DN text damage (`Testing""uthority`), NUL insertions, large zeroed key-material segment.
- **Risk focus / study:** String/ASN.1 length mismatch, malformed BIT STRING / key parsing robustness.

### `8d404cd57182e82196bf7afdf8ede9d5fff16718`
- **Purpose / integration:** Corruption-focused OCSP response seed.
- **Notable symbols/config:** Escaped/mutated DN (`\esting Authority`), algorithm/OID byte swaps.
- **Risk focus / study:** Tag/value confusion and signatureAlgorithm parsing edge cases.

### `8d96fa1ada72f649379e00a06cec884c7635bcbf`
- **Purpose / integration:** Symantec-chain OCSP responder seed (larger real-world style).
- **Notable symbols/config:** CA subject “Symantec Class 3 Secure Server CA - G4”, OCSP EKU, AIA/CPS/RPA URLs.
- **Risk focus / study:** Deep nested cert-extension handling and long-certificate path parsing.

### `8e6c195c8651b3efc77d618ff88d97c2a491dd93`
- **Purpose / integration:** Mutated “Testing Authority” seed with DN field corruption.
- **Notable symbols/config:** Country/attribute fields overwritten by NUL bytes and shifted text.
- **Risk focus / study:** Distinguished Name attribute decoding and bounds checks.

### `8f09ff4d1ff1274273e7c2b1999afff207e27283`
- **Purpose / integration:** OCSP responder-certificate-heavy corpus item.
- **Notable symbols/config:** “Testing Authority OCSP Responder” subject, multiple extension blocks with anomalies.
- **Risk focus / study:** Extension list iteration, duplicate/odd extension tags, parser resilience.

### `8fb8909cdde1fdf5d1710f4be2fdb305d4bf2a02`
- **Purpose / integration:** Symantec-chain mutation variant.
- **Notable symbols/config:** Corrupted issuer/country attributes and DN bytes, still retains CPS/RPA URLs.
- **Risk focus / study:** Partial-valid chain decoding under damaged subject/issuer encodings.

### `90a14206b7d15c09b6d106dbc7f8ea72c4f2ac5a`
- **Purpose / integration:** Symantec OCSP seed with aggressive timestamp/field corruption.
- **Notable symbols/config:** Broken validity times (`551700335959Z` etc.), malformed issuer fields.
- **Risk focus / study:** GeneralizedTime parsing overflow/validation logic.

### `90a6e614d88815789bda4b34a2bc4c8606ceb9dc`
- **Purpose / integration:** “Testing Authority” seed with truncated/repeated tail blocks.
- **Notable symbols/config:** Repeated extension/signature fragments; malformed subject key identifier bytes.
- **Risk focus / study:** Robustness to duplicated ASN.1 sections and truncated continuation.

### `90dca9419440873724d8ec2a51d776e6380ba35d`
- **Purpose / integration:** Highly fuzzed Symantec-style OCSP sample.
- **Notable symbols/config:** Extensive random ASCII/NUL injections, broken OIDs and URL fields.
- **Risk focus / study:** Worst-case malformed input behavior; prevent parser crashes in garbage-rich payloads.

### `919b37b86c8759032dbd5cd5c7f1b52a3ba5afca`
- **Purpose / integration:** “Testing Authority” response with mixed semantic corruption.
- **Notable symbols/config:** Mutated OIDs/signature alg bytes and absurd time values.
- **Risk focus / study:** Time normalization and algorithm-ID strictness.

### `925313b18b1e23c9d83231bc251fb8a57de69382`
- **Purpose / integration:** Mutated baseline with long zeroed key/cert sections.
- **Notable symbols/config:** NUL-filled public key area, partial DN damage.
- **Risk focus / study:** Length-driven memory access safety with zero-content BIT/OCTET strings.

### `9275a3ddc809ab4ed61cb615c517fb5f2a5fad24`
- **Purpose / integration:** Symantec-chain variant with scattered binary corruption.
- **Notable symbols/config:** Damaged AIA/subject fields and malformed date substrings.
- **Risk focus / study:** Parser continuation across partially valid extension sets.

### `9392f69f62b39f2f92f3ab579630051787a77b19`
- **Purpose / integration:** “Testing Authority” seed with duplicated cert portions.
- **Notable symbols/config:** Time field mutation (`20326*...`), repeated certificate-like blocks.
- **Risk focus / study:** Duplicate-object handling and recursion/loop safety.

### `939d187ed9172fe58da53f045b90d44b5a9e104c`
- **Purpose / integration:** Baseline-family mutation targeting DN attributes.
- **Notable symbols/config:** Subject attribute OID swapped (`U+0007` style field), end-date boundary mutation.
- **Risk focus / study:** Non-standard RDN attribute parsing and expiry comparison edges.

### `93b0bb62fbd4a141ab5b4e45b07e7befc6f3c77c`
- **Purpose / integration:** Corrupted baseline with splice-like insertion near tail.
- **Notable symbols/config:** Mixed valid sequence plus appended repeated fragments.
- **Risk focus / study:** Trailing-junk tolerance and re-synchronization of DER parser.

### `944ac4f4f1638073beee19ae0831cb38cbe3cb70`
- **Purpose / integration:** Mostly valid Symantec OCSP chain sample.
- **Notable symbols/config:** Clear CA/responder names, EKU OCSP signing, CPS/RPA links.
- **Risk focus / study:** Reference “good-ish” long sample for regression comparison.

### `94a0c499ed5a61db10912a62be45fae1d19db73f`
- **Purpose / integration:** Symantec sample with severe date and DN corruption.
- **Notable symbols/config:** Impossible times (`403406...`), altered attribute OIDs/chars.
- **Risk focus / study:** Defensive handling of impossible validity periods and corrupted name fields.

### `94b5649ee4e7df4e633c46cfb7f8f5df7e601a7c`
- **Purpose / integration:** Symantec variant focused on broken temporal metadata.
- **Notable symbols/config:** Far-future/invalid date stamps and altered DN attributes.
- **Risk focus / study:** Time parser bounds, integer conversion safety, certificate period checks.

### `94c662bdc5056f0b320f3fe6f94e56934b5e6076`
- **Purpose / integration:** Garbage-injected Symantec response.
- **Notable symbols/config:** Repeated chars (`eeee...`, `pppp...`), long NUL runs.
- **Risk focus / study:** Robustness against repetitive patterns, potential quadratic parsing paths.

### `9549bc01c6d17e44b2e63f0d40bc20b725abf1ef`
- **Purpose / integration:** Symantec-like sample with moderate structural damage.
- **Notable symbols/config:** Subtle extension-field corruption and sporadic NUL injections.
- **Risk focus / study:** Extension parser integrity when top-level structure remains mostly intact.

### `9568004c8c522e8f12e21396d96236d76890b2dd`
- **Purpose / integration:** Mutated Symantec responder cert with malformed extensions.
- **Notable symbols/config:** Broken time, altered OID bytes, partially damaged extension headers.
- **Risk focus / study:** Strict DER length/tag validation under near-valid envelopes.

### `961c9c9405aac31ab6c587a0533fc30ee50619fb`
- **Purpose / integration:** Symantec seed stressing odd temporal values.
- **Notable symbols/config:** Nonsensical producedAt (`000026...`), altered DN OIDs.
- **Risk focus / study:** Date parsing fallback and rejection paths.

### `9627040a0bc71c5ef053fbc0d397bd399bad3c57`
- **Purpose / integration:** Symantec-chain mutation with punctuation-level field damage.
- **Notable symbols/config:** Invalid date char `(` in `170505...`, minor extension text corruption.
- **Risk focus / study:** Character-class validation for time fields.

### `967aecbb71b1d986c83cab1c110c7328eabcf93b`
- **Purpose / integration:** Baseline “Testing Authority” near-canonical sample.
- **Notable symbols/config:** Classic OCSP structure with CA cert/signature payload.
- **Risk focus / study:** Stable comparison seed; helps isolate regressions from heavy mutants.

### `9699017a4ef7ca30b901c914469ad713249b8cac`
- **Purpose / integration:** “Testing Authority OCSP Responder” family with DN typos.
- **Notable symbols/config:** `Authozity` / `Autho2ity` substitutions, extension block oddities.
- **Risk focus / study:** Parser behavior with semantically wrong but syntactically plausible strings.

### `97de7aab804486e89633fa41393021d804fb2aaa`
- **Purpose / integration:** OCSP responder variant with corrupted ASN.1 and OID text.
- **Notable symbols/config:** Damaged responder name/time and injected OID-like plaintext.
- **Risk focus / study:** Tokenization safety when binary mixes with pseudo-text OIDs.

### `984e6b613a862940c5068f5e68622235c3ee3fb3`
- **Purpose / integration:** Baseline-family “Testing Authority” with cert serial corruption.
- **Notable symbols/config:** Certificate serial/ID bytes heavily altered while layout preserved.
- **Risk focus / study:** Integer decoding and serial-number edge handling.

### `98f1228c8e198c01945d0d9a667d41ff57bcfa3d`
- **Purpose / integration:** Symantec seed with mixed RDN/time corruption.
- **Notable symbols/config:** Corrupted country/organization fields and malformed validity.
- **Risk focus / study:** Name parsing resilience and extension traversal correctness.

### `991989a2f1fb26f4622b9514a424c1f8cdd40ab5`
- **Purpose / integration:** OCSP responder sample with extreme quote/repetition noise.
- **Notable symbols/config:** Subject string `Testi""""...`, repeated extension segments.
- **Risk focus / study:** String handling, escaped data tolerance, parser desync recovery.

### `99834a21f010b31b58c7b432afea8717a3eafdbf`
- **Purpose / integration:** Symantec mutation with DN and extension URL corruption.
- **Notable symbols/config:** Broken AIA text and malformed host fragments.
- **Risk focus / study:** Safe URL/IA5String extraction from damaged extensions.

### `99e772af1a5f54caa2995e479e9f17413b4461f3`
- **Purpose / integration:** Symantec-chain malformed OID/time variant.
- **Notable symbols/config:** Time typo (`201073...`), random literal `general` insertion.
- **Risk focus / study:** OID/algorithm parser tolerance to injected plaintext tokens.

### `9a2e3237b8762a077a46c730a0e6a43e8b6821ff`
- **Purpose / integration:** Short OCSP response sample (minimal certificate context).
- **Notable symbols/config:** Compact single-response structure with heavily corrupted times.
- **Risk focus / study:** Small-input parsing paths, minimal sequence handling, underflow checks.

### `9a5cb0777f25d2433a0fedb53190cba119bfbe6e`
- **Purpose / integration:** OCSP responder-family mutation with extension-type shuffling.
- **Notable symbols/config:** Duplicate/shifted `U` extension tags and malformed critical bits.
- **Risk focus / study:** Extension map robustness under repeated/incorrect OIDs.

### `9ab586d3f403bfefb364a3150c16faac556f9045`
- **Purpose / integration:** “Testing Authority” highly damaged mixed-format sample.
- **Notable symbols/config:** Multiple repeated cert/signature fragments and malformed tag bytes.
- **Risk focus / study:** Decoder synchronization after nested corruption.

### `9b1f577c134dcc42396772352b543a6617ad06ed`
- **Purpose / integration:** OCSP responder sample with zeroed key material region.
- **Notable symbols/config:** Public-key body partially NUL-filled; extension duplication.
- **Risk focus / study:** BIT STRING length vs content consistency checks.

### `9b37bce1e711633af22680b9a282dedf2ad2c234`
- **Purpose / integration:** Symantec variant with many RDN/type flips.
- **Notable symbols/config:** Altered DN type bytes and extension IDs (`U6` style corruption).
- **Risk focus / study:** Unknown/invalid extension type handling.

### `9ca90b0a68839582836a5c1e871c1cc4153405a5`
- **Purpose / integration:** Symantec mutation retaining long chain shape.
- **Notable symbols/config:** Minor signature/time and DN noise with largely intact skeleton.
- **Risk focus / study:** Semantic validation after successful structural parse.

### `9d8fd36c716e5bed2572a9b2cb163d7f10fc65b7`
- **Purpose / integration:** OCSP responder sample with broad field corruption.
- **Notable symbols/config:** Tag swaps in DN and extension zones; random binary spikes.
- **Risk focus / study:** Tag-class validation and safe rejection paths.

### `9db5648f3a88bd4c3bb98ddfa016e4899a9da689`
- **Purpose / integration:** Baseline-family mutation focused on extension tag drift.
- **Notable symbols/config:** `U`/`U` substitutions and embedded NULs.
- **Risk focus / study:** Extension parser strictness on expected OIDs/critical flags.

### `9dff4737f8e797fc7b6f777abefe9144d5482b8d`
- **Purpose / integration:** Symantec seed with AIA/URL and issuer corruption.
- **Notable symbols/config:** Mixed ASCII domain fragments and malformed extension payloads.
- **Risk focus / study:** Avoid parser misinterpretation of text-like garbage in DER.

### `9e5ab5834c97ef0e9c8d4372a0769647a806104a`
- **Purpose / integration:** Symantec-chain severe fuzz sample.
- **Notable symbols/config:** Multiple altered OID bytes, odd hostnames (`Xym...`), injected patterns.
- **Risk focus / study:** Hardening against malformed string/IA5/UTF8 extension values.

### `9e890471a412705309fb8ee9791c433fa5371f0b`
- **Purpose / integration:** Symantec OCSP seed with oversized text insertion.
- **Notable symbols/config:** Long `>>>>>>>>` run in subject area and extension tag drift.
- **Risk focus / study:** Large repeated-char handling; avoid pathological parser behavior.

### `9fa36734c4519204fb6aea5165edd7f48079ec05`
- **Purpose / integration:** Symantec mutation with invalid producedAt and extension OID drift.
- **Notable symbols/config:** Weird responder DN (`;` attribute), malformed EKU bytes.
- **Risk focus / study:** Time parse failures and extension filtering.

### `a14f7618e7f841f5328b0fb41d2924d491af9d34`
- **Purpose / integration:** Baseline “Testing Authority” with mild OID/tag corruption.
- **Notable symbols/config:** Attribute type byte swaps (`UD`, `K`), extension id changes.
- **Risk focus / study:** Parser acceptance/rejection boundary for close-to-valid DN structures.

### `a1587891f687df69df79b92087ec899e57a6addb`
- **Purpose / integration:** Baseline mutation with NUL-heavy subject and broken signatures.
- **Notable symbols/config:** Subject text partially zeroed; doubled signer data fragments.
- **Risk focus / study:** Handling of embedded NUL inside printable string fields.

### `a1992bde00779c8cdad625c93e45bafb83c50dd3`
- **Purpose / integration:** Compact OCSP sample with mostly coherent structure.
- **Notable symbols/config:** Small single-response payload, short cert/signature section.
- **Risk focus / study:** Fast-path parser correctness on short valid-ish input.

### `a1dcd3466d73511dd38f978e8fda20a75a74268e`
- **Purpose / integration:** Baseline sample containing duplicated mid-file blocks.
- **Notable symbols/config:** Repeated full certificate/authority sequence appended.
- **Risk focus / study:** Duplicate object handling and state reset between repeated sequences.

### `a4b2f09e386724816c5b263a21da374533a2640c`
- **Purpose / integration:** Responder-family seed with concatenated/repeated chunks.
- **Notable symbols/config:** Date corruption and partial second object splice.
- **Risk focus / study:** Multi-object stream confusion and end-of-object detection.

### `a4d5675b01e56402b3781ccb57c41a07182d7055`
- **Purpose / integration:** Highly malformed Symantec sample with broad byte noise.
- **Notable symbols/config:** Invalid dates, symbolic garbage, repeated patterns (`111...`).
- **Risk focus / study:** Crash resistance under extreme structural and content corruption.

### `a5e5690ca7d4f847075f56e269398de37285a770`
- **Purpose / integration:** Baseline-family sample with time corruption and tag substitution.
- **Notable symbols/config:** NUL-prefixed date, altered extension tag bytes.
- **Risk focus / study:** Time decoding and extension table sanity checks.

### `a68da25336716d4ce80b37b9e83a908dbd240943`
- **Purpose / integration:** OCSP responder mutation with name/hash field perturbation.
- **Notable symbols/config:** Subject text truncation and minor CertID/hash bytes altered.
- **Risk focus / study:** CertID parsing tolerance and request/response matching paths.

### `a72d729878ea4812258d4f85c89e5991481bbc12`
- **Purpose / integration:** Symantec chain variant with malformed producedAt/nextUpdate.
- **Notable symbols/config:** Time field contains control chars/NULs; extension OID text drift (`cOs`).
- **Risk focus / study:** Date parser robustness and IA5 string validation.

### `a742cc351060d2be03d92f8c9b4fd50e148dacfc`
- **Purpose / integration:** Responder-family sample with NUL-inserted key body.
- **Notable symbols/config:** Public key area zeroed in chunks; extension-tag mutations.
- **Risk focus / study:** Length-consistency and safe traversal of sparse key data.

### `a758129cae5314ce2e3bc2356c016bded5b84f3a`
- **Purpose / integration:** Mostly valid Symantec sample with light typo mutation.
- **Notable symbols/config:** Subject typo (`S<mantec`) while core chain remains intact.
- **Risk focus / study:** Semantic-field corruption with structurally valid ASN.1.

### `a7ab4d81f00f9fb8eb2d79b668dc447e84494527`
- **Purpose / integration:** Baseline-family with mixed tag/date corruption and repeats.
- **Notable symbols/config:** Altered DN bytes and repeated trailing cert-like blocks.
- **Risk focus / study:** Robust termination and duplicate tail handling.

### `a881833a44efa4a9246023b3ff40577465c41dbd`
- **Purpose / integration:** Responder-family sample with extreme historical/future date anomalies.
- **Notable symbols/config:** Start date `060323...`, malformed tag bytes in extensions.
- **Risk focus / study:** Date range checks and legacy-time parsing behavior.

### `a8e2046fdcd64d3f32e2bf6eb6ce6563a7d9f30c`
- **Purpose / integration:** Baseline seed with attribute-OID substitutions.
- **Notable symbols/config:** Subject attribute type altered (`U` etc.), near-standard structure.
- **Risk focus / study:** Unknown RDN OID handling without parser abort/crash.

### `a91a2b74a04872e0beb06e112c48852f3763dd8b`
- **Purpose / integration:** Symantec mutation with duplicated/overwritten extension content.
- **Notable symbols/config:** Mixed duplicated responder certificate snippets and malformed AIA blocks.
- **Risk focus / study:** Parser stability under overlapping / repeated extension payloads.

### `aa54e6bbc39e5c4f3dfa2b6169e1f72945a3df19`
- **Purpose / integration:** Baseline-family with malformed date format (`2012.5.29...`).
- **Notable symbols/config:** Non-GeneralizedTime formatting and mild DN typo.
- **Risk focus / study:** Strict time-format validation.

### `aa649bea1833d51f127bac5f73ee1b72a418f90f`
- **Purpose / integration:** Baseline variant with non-standard subject attribute encoding.
- **Notable symbols/config:** Uses unusual attribute bytes and corrupted subject text.
- **Risk focus / study:** Parser handling for unexpected string type/attribute type combos.

### `abc5dae199ce73565f1cd931aba83680f140dfce`
- **Purpose / integration:** Heavily corrupted Symantec sample with ASCII injections.
- **Notable symbols/config:** Random text and OID-like fragments in extension body.
- **Risk focus / study:** Reject malformed extension payloads safely.

### `adaf1c5190bf4e5310fc3e731e902cdba97b8eee`
- **Purpose / integration:** Extreme splice/collision sample (multiple partial objects mixed).
- **Notable symbols/config:** Repeated OCSP response starts and broken boundaries.
- **Risk focus / study:** Stream desynchronization and parser reset safety.

### `af70d159d06b9e1b2f41b400e9ef696050109c9b`
- **Purpose / integration:** Symantec variant with severe DN/type byte mutation.
- **Notable symbols/config:** Country/type fields altered (`3US` etc.), extension IDs shifted.
- **Risk focus / study:** Type decoding robustness across RDN and extension spaces.

### `b16b1618070384ba27d5386af8fd3fd932856f87`
- **Purpose / integration:** Symantec chain mutation with subtle string-level distortions.
- **Notable symbols/config:** `S\cure`, `\GV-D-3857`, and URL field perturbations.
- **Risk focus / study:** Graceful handling of near-valid strings and escaped bytes.

### `b1b6fdd8712e3487c7133d0dce9ece03d2517055`
- **Purpose / integration:** Baseline mutation with quote insertion and NUL-padded key.
- **Notable symbols/config:** `Testing""uthority`, long zero run in key section.
- **Risk focus / study:** Quoted-string anomalies and BIT STRING bounds safety.

### `b2a217d6fda6653fcf084ea22ff8c9c24addc802`
- **Purpose / integration:** Symantec variant with mixed issuer/extension corruption.
- **Notable symbols/config:** Some key bytes replaced; extension parser still traversable.
- **Risk focus / study:** Partial corruption in otherwise long valid chain.

### `b2d9e2215a9eebe7506fbbcd117fc3331b1aceac`
- **Purpose / integration:** OCSP responder sample with early header truncation.
- **Notable symbols/config:** Broken responder name/time prefix plus largely intact cert body.
- **Risk focus / study:** Early-field parse failure path and continuation behavior.

### `b376b5e90801a0e7945b487b87a3edd5523ef800`
- **Purpose / integration:** Symantec mutation with sporadic extension and URL typos.
- **Notable symbols/config:** `Network` misspellings, URL typo (`hptp`), minor integer flips.
- **Risk focus / study:** Non-fatal extension value corruption across long chain.

### `b55074beffd908158ddbe5c378d9700234d51dd2`
- **Purpose / integration:** Responder-family sample with exaggerated future date.
- **Notable symbols/config:** Time mutated to `2086...`, otherwise familiar structure.
- **Risk focus / study:** Acceptance policy for far-future producedAt/thisUpdate/nextUpdate.

### `b6dd30d4e2bd758030ac8dc14889091f390123bc`
- **Purpose / integration:** Symantec chain with signature/validity irregularities.
- **Notable symbols/config:** Garbled algorithm bytes and malformed validity range.
- **Risk focus / study:** AlgorithmIdentifier validation and certificate date consistency.

### `b8593b4fdd28aa138b090d3cd20f7e743dd5bbae`
- **Purpose / integration:** Symantec variant with field retyping in DN.
- **Notable symbols/config:** Attribute types swapped in issuer/subject sequences.
- **Risk focus / study:** Robust decoding when known DN attributes are wrong-tagged.

### `b868b0a83de9452f1d8438f00bbac61ec9eda97f`
- **Purpose / integration:** OCSP responder mutation with spelling and OID/string injections.
- **Notable symbols/config:** `Authytior` typo; OID-like textual fragments in extensions.
- **Risk focus / study:** Parser should reject malformed values without memory faults.

### `ba36e1c7940769f4eab3c3a09244487bf45d6872`
- **Purpose / integration:** Very noisy Symantec corpus entry with multiple concatenated mutations.
- **Notable symbols/config:** Repeated partial headers, host/idna-like fragments, mixed binary/text.
- **Risk focus / study:** Hard crash-resistance test for chaotic multi-error inputs.

### `bc30d72fd5df5d466f275445b927b2336fbb18a1`
- **Purpose / integration:** OCSP responder family variant with name typo + extension drift.
- **Notable symbols/config:** `Authozity` / `Autho2ity`, extension identifiers shifted.
- **Risk focus / study:** Name corruption plus extension traversal resilience.

### `bc3d21beb9b14f919bdde45f5b1eeab8dbcbe56f`
- **Purpose / integration:** Symantec variant with issuer field contamination and strange bytes.
- **Notable symbols/config:** Damaged issuer DN and extension flags.
- **Risk focus / study:** Parser robustness on malformed issuer chain metadata.

### `bc5a8b6231e3a71cce95aaa9f69b0f55e467f341`
- **Purpose / integration:** Baseline “Testing Authority” mutation with punctuation substitutions.
- **Notable symbols/config:** `T<sting` / `Au<hority`, minor signature/trailer damage.
- **Risk focus / study:** String decoding with near-ASCII perturbations.

### `be6ea2ec82b7a3f3f0b00878fa235a2291383459`
- **Purpose / integration:** Noise-heavy Symantec sample with repeated zero regions.
- **Notable symbols/config:** Multiple duplicated extension chunks and NUL floods.
- **Risk focus / study:** Memory-safety and parser progress guarantees under degenerate inputs.

### `be9d66797c102b44dc288ef80167096285f09c75`
- **Purpose / integration:** Symantec variant with date and AIA host corruption.
- **Notable symbols/config:** Start-year mutation (`07020...`) and URL spelling drift.
- **Risk focus / study:** Date parse + URI extension validation.

### `beaba6ceb0d7c01e9a69d2cf601b433549de986e`
- **Purpose / integration:** Compact/short OCSP sample with extreme date corruption.
- **Notable symbols/config:** Very short payload with wildly invalid generalized times.
- **Risk focus / study:** Minimal object handling and time parser hardening.

### `bf112f5c73788531fb1a79ad59dd8fcc247d232c`
- **Purpose / integration:** Baseline mutation emphasizing impossible `producedAt`.
- **Notable symbols/config:** Time starts `000008...`; otherwise recognizable baseline.
- **Risk focus / study:** Parsing/validation split between syntax and semantic date checks.

### `c1ce7a89b88930bd1e023157f9438496d4ac5e4a`
- **Purpose / integration:** Baseline variant with symbolic char substitutions (`+u+` etc.).
- **Notable symbols/config:** Minor algorithm-field perturbation and extension boundary noise.
- **Risk focus / study:** Character-level corruption in DN/algorithm fields.

### `c2247b1ee04a3bab47c2040bde29d5ffa1190b07`
- **Purpose / integration:** Baseline-family with heavy tail duplication.
- **Notable symbols/config:** Repeated authority/cert blobs and malformed extension IDs.
- **Risk focus / study:** Protection against repeated sequence amplification.

### `c2a92360c8a63abe2b90e71f4919837b1b59eb54`
- **Purpose / integration:** OCSP responder mutation with plus-sign and garbage injections.
- **Notable symbols/config:** Subject text partially overwritten (`Auth++...`), extension-list corruption.
- **Risk focus / study:** String/token corruption plus extension iteration safety.

### `c2b5fff7918d7df8dc7e3a0d94b72e837f0ce298`
- **Purpose / integration:** OCSP responder sample with malformed validity period.
- **Notable symbols/config:** Date corruption (`570323445884Z`) and key/signature body still long.
- **Risk focus / study:** Time sanity checks without destabilizing deeper parser paths.

### `c2bcb408673de6549b823009ddb152290345bdd3`
- **Purpose / integration:** Symantec variant with extension-header corruption and URL quirks.
- **Notable symbols/config:** Distorted OIDs, malformed RPA/CPS text, mixed binary noise.
- **Risk focus / study:** Defensive extension parsing in long nested certificates.

### `c3a7db978b0077dea1ba3e3f36fec5a77937e0ac`
- **Purpose / integration:** OCSP responder sample with internal splice and time corruption.
- **Notable symbols/config:** Invalid `producedAt`/`thisUpdate`, repeated inner chunks.
- **Risk focus / study:** Resilience to mid-object splice artifacts.

### `c46fffb2d097b0fdf14b78b9797a59e6bb61ab52`
- **Purpose / integration:** Highly malformed responder-family corpus item.
- **Notable symbols/config:** `>>>>>>>>` runs, broken key/cert body, random binary expansions.
- **Risk focus / study:** Crash hardening under highly adversarial malformed DER.

### `c4a80026d30904eb01a7f3143add1430704f7ed8`
- **Purpose / integration:** Symantec sample with issuer text mutation and IA5/type drift.
- **Notable symbols/config:** Slight DN typos, altered extension text (`utf8String` fragment).
- **Risk focus / study:** Extension string-type mismatches.

### `c4c4f42b796951cf851dcb8fabbefc1571afb015`
- **Purpose / integration:** **Tiny/truncated** OCSP blob (very short malformed seed).
- **Notable symbols/config:** Minimal ASN.1 sequence with broken OID/tags.
- **Risk focus / study:** Early EOF handling and zero-length sequence protections.

### `c4e1782fc77b9d29a028e60b307a00c74b4edad7`
- **Purpose / integration:** Symantec mutation with minor CA label corruption.
- **Notable symbols/config:** `S    tec` and `TG;-D-3857` text glitches.
- **Risk focus / study:** Robustness to embedded NUL in string-valued extensions.

### `c5cc6bca8b817bcb0e21494a7c1c099ed89911e1`
- **Purpose / integration:** Responder-family mutation with altered DN attribute type.
- **Notable symbols/config:** RDN uses nonstandard attribute bytes; serial block altered.
- **Risk focus / study:** RDN decoding fallback and unknown attribute handling.

### `c5dac0a8e989b40b3539d60861b6360f565c0d92`
- **Purpose / integration:** Baseline sample with small tag corruption in extensions.
- **Notable symbols/config:** Extension OID bytes (`U#` / `U `) shuffled.
- **Risk focus / study:** Extension dispatch safety when IDs are near-miss values.

### `c5eb01d07ca7f2d0e64eb533153ec0fc8b8b57e6`
- **Purpose / integration:** Symantec mutation with subtle DN and URL changes.
- **Notable symbols/config:** `T"V-D-3857`, `coM/rpa` style case/byte drift.
- **Risk focus / study:** Case/byte anomalies in IA5 fields and parser normalization.

### `c64a1377c5a5b3c250b6481cab7ba8b723d83c48`
- **Purpose / integration:** Extremely corrupted Symantec long-form sample.
- **Notable symbols/config:** Repeated random host fragments, xn-- text, NUL/ASCII mixture.
- **Risk focus / study:** Parser stability and memory safety under severe multi-field corruption.

### `c6ae931b17cc16c41bf53d5cced815e54cc9886b`
- **Purpose / integration:** Responder-family variant close to `b868...` with typo and OID noise.
- **Notable symbols/config:** `T!sting` subject typo, textual OID injections.
- **Risk focus / study:** Combined string corruption + extension parser hardening.

### `c7737ce75822fb23d0fade6e5b31ce705fa3e21d`
- **Purpose / integration:** OCSP responder sample with extreme quote flooding.
- **Notable symbols/config:** `Testi""""...` subject and repeated tail extension data.
- **Risk focus / study:** Input sanitization and parser progress in repetitive malformed text.

### `c7e8f7bd234ab3c66479ee22a775ada1d29545a1`
- **Purpose / integration:** Responder-family sample with one-second validity skew.
- **Notable symbols/config:** `...223118Z` off-by-one timestamp and minor DN typo (`Authoritr`).
- **Risk focus / study:** Boundary conditions in time comparisons and inclusive/exclusive checks.

### `c8b0cd6986ced8ff6121e9b7d4fa4f43ae230c4f`
- **Purpose / integration:** Baseline mutation with signature/header bit flips.
- **Notable symbols/config:** Slight corruption in signature-value and extension IDs.
- **Risk focus / study:** Signature BIT STRING decode safety.

### `c93a597455a13cf29c8cdc7b778a202c2345f50a`
- **Purpose / integration:** Symantec variant with many interleaved time/field edits.
- **Notable symbols/config:** Mixed malformed dates and attribute-type drifts.
- **Risk focus / study:** Compound corruption path coverage (time + DN + extensions).

### `c9716817212b96c5cac020decb088c4df232774a`
- **Purpose / integration:** Symantec-chain mutation with malformed extension metadata.
- **Notable symbols/config:** Corrupted subject alt/AIA text and odd extension headers.
- **Risk focus / study:** Extension boundary checks and malformed nested SEQUENCE handling.

### `ca3404eb331276786aab791945c33eb2a4528d91`
- **Purpose / integration:** Symantec variant with OID text injection in subject.
- **Notable symbols/config:** RDN field contains `1.3.6.1.5.5.7.3.9` plaintext.
- **Risk focus / study:** Ensure parser treats string payload as data, not structural OID.

### `caa8dc1d8f107c8774df670ddc91a86e90029bb9`
- **Purpose / integration:** Symantec mutation with altered hash and DN type bytes.
- **Notable symbols/config:** CertID hash/start-field corruption and extension type drift.
- **Risk focus / study:** CertID parsing correctness under byte-level mutations.

### `cab28c87bc4a65693e9b26737b2126dbeb999811`
- **Purpose / integration:** Symantec sample with long repeated punctuation runs.
- **Notable symbols/config:** Subject includes long semicolon sequences, extension labels damaged.
- **Risk focus / study:** Large repetitive strings and parser performance/stability.

### `cc899171e0b228e360bd9366c709f1eeeb685f1e`
- **Purpose / integration:** Baseline-family with date/extension field inconsistencies.
- **Notable symbols/config:** Off-by-one producedAt (`...529`) and extension tag variants.
- **Risk focus / study:** Semantic date validation and tolerant/strict mode behavior.

### `cd987bbf330ae15a5891db3c52fabd41e0ff0429`
- **Purpose / integration:** Symantec mutation with issuer validity and algorithm corruption.
- **Notable symbols/config:** Invalid thisUpdate/nextUpdate and altered signature algorithm bytes.
- **Risk focus / study:** Cross-checking responder cert validity vs OCSP timestamps.

### `cf6704d68ab044a8abd0ae734bbb9d12ae6b5995`
- **Purpose / integration:** Baseline mutation with injected literal token (`otherName`).
- **Notable symbols/config:** Mid-sequence plaintext insertion and trailing signature corruption.
- **Risk focus / study:** Binary parser safety when ASCII fragments appear inside DER streams.

### `d0a881dd69b4503b399a0b6497d6571cfd9a50dc`
- **Purpose / integration:** Baseline with duplicated authority/trailer sections.
- **Notable symbols/config:** Repeated cert tails and mutated extension IDs.
- **Risk focus / study:** Duplicate data ingestion and parser termination correctness.

### `d2cfc72b7b10156d31a430b0ebb3926e28d90c38`
- **Purpose / integration:** Symantec variant with delimiter/terminator corruption.
- **Notable symbols/config:** Time suffixes mutated (`U`, `^`, weird chars), altered tags.
- **Risk focus / study:** Robust read of date strings and token delimiters.

### `d334482b23715a79e45ddc6810446bc8fb6dbfaa`
- **Purpose / integration:** Baseline-family with bizarre producedAt and duplicated tail snippet.
- **Notable symbols/config:** `403206...` timestamp and appended replay chunk.
- **Risk focus / study:** semantic date rejection and trailing-junk resilience.

### `d42ecdc9050ea76b9bffb49c31330a07c96ce8bb`
- **Purpose / integration:** Compact short-form OCSP with malformed times.
- **Notable symbols/config:** Minimal structure; severe timestamp anomalies.
- **Risk focus / study:** Small-object parse plus date parser hardening.

### `d52c170d40a5b2f5eb6866d1da7f998f6dd64778`
- **Purpose / integration:** Symantec mutation with extension pointer corruption.
- **Notable symbols/config:** Mixed extension OIDs and punctuation in URLs.
- **Risk focus / study:** Safe iteration through extension arrays when length/type corrupted.

### `d5a563f4872951d50ac72258636547d0c8e90bb5`
- **Purpose / integration:** Responder-family sample with heavy backslash and text noise.
- **Notable symbols/config:** Subject contains many `\` chars; extension contents drift.
- **Risk focus / study:** Escaped-character handling and UTF8/PrintableString constraints.

### `d5bf2053bcdff45bb2d054bd5117506dc9d6fb19`
- **Purpose / integration:** Very noisy Symantec variant with URL/token corruption.
- **Notable symbols/config:** Embedded `www`, mixed repeated fragments, malformed hostname fields.
- **Risk focus / study:** Defensive parsing of IA5String/URI fields in corrupted ASN.1.

### `d5d0ac153fdc1d2fc7dc37ebfca84d9a24fa4d9c`
- **Purpose / integration:** Baseline mutation with subtle subject-char and extension swaps.
- **Notable symbols/config:** `Authority` byte change, extension tag variants (`U` etc.).
- **Risk focus / study:** Small field-level perturbation around otherwise valid structure.

### `d6379e61cd0a3128777fe34548bbff8687a011eb`
- **Purpose / integration:** Responder-family with backslash and OID-text insertion.
- **Notable symbols/config:** Subject includes `1.2.840.11354...` text and many escapes.
- **Risk focus / study:** Prevent confusion between data bytes and structural OID parsing.

### `d6e4ae14d0183e85c6762628e079afa1cae2b4d8`
- **Purpose / integration:** Symantec variant with slight top-level tag/version mutation.
- **Notable symbols/config:** Start byte altered (`01`), anomalous date (`2717...`).
- **Risk focus / study:** Version/tag validation and graceful early rejection.

### `d702188c6b078f3445e59107adb01a5a2d7cac09`
- **Purpose / integration:** Symantec mutation emphasizing extension/URL corruption.
- **Notable symbols/config:** Corrupted CPS/RPA host fragments and strange xN label text.
- **Risk focus / study:** URI extension parser robustness under malformed domains.

### `d85d48ce3ab667a79487dfbe5a62adceeffaed60`
- **Purpose / integration:** Baseline mutation with malformed notBefore year.
- **Notable symbols/config:** Year `6016...` and small extension/critical-bit changes.
- **Risk focus / study:** Year-bound enforcement and date conversion safety.

### `d9cddfddba8e264930947dfb3650686c32bb7ce0`
- **Purpose / integration:** Symantec chain with broad DN and extension drift.
- **Notable symbols/config:** Attribute type flips (`U`, etc.) and text corruption.
- **Risk focus / study:** Unknown RDN/extension type handling in deep nested certs.

### `d9ce4fd068f94af4ef59b0db85a87f120b22f581`
- **Purpose / integration:** Baseline-family with mixed subject and signature-tail corruption.
- **Notable symbols/config:** Subject partially zeroed; slight tail signature noise.
- **Risk focus / study:** Safe parse of nearly valid response with localized damage.

### `d9e2e77dca44444590d21586296e94391e378cd5`
- **Purpose / integration:** Baseline variant with tag and date inconsistencies.
- **Notable symbols/config:** Subject type mutations and extension-ID drifts.
- **Risk focus / study:** Field-type strictness and compatibility behavior.

### `dafd65f8a4a8ed1aa71c18e91c0f82348904771c`
- **Purpose / integration:** Symantec mutation with subtle subject prefix typo and extension shifts.
- **Notable symbols/config:** `\GV-D-3857` and minor OID/value corruption.
- **Risk focus / study:** Tolerance to near-valid but semantically broken extension fields.

### `db16f3ea7bb0d7c4bb53a46ef14973f818b5a701`
- **Purpose / integration:** Responder-family sample with mixed DN/tag corruption.
- **Notable symbols/config:** Subject/responder names partially clipped and malformed type bytes.
- **Risk focus / study:** RDN parsing robustness and fallback.

### `db3778bc6ebe87cb346338aab080f268cee4909e`
- **Purpose / integration:** Highly corrupted responder-family entry with repeated delimiters.
- **Notable symbols/config:** Extension/tag chaos and several split/repeated chunks.
- **Risk focus / study:** Ensure parser always halts safely on compound corruption.

### `dd350e89b4b095f13b6298c6c5623f9fd9258921`
- **Purpose / integration:** Symantec variant with altered DN/extension IDs.
- **Notable symbols/config:** RDN and extension tag-type mismatches while structure remains long.
- **Risk focus / study:** Parsing unknown type codes in sequence-heavy objects.

### `dd76575f337eb085c10f6caf1612a640f3d625d7`
- **Purpose / integration:** Symantec sample with moderate extension field corruption.
- **Notable symbols/config:** `U4`/`U0` style extension-byte drift and DN punctuation glitches.
- **Risk focus / study:** Extension dispatch correctness under near-random tag mutations.

### `de2c8143b5e069d14771e24eba51765389d038f8`
- **Purpose / integration:** Responder-family with broken top-level producedAt and mixed OID text.
- **Notable symbols/config:** Time `000016...` and explicit RSA OID text inside payload.
- **Risk focus / study:** Handling of embedded algorithm-text noise vs DER structure.

### `ded74397b060b7f04c17575b159c5b466c597b67`
- **Purpose / integration:** Symantec mutation with subtle extension and URL corruption.
- **Notable symbols/config:** `sJmauth` / `symuth` variants; minor date prefix anomaly.
- **Risk focus / study:** Extension string validation and URL parsing robustness.

### `dedcc8b47b46ed027a778ee2795dd2930fa5e32d`
- **Purpose / integration:** Highly corrupted long sample with repeated responder chunks.
- **Notable symbols/config:** Mid-stream duplicated object portions and malformed extensions.
- **Risk focus / study:** Parser re-entrancy and protection against internal stream splicing.

### `df4a3427eb4b53bff8e1798614e17f74af8083da`
- **Purpose / integration:** **Tiny malformed seed** (header + zeros/truncation).
- **Notable symbols/config:** Very short ASN.1 prefix with immediate truncation.
- **Risk focus / study:** Early EOF / null-content safety path.

### `e1cfbdd034417312fa1c94dc4adb0b518842ac47`
- **Purpose / integration:** Responder-family mutation with first-char subject corruption.
- **Notable symbols/config:** Subject starts with control/altered byte (`esting`), plus extension tag drift.
- **Risk focus / study:** String decoder robustness against non-printable leading bytes.

### `e2a4a50c7b9a4de48224e93dd8d9b6a58e5687f9`
- **Purpose / integration:** Symantec variant with future date and field swaps.
- **Notable symbols/config:** ProducedAt year bump (`2067...`), responder subject/extension mutations.
- **Risk focus / study:** date semantic checks plus extension parse continuity.

### `e407fed888b9f5d53a2f46851867c3a25dc07641`
- **Purpose / integration:** Very noisy Symantec mutation with mixed valid and random segments.
- **Notable symbols/config:** Multiple malformed date chunks, duplicated token areas, random byte runs.
- **Risk focus / study:** Comprehensive resilience test under chaotic long input.

### `e605204f41df95efe64632b2f4fbee3e95c99973`
- **Purpose / integration:** Symantec sample with minor OID byte change in hash algorithm.
- **Notable symbols/config:** One algorithm byte differs (`+` area), rest mostly intact.
- **Risk focus / study:** Robust algorithm identifier parsing and fallback behavior.

### `e60e9ae6b41a8047ebaa5d255c08a5e6c25bfffd`
- **Purpose / integration:** Symantec mutation with NUL insertion and DN drift.
- **Notable symbols/config:** Binary NUL in issuer area and extension OID prefix corruption.
- **Risk focus / study:** Embedded NUL and malformed tag handling in long chain parse.

### `e64d4a5ce1a596436402a506c00bcf690ea28013`
- **Purpose / integration:** Compact short OCSP with severely broken time values.
- **Notable symbols/config:** Tiny payload and unrealistic producedAt/nextUpdate dates.
- **Risk focus / study:** semantic date rejection and short-buffer robustness.

### `e65f43d6b9d345010417b538c5ff058ad1806a49`
- **Purpose / integration:** Symantec variant with long duplicated/trailing fragments.
- **Notable symbols/config:** Repeated inner chunks and stray zeros in tail.
- **Risk focus / study:** parser completion correctness and trailing-data safety.

### `e68e4729b8b8b2b3ad4aa927a8a415b60c06b6de`
- **Purpose / integration:** Symantec mutation with time field garbling and CA text errors.
- **Notable symbols/config:** Broken date token (`201703....`), malformed CA name bytes.
- **Risk focus / study:** Date tokenization and issuer DN decode under corruption.

### `e6c108d6cb43a48320dbd0e05d8322fff5b07455`
- **Purpose / integration:** Responder-family sample with long quote/punctuation abuse.
- **Notable symbols/config:** Subject text heavily repeated and malformed extension tags.
- **Risk focus / study:** Parser robustness against huge repetitive string-like payloads.

### `e76dad9645f3d917391ff7b14601b6d30a17297a`
- **Purpose / integration:** Symantec variant with altered notBefore year.
- **Notable symbols/config:** CA cert validity starts `160204...` and minor signature/body drift.
- **Risk focus / study:** Boundary date handling and cert chain validity assumptions.

### `e7b4b4ea07a3b520abaed667728f3c3f1094a0ef`
- **Purpose / integration:** Symantec seed with mixed date anomalies and stream duplication.
- **Notable symbols/config:** Multiple impossible dates (`403406...`, etc.) and noisy suffix.
- **Risk focus / study:** Hardening of date parsers and long-input memory safety.

### `e7f35ae5eb7c72ab79c186168842fefd7d9d7e64`
- **Purpose / integration:** Baseline-family with duplicated “Testing Authority” chunk.
- **Notable symbols/config:** Repeated subject/cert segments and slight year typo.
- **Risk focus / study:** Duplicate-sequence handling and parser loop prevention.

### `e82ed0823e2cdf303c34d10cc50b1b11bc444cc6`
- **Purpose / integration:** Baseline mutation with symbolic substitutions in DN.
- **Notable symbols/config:** `>ut>o>ity` and other char swaps; near-valid outer structure.
- **Risk focus / study:** String-field corruption with preserved DER skeleton.

### `e86da808db60cf3ce559e6ed83ae7db80a673a9c`
- **Purpose / integration:** Very noisy Symantec sample with repeated/overlapping chunks.
- **Notable symbols/config:** Many random insertions, long duplicated segments, host corruption.
- **Risk focus / study:** Stress parser against fragmented and overlapping ASN.1.

### `e8b567a61833503404894267b548de5269f942ee`
- **Purpose / integration:** Symantec near-valid seed with small label typo.
- **Notable symbols/config:** Minor subject typo (`C,ass`) while extension set remains.
- **Risk focus / study:** Semantic-field mutation within otherwise decodable cert chain.

### `e8f05a3abcce582878673d312e06a8ac9540716a`
- **Purpose / integration:** Symantec variant with date and extension-byte edits.
- **Notable symbols/config:** `...21193618Z` nextUpdate mutation and OID/tag drift.
- **Risk focus / study:** Temporal consistency and extension decode robustness.

### `ebf3937dd4befb058f1bd1fe903077c54f65648e`
- **Purpose / integration:** Baseline-family sample with inserted duplicated sequence in middle.
- **Notable symbols/config:** Spliced repeated authority block before extensions.
- **Risk focus / study:** Parser should fail safely without over-reading on splice.

### `ec47a04aee82946c9e45faff35c45c1e25248ba6`
- **Purpose / integration:** Baseline mutation with mixed zero-byte and text corruption.
- **Notable symbols/config:** Hash bytes altered (`���`) and cert serial/time mutated.
- **Risk focus / study:** CertID hash field parsing and robustness to subtle binary edits.

### `ed2d6ae47ab3a4a6450e567cff2dc28d91e1871e`
- **Purpose / integration:** Very short/minimal OCSP-like object with severe randomization.
- **Notable symbols/config:** Broken algorithm OIDs, malformed time encodings, tiny envelope.
- **Risk focus / study:** tiny-object malformed handling and safe early exits.

### `ed4f2496bfd6d6cdbbccfee376025977bbf7a3ed`
- **Purpose / integration:** Symantec chain variant with `2817...` time corruption.
- **Notable symbols/config:** Bad producedAt year and minor extension byte shifts.
- **Risk focus / study:** Date parser bounds + extension walk under near-valid chain.

### `ed716eb75f71cf50292873575ff3fb2e404d2e49`
- **Purpose / integration:** Symantec mutation with altered initial key hash bytes.
- **Notable symbols/config:** First cert hash field changed (`E $&...`) and date punctuation edits.
- **Risk focus / study:** CertID extraction resilience when hash field is corrupted.

### `ed8821170058c2a4f29a304352fa10e4c8c2bdbc`
- **Purpose / integration:** Responder-family mutation with shifted type bytes and partial duplication.
- **Notable symbols/config:** Nonstandard attribute/type tags and repeated chunks.
- **Risk focus / study:** Unknown tag handling and parser recovery.

### `edf3ce2cd69640d840b305314ae32aa5b7ca9428`
- **Purpose / integration:** Symantec variant with issuer/type corruption and massive text/noise in extensions.
- **Notable symbols/config:** DN/type bytes changed; extension URLs and OIDs distorted.
- **Risk focus / study:** Long-chain robustness under mixed semantic corruption.

### `edfeafe0cb45a2f58d13a1e600f924a2cd4ae26d`
- **Purpose / integration:** Very noisy Symantec sample with repeated payload tails.
- **Notable symbols/config:** Multiple duplicated body fragments and malformed host strings.
- **Risk focus / study:** Parser stability and resource safety under repeated malformed tails.

### `ee137e61a7dad85e75c7d168d17a4da771f4b394`
- **Purpose / integration:** Symantec variant with top-level hash corruption and noisy suffix.
- **Notable symbols/config:** Broken initial digest bytes and mixed extension text noise.
- **Risk focus / study:** Early-response field validation and continued safe traversal.

### `ee66eea8c67d433da1d358e3dcc9b0d0fa9cf424`
- **Purpose / integration:** Baseline mutation with malformed time separators (`...28` etc.).
- **Notable symbols/config:** Control characters in GeneralizedTime and trailing numeric noise.
- **Risk focus / study:** strict time tokenization and control-char rejection.

### `ee7562ad7231e891abcbdf60535542ad4121fd76`
- **Purpose / integration:** Responder-family sample with minor subject typo (`Auth�rity`).
- **Notable symbols/config:** Mostly standard body with slight DN and extension perturbations.
- **Risk focus / study:** semantic-typo handling within otherwise parseable structures.

### `eee6dd6f3836c5efe98ffca84b072903aee559b2`
- **Purpose / integration:** Symantec variant with issuer hash corruption at head.
- **Notable symbols/config:** CertID initial bytes changed and extension OID drift near tail.
- **Risk focus / study:** CertID/key-hash parsing and unknown extension safety.

### `ef1e42126bcc458218c7c437c0a8328a9f56a8dc`
- **Purpose / integration:** Symantec mutation with a few field-case/time anomalies.
- **Notable symbols/config:** `sJmauth` in URL and altered extension OIDs.
- **Risk focus / study:** IA5 URL extraction and extension parser strictness.

### `efadc991fc286255d185adf041f725450e3b33b7`
- **Purpose / integration:** Baseline-family heavily malformed seed with repeated sections.
- **Notable symbols/config:** Multiple duplicated cert tails, bad years (`100806...`), tag flips.
- **Risk focus / study:** Crash resistance in multi-splice baseline-derived input.

### `efc94e652a0f1d0a1d878c520ea48dcf57575b1d`
- **Purpose / integration:** Responder-family seed with large repeated fragments and injected symbols.
- **Notable symbols/config:** `>>>>>>>>` and repeated OCSP chunks embedded.
- **Risk focus / study:** Robustness to repeated object boundaries and parser desync.

### `f0078cce5c750e2cb3348af458e064ec72451f0c`
- **Purpose / integration:** Symantec near-valid seed with mutated validity (`170595...`).
- **Notable symbols/config:** Mostly intact responder cert chain, one malformed date segment.
- **Risk focus / study:** Semantic date check path after successful deep parse.

### `f051e58b6eeaa37eb3c33bc5baa724b153fafb53`
- **Purpose / integration:** Responder-family mutation with algorithm OID tweak.
- **Notable symbols/config:** Signature algorithm nibble differs (`... `), otherwise familiar.
- **Risk focus / study:** Algorithm parser strictness for close OID variants.

### `f1bc61e4e41aa4ef4cd5161f488982feaa86acae`
- **Purpose / integration:** Compact OCSP sample with mostly coherent structure.
- **Notable symbols/config:** Short single-response form and small signature block.
- **Risk focus / study:** Small-input behavior and minimally-nested ASN.1 path coverage.

### `f38776ce3c9a0d251eab2af7a3674dc4c611fabb`
- **Purpose / integration:** Baseline mutation with embedded quotes and altered key zeros.
- **Notable symbols/config:** `Tes"ing""uthority`, NUL-heavy key area, minor tail corruption.
- **Risk focus / study:** String parsing and sparse-key decoding safety.

### `f3a63e4823e94ee5c9a1321b573a0ba310b44881`
- **Purpose / integration:** Symantec sample with invalid dates and type-byte edits.
- **Notable symbols/config:** `201783...` and `870505...` date anomalies; extension/type corruption.
- **Risk focus / study:** date parse hardening and extension map robustness.

### `f4865af8abc968d57a5a2613d0de1a8aa73ad028`
- **Purpose / integration:** Symantec mutation with initial hash-field corruption and large noise.
- **Notable symbols/config:** Head bytes altered (`E i...`), many tail inconsistencies.
- **Risk focus / study:** Early CertID parsing and safe traversal of long malformed tails.

### `f49b60e1fe90a9d0894f392643f4c0f56849f130`
- **Purpose / integration:** Baseline-family sample with intentionally zeroed public-key region.
- **Notable symbols/config:** Massive zero run inside cert key BIT STRING.
- **Risk focus / study:** key decoding should reject safely without out-of-bounds reads.

### `f4dc35b5a7a5baa423767126fdbdb8406abdd045`
- **Purpose / integration:** Symantec variant with mixed time and extension drift.
- **Notable symbols/config:** Future dates + altered extension ID bytes near AIA/CPS.
- **Risk focus / study:** date checks plus robust extension parsing.

### `f57474482fd6ef3c73c7aa332a9808c29f8943d6`
- **Purpose / integration:** Baseline mutation with malformed field ordering and tag edits.
- **Notable symbols/config:** Early bytes include reordered/odd tag-like sequences and date glitches.
- **Risk focus / study:** ASN.1 tag-order validation and safe failure on scrambled headers.

### `f59846f6eda0ccba9279e7050ce9cf41509dd794`
- **Purpose / integration:** Symantec variant with broad DN/extension and date corruption.
- **Notable symbols/config:** Invalid dates (`201783...`) and mixed extension-header anomalies.
- **Risk focus / study:** parser stability in combined semantic + structural corruption.

### `f5af497556c7aa6e52eec22d9e9a1136b99640e8`
- **Purpose / integration:** Baseline with impossible producedAt and mostly intact body.
- **Notable symbols/config:** `000041...` timestamp and mild cert/extension perturbations.
- **Risk focus / study:** clear semantic-invalid-time coverage on baseline structure.

### `f5b0db5a7e820490c9c320e614cd6135e6da5361`
- **Purpose / integration:** Baseline variant with attribute type byte mutations.
- **Notable symbols/config:** DN and signature algorithm bytes slightly shifted.
- **Risk focus / study:** ensure strict OID/tag validation without parser crash.

### `f6139c3a78052f8f46562b29fa9a5f4eb4abe235`
- **Purpose / integration:** Responder-family sample with responder-name truncation and OID noise.
- **Notable symbols/config:** Subject/responder field clipped; mixed OID/extension corruption.
- **Risk focus / study:** robust handling of incomplete responder name and malformed extension map.

### `f61fdf132b2cd774d42524b5ca87b075a715d46c`
- **Purpose / integration:** Symantec chain mutation with minor date and tag drift.
- **Notable symbols/config:** NotBefore mutated (`171204...`) and extension OID variants.
- **Risk focus / study:** validity-period checks plus long-chain decode reliability.

### `f7abb2987dfbfbbe041b0e1a1c149920cca6197d`
- **Purpose / integration:** Baseline mutation with hash/issuer bytes altered.
- **Notable symbols/config:** Initial digest bytes corrupted and DN tag flipped.
- **Risk focus / study:** CertID hash decode and issuer name robustness.

### `f7e028315e11b3671d6c755b9e51ee8b5dfb18b0`
- **Purpose / integration:** Symantec variant with malformed producedAt date.
- **Notable symbols/config:** `20170036139518Z` style invalid timestamp.
- **Risk focus / study:** parser/date validator boundary behavior on malformed but long input.

### `f830ba87a91d6028711947c1ad0bb01b92fd02f5`
- **Purpose / integration:** Baseline-family sample with major initial-field damage and binary noise.
- **Notable symbols/config:** Subject/time fields partially zeroed and tag mismatches.
- **Risk focus / study:** header parse fail-fast path and safe cleanup.

### `f8d8242cfc6ebc10551cbba6a32ede3e5f5f7e30`
- **Purpose / integration:** Symantec mutation focused on date skew.
- **Notable symbols/config:** producedAt/thisUpdate changed (`...3916...`, `...6936...`), chain intact.
- **Risk focus / study:** temporal consistency checks across OCSP response fields.

### `f992953783429ff7fddbb9d53720fb7a070f5646`
- **Purpose / integration:** Baseline with extreme zero-filling and duplicated blocks.
- **Notable symbols/config:** Massive NUL regions replacing cert key/body; repeated authority segments.
- **Risk focus / study:** prevent OOM/overread on very sparse but long ASN.1 containers.

### `fa5c2a01d179f72a0235ecec763bb23d9d1ce494`
- **Purpose / integration:** Symantec variant with chain-time and extension corruption.
- **Notable symbols/config:** Invalid validity years and broken URL/extension text fragments.
- **Risk focus / study:** long-chain parse under simultaneous date and extension faults.

### `fa71568d18df89f28f1acc5bb9903c1c4f4fe8e5`
- **Purpose / integration:** Baseline mutation with responder-type change and date drift.
- **Notable symbols/config:** DN type differs (`U`), notBefore shifts (`201608...`).
- **Risk focus / study:** schema/type strictness in RDN attributes.

### `faf1a931cab9cc675ad3d11651a0e9cf5fe9b256`
- **Purpose / integration:** Symantec variant with validity and extension identifier mutations.
- **Notable symbols/config:** Date/extension bytes changed while overall DER envelope preserved.
- **Risk focus / study:** semantic-error handling after deep parse success.

### `fb991429d367271e4b2ab168592cbbc84d02974b`
- **Purpose / integration:** Symantec sample with extension and URL field noise.
- **Notable symbols/config:** `U#`/`U5` changes and malformed URL/value strings.
- **Risk focus / study:** extension parser robustness against malformed identifier/value pairs.

### `fbd99734d33efb9d846eb18b8946e15472c5925d`
- **Purpose / integration:** Symantec mutation with small OID/field edits in many places.
- **Notable symbols/config:** Signature/body mostly intact; several type-byte perturbations.
- **Risk focus / study:** broad shallow mutation coverage across all parser branches.

### `fce8fc2ccf6ad1e5cfef016cb60e9989e2b59b29`
- **Purpose / integration:** Symantec variant with responder hash and textual URL noise.
- **Notable symbols/config:** Head hash bytes shifted and extension text contains noisy fragments.
- **Risk focus / study:** CertID and extension parsing stability when both are partially corrupted.

### `fd6272fca4cf554a4e3cb1fc431fc6a2a7ae5ea7`
- **Purpose / integration:** Baseline mutation with small date shift and OID drift.
- **Notable symbols/config:** notBefore changed (`201602...`), otherwise baseline-like.
- **Risk focus / study:** subtle semantic mutations for regression sensitivity.

### `ff71f95e001705ac427e2037e63e7309c4d511eb`
- **Purpose / integration:** Compact short OCSP seed with heavily broken dates.
- **Notable symbols/config:** Very short object; bizarre generalized times and altered OID bytes.
- **Risk focus / study:** short malformed input handling and time parser hardening.

