# Research: sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.in/ff1ea2db34c9e25f96fd698bdb839c4944ea7c07

Source group: `group-026616-0cbf41dc3c29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.in` — group-026616-0cbf41dc3c29

### `c0a472f06a73f18123dacbf888700d426bd75683`
- Purpose: HARICA/Aristotle CA-like DER corpus seed with corruption; Notables: RSA cert, long policy/AIA/CRL/CPS text, SAN/permitted-subtree noise; Dependencies/role: hits GnuTLS ASN.1/X.509 extension parsing paths; Risks/study: long textual extensions + URL fields + malformed UTF8/lengths.

### `c0eb8b33a7a3b077536a9ae6a07ef00fe44650e9`
- Purpose: short KBG1-PRT test cert mutation; Notables: repeated `2.5.29.19`-style blocks and malformed CN/URI; Integration: exercises basic cert + extension duplication handling; Risks: inconsistent string types/time windows.

### `c103f6289f9448589bc11be3ede0a0d4719acdc7`
- Purpose: JP-themed cert with heavy DN corruption; Notables: impossible generalized times and duplicated issuer/subject chunks; Role: parser robustness for Name/time decoding; Risk: invalid tag/length around DN components.

### `c110fb7f02a2f5352fd2cfc838740c34c97a8376`
- Purpose: large ICP-Brasil/SERASA chain fragment; Notables: many policy OIDs and repeated repository URLs; Role: stresses policy/CRL/AIA parsing; Risk: oversized extension lists and repeated sections.

### `c15a760b22810ac4425db9c7885e3b0b1e3f9877`
- Purpose: `cassa` cert with validity/extension corruption; Notables: duplicated validity extension blocks and odd custom OIDs; Role: UTCTime/generalizedTime and extension reparse paths; Risk: contradictory date ranges.

### `c18146010d43fddf2a8a3765811331f528f1e750`
- Purpose: extreme SAN explosion sample (NGN domains + many malformed hostnames); Notables: huge `subjectAltName` with IDN-like junk; Role: SAN iteration/name constraints handling; Risk: memory/CPU blowup and normalization edge cases.

### `c19f80946117b994b6a0f430ce39ab4a535ce38b`
- Purpose: `hlpcapitol` self/issuer-mutated RSA cert; Notables: CN typo (`.Zom`) and inconsistent AKID/SKID blocks; Role: issuer/subject matching robustness; Risk: bad signatureAlgorithm/issuer linkage assumptions.

### `c22272c2d4c91df88373acb5b086623689f38ddc`
- Purpose: COMODO ECC cloudflare-style cert with repeated/garbled extensions; Notables: duplicated key identifiers and repeated unknown ext bodies; Role: ECC + extension dedupe/skip logic; Risk: parser loops on redundant ext chains.

### `c2e84dbccc11c6f1de7332fff740c93ecdd37769`
- Purpose: GOST R 34.10-2001 example cert seed; Notables: Russian CryptoPro OIDs and GOST key/signature params; Role: non-RSA algorithm dispatch; Risk: uncommon OID parameter decoding regressions.

### `c37363369912e624a9b79d70e199fea8764e8b8e`
- Purpose: near-duplicate HARICA sample with slightly cleaner text than `c0a...`; Notables: long CPS/legal statement + AIA/CRL URLs; Role: differential behavior across tiny byte changes; Risk: brittle string/URL parsing.

### `c3b2e971779088bae0372b1f0a93cd078b9ca743`
- Purpose: minimal wildcard cert with malformed times; Notables: tiny key + sparse extensions + null-heavy tail; Role: low-size boundary path; Risk: underflow on short extension content.

### `c3d6efdf327c7c8b90cde5caab1486ae8a762f31`
- Purpose: very large aDog/IDS server cert with duplicated SAN/subject blocks; Notables: repeated extension segments and many service-name SANs; Role: large-certificate stress; Risk: repeated parsing of same ext blob and resource use.

### `c3f3d7a0726808a579f7f9050db2cc23ed0513f6`
- Purpose: SourceForge `sb.sf.net` massive wildcard inventory with corruption; Notables: hundreds of CN-like host entries and duplicated chunks; Role: long Name/SAN iteration; Risk: quadratic handling in hostname validation paths.

### `c4441aca86863eda1e11d23ace251099ab187fda`
- Purpose: EMA intermediate-like cert with punycode/IP-like SAN corruption; Notables: mixed DNS/IP textual confusion and junk trailer bytes; Role: SAN type discrimination; Risk: misclassification of SAN IA5 vs raw bytes.

### `c5725124e4ea9b0e780fcb8fe3bd6602b8d140d4`
- Purpose: short malformed wildcard test (same family as `c3b2e...`); Notables: broken OIDs and duplicate minimal extensions; Role: quick reject path fuzzing; Risk: malformed OID length handling.

### `c5e960cc8b4d7a848a7a36ea28aa1150f0b627ae`
- Purpose: another tiny wildcard-mutation variant; Notables: invalid validity and duplicated ext IDs; Role: regression check for strict DER checks; Risk: accepting malformed primitive lengths.

### `c60546ce85868332cfb7941923586b29762e25d2`
- Purpose: ECC `Raijin CA`-style cert with distorted DN fields; Notables: EC public key with malformed country/locality/ordering; Role: EC cert parse + DN normalization; Risk: lenient acceptance of broken DN strings.

### `c6959d4689fa4a5715a49adb51e7a616839cdcde`
- Purpose: tiny self-signed-ish cert with malformed SAN OID string; Notables: bizarre SAN value (`1.2.840...` garbage) and date anomalies; Role: SAN parser strictness; Risk: OID-as-name confusion.

### `c704f9e9aa50b6564ffd71ad54e0abadad2debbe`
- Purpose: IPSCA CLASEA1 sample with highly duplicated ext blocks; Notables: repeated KU/EKU/BC/AIA sections and mixed language attrs; Role: extension duplication resilience; Risk: parser state desync after repeated same OID.

