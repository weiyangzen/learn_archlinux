# Research: sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.in/2439fcd5b65980bad342ce44ecc2898e27ab53ae

Source group: `group-026558-bef2d69ce829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.in/02eea2d23e32baafc9dee473e45dae4bd023915f`
Purpose: malformed DER OCSP response seed. Symbols/config: OCSP OID, `Symantec*`/`Testing Authority`-like DN fragments, broken generalizedTime fields. Dependencies/integration: fed to `gnutls_ocsp_resp_parser_fuzzer` (GnuTLS+libtasn1 parser path). Risks/study: stacked nested SEQUENCE corruption + duplicated cert blocks; good for recursion/length/state bugs.

## `.../03bdb641d5a00bc4e6a513d466e46ed3372a3807`
Purpose: near-valid “Testing Authority OCSP Responder” sample. Symbols: SHA1/RSA-like OIDs, responder name/time, cert chain block. Integration: baseline-style corpus entry. Risks: semantic/time checks and extension parsing under mild mutation.

## `.../041a7123c6e3d349390100998d121953789ad041`
Purpose: mutated variant of testing-authority OCSP sample. Symbols: DN/time/OID bytes with targeted flips. Integration: parser robustness seed. Risks: invalid time strings + extension/OID drift.

## `.../0583ac639ef79d3e01f9dab57f028a14c02e7778`
Purpose: testing-authority OCSP with severe field damage. Symbols: garbled issuer/subject text and extension sections. Integration: fuzz corpus malformed DER. Risks: decoder resilience to partially coherent cert+OCSP envelopes.

## `.../05a399bc529b2bd5a44923cae514df2dde4b5d99`
Purpose: large Symantec-chain OCSP mutation. Symbols: responder CN, policy URLs, extension-like `TGV-D-38570` text. Integration: deep parser path coverage. Risks: long-length handling and mixed-validity extension decoding.

## `.../06e4d9d8657b06b92dd0a9dd3b9398922b4beecf`
Purpose: Symantec OCSP near-baseline with bit flips. Symbols: OCSP basic response structure + cert block. Integration: corpus differential mutation. Risks: subtle single-byte corruption in name/time/extension fields.

## `.../06e58512037748d6d5b77a10265b089517c4c0cb`
Purpose: testing-authority sample with malformed OIDs/text. Symbols: corrupted algorithm OID bytes and SAN-like text chunks. Integration: ASN.1 parser stress input. Risks: wrong-tag/invalid-length branches.

## `.../073159683e0c1cecde5cb6373e396343a315f280`
Purpose: heavy-corruption Symantec OCSP record. Symbols: many zeroed/`@`-padded regions, distorted DN and URI fields. Integration: aggressive mutation seed. Risks: boundary/overflow checks and recovery logic.

## `.../07928dfa4835fa6c617933884c139b503375c5ab`
Purpose: testing-authority OCSP with moderate corruption. Symbols: mutated subject CN and extension bytes. Integration: parser fuzz case. Risks: signature/cert sub-structure parsing after upstream corruption.

## `.../07a8a0692062798eb3d786a9f9409c8b94ec802e`
Purpose: testing-authority sample with large zero-filled key area. Symbols: long NUL runs in public-key block. Integration: edge-case DER length/content handling. Risks: allocator/path behavior on huge low-entropy spans.

## `.../08ddc3a05c45b937ee9c24f3dd80f4e2185c2358`
Purpose: testing-authority OCSP mutation with extension corruption. Symbols: malformed extension OID/critical/value sections. Integration: extension walker coverage. Risks: index/offset mistakes in extension iteration.

## `.../0946921220061ac2d06e66b66f4010f7f50d1193`
Purpose: Symantec sample with repeated/duplicated extension chunks. Symbols: repeated `U`-style extension fragments and odd times. Integration: duplicate-extension behavior testing. Risks: infinite-loop/duplicate-state handling.

## `.../0b1cabfe0ded2bf924a46e6e6d40a04d654ce12c`
Purpose: Symantec OCSP mutation, mostly structurally intact. Symbols: responder CN + policy URLs preserved with byte flips. Integration: medium-noise corpus entry. Risks: semantic validation path divergence.

## `.../0b35bf7d3432689d8d1e59fc4d545b25a02e957e`
Purpose: testing-authority variant with small local corruptions. Symbols: issuer/subject and extension offsets mostly intact. Integration: near-valid negative test. Risks: subtle parser misclassification as valid.

## `.../0b799a6b0035dc8580631cde6465ac5f1ec736bd`
Purpose: testing-authority OCSP with null inserts and truncation artifacts. Symbols: blanked hashes and broken dates. Integration: malformed-value parsing path. Risks: null-pointer paths after partially missing fields.

## `.../0e173d55420fea9fc87c478bb86010b75d82c617`
Purpose: testing-authority response with extreme timestamp and DN mutations. Symbols: impossible years and misspelled responder labels. Integration: time parser hardening input. Risks: integer/time conversion edge cases.

## `.../104345f48c94ee3c5457463ef58e73c8a7418375`
Purpose: Symantec chain sample with major DN and URI corruption. Symbols: long garbled subject fields and policy URL distortions. Integration: string normalization/error path coverage. Risks: DN formatter robustness.

## `.../10fa9dc886795d9dc674c99b4a873cd2abac0368`
Purpose: Symantec OCSP mutation focused on time and extension bytes. Symbols: invalid dates + broken extension table. Integration: parser negative corpus. Risks: decode-order assumptions.

## `.../125b910760c2d8c3ff93249b6d8eb37c276127e1`
Purpose: Symantec response with internal duplicated OCSP fragment. Symbols: repeated `OCSPResponse`-like segments in one blob. Integration: nested import/partial-reparse stress. Risks: state reset and re-entrancy bugs.

## `.../13d0fab9a184526fec79231c51fd4cfef34c88bf`
Purpose: tiny truncated ASN.1 blob. Symbols: short SEQUENCE + minimal OID bytes only. Integration: early-fail path seed. Risks: short-read/underflow handling.

## `.../13ef8b8b09dd8e647f94d44bddfe9129f5363d75`
Purpose: testing-authority sample with scattered corruption across signature/ext. Symbols: malformed basic response and extension tail. Integration: broad parser branch coverage. Risks: signature-block length mismatch handling.

## `.../1755b549897cf5f5a86e1d5fa166141468b8966d`
Purpose: Symantec OCSP near-baseline with DN typo (`Syuantec`). Symbols: mostly intact chain/extension map. Integration: typo-level mutation case. Risks: name compare/canonicalization assumptions.