### `c70e164a34d1d06d8434b8e6964f1ce504abef1b`
- Purpose: aDog/IDS duplicate-heavy variant of `c3d6...`; Notables: same long SAN matrix plus corruption in issuer names/URLs; Role: robustness against near-duplicate malformed corpora; Risk: subtle branch coverage drift.

### `c74f1686d924e7960462d2f592a891c6be7fa50e`
- Purpose: KBG1-PRT mutation with changed ext semantics; Notables: toggled CA bits and text payload corruption; Role: bitfield interpretation checks; Risk: conflicting BC flags.

### `c76d2400dac9fc60b1720bd0d7851395beb91a46`
- Purpose: COMODO ECC cloudflare variant with repeated ext stack; Notables: mixed valid/invalid SAN entries (`*.exad.me` etc.); Role: SAN + policy parsing under corruption; Risk: partial parse acceptance.

### `c7c9355798c758c6f82e59f43c3aa2aac40a1806`
- Purpose: AWS ELB hostname cert sample; Notables: ECDSA key, short SAN set, normal-ish structure; Role: baseline valid-ish ECC path among malformed corpus; Risk: if parser overfits malformed-only assumptions.

### `c836a1094f95527ab48894b30b93bcb409f31c81`
- Purpose: VPN cert (`soc1..zbrin8`) with CRL distribution syntax damage; Notables: URL + issuer fragment truncation; Role: CDP parsing and string bounds checks; Risk: out-of-bounds on truncated DN refs.

### `c854b2814bc9512541c8cce2e95747d9cd65817f`
- Purpose: KBG1 malformed RSA cert with repeated extension copies; Notables: mutated signatureAlgorithm and ext IDs; Role: algorithm OID mismatch handling; Risk: mixed sig alg in TBSCert vs outer cert.

### `c8ef056996ddb66fe1ec85184a1017969d5795a6`
- Purpose: VeriSign EV-style leaf cert sample; Notables: EV policy, many classic AIA/CDP/EKU extensions; Role: rich real-world extension compatibility path; Risk: long extension parsing + policy chain checks.

### `c9b804091359936ecb1d47e042244fdc8fddbc73`
- Purpose: HARICA duplicate with slight byteshift in policy/SAN section; Notables: same long legal text + malformed constraint bytes; Role: differential fuzz seed; Risk: off-by-one handling in repeated strings.

### `ca0e06356a252cd8ec1efd59b255b7d036ea9f93`
- Purpose: DSA-like cert around `46.226.248.68`; Notables: duplicated body fragments and DSA param-like structure; Role: DSA parser path coverage; Risk: parameter/signature length inconsistencies.

### `ca8cf9da88ab3582629199b9dfb8baebf5d23b28`
- Purpose: KBG1 mutation with wildly invalid dates; Notables: broken year/month fields and malformed ext text; Role: time parsing rejection behavior; Risk: integer/date normalization bugs.

### `cb0c61f009223ff660b702d7fe2a72d2c70d67e8`
- Purpose: Banco do Brasil internal CA chain fragment; Notables: Portuguese policy text and CA->intermediate profile; Role: long policy/CP parsing in Latin text; Risk: cp/cps display strings with unusual encodings.

### `cba0e4e585f5dc40d93a32ccefe2ccd1937122c5`
- Purpose: GOST PKCS12 example CA cert; Notables: Russian GOST OIDs and CA/basic constraints set; Role: GOST CA semantics path; Risk: unsupported algorithm fallback behavior.

### `cbca7527f779fb87d29b814a49f2599e10c699f0`
- Purpose: Mitel ICP server cert with massive DN/alt-name corruption; Notables: IP-like CN entries and duplicated issuer blocks; Role: SAN/IP textual parsing hardening; Risk: malformed IP parsing and huge RDN loops.

### `cbfe70cefa11b747061d4e937c6f90cf00a3383a`
- Purpose: Syncapse wildcard cert with field-order corruption; Notables: DN attributes shuffled/invalid and duplicate org strings; Role: Name parser tolerance tests; Risk: unexpected attribute type lengths.

### `ccbd85e7740696799371dfb12ba7dba3e20c193f`
- Purpose: HARICA variant with typographical mutations (`Hmllenic`, `RootC1/20A1`); Notables: URLs and legal text partially mangled; Role: parser resilience to content corruption while DER frame remains; Risk: UTF8/IA5 confusion.

### `cddda9519a46e64ca98ee83385eeb748b4b25e97`
- Purpose: GOST 34.10-2012 256-bit CA sample; Notables: TK26 OIDs, self-issued AKID/SKID layout; Role: modern GOST branch coverage; Risk: OID parameter handling differences vs 2001/94 suites.

### `ceb49f2d4720aa01d98fa552de4fb99e49b046c8`
- Purpose: WoSign DV server cert with duplicated tail chunks; Notables: OCSP/AIA/CDP and SAN domain set; Role: mainstream RSA leaf path with corruption; Risk: duplicated trailing cert body causing parser overread assumptions.

### `cfa852368be8b28f5674fa267a0109d13fd9a883`
- Purpose: HARICA variant where CRL filename differs (`crlv1.der.crl`); Notables: same policy/legal payload; Role: URL/path parsing variance; Risk: string-sanitization edge cases.

### `d038a314154a51fc40e93a694a2bbf90d7e7d671`
- Purpose: `cassa` mutated validity/extension sample; Notables: repeated validity ext with impossible dates and byte noise; Role: generalizedTime edge coverage; Risk: date parser overflow/acceptance.

### `d04816e27fd2d1d66a10b96e464c2bb51675820d`
- Purpose: tiny wildcard malformed cert (family); Notables: minimal extension set and changed critical flags; Role: critical-flag handling; Risk: critical unknown ext path regressions.

### `d04a0c34e3462feaf91ecd45925b869c02fd1c1f`
- Purpose: Google IAG2-issued cert fragment with duplicated AIA/OCSP sections; Notables: `mail.google.com` SAN and ECDSA key; Role: modern CA chain parsing; Risk: broken duplicate blocks causing state confusion.