## `.../1770235339b25f676341eefbfd64b52a7c44814b`
Purpose: testing-authority variant matching 0b35 family. Symbols: identical structure with small flips. Integration: mutation-cluster member. Risks: regression check for tiny deltas.

## `.../17850a2b31251b570fb3b5eba536bfbadc4264c0`
Purpose: testing-authority OCSP with impossible date values. Symbols: weird generalizedTime in both responder and cert blocks. Integration: time validation fuzz case. Risks: overflow and compare logic.

## `.../183aaaf77a6d6b912c6ee6d460062b38706f0b2c`
Purpose: Symantec response with mid-stream binary noise and marker runs (`cccc...`). Symbols: partially valid OCSP shell + random payload islands. Integration: parser recovery stress. Risks: desync after random runs.

## `.../185ffffaa6ac674323c12524067d9adaf337cf08`
Purpose: testing-authority sample with date and algorithm corruption. Symbols: wrong years, altered OID bytes, duplicated cert-like blocks. Integration: malformed algorithm-path coverage. Risks: unsupported OID handling.

## `.../19970ed6b06ea2e795bc6d4b99bbc69014848ca7`
Purpose: testing-authority OCSP with serial/field zeroing. Symbols: malformed issuer/subject attributes and null regions. Integration: null-data behavior testing. Risks: default-value fallbacks causing unsafe reads.

## `.../1a10cddfb5f095099affc7373eba09ccdc2f4e67`
Purpose: testing-authority variant with blanked hash fields. Symbols: `( ... )` anomalies in certID hash parts. Integration: certID decode path fuzzing. Risks: hash-length assumptions.

## `.../1a750d96ef500d5e4ecbccb8a79f55e8883834c1`
Purpose: Symantec OCSP mutation with DN/OID byte substitutions. Symbols: altered RDN tags and extension pointers. Integration: robust tag handling. Risks: tag-class confusion.

## `.../1a8759f61368cc38f4a3392f4364baaabd8f0dba`
Purpose: compact OCSP-style response with short cert payload. Symbols: nonce-like serials and reduced signature section. Integration: small-but-structured seed. Risks: edge behavior for minimal valid-ish objects.

## `.../1b771e48200bc9936671c5726f650f7294ee0c0a`
Purpose: Symantec sample with distorted producedAt/thisUpdate times. Symbols: generalizedTime anomalies and extension drift. Integration: temporal field parser coverage. Risks: invalid-time normalization bugs.

## `.../1ba8b773759beb6705ff3ef084b893a9f8235c31`
Purpose: testing-authority corpus with status byte mutation near header. Symbols: early responseStatus-like byte changed. Integration: top-level OCSP status switch coverage. Risks: wrong branch selection.

## `.../1c4051269992ee3d4e609b8e7de63ec2cada4020`
Purpose: Symantec response with cert validity inversion (notBefore/notAfter issues). Symbols: date fields contradictory. Integration: semantic-check path trigger. Risks: compare logic and negative duration handling.

## `.../1d18ffcc7e97c62b2fae472a2a2f4f3cd2c700e3`
Purpose: testing-authority variant with quote/punctuation insertion in DN. Symbols: malformed UTF8/PrintableString-ish fields. Integration: DN string decode fuzzing. Risks: text parser sanitization faults.

## `.../1d1f173e184b53b39f0226214cdbb0ce4bdef15e`
Purpose: compact OCSP-like sample with bad timestamp punctuation (`;`). Symbols: short form, altered signature tail. Integration: reduced-size parser path. Risks: time tokenizer robustness.

## `.../1d985841dd701e67d2a6378e1365f27a24001655`
Purpose: testing-authority mutation with zeroed date prefix and OID drift. Symbols: malformed generalizedTime and algorithm bytes. Integration: tolerant-failure path testing. Risks: partial parse acceptance.

## `.../1dbec7fa6e6ab0368a114b1f394353f5c6254ba0`
Purpose: testing-authority input with embedded NULs in DN/cert fields. Symbols: broken attribute strings. Integration: string extraction hardening. Risks: premature string termination assumptions.

## `.../1f6d6ea645ecfe5363a52e87c83020463409a8e9`
Purpose: minimal malformed OCSP fragment. Symbols: tiny sequence with mostly zeros. Integration: fast-fail corpus member. Risks: unchecked minimal-length access.

## `.../1fe3c7858482c1dcaf5242b0f7cadbbff62965e6`
Purpose: testing-authority sample with subtle case/time marker mutations (`z` vs `Z`). Symbols: small canonicalization differences. Integration: normalization logic coverage. Risks: case-sensitive time parser bugs.

## `.../22d10cf2a81526bd550b8b1ac0be13a8c4f3b775`
Purpose: Symantec sample with issuer class mismatch (`Class 4` text). Symbols: semantic DN inconsistency amid valid-like structure. Integration: semantic vs syntactic parser paths. Risks: trust logic confusion in downstream consumers.

## `.../230042b3a7355e8bf5dee1681e1bc169957cb30f`
Purpose: testing-authority with OID/tag corruption across cert and extension blocks. Symbols: altered tag bytes and malformed critical flags. Integration: extension decoder stress. Risks: tag misalignment cascades.

## `.../2439fcd5b65980bad342ce44ecc2898e27ab53ae`
Purpose: Symantec mutation with partial zeroed responderID and SAN/url garbage. Symbols: broken RDN and URI strings. Integration: responder extraction path. Risks: null+string hybrid handling bugs.

## `.../24f37acd336c3f3b9acc5710cf123d26fbe9cb11`
Purpose: Symantec variant with embedded zero runs in certID hashes. Symbols: certID hash/value truncations. Integration: certID check logic path. Risks: hash length validation.

## `.../2504b7ee8ad0c15352a8260af3d9b2678a6f6370`
Purpose: Symantec mutation with responder/cert date distortions and subject typo. Symbols: invalid year and malformed CN bytes. Integration: parser resilience test. Risks: date parser + DN formatter interactions.

## `.../25ce6c34c051df14cb3271e15e8953e45ab80f9e`
Purpose: testing-authority sample with NUL injections in DN. Symbols: null-padded name components. Integration: string field extraction tests. Risks: truncation and over-read in DN conversion.

## `.../25d40291ae84c1b187a656d2d32e3d5e4173d840`
Purpose: Symantec response with exaggerated year (`2067...`) and structural noise. Symbols: date overflow candidates + extension corruption. Integration: temporal validation path fuzzing. Risks: integer bounds and compare failures.

## `.../2741262413e11ac428565867ebd640f25afe697d`
Purpose: highly truncated/fragmented ASN.1 scaffold. Symbols: repeated short `SEQUENCE`/attribute fragments only. Integration: ultra-short malformed class. Risks: parser state machine reset behavior.