### `d04b1acd0cf310c9f9f64dc585bbed20d3de8520`
- Purpose: near-empty issuer/subject cert with CA bit noise; Notables: mostly null DN, self-key identifiers; Role: empty Name handling path; Risk: assumptions that CN/issuer non-empty.

### `d054c9adb3b6202a17cfd055b00cc176d3bc2d06`
- Purpose: COMODO ECC variant with repeated key-id/ext fragments; Notables: many malformed copies of SKID/AKID; Role: extension parser idempotence checks; Risk: duplicate ext + partial truncation.

### `d0d6ff22e7ed56bb87bd2329277329cfd4fff183`
- Purpose: IPSCA CLASEA1 variant with altered org/email fields; Notables: duplicated policy text, malformed SAN emails/URLs; Role: IA5 string validation paths; Risk: mixed email/DNS SAN decoding.

### `d17f92fcc792864d189219c3e3379cd7abefd1c0`
- Purpose: iTrusChina test server CA-issued cert; Notables: UCS-2-like DN strings and test-policy text; Role: BMPString/UTF16 name handling; Risk: wide-string conversion bugs.

### `d219f57ddd13fe63c2c9394f000f3ae97556bfef`
- Purpose: Chinese gov domain cert with non-ASCII DN corruption; Notables: CN `www.cc.gov.cn`, CRL LDAP tail; Role: multilingual DN decoding; Risk: invalid multi-byte handling.

### `d24c9f8a402004880ab640158ad7b751774ff1cc`
- Purpose: KISA/KICA Korea CA chain sample; Notables: long CPS text (UTF16-like), LDAP CRL and Korean org fields; Role: large policy + i18n string parsing; Risk: encoding and line-length robustness.

### `d264d06827e269688bb4cda1aa0747eaf0c05d7b`
- Purpose: large WISeKey ICC-CPI advanced CA sample; Notables: very long QC/policy/application OID lists; Role: extension-heavy stress seed; Risk: ext list traversal performance and bounds checks.

### `d2f829fe69f21775704dbb912fe5011dc62d1203`
- Purpose: tiny malformed ASN.1 structure, likely non-certificate; Notables: invalid/null OIDs and short lengths; Role: fast-fail DER gate in fuzzer harness; Risk: parser crashes before cert-type check.

### `d2fec9aecc84ad32e8fbc7b55f5dfa4703b25ad3`
- Purpose: cleaner SourceForge massive wildcard cert (`sb.sf.net`) baseline; Notables: hundreds of host patterns; Role: large SAN/cN stress; Risk: hostname matching complexity.

### `d351a86ea894812b98a402f7f47d61e713befb3c`
- Purpose: IPSCA variant with duplicated malformed extension loops; Notables: repeated KU/EKU/AIA chunks with broken delimiters; Role: duplicate-ext resilience; Risk: parser re-entry/state corruption.

### `d35daebd55d77f3b6c43e634195dc9a419af9195`
- Purpose: Bracket Computing ELB cert mutation; Notables: invalid future date (`6109...`) and tweaked subject; Role: time-range and hostname parsing; Risk: date overflow and wildcard checks.

### `d3fe83b8d87ccda2bbca5e81ce3ab1a1400bfbe8`
- Purpose: single-byte garbage seed; Notables: non-DER body; Role: absolute minimal crash canary; Risk: unguarded read on empty/short input.

### `d43782a1f943a966f4ea1ac96bd048fe68d4d951`
- Purpose: GOST R34.10-94 example cert; Notables: older GOST94 OIDs and large key blob; Role: legacy GOST algorithm parser; Risk: obsolete-parameter handling regressions.

### `d454df7c4c4a4cf366016af032581456353a7b22`
- Purpose: postlunch root->issuing chain fragment with many SAN name-constraints-like entries; Notables: mixed DNS/punycode and huge signature tail; Role: large DN+SAN+AIA handling; Risk: pathological extension sizes.

### `d47ce2543e4ee9da211123c50bb6a9505adb758f`
- Purpose: tiny wildcard malformed variant; Notables: corrupted OIDs and all-zero terminal signature bytes; Role: signature parser reject path; Risk: permissive acceptance of zeroed signatures.

### `d6605c546ca2db48b0498009b3325d2ecf2b939c`
- Purpose: CAcert-issued host cert with enormous SAN list (many IDN-like entries); Notables: `vcvps524.vcdns.de` plus many domain variants; Role: SAN parser scalability; Risk: punycode normalization and memory usage.

### `d66782c27fe66a5f7d4a0d007b35884ab57151e7`
- Purpose: VPN cert (`soc1..zbrin8`) heavily zeroed/corrupted copy; Notables: broken CDP URL and subject text; Role: near-duplicate mutation path; Risk: hidden parser assumptions on printable chars.

### `d6884a03bef7e4c1f003da34e7fdfaa03243160b`
- Purpose: COMODO ECC variant with repeated CRL-related ext blocks; Notables: noisy `*.exad.me` style SAN injection; Role: ext OID parser robustness; Risk: misaligned TLV after repeated ext.

### `d6af87d0abd977fcb1523086b860faa6c6345bc5`
- Purpose: IPSCA variant with extreme repetitive extension duplication; Notables: many cloned KU/BC entries and broken critical flags; Role: extension-loop hardening; Risk: infinite/long loops in ext scanning.

### `d71cec9ccfa683ebf053d0372a2b79368c2ffff9`
- Purpose: IPSCA variant with mixed valid/invalid copied chunks; Notables: repeated CRL/AIA references and malformed OID prefixes; Role: tolerant vs strict behavior checks; Risk: inconsistent validation outcomes.

### `d73823145cf9944e048c7cf4f1677c6f5d4842d6`
- Purpose: WISeKey ICC-CPI duplicate variant; Notables: same huge policy/alt-name structures with altered bytes; Role: differential parsing regression seed; Risk: subtle bounds bugs in repeated sections.

### `d762b3e5f05987f1b903ea5203816c861c8eb921`
- Purpose: SAFE-Biopharma / JNJ root CA sample; Notables: rich enterprise policy + LDAP/HTTP AIA/CDP; Role: realistic complex cert semantics; Risk: policy OID matrix and CRL URI parsing.

### `d830b62b81d4b6612a6c0d2ba1f596ebba021371`
- Purpose: `cassa` mutation with bizarre validity extremes and custom ext; Notables: multiple date windows and weird sequence nesting; Role: date-field robustness; Risk: time decode/compare errors.

### `d8c989aba0f45b8e2610f5c4bad1cb61cf25f465`
- Purpose: ADG Russian intermediate/signing CA sample (ECC); Notables: Cyrillic DN, CPS URLs, OCSP/CDP; Role: UTF8/Cyrillic + ECC ext parsing; Risk: locale-dependent normalization.

### `d91019710da8cbf2466b021fd1cd45fddf0afefb`
- Purpose: tiny malformed wildcard cert with altered public-key blob length; Notables: duplicated zero extensions; Role: SPKI length checks; Risk: key parser overread.

### `d9658f8a95f423df24d7ba47a3bc33abea643fa8`
- Purpose: GOST 2012 (256-bit) self-issued example; Notables: modern GOST OIDs + AKID/SKID and self-reference; Role: GOST2012 path coverage; Risk: self-issued extension consistency handling.

### `d9eda4c148afa43f6f93dd222960b110a1608707`
- Purpose: CAcert-issued `hongabar.org` cert with huge SAN extension; Notables: OCSP URI and wildcard-related SAN entries; Role: classic RSA + SAN checks; Risk: malformed SAN list in otherwise plausible cert.

### `da1909560eeaffe5235afacb593ac7b40d13eea4`
- Purpose: EMA intermediate-like variant; Notables: corrupted SAN with mixed `xn--` fragments and internal IP-ish tokens; Role: SAN type parser robustness; Risk: IA5 decoding + punycode edge cases.

### `da646fdf61f7a9069ae87373a74f8e22a4b96d72`
- Purpose: US Federal PKI ECA Root CA2 sample with repeated sections; Notables: LDAP/HTTP AIA/CDP and policy OID clusters; Role: gov-PKI extension complexity; Risk: duplicated long LDAP URIs.

### `daa12cac0dc933f8d6b5c394612633d02925d5be`
- Purpose: OmniPCX Office self-managed cert with huge SAN IP list; Notables: many IPv4 SANs and vendor OIDs; Role: IP SAN parser + large SAN array; Risk: IP SAN conversion loops.

### `db83a5af5244ddb18bb26bb187e0b5ca1ea627a8`
- Purpose: GnuTLS Test CA leaf (`localhost`) with odd algorithm OID noise; Notables: malformed SPKI algorithm bytes; Role: internal regression seed for harness; Risk: parser branch on unknown key algorithm.

### `dbf2566921bd722eee70782c8fc1c49a2d6935b6`
- Purpose: Russian treasury GOST cert with extensive Cyrillic attributes; Notables: many proprietary OIDs and CRL URL; Role: GOST + Cyrillic + custom extension parsing; Risk: unsupported private OIDs.

### `dc1c802621723b5522352e0ac5b8ed9dd89930f9`
- Purpose: `cassa` family with duplicated validity and CRL issuer references; Notables: overlapping dates + custom ext values; Role: multiple ext occurrence handling; Risk: conflicting validity sources.

### `dc300318b73c293695983154f3e65a13ff18617f`
- Purpose: ASA temporary self-signed ECC fragment; Notables: short cert with visible text corruption; Role: network-device cert parsing path; Risk: malformed CN/date should fail safely.

### `dc37d68a9ed909efde01acce0c05a4f920f2bd66`
- Purpose: synthetic all-zero-heavy cert-like blob; Notables: repeated `000...` fields and duplicated extension blocks; Role: fuzz stress for string/length handling; Risk: excessive trust in printable content.

### `dcc26b8f2782d0a9ff03ae618d5035b895542092`
- Purpose: another `hongabar.org` CAcert variant with URL/text corruption; Notables: SAN/OCSP strings mangled; Role: differential parser behavior; Risk: acceptance differences under small corruption.

### `dd307e8d31231ae79540eab011c06582935afd12`
- Purpose: COMODO ECC variant with duplicated ext and OID mutations; Notables: broken AKID/SKID and repeated policy blocks; Role: extension decoding resilience; Risk: malformed criticality flags.

### `dd607cf6e78306e288850138149d8dda5f10a75a`
- Purpose: `cassa` mutation with duplicated SKID/AKID-like blocks; Notables: repeated issuer pointers and null ext values; Role: identifier extension handling; Risk: parser confusion between SKID/AKID entries.

### `dd65f247969858259052a75f8560a7b0d909e7c3`
- Purpose: COMODO ECC heavily corrupted ext copy; Notables: many near-identical ext records with byte flips; Role: robustness against repetitive malformed input; Risk: high parser work factor.

### `dd6cc94ba904633b2de45e41bc17e3007c4fa146`
- Purpose: IPSCA variant with massive extension duplication and URL corruption; Notables: many repeated AIA/CRL references; Role: TLV resynchronization stress; Risk: parser desync after malformed ext.

### `dd7f720306b47176ea9b89f4a27dca2bd5cbb0e2`
- Purpose: IPSCA variant with “NOT VALIDATED” policy text fragments repeated; Notables: mixed duplicate cert portions; Role: long text + duplication stress; Risk: memory/time overhead.

### `de50a21b62173f1075565ae6aa4e93922844bd49`
- Purpose: ASA temporary ECC cert with slash/backslash stuffing; Notables: repeated escaped chars in subject; Role: string sanitizer edge cases; Risk: parser handling of control/escape-like bytes.