## `.../278b65a277490113ef13fb6040f837bb74a78d91`
Purpose: Symantec near-baseline with status-byte mutation early in object. Symbols: top-level status tag differs. Integration: responseStatus branch coverage. Risks: incorrect success/failure path.

## `.../27bfab58e960ce4501ee8212d39906fbf3d5c968`
Purpose: testing-authority sample with issuer/location field corruption. Symbols: altered RDN and serial/time bits. Integration: mild mutation family. Risks: field offset drift.

## `.../27c4c7923dca9900a174850d570a7e28700c9933`
Purpose: Symantec sample with repeated duplicated extension chunks. Symbols: extension blocks copied multiple times. Integration: extension iteration stress. Risks: loop/dup-detection issues.

## `.../2892579441f370ae0a892f74005a367d310e2e92`
Purpose: testing-authority mutation with deep mid-blob splice. Symbols: displaced DER segments and repeated headers. Integration: desync recovery test. Risks: offset/length compounding errors.

## `.../297df57be0dd5fca493a6107e6dddbe7b0790860`
Purpose: testing-authority blob with long duplicated trailer segments. Symbols: repeated signature/ext tail bytes. Integration: duplicate-tail parser behavior. Risks: premature EOF vs extra-bytes handling.

## `.../2af87ff51b8e63209381a3e696238e0459c5228e`
Purpose: compact OCSP-like sample with absurd dates and repeated signature phrases. Symbols: short structure + randomized time strings. Integration: small malformed variant. Risks: tokenization and ASN.1 length mismatch.

## `.../2b2274fe161a15ee5a025ff359e206ccd4e0c607`
Purpose: compact OCSP-like sample with impossible producedAt/nextUpdate values. Symbols: small certID/signature layout preserved. Integration: reduced-size timing edge case. Risks: timestamp parser failure modes.

## `.../2d1270fe213d4c82c82f8e5d42429409cb6bec12`
Purpose: Symantec sample with slight time drift (`...193418`). Symbols: mostly-valid shell with subtle date mutation. Integration: semantic-negative near-valid case. Risks: validation edge handling.

## `.../2d1af3f1a183be4fcc2c11ddd89ac8e85f16d6ea`
Purpose: testing-authority with hash-byte mutation in certID. Symbols: one-byte hash region edits. Integration: cert match logic fuzzing. Risks: incorrect equality/compare routines.

## `.../2dd9eb84eb63cdd38404611bfa8e90255d80cf32`
Purpose: Symantec sample with far-future malformed `nextUpdate` prefix (`5017...`). Symbols: time field corruption. Integration: date parser stress. Risks: overflow/signedness issues.

## `.../3081ca5f1ff5aebf48cd86885f99b91ace24c9ee`
Purpose: testing-authority mutation family member (authytior typo cluster). Symbols: same structure, altered extension strings. Integration: regression set for clustered mutations. Risks: parser consistency across close variants.

## `.../30c02b094910a651c262c1750349d055a350fa75`
Purpose: testing-authority sample with attribute-tag and OID corruption. Symbols: wrong RDN tags and mixed algorithm bytes. Integration: tag validation path. Risks: mis-decoded names/extensions.

## `.../3164b128eae000d2d6a7f74525417d19013e22cc`
Purpose: Symantec near-valid with cert validity shortening (`170105...`). Symbols: normal structure, changed notAfter. Integration: semantic validity checks. Risks: boundary comparisons on times.

## `.../320451074a9b145c1449ab8d72258854a658b607`
Purpose: aggressively fuzzed Symantec sample with large injected symbols and repetitions. Symbols: plus-sign runs, mixed URLs, repeated extension noise. Integration: heavy mutation stress input. Risks: parser desynchronization and allocation spikes.

## `.../3241907a8d54102f7e32ba5e815331c4fff38cb3`
Purpose: Symantec sample with thisUpdate off-by-values and slight signature noise. Symbols: mostly intact OCSP wrapper. Integration: mild semantic mutation. Risks: boundary-time logic.

## `.../325a1d03a33795a9fc5e55b1d64848ef1eafe0e3`
Purpose: testing-authority with small DN truncation (`Authorit `). Symbols: printable name damage. Integration: DN rendering path test. Risks: trimming and null-term logic.

## `.../329aca065f7bb24bac2feabd560d34f00c44376a`
Purpose: testing-authority variant with non-ASCII/invalid RDN bytes. Symbols: damaged subject field encoding. Integration: UTF8/PrintableString robustness. Risks: conversion errors.

## `.../343e1d8dc1d2c4983005b8fd26a6463b37f99db2`
Purpose: testing-authority sample with deliberate long marker insertions (`<<<<`). Symbols: heavy textual token injections inside DN/subject. Integration: malformed-string stress. Risks: parser scan loops and string bounds.

## `.../346e2103e28a4930bad95639ab29e592c08cefa6`
Purpose: testing-authority with altered OID/tag bytes near cert and ext blocks. Symbols: wrong class/tag in a few positions. Integration: strict DER compliance paths. Risks: incorrect fallback parsing.

## `.../34fc9866e5d186fbf9d5de5f3fab412c56334e99`
Purpose: heavily corrupted Symantec sample with repeated junk + URL/policy damage. Symbols: mixed valid and random runs. Integration: deep error-recovery coverage. Risks: runaway parser state.

## `.../3507b8354533528a23ab4315d4c885728d4517f7`
Purpose: testing-authority response with status/extension byte flips near end. Symbols: mostly intact cert/signature data. Integration: end-of-object robustness. Risks: trailer parsing safety.

## `.../35155bd9d42b3efc9fe082aaa8bc797460e9f755`
Purpose: Symantec sample with minor punctuation and DN drift. Symbols: extension table present; policy URIs mostly valid. Integration: near-valid negative case. Risks: tolerant parse vs strict reject consistency.

## `.../35fee2a8977ed3d1ffe28af62a77dce7117cd452`
Purpose: testing-authority variant with expiration and signature-region tweaks. Symbols: date changes + cert block intact. Integration: semantic validity path. Risks: accept/reject divergence.

## `.../37a5fb8fbe8ccff326e9e9910569111646747751`
Purpose: Symantec sample with mild RDN typos (`SymantoeCprc`). Symbols: otherwise stable layout. Integration: DN normalization test. Risks: downstream string comparisons.

## `.../37b8b7efc0109a3c636298dda2aa46420195a962`
Purpose: testing-authority with large plus-sign injection in subject text. Symbols: text-field stress + preserved ASN.1 shell. Integration: string-heavy corruption case. Risks: decoder loops over repeated chars.