### `df1aeb620bdc67a19d4a9c50a6ff64267809aa35`
- Purpose: `cassa` malformed-validity variant; Notables: contradictory date entries and duplicated ext sequence; Role: strict validity parse; Risk: false acceptance of impossible timestamps.

### `df1e4e59fbeced0336bcb740e22ddd03f94d3fbe`
- Purpose: short `Martilt/nsa` cert mutation; Notables: AKID/SKID and issuer self-reference with corrupt chars; Role: small-chain validation path; Risk: name matching with broken encodings.

### `df6592e39425d57bb8cb7bfe5f46a58ca2af0f68`
- Purpose: HARICA variant (same family as `cfa.../fc5...`); Notables: `crlv1.der.crl`, long CPS/legal text; Role: regression consistency across duplicates; Risk: subtle off-by-one decode.

### `e04f6898f8b0e044e3156af2f4dce5aedb016654`
- Purpose: ASA temporary cert with zeroed key material; Notables: mostly null EC point; Role: key decode failure path; Risk: EC point validation bypass.

### `e07741b11626ee239319e2557bfc292075e6571a`
- Purpose: HARICA variant with minor signature/body drift; Notables: same rich ext suite; Role: differential corpus point; Risk: parser nondeterminism on near-identical samples.

### `e08f9ad71e189211955572cf3f853a25c9e9545d`
- Purpose: COMODO PositiveSSL cert variant (`sni31993...`); Notables: repeated AIA/CDP chunks and malformed policy OIDs; Role: ECC + large ext duplication; Risk: repeated-state handling.

### `e0b2f79edd6a1aa194ea434a929743bb68d3f1aa`
- Purpose: `cassa` cert with many conflicting validity fields; Notables: repeated `2.5.29.16` blocks with impossible dates; Role: validity extension precedence behavior; Risk: integer/date parser bugs.

### `e0eee177ff457e80e5445d2d5cd2a9fbf25feac3`
- Purpose: ASA temporary cert corrupted/truncated subject and date; Notables: split cert text and malformed sequences; Role: early DER failure path; Risk: recovery after partial structures.

### `e12d230e41da0d5448b1898534329a5a99f2954b`
- Purpose: tiny wildcard cert with heavily broken algorithm/OID bytes; Notables: repeated zeroed extensions; Role: unknown-algorithm rejection path; Risk: algorithm dispatch crash.

### `e16282531cf74831b081ea709e7a72babe6d79e0`
- Purpose: old `ihires.it` server cert with many IP SANs; Notables: outdated validity + mixed SAN types; Role: legacy cert compatibility path; Risk: SAN parsing for mixed DNS/IP raw forms.

### `e17f814eaac23fd6df88902e80bd7f6c674f7849`
- Purpose: synthetic selfsigned wildcard with strange AIA refs; Notables: `pl3.selfsigned.org`-like references and malformed BC/AKID; Role: trust-anchor edge behavior; Risk: malformed authority linkage.

### `e1e06c8f480b78b192b000f2e8d80da1f65ed40b`
- Purpose: Kansas Data cert with CRL/AIA URLs; Notables: short-lived leaf and issuer self references; Role: realistic enterprise cert path; Risk: malformed repeated issuer chunk near end.

### `e1ea9e24d98c45caaa8a2384802e150944f9ef26`
- Purpose: DSA/IP cert (`46.226.248.68`) expanded variant; Notables: duplicated body and DSA signatures; Role: DSA parser fuzzing; Risk: duplicate TBSCertificate confusion.

### `e2e99a6beb3d5094b201ce803ddbb83014f90a34`
- Purpose: tiny wildcard malformed clone with ext OID tweaks; Notables: minimal payload + duplicated no-op ext; Role: quick parser reject tests; Risk: unknown critical ext behavior.

### `e3a21bd063a954f6a2adf8d631f7cb82caca4ad9`
- Purpose: IPSCA sample with repeated extension ladders and inserted valid-looking blocks; Notables: interleaved duplicate cert fragments; Role: parser resynchronization stress; Risk: mixed valid/invalid ext ordering.

### `e3d55927e1e6ea2ab30042675e9a03014b0a1f1c`
- Purpose: ALEX Berlin DSA self-issued cert; Notables: DSA algo, email in DN, basic SANs; Role: DSA + German locale text path; Risk: rare DSA code path regression.

### `e45a6c7cbf38ffee08605de07bb8715797a5a4d1`
- Purpose: WoSign duplicate variant; Notables: repeated tail chunks and policy/AIA/CDP mix; Role: duplicate-fragment tolerance; Risk: parser reading duplicated cert body as extensions.

### `e491f98324f4500498a837acae0f6c792077ddae`
- Purpose: Czech CSCA (MRTD-style) cert; Notables: unusual signature algorithm container and national policy OIDs; Role: ePassport-like cert parsing; Risk: uncommon algorithm wrapper handling.

### `e51740818c2e18b32a98a93094ba0e91f800e635`
- Purpose: synthetic zero-filled cert with escaped backslashes and duplicated ext blocks; Notables: repetitive `000...` SAN/policy strings; Role: stress invalid-string handling; Risk: pathological loops/memory.

### `e55b98342ab8c4fb28832712419b5db6e29e8ff6`
- Purpose: aDog/IDS huge duplicate-heavy variant; Notables: repeated cert sections, multiple URL blocks, extension copy-paste corruption; Role: large malformed corpus anchor; Risk: parser performance cliffs.

### `e5829d8583e8beca2d759560d5b8f1cc7c4c3c74`
- Purpose: tiny malformed wildcard variant; Notables: duplicate ext OIDs and null signature tail; Role: minimal invalid input; Risk: bad assumptions on mandatory fields.

### `e701d3b40215f2b7f10c0dd2d60c24415819a6c4`
- Purpose: `cassa` cert with impossible years and repeated validity sequences; Notables: overlapping invalid date windows; Role: date parser hardening; Risk: overflow in generalizedTime parse.

### `e7a1c2e64773ab2457728b2236a62fa5dab66647`
- Purpose: Migros server cert with broad EKU and policy text; Notables: long application OID set; Role: EKU/policy list parsing; Risk: OID set explosion handling.