## `.../37cbafc727a8da9c84ae83c3df969b55a5c4e41e`
Purpose: Symantec sample with many comma runs and duplicated CN fragments. Symbols: noisy DN and ext values. Integration: parser resilience test. Risks: malformed-string and extension pairing errors.

## `.../37e5668f9bb3fc5988733998c05abc94283d428f`
Purpose: Symantec mutation with extreme future/past timestamps. Symbols: generalizedTime anomalies across multiple fields. Integration: time parser stress. Risks: range/overflow defects.

## `.../381c658f843db2f5d43ccb4a43cb04682e1f2bf4`
Purpose: Symantec sample with wrong algorithm OID/tag bytes. Symbols: signature algorithm area corrupted. Integration: algorithm dispatch error paths. Risks: unsupported algorithm handling robustness.

## `.../394de55583a0048f5c66fe7000bdca33fafe6119`
Purpose: testing-authority mutation with duplicated extension-kind tags. Symbols: many `U%`/`U`-like repeats. Integration: extension parser stress. Risks: duplicate extension handling and index safety.

## `.../394ffb858cc3abc3b91c70bde51b06b7ee2fbcf5`
Purpose: Symantec sample with malformed producedAt/validity (`...8Z16931`). Symbols: mostly-valid structure otherwise. Integration: targeted time-field fuzz. Risks: strict generalizedTime parsing.

## `.../3a06f6e1b6125cc3b3172ffeb8ed62dfe00c2341`
Purpose: Symantec mutation with signature/data punctuation errors. Symbols: altered date and signature-value regions. Integration: signature block decode stress. Risks: length/value mismatch handling.

## `.../3ce8c279df4cbe2c4ea31123a0d3e9b4c951914c`
Purpose: same family as `02ee...` (deeply corrupted long Symantec OCSP). Symbols: duplicated chain blocks and malformed extensions. Integration: high-complexity malformed seed. Risks: nested length recursion and extension walker robustness.

## `.../3ea9002c31e63b87205bb738acf7fc81b49272e7`
Purpose: compact OCSP-like sample with slight timestamp byte corruption. Symbols: short structured response + long signature blob. Integration: small-size structured mutation. Risks: malformed generalizedTime parsing.

## `.../3ed1c161615ff3e938c758a88a9f65ff8f0dd339`
Purpose: testing-authority with injected plus signs and mixed trailer corruption. Symbols: corrupted subject string and signature tail. Integration: text+tail mutation case. Risks: parser stability under noisy tails.

## `.../3f4291ca219f240c04e6d3e5aa96dacb6e799080`
Purpose: testing-authority with punctuation edits in CN (`Testin;`). Symbols: mostly intact ASN.1 hierarchy. Integration: DN tokenization test. Risks: normalization corner cases.

## `.../401b675ac5e37dfa04204ce140b9303ba32b5b6e`
Purpose: testing-authority sample with odd date digits and field-tag drift. Symbols: malformed year + RDN anomalies. Integration: date/tag validator coverage. Risks: ambiguous error classification.

## `.../404e87f63722081e798c590e2e7c2f40e56dbe30`
Purpose: compact OCSP-like response with `!` inserted in timestamps/hashes. Symbols: short response with preserved certID/signature structure. Integration: small malformed time case. Risks: parser lexing of non-digit time chars.

## `.../415ed953d36e3183979077b60c0d7e5cad047684`
Purpose: Symantec sample with mixed field edits and `ww'.` URL mutation. Symbols: ext URL corruption + date anomalies. Integration: URI extraction path. Risks: malformed URI string handling.

## `.../41a85fdfac68a99d4ce01e99001e735f831158fb`
Purpose: testing-authority mutation cluster member (authytior). Symbols: standard layout with altered SAN-like tail text. Integration: regression corpus for small byte flips. Risks: long-tail parser correctness.

## `.../41f0f72c8d5bfcf4c8dcf389cfc81b48e8f442af`
Purpose: Symantec sample with corrupted leading key hash and extension table tweaks. Symbols: mostly-valid body; noisy responderID/dn. Integration: mixed-validity parser path. Risks: trust in partially parsed responder identity.

## `.../44ea7930ff7b492d5af4ee670cce4480063b2151`
Purpose: testing-authority with impossible dates and malformed responder label (`OCSX`). Symbols: time and CN corruption across blocks. Integration: semantic invalid-response case. Risks: invalid-time accept paths.

## `.../4513ac6688f0ee25424148b34daf709d611224d4`
Purpose: Symantec response with date digit drops and minor subject corruption. Symbols: mostly intact chain/ext. Integration: subtle field corruption fuzz case. Risks: permissive parsing of malformed time.

## `.../455959785378d18fc2e3edf67e8a1c788ed8abe4`
Purpose: Symantec sample with weird thisUpdate and notAfter variations. Symbols: date fields mutated; body largely intact. Integration: temporal edge-case input. Risks: compare logic under invalid chronologies.

## `.../45d4bb696603560aedbab3931f92061fdecada67`
Purpose: Symantec mutation with `ww'.` URL typo and scattered tag edits. Symbols: extension/policy field corruption. Integration: extension+string path coverage. Risks: bad URI and tag handling.

## `.../45f1b0d5dcaa3131571748f33263330d53c5e1d9`
Purpose: testing-authority with altered responseStatus and mixed duplicated text. Symbols: valid-like shell, noisy payload. Integration: status-driven branch coverage. Risks: status parse robustness.

## `.../46a5f1d1312924abce3dccfdde8a0cde929b27e1`
Purpose: testing-authority with case/label corruption (`sTegtinAuthority`). Symbols: DN string mutation, otherwise standard. Integration: string decode edge case. Risks: DN parser assumptions.

## `.../46b109bd4d536e78f3490c56e1fb154074f33090`
Purpose: Symantec near-baseline with small OID/tag substitutions. Symbols: ext IDs and RDN tag bytes tweaked. Integration: strict DER vs permissive path testing. Risks: tag-class confusion.

## `.../46d8eb0390144707541a5975d274cdf15dcbb313`
Purpose: testing-authority with issuer serial corruption and extension-tail damage. Symbols: malformed cert serial/hash bytes. Integration: certID matching paths. Risks: mismatch handling and error propagation.

## `.../46eb6575f0a502b62b4e65d3bd5d3404240d4f94`
Purpose: Symantec mutation with OID corruption near signature algorithm area. Symbols: broken algorithm bytes + extension noise. Integration: algorithm dispatch error path. Risks: unsupported algorithm fallback safety.

## `.../47893ae353e371706a6058aadeb7ca4f6184f8ac`
Purpose: testing-authority (authytior cluster) with SAN tail corruption. Symbols: common structure; malformed DNS-like fragments. Integration: SAN/ext parser hardening. Risks: ext value decoding safety.