### `e8dfc777dcd4636bc8be2ff7c4f02640bd0a0925`
- Purpose: Sinopec cert with odd algorithm bytes and CRL URI; Notables: textual org fields and malformed `subjectAltName`/policy segment; Role: mixed-encoding enterprise cert path; Risk: malformed algorithm OID.

### `e8e22d36d158553a7d7e7d7e7b203095e14d05af`
- Purpose: large aDog/IDS duplicate variant (with many repeated SAN blocks); Notables: repeated service hostnames and URL ext; Role: stress on repeated SAN extension decoding; Risk: duplicate SAN dedupe/pathological runtime.

### `e9244bc3f7fac75903d36a0441fc3488f0f38c22`
- Purpose: Equifax Secure CA root sample; Notables: classic legacy root structure and CRL pointers; Role: trust-anchor parsing baseline; Risk: legacy string type support.

### `e9fed9b3c21d4e0192f9809298e65b6ccb7c81ab`
- Purpose: ASA temporary cert with repeated subject text fragments; Notables: malformed CN duplication; Role: string parsing and truncation behavior; Risk: accepted partial RDNs.

### `eabdcc4cadd5c8bbd6aaffc64c39d09f7f8877f1`
- Purpose: IPSCA variant with extreme extension repetition; Notables: multiple duplicated KU/EKU/CA blocks and URL noise; Role: extension scanner resilience; Risk: parser desync.

### `eacf1713c152ac762a1c81a5831be5ca573abd16`
- Purpose: COMODO PositiveSSL variant (`sni31993`) with duplicated AIA/CDP; Notables: repeated ext frames + malformed SAN tail; Role: ECC ext parser stress; Risk: repeated-object handling bugs.

### `eadfbd21ec99abebc06e7aac31d60a845a6cb57c`
- Purpose: postlunch issuing CA cert large variant with huge signature/body duplication; Notables: SAN with multiple domains and long CRL/AIA; Role: large structured cert parse; Risk: high memory/time path.

### `eb0352b35ad79f2237ef00b05c56981d3179e2c8`
- Purpose: `cassa` malformed chain variant; Notables: contradictory validity entries and duplicate ext segments; Role: validation-time edge conditions; Risk: incorrect notBefore/notAfter selection.

### `eb60464b3e88b52c12068230ef7ed13ab9a1ce52`
- Purpose: KBG1 cert mutation with altered ext IDs/lengths; Notables: malformed OID bytes in text extension; Role: extension OID decoder hardening; Risk: OID parser read overflow.

### `eb7100f31cd1529dcae4e2666d09da01191a4699`
- Purpose: GOST 34.10-2012 512-bit recipient cert under TK26 CA; Notables: distinct 512-bit GOST key OIDs; Role: broader GOST2012 key-size handling; Risk: wrong curve/param mapping.

### `eb78747257142468a6497087b273aca6c19e36be`
- Purpose: ADG signing cert variant with slight corruption in CPS text/OIDs; Notables: Cyrillic DN and OCSP/CDP still present; Role: i18n+ECC regression compare with `d8c9...`; Risk: encoding edge cases.

### `ebe7d1e889d9f0e618a47024cd7a74772ede30cc`
- Purpose: Korean Government PKI root CA sample; Notables: long-lived root, classic RSA profile; Role: country-specific root parsing baseline; Risk: legacy encoding and signature handling.

### `ec5e3dabd95ab0a9b6b82eb4de6b500331374ce6`
- Purpose: Experian sub-CA-issued host cert with AD-style DN (`local/experian`); Notables: LDAP-like structures and CRL URI; Role: enterprise directory-style cert parsing; Risk: large hierarchical DN handling.

### `ec8650150daff1651a6156d9ca24e0c40aa17c67`
- Purpose: postlunch issuing CA variant with `version`/serial corruption; Notables: root/issuing names plus SAN constraints; Role: malformed serial/version handling; Risk: parser assumptions on version field.

### `ed3b8fa92d1064e6c337e3926059c018e1525bcd`
- Purpose: CAcert cert with enormous SAN/IDN list variant; Notables: repeated punycode and multilingual domains; Role: SAN normalization stress; Risk: IDNA conversion issues.

### `edf5f162ed77bdad93474dad0e71a1260a3cd510`
- Purpose: HARICA variant with typo mutations in issuer strings/URLs; Notables: long legal text and CRL/AIA fields preserved; Role: robustness against in-content corruption; Risk: decoder resilience around near-valid UTF8.

### `edfbcffbd1b4b56797ce51152661789038b0cf74`
- Purpose: WISeKey ICC-CPI variant with policy prose included in ext; Notables: human-language policy string in wide chars; Role: policy text handling; Risk: mixed character-set parsing.

### `ee0d8bee90c3bfb7b287a6adac4ceb310ced151a`
- Purpose: tiny wildcard malformed cert clone; Notables: sparse fields + null-heavy signature; Role: small-input reject path; Risk: insufficient length checks.

### `ef00ffb49e2e54e97eb649d719ba409fa0927b7a`
- Purpose: COMODO ECC sample with extensive repeated `2.5.29.30`-like noise; Notables: repeated zero-filled extension chunks; Role: extension-loop and bounds checks; Risk: CPU abuse via duplication.

### `ef6aa1850f2a5fb03020cd6c05936687e660ebdb`
- Purpose: small DooC Clan self-signed CA-like cert; Notables: simple RSA profile, AKID/SKID mirror; Role: baseline self-signed path; Risk: date and CA-bit validation assumptions.

### `ef6d40e61a8294230c3bd4bad76773fc72c25a84`
- Purpose: tiny malformed wildcard with bad tag near SPKI; Notables: minimal ext and no meaningful SAN; Role: SPKI parse fail path; Risk: tag misinterpretation.

### `ef8d019e6676ab20713ac88bcb9a5aac9aeaa78e`
- Purpose: WISeKey ICC-CPI large duplicate-like sample; Notables: same massive policy/SAN structures; Role: stability check on repeated complex input; Risk: high parser resource use.

### `eff647a5e0745501cc302b4ac42bff642cd1818d`
- Purpose: ASA temporary ECC cert with date/CN corruption; Notables: broken UTCTime and repeated subject fragments; Role: date parsing robustness; Risk: invalid-time acceptance.

### `effb37e3d9158ec746c18a04fdcedd41fcd5c349`
- Purpose: gigantic aDog/IDS duplicated-extension mutant; Notables: repeated cert fragments and URLs multiple times; Role: deep ext parser stress; Risk: runaway parsing loops.

### `f0a2688b5bcfa215469c43489acb35d50cf7c625`
- Purpose: ASA temporary cert with malformed OID injection and broken subject; Notables: malformed `rsaEncryption` OID placement; Role: algorithm OID parser hardening; Risk: wrong ASN.1 context transitions.

### `f0ccb4c4969707ccec27b603300626e211fa0b17`
- Purpose: aDog/IDS duplicated-chunk variant (same family as `c70e.../f0ccb...`); Notables: repeated SAN + issuer corruption; Role: compare robustness across similar large seeds; Risk: branch instability.

### `f230dd8176ee4636857bfcf3f29a5e5b2f14c46a`
- Purpose: old `ihires.it` firewall cert variant; Notables: legacy dates and mixed SAN IPs; Role: historical cert compatibility path; Risk: obsolete fields and signature alg behavior.

### `f27fa707e9600580efb49a3e72510e438917a572`
- Purpose: tiny malformed cert with broken validity and SAN encoding; Notables: short key + malformed SAN OID text; Role: small malformed boundary tests; Risk: underflow on short TBSCertificate.

### `f2d4d563d90b1e2ba89bad955ff3e344c3374dc1`
- Purpose: very large Lucent CA-issued cert with many LDAP/HTTP CDP/AIA entries; Notables: enterprise CRL distribution matrix; Role: long URI and multi-endpoint extension parsing; Risk: memory/time + LDAP URI parsing.

### `f2eee30fe75d4d1de6a24f7426b9eed30ba19cb5`
- Purpose: KBG1 malformed cert with inserted free-text extension chunks; Notables: duplicated basic constraints and text payload; Role: text extension handling; Risk: malformed IA5/UTF8 ext contents.

### `f35882a879ec62d1f8b77934f3955dfc2faf0f86`
- Purpose: tiny wildcard malformed clone (algorithm bytes broken); Notables: minimal extensions and null tail; Role: reject-path determinism; Risk: inconsistent error codes.

### `f3faee77126782a4f0591c9fd3f7021699646a90`
- Purpose: older Buehler Foods leaf cert; Notables: simple RSA + expired dates; Role: straightforward legacy parse baseline; Risk: old date format handling.

### `f40fc5a80a670a436454a28709a916cec23aa92d`
- Purpose: COMODO ECC highly duplicated malformed ext variant; Notables: repeated bitfield-like ext chunks; Role: ext decoder robustness; Risk: critical flag parsing errors.

### `f44a496be21e10b091470072936ef4ebfa421811`
- Purpose: SERASA/ICP-Brasil sample with partial truncation mid-key/signature; Notables: long policy URL list remains; Role: truncated-large-cert handling; Risk: mid-structure truncation safety.

### `f4c85a9c1952c51e5e880cab188f872b250b9541`
- Purpose: COMODO ECC variant with mixed typo fields and malformed ext OIDs; Notables: broken issuer strings and duplicate policy blocks; Role: tolerant Name parsing; Risk: malformed UTF8 in DN.

### `f534d8defa3e0f01d54356db573413a71d600f75`
- Purpose: HARICA sample with many textual typos and shifted bytes; Notables: mutated issuer words and URLs; Role: corpus diversity for same structural cert; Risk: parser should ignore content corruption, not crash.

### `f5a4b68e7c1ffd1a677b2ec013b66253e74ac37a`
- Purpose: ASA temporary cert with extreme repeated punctuation in subject; Notables: many commas/placeholder text; Role: RDN string parser edge-case; Risk: sanitizer/pathological string handling.

### `f61f40bdab4acea9ddfcce608880ee0ff9227683`
- Purpose: IPSCA sample with dense repeated extension sequence; Notables: many cloned AIA/CRL blocks; Role: extension iterator stress; Risk: repeated-TLV parsing performance.

### `f6e4f7cb85f28db80723354e40ff567db262957c`
- Purpose: `cassa` variant with noisy signature and broken dates; Notables: duplicate validity ext and malformed separators; Role: validity parsing hardening; Risk: parser accepts nonsensical date tokens.

### `f6fce7f1cad2e19b8d0f6e4403c2282856f50604`
- Purpose: extremely short malformed DER fragment; Notables: almost no cert structure; Role: earliest error handling path; Risk: crash on tiny buffer.

### `f759d004b43db028079b7074b89bb9b96957b802`
- Purpose: US Federal Common Policy / Treasury root CA sample; Notables: rich FPKI policy OIDs + LDAP/HTTP AIA/CDP; Role: complex policy extension coverage; Risk: large policy matrix parsing.

### `f76cb7863d3cccdc033459dd61923691d769c82c`
- Purpose: ASA temporary cert with comma flood in subject; Notables: escaped punctuation-heavy RDN; Role: string-length/pathological token parsing; Risk: potential quadratic string ops.

### `f7ca74d67d8b91f889c17a72e30120fa7905db31`
- Purpose: ASA temporary cert with duplicated CN fragments; Notables: repeated CN text and otherwise small ECC body; Role: duplicate RDN handling; Risk: parser consistency for repeated AVAs.

### `f7f91bf692394d8339d442828de21cae2c29dcb8`
- Purpose: synthetic ECC cert with very large serial and crafted SAN/NameConstraints; Notables: `host1.com/host2.com`, huge numeric strings; Role: generic ext parser stress; Risk: big integer/serial and custom constraints handling.