## `.../47a79c1c31d44ea77760d5e1296e5662c70a49f3`
Purpose: testing-authority with altered date and duplicated text remnants. Symbols: moderate field corruption. Integration: clustered mutation regression. Risks: stability under repeated fragments.

## `.../484b88501d4ffa48ed5029c74676ecc489cc9378`
Purpose: Symantec sample with organization string damage and embedded duplicate blocks. Symbols: ext URLs mostly present, mixed noise. Integration: long-blob parser resilience. Risks: mixed-validity recovery correctness.

## `.../4859c552f7b35cd52ba095b5bf1f81af3aca8ded`
Purpose: Symantec variant with escaped chars in subject text (`>\` etc). Symbols: DN parsing stress. Integration: RDN formatter path. Risks: escaping/printing robustness.

## `.../4a8298f0e1001883547ad51571aae6475920fdbd`
Purpose: heavily corrupted Symantec seed (same family as 02ee/3ce8). Symbols: high noise in cert/extension/policy areas. Integration: maximal malformed coverage. Risks: deep parser desync/overflow guard coverage.

## `.../4a8917b9d77abc022b6607a667f827d5b24ec578`
Purpose: Symantec corruption with comma-run injections and duplicated CN patterns. Symbols: malformed subject and responder naming. Integration: DN handling fuzz case. Risks: string parsing and dedup logic.

## `.../4ad004ce95d172ff9853b8c235dad5b3d0a0a9f1`
Purpose: testing-authority sample with quote and OID corruption. Symbols: malformed date prefix and ext sections. Integration: general malformed DER corpus. Risks: parser robustness to mid-structure disruptions.

## `.../4b1a2b34f41c3a77b07a945f7502171b4b25275a`
Purpose: testing-authority with zeroed DN pieces and malformed validity. Symbols: NUL-injected attributes. Integration: name extraction edge case. Risks: null-term mistakes.

## `.../4cb675a2832ea35f71d6b96cd0b50e949107c33f`
Purpose: testing-authority (`OCSX`) malformed-time variant. Symbols: impossible years + responder label typo. Integration: semantic-invalid input. Risks: time parser hardening.

## `.../4d32c941752dd84aa24d932a62794a875ebf52c7`
Purpose: Symantec near-valid with minor extension-field and policy-tag edits. Symbols: mostly intact chain. Integration: low-noise mutation control. Risks: subtle acceptance differences.

## `.../4dba7517df9555afb0acd7d6525c75809db292d0`
Purpose: ultra-minimal 2-byte-ish ASN.1 fragment. Symbols: almost empty SEQUENCE. Integration: shortest-input fail path. Risks: immediate underflow handling.

## `.../4df1562da15d34ba269cf9f24dfcc8a9b19a222a`
Purpose: testing-authority with malformed extension critical/value tags. Symbols: repeated `U`-like areas damaged. Integration: extension parser stress. Risks: wrong-length reads.

## `.../4e5e2746ec1049c86ffc4edecb1778cd1c6fc504`
Purpose: Symantec sample with embedded duplicate OCSP preamble and URL typo. Symbols: mixed nested fragments. Integration: reparse/state-reset test. Risks: parser re-entry/state corruption.

## `.../4efb90be149d557d5cc88b81c481b5ac53a92f5a`
Purpose: testing-authority sample with attribute-type mutation (`` for CN). Symbols: RDN tag/value mismatches. Integration: X.509 name decoding path. Risks: tag mismatch handling.

## `.../4f327f2c160ed1fb0782c0c11b5daaaf3d7f7c3d`
Purpose: testing-authority with mixed attribute OIDs and blank spans. Symbols: malformed DN attributes. Integration: attribute parser hardening. Risks: incorrect OID-to-type mapping behavior.

## `.../4fbbc619e96fddfc793ae1fb0372b433b0d993f7`
Purpose: testing-authority with malformed producedAt and signature tail. Symbols: date parser and signature-value corruption. Integration: combined semantic+binary mutation. Risks: error propagation through verify paths.

## `.../5004e50d15681eba33f6f53503a9d5f90f8dd70d`
Purpose: testing-authority with date drift and many null-like insertions. Symbols: malformed validity and extension area. Integration: parser robustness under sparse damage. Risks: uninitialized-field usage.

## `.../504d91199108e95fe9d8231069365d25590aefe8`
Purpose: testing-authority with extension-tag perturbations (`/` etc). Symbols: DER tag/class distortions. Integration: strict DER rejection path. Risks: tag confusion bugs.

## `.../524357263309b10b2ce4f7386ff3d2f6bd4e3ad6`
Purpose: testing-authority sample with malformed date literals and signature bytes. Symbols: generalizedTime corruption. Integration: time parser mutation set. Risks: parser tolerance misconfig.

## `.../52f8af343365b28116339c561463380c2e96bac6`
Purpose: testing-authority with duplicated chunks and malformed date in issuer cert block. Symbols: splice artifacts. Integration: resilience to repeated internal fragments. Risks: state desync.

## `.../530b733cf01ec927faefdd6b8152df8e72b6e4a2`
Purpose: testing-authority with mutated country/issuer attributes and odd date. Symbols: DN-type flips (`U`). Integration: DN type parser coverage. Risks: invalid attribute handling.

## `.../536cee50a52397ce3b2d6a13afc208fbf906787e`
Purpose: Symantec sample with `nextUpdate` year mutated (`2712...`). Symbols: otherwise stable body. Integration: semantic date invalidity case. Risks: date-range guards.

## `.../53a566d9825b1995770b6a74d80e6d81102fe60c`
Purpose: testing-authority variant with extension index/value corruption. Symbols: malformed ext table and SAN-like endings. Integration: extension iterator fuzzing. Risks: out-of-range ext index access.

## `.../53a750a14aa1909962f7153c041c9403d9c4deb5`
Purpose: tiny malformed ASN.1 (`0x30 0x03 ...`). Symbols: minimal SEQUENCE only. Integration: shortest negative testcase. Risks: quick-fail path correctness.

## `.../53db217815def61ac7e1ee9cdac444d11ccb2d00`
Purpose: Symantec with producedAt moved far future and mixed URL/cert text damage. Symbols: date overflow + policy string corruption. Integration: semantic/time stress. Risks: overflow + bad-string resilience.

## `.../540c900c05822b68b5e0f3a8692781e2a1cb666d`
Purpose: highly corrupted Symantec seed with many NUL pads and weird repeats. Symbols: DN/ext/url heavily distorted. Integration: high-entropy stress corpus. Risks: length/path explosion and parser recovery safety.

## `.../5451e479e0bc6e683c11c8958f6a02f567db2f60`
Purpose: Symantec near-valid with tiny time shift (`...619`). Symbols: body mostly intact. Integration: subtle semantic mutation. Risks: off-by-one time handling.

## `.../548b857a703d84a945c86279bf831e165f0f2efe`
Purpose: Symantec sample with producedAt minute/second drift and extension string damage. Symbols: malformed URLs and alt-name chunks. Integration: datetime+extension path. Risks: normalization and bounds checks.

## `.../54fd7e8bcce8f6face5cd650159dfabcbe1c1ffd`
Purpose: Symantec sample with thisUpdate mutation and minor URL typo. Symbols: valid structure with small edits. Integration: low-noise mutation test. Risks: inconsistent accept/reject across parsers.

## `.../55e1fe3b23a5166ec6ea28ff37b469055eb16c19`
Purpose: testing-authority with slight key/signature block deviations. Symbols: malformed key bytes, intact wrapper. Integration: crypto-structure parse robustness. Risks: key-length interpretation bugs.

## `.../5641870527cb47edeeed8b85c03417815368ec7d`
Purpose: Symantec sample with strong splice artifacts and metadata leakage-like strings. Symbols: mixed URI/OID text explosions. Integration: parser hardening against text-rich corruption. Risks: unusual strings in extension parsers.

## `.../56462d3da671108c2f1da1563f2170650556d26e`
Purpose: testing-authority with massive `>` insertions in DN and mixed corruption. Symbols: heavy subject-string mutation. Integration: DN tokenizer stress. Risks: pathological string scanning.

## `.../5686f395a03f1d62cd9493c88c53d80c084e7221`
Purpose: Symantec sample with subject typo (`Symantunknown`) and URL corruption. Symbols: near-baseline otherwise. Integration: low/medium mutation family. Risks: string canonicalization assumptions.

## `.../569493294998a3a5f470f112fc44d3ba4c1e62cb`
Purpose: essentially empty/1-byte malformed blob. Symbols: no meaningful ASN.1 tree. Integration: absolute-minimum failure path. Risks: guard checks on empty inputs.

## `.../59ac9705fed3c7a17f53a8501b9ed953e2a6dca6`
Purpose: testing-authority with early date exaggeration and signature block noise. Symbols: malformed years and altered cert bytes. Integration: semantic+binary corruption case. Risks: multi-error handling order.

## `.../5a7fa8a9ab7b544c910c46424404c16d0b673519`
Purpose: Symantec response with mixed date corruption and repeated extension fragments. Symbols: malformed times and duplicated blocks. Integration: parser resilience and dedup behavior. Risks: duplicate state anomalies.

## `.../5b37b2dd30ce3bd843b8e5802a071167269ec999`
Purpose: Symantec sample with mutated country/corporation fields and many tag edits. Symbols: partly coherent DN plus ext table. Integration: name+extension combined fuzz. Risks: field mapping drift.

## `.../5c87ce2edfcdc2baab9eca65523e78e10c9fb9c9`
Purpose: Symantec variant with decimal-point dates (`20.703...`) and URI typo. Symbols: malformed generalizedTime and extension URLs. Integration: lexical parser hardening. Risks: non-digit date parsing.

## `.../5dd14dccba0d9748832e8a864cde258e42f86297`
Purpose: Symantec with organization/time and ext noise near tail. Symbols: mostly intact shell + corrupted policies. Integration: URI/ext parser case. Risks: trailing-garbage handling.

## `.../5ddaa1fbe85f406e64a43f275dd95ff2894cd64a`
Purpose: testing-authority input with top-level status byte changed (`01 02 ...`). Symbols: responseStatus mutation + otherwise similar body. Integration: status branch testing. Risks: wrong success-path execution.

## `.../60628e6afcdd234f793ec2b424f72efb3109ab08`
Purpose: testing-authority variant with algorithm/tag corruption. Symbols: altered `signatureAlgorithm` bytes. Integration: algorithm decode robustness. Risks: unsupported OID path safety.

## `.../61698709085b84b0e8d8697a88a00db8b00ac07a`
Purpose: testing-authority with impossible producedAt and malformed certID hash bytes. Symbols: severe date + hash corruption. Integration: certID parser stress. Risks: hash-size and time-validation failures.

## `.../61873b0274152a7f2c33848ca3e9bb9b79dad6b3`
Purpose: Symantec sample with validity end-time altered (`551107...`). Symbols: mostly coherent chain and extensions. Integration: semantic invalidity case. Risks: notBefore/notAfter comparison logic.

## `.../61a4fe120bd9971fc1f5ae9732d5ca12358df961`
Purpose: Symantec near-baseline with subtle URL/OID noise. Symbols: extension URIs partly malformed. Integration: near-valid robustness testcase. Risks: parser inconsistencies under tiny corruption.

## `.../6265d48a2e60c824b32336c2708f090059db6fe3`
Purpose: testing-authority with malformed early date and algorithm bytes. Symbols: OID drift + date corruption. Integration: lexical/date parser stress. Risks: improper fallback/default handling.

## `.../632c28ba8779b15c161e30b1bfccb230b5952dcd`
Purpose: Symantec with thisUpdate changed (`201702...`) and mixed URI artifacts. Symbols: valid shell, altered time and policy text. Integration: semantic + string mutation. Risks: stale-response logic paths.

## `.../640a8cb582c76ecf3282c7175f83cde27d09cb1f`
Purpose: heavily corrupted Symantec sample with many zero/garble insertions. Symbols: malformed certID hashes and duplicated ext text. Integration: stress corpus, high entropy. Risks: bounds/length handling under severe corruption.

## `.../6435347dad861efcd24027e9201be19fa5eeed09`
Purpose: Symantec with mixed tag edits and year/date distortions. Symbols: altered DN URLs and extension tables. Integration: parser resilience input. Risks: desync from small tag mutations.

## `.../64538fedb70601efa22f55ffd1a34b0d4b7726f8`
Purpose: Symantec with future producedAt and repeated extension runs. Symbols: duplicated ext tags + broken date strings. Integration: extension walker hardening. Risks: loop/index safety.

## `.../648ac3a8409625c7b0e313f83c14a47ad5430eef`
Purpose: Symantec sample with producedAt/thisUpdate field digit swaps. Symbols: mostly valid DN/extension structure. Integration: subtle time mutation case. Risks: tolerant parse false-positives.

## `.../656a80edfa182e065c92569c4d03a9d20a3a730e`
Purpose: Symantec with bizarre producedAt (`003406...`) and malformed URL tail. Symbols: semantic+string corruption. Integration: temporal parser + URI parser. Risks: overflow and bad-string stability.

## `.../6614270c00cd9c110aa444a28fbb9b8a9dc8abda`
Purpose: testing-authority with date corruption and serialization drift. Symbols: malformed validity and signature segments. Integration: generic malformed DER corpus member. Risks: cumulative offset errors.

## `.../662df7524228608f3af2f603ee147ad55cb7973c`
Purpose: Symantec sample with thisUpdate day/time corruption (`201073...`). Symbols: mostly intact OCSP shell. Integration: near-valid semantic mutation. Risks: date parser strictness differences.

## `.../66f6facc7bf7219b9efa313199e88c71a645f288`
Purpose: testing-authority sample with early signature-region distortions. Symbols: one-byte corruption cascades in key/signature bytes. Integration: crypto blob parser hardening. Risks: length vs content mismatch.

## `.../68ab9ca40775754dc9dc5cacc1b61f420efff969`
Purpose: Symantec sample with swapped digits in producedAt + minor ext corruption. Symbols: valid-like layout retained. Integration: semantic edge mutation. Risks: stale/nextUpdate logic.

## `.../6a2666d17d04eedf1f7163021be6a4f87fe8c94b`
Purpose: tiny malformed OCSP shell. Symbols: minimal sequence with junk bytes. Integration: short-input fail path. Risks: underflow and type-check robustness.

## `.../6c3c3b9c8d03001c711975f08962293fa7180d17`
Purpose: Symantec sample with broken `nextUpdate` and ext/policy noise. Symbols: date truncation + URL corruption. Integration: parser robustness seed. Risks: partial-field reads.

## `.../6c5c667d2a67111f6af408a6efc9e64fde0ceedf`
Purpose: testing-authority variant with quote insertion in issuer name. Symbols: DN string perturbation. Integration: DN tokenization coverage. Risks: escaping/printing handling.

## `.../6cc20006d0be6beb2f7885132650ca19fa137cc8`
Purpose: testing-authority cluster sample with ext-tail hostname punycode-like mutation. Symbols: SAN-like values malformed. Integration: extension value decoder stress. Risks: malformed hostname parsing.

## `.../6ce0616776f0945f13744f584e7c00cb5de00352`
Purpose: testing-authority with duplicated extension OIDs and malformed tail. Symbols: repetitive `U%` sections. Integration: extension iteration and dedup checks. Risks: repeated-extension logic bugs.

## `.../6cec916f8c7ec4022f80ea78d431bc7aed4f26a5`
Purpose: testing-authority with punctuation and malformed OID clusters. Symbols: mixed DN and extension tag damage. Integration: broad malformed coverage. Risks: parse error propagation consistency.

## `.../6de2601db8b54fd59a963c16958891a373a4db28`
Purpose: Symantec sample with validity/tag distortions (`700515...`). Symbols: date and subject-byte corruption. Integration: semantic-invalid path. Risks: parser assumptions on monotonic times.

## `.../6de414e85c0140082b76d5aec9b62d074288a64b`
Purpose: Symantec mutation with producedAt second-level noise and extension duplications. Symbols: broken date literals, repeated tags. Integration: time/ext robustness test. Risks: fragile date parsing + duplicate ext loops.

## `.../6f276a9c83873f20f6d86ad78d415160d7feaffa`
Purpose: testing-authority with long `>` marker injection (string stress). Symbols: subject string flood, otherwise standard shell. Integration: pathological text input for DN decode. Risks: scanning performance/safety.

## `.../6f47905c85dca58b032b80a586e39a8850e61dc8`
Purpose: testing-authority with year mutation (`2096...`) and duplicated tail fragments. Symbols: altered validity and repeated certificate text. Integration: semantic + repetition stress. Risks: duplicate parse artifacts.

## `.../70a470e76e6f05182c5a1c157ccd53e31721cefe`
Purpose: testing-authority with small hash/time byte drifts. Symbols: mild certID and signature corruption. Integration: low-noise mutation case. Risks: hidden parser state bugs from subtle deltas.

## `.../70c1e21db7d3e8e1fb075851f42adcf9de75e687`
Purpose: Symantec sample with extreme year/value corruption and URL noise. Symbols: malformed generalizedTime and SAN-like extensions. Integration: stress semantic validators. Risks: overflow/time parse failures.

## `.../71087993534c29e805d3c013f10ae8f7978fc8b3`
Purpose: testing-authority mutation with odd ext flags and algorithm bytes. Symbols: extension critical/value corruption. Integration: extension parser hardening. Risks: boolean/flag misread.

## `.../7155b3180d8d1492c62fa3ce8fd1ed7abbfe232b`
Purpose: Symantec sample with malformed thisUpdate year (`2710...`) and text noise. Symbols: mostly intact body. Integration: semantic-invalid near-valid case. Risks: date handling edge cases.

## `.../72bd35571c16de6b16f0f72c7f68de656bad3e69`
Purpose: Symantec with bizarre producedAt (`000026...`) and DN tag mutations. Symbols: attribute-type edits + policy URL remains. Integration: tag/time combined fuzz. Risks: mixed error path ordering.

## `.../72de50993cabe5d62293f7d91b6e44a7bf48e733`
Purpose: testing-authority with typo and signature-tail noise. Symbols: `Authopity` CN corruption. Integration: DN and trailer mutation set. Risks: robustness to soft text corruption.

## `.../7321714387a121d4fb929ae2a90963cf4ad31f96`
Purpose: testing-authority with `<<<<`/marker insertion and malformed OIDs. Symbols: string-field pollution. Integration: parser hardening for hostile printable payloads. Risks: long-run scanning.

## `.../732e446aa783174459b4d955b5b41c65d643dfd5`
Purpose: testing-authority cluster variant with SAN-tail punycode-like corruption. Symbols: mostly unchanged structure. Integration: clustered regression sample. Risks: extension value parser differences.

## `.../73dc393e48e5a652ba4497f81e07f022658dc63d`
Purpose: Symantec near-valid with subtle date + extension drift. Symbols: minor changes in producedAt and ext tags. Integration: low-noise mutation. Risks: semantic validation corner cases.

## `.../742bdba9fe1b7f20d0cadf72bb2fdd83ebad3484`
Purpose: testing-authority variant with duplicated extension tags and malformed trailer. Symbols: repeated `U%` forms. Integration: extension iterator edge case. Risks: duplicate handling loops.

## `.../7435f6f04acb0eb5e89768d795ae3bec28b51089`
Purpose: heavily corrupted Symantec sample with duplicated internals and random runs. Symbols: malformed chain + repeated chunks. Integration: high-noise stress case. Risks: deep error recovery robustness.

## `.../74449edbf04657e36714c014ca4c30c456f781e0`
Purpose: testing-authority with `<`-injected DN strings and tag anomalies. Symbols: printable-string corruption. Integration: DN decoder stress. Risks: canonicalization and escaping bugs.

## `.../770112631a2cb04eac3f1aea84bb77472b6d6a0b`
Purpose: compact OCSP-like sample (small structured). Symbols: short certID/signature layout. Integration: small-size baseline mutation. Risks: reduced-size parser boundary handling.

## `.../7747e0c5cb480d68cdd2bd54eba52c011c936870`
Purpose: same heavy-corruption family as `640a`/`540c` (NUL pads, weird URLs). Symbols: mixed valid OIDs with dense garbage. Integration: maximal malformed stress. Risks: offset arithmetic safety.

## `.../77f1a05f72bc6e12514795c3756522b960c3b2c0`
Purpose: testing-authority with date tweak (`201602...`) and duplicated text in tail. Symbols: mild semantic mutation. Integration: near-valid negative control. Risks: semantic checker consistency.

## `.../7856699e5d93fb1462507374a02a1cbbae21b7df`
Purpose: Symantec sample with tag-class drift and URL/ext noise. Symbols: altered `U` extension tags and policy strings. Integration: tag validation coverage. Risks: class/tag confusion.

## `.../78d5b7d877a6294aeed7f3f2f691daebae81be94`
Purpose: testing-authority cluster entry with SAN hostname-like corruption. Symbols: extension tail carries malformed `xn--` text. Integration: ext string decode test. Risks: hostname parser safety.

## `.../7b61bb3ef4ae8e4aee2d064f1adce9e6ed85532b`
Purpose: Symantec variant with malformed year and altered DN tags. Symbols: near-valid body with semantic damage. Integration: semantic-validation fuzz. Risks: incorrect accept on invalid time.

## `.../7c0c131adfe87c1b0b6b7fe49a8b803a7e9c03d2`
Purpose: testing-authority with punctuation/comma edits and extension-tag anomalies. Symbols: DN normalization stress. Integration: malformed-string regression case. Risks: text parser edge conditions.

## `.../7c99ca3a1dc909affd39d44060cd573da4b810e2`
Purpose: heavily corrupted Symantec sample with duplicated blocks and injected zeros. Symbols: broken certID/time/signature sections. Integration: maximal parser robustness case. Risks: desync and memory safety edges.

## `.../7d647c65baa53925771354ddcfa8ae4ecbab786f`
Purpose: Symantec sample with future `nextUpdate` and minor structural edits. Symbols: mostly valid chain/ext with one major semantic mutation. Integration: time-semantic negative case. Risks: stale validity logic.

## `.../7e20786ea48bafeb27a1e2acc2b67d8ade5dfbd3`
Purpose: Symantec with odd OID/date variation and URL typo. Symbols: preserved structure plus subtle tag/text drift. Integration: low/medium mutation coverage. Risks: parser branch divergence.

## `.../7e55ded2c85849751a716dc30e16233f23dc859e`
Purpose: Symantec with small DN/OID perturbations and mixed tail noise. Symbols: near-baseline body. Integration: clustered mutation seed. Risks: inconsistent behavior on tiny corruptions.

## `.../7f0694d007d56eabf8cd58d0d3c6b8d6811ba698`
Purpose: tiny malformed ASN.1 object. Symbols: only a few bytes (`0x30 ...`). Integration: minimum-size crash guard case. Risks: underflow and early-return correctness.

## `.../7f84262be1de18a41c290012fd126483de683dab`
Purpose: Symantec near-valid with cert validity mutation and punctuation drift. Symbols: mostly complete extension/policy blocks. Integration: semantic negative control. Risks: validity-window checks.

## `.../8074c496722dc6aa3baff923fac7c601b511b9b2`
Purpose: Symantec sample with algorithm tag mutation (`!`). Symbols: subtle ASN.1 tag change in signature alg area. Integration: strict DER parse branch. Risks: unsupported tag fallback safety.

## `.../818ec1608ead6ab951c7b5e1c1900585811e5b7c`
Purpose: compact OCSP-like with malformed timestamp punctuation and shortened fields. Symbols: small structure, long signature tail. Integration: reduced-size malformed class. Risks: parser tokenization and short-length checks.

## `.../824612d5f11cbbcda43b14f609a4a39318b11227`
Purpose: Symantec sample with duplicated extension metadata and malformed CN/OID text. Symbols: repeated extension chunks. Integration: extension loop/stability test. Risks: repeated-field handling errors.

## `.../83d7127835e846010362c627da85b0e1dac8fab8`
Purpose: testing-authority with broad corruption across date, cert and signature blocks. Symbols: mixed valid DER with noisy replacements. Integration: general hardening seed. Risks: error cascade handling.

## `.../8440cd50e780a8836d62ced57c99aa9262964f8f`
Purpose: testing-authority cluster entry with `T!sting` issuer typo and SAN drift. Symbols: mostly stable hierarchy. Integration: lexical mutation regression. Risks: DN display/parser differences.

## `.../84f6b05f5153e62f60143ab47e994b41ee2e5666`
Purpose: Symantec sample with large DN/tag corruption and policy field noise. Symbols: long object still parse-like. Integration: deep parser stress. Risks: nested length handling.

## `.../8604dd3817e3e72e2c72c7e7b1e70275842d68db`
Purpose: testing-authority with strong printable-string corruption and tag errors. Symbols: damaged subject/issuer labels and signature blocks. Integration: high-noise text mutation. Risks: scanner robustness.

## `.../861313e7dec5625f8cff541849761ef9d513511a`
Purpose: Symantec near-valid with year typo and extension-field mutations. Symbols: mostly intact chain. Integration: semantic mutation case. Risks: time parser strictness + extension parse consistency.

## `.../866c4e15461f6131f2f538990ee49fbcfc75c6a2`
Purpose: testing-authority cluster case (`Authopity`) with cert/signature tail perturbations. Symbols: standard OCSP wrapper plus noisy ext tail. Integration: clustered regression seed. Risks: small-text + tail corruption interactions.

---

### Cross-file study notes
- Dominant intent is clear: DER OCSP parser hardening via many near-duplicate mutations around responder DN, generalizedTime, extension OIDs/values, and embedded cert blocks.
- Important recurring symbols: OCSP basic response OID bytes, X.509 DN strings (`Testing Authority`, `Symantec...`), policy URLs (`symauth.com`), extension-like `TGV-D-38570`.
- Integration role: these are corpus entries for `gnutls_ocsp_resp_parser_fuzzer`; they primarily exercise `gnutls_ocsp_resp_import` and dependent ASN.1 decode paths.
- Main risks targeted: length/offset desync, short-input underflow, duplicate-extension loops, malformed time parsing, DN string conversion, and semantic-validity edge cases.