### `f8215e0b7b2636502715be31de0bfdd178311497`
- Purpose: WISeKey ICC-CPI variant (same large family); Notables: duplicate long policy/OID sets; Role: repeated complex input regression; Risk: parser resource saturation.

### `f82270fa639e80a4b11f152d9ed62d497257093b`
- Purpose: ASA temporary cert with quote flood and zeroized key bytes; Notables: malformed EC point and subject noise; Role: EC point validation + string parsing; Risk: acceptance of invalid point.

### `f85c066406db69b6231184e30b613babbe88fe49`
- Purpose: VPN cert heavily zeroed (soc1/zbrin family); Notables: key body mostly zeros while ext headers remain; Role: SPKI/extension resilience; Risk: zero-key acceptance or crash.

### `f872da89ceb85206927a249526caa21c38cc6ceb`
- Purpose: COMODO ECC `sni72076` with duplicated/misaligned ext blocks; Notables: SAN includes `*.exad.me` corruption; Role: ECC + SAN parsing under truncation; Risk: malformed ext length traversal.

### `f8d06f486c023f0c8de24fd621a57e3a4c64a737`
- Purpose: COMODO ECC variant with broken issuer strings and ext tags; Notables: many malformed `2.5.29.15` chunks; Role: keyUsage/ext-tag robustness; Risk: wrong bitstring parsing.

### `f927b42759bc4e99cbc2d379c8f73c117eae8c8b`
- Purpose: IPSCA sample with nested duplicate certificate fragments inside extensions; Notables: repeated cert metadata and AIA refs; Role: resilience to injected substructures; Risk: recursive-like parse confusion.

### `f9559156e1f509e2840ad88877be99ff5ae57af4`
- Purpose: ADG signing cert variant with tiny text corruption; Notables: Cyrillic DN + CPS/CP OIDs; Role: compare against other ADG samples for regression triage; Risk: locale-sensitive string parsing.

### `f97a18aa269a11d5d2a7aa6096b3bec6e41b7fe1`
- Purpose: `cassa` cert with malformed serial/date and CRL issuer fields; Notables: odd separators in validity text; Role: strict DER+time parse checks; Risk: ambiguous date decoding.

### `fb88d3ca80ac25b65cd4ea01fe96fc26663d7571`
- Purpose: KBG1 cert with impossible dates and ext text corruption; Notables: malformed CN/SAN references; Role: time + string parser edge path; Risk: date parser integer errors.

### `fb94e0c971211490d05d4b6020e7a85c7f9a03d9`
- Purpose: FNMT wildcard cert (`*.CARM.ES`) with rich subject details; Notables: many personal-identity attributes and CRL pointers; Role: complex RDN attribute decoding; Risk: mixed string types and long subject parsing.

### `fc273899484f32b8a9e9a1b1edb9227e69ca4a0f`
- Purpose: `cassa` variant with altered signature tail and CRL ext; Notables: repeated issuer refs + broken organization string; Role: robustness on mild structural corruption; Risk: parser tolerance inconsistency.

### `fc5ae3dfd0b6657d32dcc30285b035c8f6238784`
- Purpose: HARICA canonical variant (good anchor in this family); Notables: consistent `crlv1.der.crl` + full legal/policy text; Role: baseline for HARICA mutation diffing; Risk: long ext text throughput.

### `fcbf7bcbaa09f01334c39a2361468738ceb76106`
- Purpose: InfoCert leaf (`comunicazioneincarichi.mef.gov.it`) with rich policy ext; Notables: Italian org fields and CA chain references; Role: real-world policy + SAN email parsing; Risk: mixed DN/email SAN handling.

### `fe6d002ac5119df773b72cbf4876025652fe1a67`
- Purpose: minimal malformed ASN.1 fragment; Notables: no coherent cert structure; Role: hard fail path; Risk: tiny-input safety.

### `feaf656fe1e369792da6ccb0cf1b0e114986ba1f`
- Purpose: ECC `Raijin CA` variant with zeroed key and broken DNs; Notables: mostly null EC point and malformed country fields; Role: EC key/Name validation; Risk: invalid point acceptance.

### `ff1ea2db34c9e25f96fd698bdb839c4944ea7c07`
- Purpose: synthetic ECC cert with crafted SAN/NameConstraints and huge serial-like values; Notables: host1/host2 SANs and custom constraints; Role: constraint parser boundary tests; Risk: malformed nameConstraints handling.

### `ff80bd6b9ec647c65e0487497a7338109af6a371`
- Purpose: short `Martilt/nsa` mutation variant; Notables: minor DN corruption and AKID linkage changes; Role: small cert regression compare; Risk: edge handling of nearly valid chain pointers.

### `ff9496a433ae29e06848d4c27b124ed944762a17`
- Purpose: `cassa` cert with extreme date/token corruption; Notables: validity strings mixed with punctuation and malformed URIs; Role: parser recovery after invalid generalizedTime; Risk: crashy error path.

### `ff9cebbabff0bf398abcbc93ef3f558f5feee82c`
- Purpose: WISeKey ICC-CPI large variant with extension prose and duplicated policy arrays; Notables: very long human-policy text in ext and repeated OID sets; Role: stress final-stage extension processing; Risk: large-text handling and repeated-object performance.

---

### Cross-file study notes
- Most files are mutated DER X.509 cert seeds for the `gnutls_x509_parser_fuzzer` input corpus, targeting ASN.1 length/tag correctness, extension decoding, and algorithm dispatch (RSA/ECDSA/DSA/GOST).
- Strong mutation families are visible: `HARICA`, `IPSCA`, `COMODO cloudflaressl`, `aDog/IDS`, `cassa`, `ASA temporary`, `WISeKey ICC-CPI`, `SourceForge sb.sf.net`, each useful for family-level deduping and minimization.
- Highest-risk parser surfaces here are: duplicated/truncated extension chains, huge SAN/policy blocks, malformed times, rare GOST OIDs, and multilingual string encodings.

