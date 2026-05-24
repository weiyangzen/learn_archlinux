# Research: sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.in/71111fb6a1919a1bc4a641badea68e54c17f2acb

Source group: `group-026615-cc5bfdbb3c5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `6bb4ec4ef6ac590a792cdf4d9a3b3765e456a812`
- **Purpose/Symbols/Deps/Risk:** Mutated RSA X.509 leaf chaining to “EMA … Intermediate”; notable SAN block with punycode/IP/email corruption and odd trailing bytes; exercised through `gnutls_x509_parser_fuzzer` into GnuTLS ASN.1/X.509 name and SAN decoders; high risk for IA5/punycode normalization and extension-length boundary bugs.

### `6cc6cbf7f98993eade5f90cc83be9f82c3e8d232`
- **Purpose/Symbols/Deps/Risk:** Equifax Secure CA-like corpus seed with mangled algorithm/extension OIDs and duplicated authority fields; drives parser handling of issuer/subject symmetry and legacy roots; integration is direct DER ingestion by X.509 parser; risk centers on malformed OID arcs and extension recursion.

### `6d7d71fcfed2bd77104ba64d816fa80d2b6d3075`
- **Purpose/Symbols/Deps/Risk:** “cassa / ems.grupocassa.com” family sample with broken validity times and repeated `U+1D10`/private OID extension blocks; used to stress time parsing and duplicate extension handling; dependency path is DER->TBSCertificate->extensions; risk is integer/time overflow and inconsistent notBefore/notAfter acceptance.

### `6da910398ae968e4c4498504b4bfa67e43da0e68`
- **Purpose/Symbols/Deps/Risk:** Synthetic mostly-zero certificate with heavy extension duplication and malformed issuer/subject fields; targets parser robustness against long repetitive ASN.1 structures; integrated as malformed fixture for extension walkers; risk is O(n²) parse behavior, loop bugs, and memory pressure.

### `6e5d49d2db59472c23cfcb9e74155dd874319c0c`
- **Purpose/Symbols/Deps/Risk:** ECDSA cert for `...elb.amazonaws.com` style CN with compact extension set; checks ECC path and SAN/CN interpretation under mild corruption; dependency is ECC SPKI + ECDSA signature decode; risk is curve/alg mismatch and string truncation edge cases.

### `6e95dc65c247fb8f5155bdc0b956b12f035464b9`
- **Purpose/Symbols/Deps/Risk:** Minimal RSA cert with broken UTCTime and near-empty extensions/signature; intended to hit early-fail paths in TBSCertificate parsing; integration is lightweight leaf parse path; risk is accepting structurally incomplete certs.

### `6eb3d20d159e55cc138689c67a0f0047eaae4e69`
- **Purpose/Symbols/Deps/Risk:** Tiny self-signed style cert containing URI SAN `https://1.1.1.1` and many zeroed key bytes; stresses URI SAN and sparse-key validation; parser dependency includes GeneralName URI path; risk is URI scheme parsing and null-heavy BIT STRING handling.

### `6eed8afdb90bf15554b8dc08317944a8326bc735`
- **Purpose/Symbols/Deps/Risk:** Large CAcert-derived cert with extremely long SAN list (many DNS names) and dense extension set; used for deep extension and SAN iteration testing; integration touches name constraints/SAN decoders heavily; risk is stack/heap growth, duplicate SAN processing, and parser timeout behavior.

### `6f6e898bfd4b6b1201b5cd59745d0a14d3f6a20c`
- **Purpose/Symbols/Deps/Risk:** Corrupted variant of the `cassa` family with embedded NULs in CN and duplicated validity extensions; tests tolerance to truncated subject strings; integrated in same path as other `cassa` fixtures; risk is NUL-termination mistakes and extension dedup logic flaws.

### `7003549a5635566f8edbb811218188906a50a83b`
- **Purpose/Symbols/Deps/Risk:** Fully synthetic zero-heavy ECC certificate with malformed policy/AIA/CRL fields; intended as grammar-level ASN.1 stress input; integration validates parser error unwinding; risk is malformed CHOICE handling and endless extension parsing loops.

### `7047cf86738ca0d6b4c66546ddb56dd9d061da0a`
- **Purpose/Symbols/Deps/Risk:** Short cert with malformed issuer RDNs, invalid RSA parameters, and odd SAN punycode labels; exercises RDN parsing and IA5 checks; dependency path is Name->RDN->AttributeValue; risk is broken string-type coercion and weak validation of malformed labels.

### `704c8df73d02bac63501f8b2aea288c10a7acee1`
- **Purpose/Symbols/Deps/Risk:** Migros CA chain-like sample with very large EKU-like extension blob and LDAP CRL DP; stresses long OID list processing; integration includes EKU/CRLDP/AIA decoders; risk is extension length misuse and OID table boundary issues.

### `71111fb6a1919a1bc4a641badea68e54c17f2acb`
- **Purpose/Symbols/Deps/Risk:** Another `cassa` derivative with broken signature/public key markers and damaged CRLDP path; used for mutation-depth around near-valid cert skeletons; dependency is full X.509 parse then signature metadata parse; risk is inconsistent state after partial decode.

### `7161adb78c2057bd7a77a25b1c5c6e46796591ab`
- **Purpose/Symbols/Deps/Risk:** ECC cert with French subject, duplicated/malformed extensions, and repeated DN fragments inside key area; stresses parser resynchronization after malformed segments; integration path covers ECC SPKI + extension parser; risk is desync between DER cursor and structure boundaries.

### `73549ba0d089f2e3c2cdf8dafbf670b4cfb4b819`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC cloudflare-like cert with aggressively duplicated and corrupted extensions; key symbols include `Domain Control Validated` OUs and repeated SKI/AKI-like data; dependency includes extension loop walker; risk is duplicate extension acceptance and parser exhaustion.

### `735a92cd63b1c9c2b7be3b7afa00e6c8ae6e59fc`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed RSA cert variant with altered name string types and broken signature bytes; used for strict DER/type checks; integration is shallow parse path; risk is wrong string-tag acceptance.

### `7361a75691903c1b83eaff178199769657e06577`
- **Purpose/Symbols/Deps/Risk:** EMA-family cert with SAN punycode/IP corruption and duplicated tail fragments; stresses SAN parser with mixed malformed tokens; dependency includes GeneralName sequence parsing; risk is parser continuation on invalid SAN entries.

### `736d70b460b63e89a0e9eb3a7978f1eb84f59935`
- **Purpose/Symbols/Deps/Risk:** Very large WISeKey/ICC-CPI chain sample with many policy/EKU/name constraints chunks and non-ASCII text; targets large-extension resilience; integration touches many extension decoders; risk is memory blow-up and malformed UTF/BMP string handling.

### `749ad6aa70a0e2509581dc0fdc8b9471b3932cb7`
- **Purpose/Symbols/Deps/Risk:** ASA temporary self-signed ECC cert baseline with short fields and malformed trailer; canonical seed for later ASA mutations; dependency is ECC cert path parse; risk is accepting malformed signature tail.

### `752d1dad45e5768274bc56f2ec34dda13df86ca5`
- **Purpose/Symbols/Deps/Risk:** Russian IDN cert (`новокузнецк.рф`) with Cyrillic RDN values and short validity; exercises UTF8/BMP handling and IDN normalization; integration includes internationalized DN decode; risk is locale/string conversion bugs.

### `755a2ba616e4a2f7a25afc6134880a8a0fe79022`
- **Purpose/Symbols/Deps/Risk:** WISeKey/ICC-CPI large duplicate corpus entry with malformed SAN/email-like name forms; used for repeated extension stress; integration as high-size cert input; risk is duplicate-processing amplification.

### `7578e4c21dec163b15e144047bf23514e869f227`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC cert with huge SAN set including many wildcard domains and repeated CPS/CRL blocks; tests SAN iteration and extension dedup; dependency includes DNSName parser heavily; risk is quadratic SAN processing and malformed IA5 handling.

### `7618a8a25d4ff3549cea1399f1743cd8fbdd2e46`
- **Purpose/Symbols/Deps/Risk:** COMODO-cloudflare variant with many duplicate extension chunks and altered OIDs; used for extension walker robustness; integration path is same as other COMODO mutants; risk is parser cursor corruption on repeated malformed extensions.

### `762f0f5712ec1201a8ddcb307a4ac0d6f73e5251`
- **Purpose/Symbols/Deps/Risk:** Large internal `RCA.ict-local` CA cert with many CRL/AIA URIs (HTTP/LDAP/file) and long modulus; stresses URI and distribution-point parsing; dependency includes URI parsing and GeneralName; risk is URI edge parsing and path explosion.

### `7669361ef6b2c0085bad629ee3e7a7ad3dc0a9d2`
- **Purpose/Symbols/Deps/Risk:** Heavily truncated `cassa` mutation with broken dates and repeated validity extensions; targets robustness to partial DER objects; integration: cert parser fallback/error paths; risk: use-after-fail style state reuse.

### `76d5fc8e6fa0363d8c81ef366d3111f5f73a3169`
- **Purpose/Symbols/Deps/Risk:** ICP-Brasil/Serasa chain-like cert with many policy OIDs and CRL/AIA endpoints (incl malformed `http::/`); exercises policy and URL validation; integration includes policy/cdp decoders; risk is malformed URL acceptance and extension count handling.

### `771876052a3cccefee8cb7490fb3df021c5aa040`
- **Purpose/Symbols/Deps/Risk:** Short malformed RSA cert variant with duplicated `U+1D36` extension IDs and broken key usage bits; fuzzes extension tag/class checks; dependency is extension dispatch table; risk is wrong OID-to-parser mapping.

### `771dded734a1c8cd64e3d787537f111240904a0b`
- **Purpose/Symbols/Deps/Risk:** Corrupted CAcert long-SAN sample with many random byte insertions in SAN values; stresses resilience to in-sequence corruption; integration includes long SAN decode loops; risk is iterator overrun and malformed string decoding.

### `7747e9487e4483bc0c4963481e366a682308ba0d`
- **Purpose/Symbols/Deps/Risk:** Another duplicated `cassa` synthetic mutation with repeated invalid validity fields; parser role is consistency check across near-identical malformed inputs; risk is non-deterministic parse behavior across same family.

### `774d969257c0dfeb240f1281bcdb84f2acf3682a`
- **Purpose/Symbols/Deps/Risk:** IPSCA->GoPC chain sample with repeated extension blocks and mixed broken OIDs; intended for extension conflict handling; integration includes KU/EKU/SAN/CRLDP parsing; risk is extension overwrite bugs.

### `77722f7b21fc3b50987927c8301c1a72642b8dbf`
- **Purpose/Symbols/Deps/Risk:** `cassa` family with broken time ranges and malformed CRLDP authority fields; tests date parser strictness and CRL DP handling; dependency on UTCTime/GeneralizedTime parser; risk is invalid date normalization.

### `7794ce170616b96f39a96471a9f076e6dc69043b`
- **Purpose/Symbols/Deps/Risk:** `cassa` variant with altered signature bits and malformed key usage bytes; used to hit post-TBS signature metadata checks; risk is mismatch handling between AlgorithmIdentifier and signature BIT STRING.

### `77d24e02b2555f44057c8b613149597acd12557c`
- **Purpose/Symbols/Deps/Risk:** COMODO cloudflare-style cert with many duplicated malformed extension records and random inserted fields; integration is deep extension parser stress; risk is parser lockup and high CPU loops.

### `787223393e7a0db5d82cbfa0965b7d493da32540`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC sample with repeated CPS/CRL extension bodies and SAN clutter; validates idempotent handling of repeated extension groups; risk is memory growth and inconsistent parsed output.

### `78ec93746721604da861c4233684c8e45205c7eb`
- **Purpose/Symbols/Deps/Risk:** Russian IDN cert variant with internal corruption in Cyrillic strings; checks Unicode path error handling; integration includes DN decoding; risk is bad UTF handling and normalization faults.

### `79427323a1cd959dc859eba924cf8d6b6e944381`
- **Purpose/Symbols/Deps/Risk:** `cassa` skeleton with absurd date values (`54..`) and malformed extension tags; built to test boundary dates; risk is date overflow/underflow and invalid tag recovery.

### `79982662ec05a53ca5d1a0956b2e30cf5434d072`
- **Purpose/Symbols/Deps/Risk:** WISeKey large sample with punycode-mutated SAN-like values and repeated policy data; stresses long string and OID parse; risk is mixed-encoding bugs and duplicate extension merge issues.

### `7a3a30cb3d1be9242caf3b2f1a57299ad90d3fdd`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed RSA cert with altered UTCTime and tiny extension set; used for lightweight DER conformance checks; risk is lenient acceptance of malformed time tags.

### `7c95b2a64bce64b48f99746fcf19867284d68334`
- **Purpose/Symbols/Deps/Risk:** Similar minimal cert but with broken version/alg bytes and embedded SHA-2 OID text in key bytes; targets parser resilience to random OID-like payloads; risk is false-positive OID decode from payload.

### `7ca8a9368f0e92d937c356eac7a8882998347201`
- **Purpose/Symbols/Deps/Risk:** IPSCA/GoPC long extension corruption sample with heavy duplication; tests parser under repetitive extension spam; risk is extension loop/reparse vulnerabilities.

### `7cc3b46674df9cccc7546a7d11c8790d8000c187`
- **Purpose/Symbols/Deps/Risk:** ZeroShell example cert with enormous SAN/IP-like packed entries and repeated chunks; stresses GeneralName parsing and large SAN arrays; risk is SAN count overflow and parse-time blow-up.

### `7d07f15822d49d2934e7db31dcf83295304248bf`
- **Purpose/Symbols/Deps/Risk:** `cassa` mutation with extreme notAfter values and inconsistent extension dates; targets date arithmetic and range checking; risk is parser integer/time bounds errors.

### `7d2f024bb6c78eb83f9e4eb766b88e04e49bc7e6`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC variant with repeated malformed policy/CRL sequences; role is extension parser fuzz depth; risk is parser desynchronization with repeated indefinite-like segments.

### `7eb0c8255d0a6263142fcaa7b07636da70a1fc6c`
- **Purpose/Symbols/Deps/Risk:** Synthetic zero cert with duplicated extension forests and escaped backslashes in URI fields; stresses parser handling of repetitive zero-value names and URIs; risk is infinite/near-infinite extension walks.

### `7ebfa2fe8a0cefa830241d47963a5f80168fe15e`
- **Purpose/Symbols/Deps/Risk:** GOST/PKCS12 example cert (RU) with uncommon algorithm OIDs; important for non-RSA/ECC algorithm decoder coverage; integration includes GOST OID mapping path; risk is unsupported-algorithm fallback faults.

### `7f09b41a3af753a99e4098ded9a086c78d4c94a8`
- **Purpose/Symbols/Deps/Risk:** Huge NGN.local cert with extremely long SAN list of domains; benchmark-like stress input for SAN parser scalability; risk is memory/time spikes and DNSName validation edge failures.

### `7f2d1e01bc4700acfe1cbdc5d2e8e7cf30dc9e37`
- **Purpose/Symbols/Deps/Risk:** Visa root-like cert with malformed policy qualifier text and unusual OID data; covers policy qualifier parser and long-text handling; risk is policy parser injection/overflow style bugs.

### `808e2bf5236c2bbb7c16fc43d0e123a324c5b800`
- **Purpose/Symbols/Deps/Risk:** US Government DoD interoperability root-style cert with repeated AIA/LDAP content; stresses LDAP URI handling and large extension blocks; risk is URI parser corner cases and duplicated sequence handling.

### `80ac501fd70d5a26b4f00069e47c781f222ec5bc`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC long-duplication variant with repeated CRLDP/CPS chunks; integration covers repeated extension parsing stability; risk is parser state corruption on duplicate OIDs.

### `80c6fb54516dde8e438793a79675840c909927e8`
- **Purpose/Symbols/Deps/Risk:** `cassa` family sample with repeated validity extensions and random time values (`2121...`); checks handling of duplicate extension OID + nonsensical times; risk is last-write-wins ambiguity and date parser bugs.

### `80cbc6eaf27c7d36c6b65ca506afaf3663ccb952`
- **Purpose/Symbols/Deps/Risk:** `gbconsite.de` CA/leaf sample with huge EKU list and multiple proprietary Microsoft-like extension OIDs; tests EKU explosion and custom extension parsing; risk is OID dispatch overrun and policy confusion.

### `80ffb210e8102988e36ffbd3082197912e27aeec`
- **Purpose/Symbols/Deps/Risk:** Truncated/duplicated `cassa` variant with repeated parse fragments; targets resilience to mid-structure restarts; risk is parser re-entry bugs and uninitialized fields.

### `81091edd780da37695e467add0f2507f605f11c8`
- **Purpose/Symbols/Deps/Risk:** Small KUG/KBG-like cert with malformed date fields and punycode SAN fragments; exercises short cert edge behavior; risk is partial-name parsing and invalid-time acceptance.

### `8169327006c2e0ed0abc897176a5b2c5c412d791`
- **Purpose/Symbols/Deps/Risk:** COMODO cloudflare mutant with repeated extension sequences and typographical OID/name corruption; used for robustness under near-valid ECC chains; risk is divergent parse trees for same bytes.

### `818ff6b334455f106d25e90e8823fba76e5d3576`
- **Purpose/Symbols/Deps/Risk:** Italian `ihires.it`-like cert with malformed SAN block and mixed binary junk in subject/email fields; stresses SAN parser and string type reconciliation; risk is invalid IA5/BMP decoding issues.

### `820179721ec5dea4be1e249b0d4e850aed73526d`
- **Purpose/Symbols/Deps/Risk:** Massive SourceForge wildcard cert with thousands of SAN-like CN entries; serves as high-cardinality SAN stress test; integration in DNSName GeneralName loop; risk is SAN count overflow and denial-of-service parse time.

### `82a8a568b1dc74d4dc46fdadde93524fc52eb7f1`
- **Purpose/Symbols/Deps/Risk:** IPSCA/GoPC sample with severe extension duplication and conflicting criticality/values; tests extension conflict resolution; risk is inconsistent validation semantics.

### `82d6ea6332267d4eec56706cb8cf7c4ddeab3dc0`
- **Purpose/Symbols/Deps/Risk:** Small self-signed `Martilt/nsa221` cert with concise AKI/SKI chain; baseline for simple RSA+basicConstraints parsing; risk is AKI issuer/serial parse corner cases.

### `831d2f575f2a013df519ae491dbf675d1d3b9735`
- **Purpose/Symbols/Deps/Risk:** Russian ADG intermediate/signing cert with Cyrillic attributes and policy URLs; validates non-ASCII DN + policy qualifier paths; risk is UTF handling and URL field corruption.

### `8361563c9fecb372ac18634d0d14d7c3a9ee157d`
- **Purpose/Symbols/Deps/Risk:** Large `RCA.ict-local` cert duplicate with extensive AIA/CRL endpoints; role is repeated URI-list stress; risk is parser scalability and duplicate URI semantics.

### `838b69e4adb85d619f1d0631450be95c5e7a24a7`
- **Purpose/Symbols/Deps/Risk:** ASA temporary self-signed mutation with altered subject attributes and malformed trailing text; keeps ECC path active under corrupted DN; risk is subject attribute type confusion.

### `83c14b9f91368059d3cfc03120bbae7073f014ee`
- **Purpose/Symbols/Deps/Risk:** Extremely large IDS/aDog cert with huge repeated extension blocks; intended to saturate extension parser loops; risk is algorithmic complexity and memory leaks in repeated OID handling.

### `8414e6cb941d052019703b4e97a5c0d78351b81d`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with odd `U+1D10`/`U+1D11` extension IDs and duplicate signature tail; tests tiny-cert error recovery; risk is accepting invalid structure after signature parse error.

### `841fb9aa7134da61a938e4e9f18057c73c8924ab`
- **Purpose/Symbols/Deps/Risk:** Korean GPKI chain-style cert with LDAP CRL URLs and mixed ASCII/Korean attributes; exercises LDAP URI and BMPString decoding; risk is mixed-encoding parsing inconsistencies.

### `848bebc84858ce770b1c7ffd0d0e370ebbc16498`
- **Purpose/Symbols/Deps/Risk:** `cassa` mutation with broken extension OIDs and malformed time fragments; tests robustness to inter-field corruption; risk is parser misalignment between fields.

### `85d4f0ca9ffb8ad14574b2fe0288ba9f5618ebbd`
- **Purpose/Symbols/Deps/Risk:** Short securemail cert with damaged OID bytes around key usage/basic constraints; used for small malformed RSA objects; risk is key usage bitmask parser tolerance.

### `85fd41e0f864940414481f397a32b5a8b9020ed9`
- **Purpose/Symbols/Deps/Risk:** HARICA/AUTH-style CA cert with long policy text and legal notice; stresses long policy qualifier string handling; risk is large text decoding and legalNotice parser boundaries.

### `8821883e77a5d982dc7be7373435c25d144e8716`
- **Purpose/Symbols/Deps/Risk:** ECA Root CA 2 chain cert with duplicated long LDAP/CRL blocks; intended for repeated crossCertificatePair parsing; risk is repeated-extension expansion and parser endurance.

### `88d012a53f66c3563a10d703fa7c10fd3e0b57dd`
- **Purpose/Symbols/Deps/Risk:** IPSCA/GoPC cert with malformed email (`support@nopc...`) and repeated extension blocks; checks DN/email corruption paths; risk is SAN/email canonicalization bugs.

### `88d967198cc75041beb9f010ff4884f6b96af9e0`
- **Purpose/Symbols/Deps/Risk:** IDS/aDog oversized duplicate with repetitive extension payload duplication; integration stresses parser determinism on repeated blocks; risk is non-termination and memory churn.

### `897179e1baeb8e92176c1d1f84590dd9922325ba`
- **Purpose/Symbols/Deps/Risk:** Tiny malformed ASN.1 fragment, likely non-certificate-like DER; used to test top-level certificate object rejection path; risk is parser crash on non-conforming top-level sequence.

### `89b4c9ee46448b3b7882dfd4af0bc742b20ab4c2`
- **Purpose/Symbols/Deps/Risk:** Short malformed cert with embedded zeros and extension fields set to near-empty; exercises null and zero-length behavior; risk is zero-length OID/value handling defects.

### `89e4f6c2496de7d7af7520aa0c2a7854a38b1752`
- **Purpose/Symbols/Deps/Risk:** COMODO duplicate with heavily repeated and altered extension types; used to hammer duplicate extension logic; risk is parser complexity blow-up and incorrect criticality propagation.

### `8a1f5a6d20f5f5a9a593b13e5df236157fc472d5`
- **Purpose/Symbols/Deps/Risk:** Minimal cert with one-character CN (`a`) and malformed algorithm identifiers; tests tiny Name objects and signature algorithm mismatch; risk is null/short string edge cases.

### `8a231ab2409bf02192ee5ac7b7eea87487f1b643`
- **Purpose/Symbols/Deps/Risk:** IPSCA sample with extreme extension repetition and malformed policy/OID bytes; integration across extension parser and OID matcher; risk is OID parser desync and overflow.

### `8a3a87d88cd6585a12de91758ec16525120560d2`
- **Purpose/Symbols/Deps/Risk:** Fraunhofer service cert with multiple AIA/OCSP/CRL URLs and long policy references; targets URL and extension-link consistency checks; risk is URI parser robustness and duplicate AIA entries.

### `8a42603e6530b0720244fae5e1fda12c2adb3085`
- **Purpose/Symbols/Deps/Risk:** IPSCA derivative with mass-repeated keyUsage-like extensions and malformed bits; stresses repeated BIT STRING extension parsing; risk is bitmask bounds and repeated critical flags.

### `8a844bb9c48eb9bca1870f214369a55f104bc9b2`
- **Purpose/Symbols/Deps/Risk:** Short `a`-CN cert mutation with malformed validity and authority fields; tests parser behavior on near-minimal valid structure; risk is weak checks around authorityKeyIdentifier length.

### `8abfd5bb4726b3ad1823ae9cd7012e3d618be2c6`
- **Purpose/Symbols/Deps/Risk:** ASA temporary cert mutation with symbol flooding (`++++`) and altered subject text; targets DN string sanitizer behavior; risk is parser accepting garbled printable strings.

### `8b0db642abd739d7e618f474dd8dc9efb05012d4`
- **Purpose/Symbols/Deps/Risk:** KBG1-PRT3014 self-signed style cert with SAN containing FQDN and “Signed Certificate” comment extension; checks private extension parsing; risk is non-standard extension text handling.

### `8b6d32776f9232512ea72856f89e8dc7deef4d81`
- **Purpose/Symbols/Deps/Risk:** Corrupted KBG variant with invalid times and malformed SAN/extension duplication; exercises short cert parser error recovery; risk is stale state after failed time parse.

### `8b8c7d4138f86c030f4731f5d4aa9dcfae873260`
- **Purpose/Symbols/Deps/Risk:** IPSCA heavy-duplication cert with conflicting extension values and malformed critical bits; role is extension conflict fuzzing; risk is inconsistent selected extension values.

### `8c8d013c4aadcb4031c688fc24de1108c71aaecf`
- **Purpose/Symbols/Deps/Risk:** IPSCA variant with inserted `xn--` artifacts and repeated OCSP/AIA snippets; stresses IDN-like token parsing in non-SAN locations; risk is text parser confusion.

### `8c93e6c0897d6165e0137e09678196b586b38110`
- **Purpose/Symbols/Deps/Risk:** COMODO-based cert with randomized duplicated extension groups and binary insertions; used for robustness of extension cursoring; risk is out-of-bounds in extension iteration.

### `8cebd45449b3797fa0161b4e9c508a7eb85fe7e7`
- **Purpose/Symbols/Deps/Risk:** NGN massive-SAN cert variant with many corrupt domain strings and duplication; stresses SAN decoder fault tolerance under very long lists; risk is memory/time exhaustion and invalid-label handling bugs.

### `8e477949d14585031206998b41cc2e05a0d89b68`
- **Purpose/Symbols/Deps/Risk:** VeriSign/Sun Microsystems server cert with classic AIA/CRL policy structure and moderate SAN set; baseline real-world chain object with slight corruption; risk is legacy extension compatibility regression.

### `8e4c392b33c3a938c85855da3345ba796d710b09`
- **Purpose/Symbols/Deps/Risk:** NIIF/KFKI Hungarian cert with repeated CRL distribution references and email SAN; tests CRLDP directoryName/URI combination parsing; risk is mixed CRLDP name form handling.

### `8ec70904b9aa52a53d4979a2610c958b7841f51c`
- **Purpose/Symbols/Deps/Risk:** ASA cert with massive zero blocks and duplicated suffix cert fragments; targets parser handling of sparse BIT STRING/public key data; risk is integer length misuse and duplicate trailing objects.

### `8f621387dd97bf0c2cacb0401e22609917480609`
- **Purpose/Symbols/Deps/Risk:** `soc1..zbrin8` VPN cert with CRL URI and minimal SAN/IP fields; checks URL + CN parse in compact certs; risk is malformed hostname with consecutive dots.

### `903150932f6379b412f514ef7f932c43543a74b8`
- **Purpose/Symbols/Deps/Risk:** Banco do Brasil internal CA/intermediate cert with policy text and constraints; serves as policy-heavy RSA chain sample; risk is large policy qualifier parsing and language-string handling.

### `90820e82bd6bac36940c49f05acf59182d5bc91f`
- **Purpose/Symbols/Deps/Risk:** ECA Root CA 2 duplicate with malformed AIA URL text fragments; stresses URI parsing under corruption; risk is parser exceptions on malformed LDAP/HTTP scheme strings.

### `90be30e2a73cf0cd592513fa16beb7d4bf7b1fce`
- **Purpose/Symbols/Deps/Risk:** CAcert long SAN baseline (less corrupted) used for large realistic SAN extension coverage; integration in SAN + policy parser; risk is performance regressions in long SAN lists.

### `915177e5507d91a2e54853e66ac5d6c45f4410a1`
- **Purpose/Symbols/Deps/Risk:** Chinese MFA cert with LDAP AIA/CRL DPs and IP-like CN `218.94.9.136`; covers directory URI and IP/CN interplay; risk is URI parsing and IP-as-CN policy ambiguity.

### `91f26717ef4d520f6b16eab723bdc3a0a79d2030`
- **Purpose/Symbols/Deps/Risk:** COMODO heavy-duplication mutant similar to other cloudflare samples; role is repeated malformed extension stress; risk is extension list re-entry and parse divergence.

### `924d22a259c89a1e9858e3004f2f057cda48bbbb`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert where AIA/SAN extensions are empty/zeroed; validates handling of empty OCTET STRING extension payloads; risk is null dereference on empty extension value.

### `927ff1ec0a86502f31c6d111fcf39e9f2e6a4b49`
- **Purpose/Symbols/Deps/Risk:** WISeKey/ICC-CPI sample with explicit “Only for authorized uses” policy text (wide chars); stresses wide-string policy qualifier parsing; risk is UCS-2/UTF-16 decoding pitfalls.

### `9289d096519556b8c8d4c943066119d8eff021f9`
- **Purpose/Symbols/Deps/Risk:** Short `a`-CN cert with malformed AKI/SKI and time fields; used for compact extension parsing under minor corruption; risk is wrong AKI reference decode.

### `92ac0f4f6d3d3b826d7ba543f99d922deb18f6e4`
- **Purpose/Symbols/Deps/Risk:** IPSCA GoPC cert with heavily repeated near-identical extension sequences; tests parser idempotency and duplicate extension handling; risk is CPU blow-up from repeated decode.

### `92b7f955e1842ef4fd4f71af6136de3b4a79bb87`
- **Purpose/Symbols/Deps/Risk:** ASA cert mutation with repeated `+` in DN fields and altered curve data bytes; checks DN tokenizer robustness; risk is printable-string validation bypass.

### `93627a6c953f446d75fd9e02e2c42c0450d4b16e`
- **Purpose/Symbols/Deps/Risk:** Migros class cert with very large EKU OID spray and LDAP CRL DP; role is EKU parser stress; risk is OID-length edge bugs.

### `936d126e29dabbe0c733ca27556857927074e307`
- **Purpose/Symbols/Deps/Risk:** MFA duplicate sample with slight AIA/CRL corruption; keeps LDAP URL and IP-CN code paths active; risk is parsing inconsistent URI schemes.

### `9390cee72a0eab955dba949e8707ab67bba19213`
- **Purpose/Symbols/Deps/Risk:** Japanese test cert with OpenSSL-generated extension text and mixed CN/IP/email forms; targets local test-CA style extension parsing; risk is optional extension assumption bugs.

### `93a53213bbe4d07316bf440aa03da2acc40cb87f`
- **Purpose/Symbols/Deps/Risk:** ECA root duplicate with repeated crossCert sections; intended to stress repeated large nested sequences; risk is recursion depth and repeated pointer churn.

### `945dcd3c8dce540eb044b3ba5d48604294ef8f05`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed RSA cert with OID corruption in AlgorithmIdentifier; checks strict algorithm OID parsing; risk is fallback to wrong signature algorithm path.

### `9481a6eab329dd4ebd9a84998cbd7bb2a2ff87de`
- **Purpose/Symbols/Deps/Risk:** CAcert long SAN variant with many inserted zeros and subtle domain corruption; tests parser resilience to embedded NULs; risk is truncation-based SAN misinterpretation.

### `9500ff3b51f7b41a31fc55147d79d747d9adfec5`
- **Purpose/Symbols/Deps/Risk:** CAcert variant with duplicated/garbled SAN chunk and noisy signature area; exercises long malformed extension continuation; risk is extension cursor overrun.

### `9642af889966278319f27e6736aa1d1f2e49db20`
- **Purpose/Symbols/Deps/Risk:** IDS/aDog massive repeated-extension sample with duplicated full subtrees; used to probe parser for catastrophic complexity; risk is exponential-like repeated parse work.

### `96dc103a4b5e0708851b91c11db9a8e4632b4376`
- **Purpose/Symbols/Deps/Risk:** Short `a`-CN cert with malformed dates and authority fields; lightweight malformed fixture; risk is UTCTime format leniency.

### `96e0b710725862e8b4a108343c906bbe68ed8be6`
- **Purpose/Symbols/Deps/Risk:** KBG-style cert with punycode-like SAN garbage and extra zero fields; tests SAN parsing of invalid labels in compact certs; risk is invalid IA5 acceptance.

### `97335aacabe616a3b92c25187ef3ccc58dc09fad`
- **Purpose/Symbols/Deps/Risk:** Equifax->GeoTrust chain cert with sane-ish structure and CRL/CPS fields; acts as semi-real baseline for root/intermediate parsing; risk is legacy DN/string handling regressions.

### `9757660a25fad5b998505fe7708c168471207b7f`
- **Purpose/Symbols/Deps/Risk:** COMODO duplicate with repetitive extension loops and altered names; validates parser stability under repeated malformed extension streams; risk is nontermination and memory growth.

### `975eb7d50ac48733b877b5376324f68ef8d98027`
- **Purpose/Symbols/Deps/Risk:** Tiny self-signed-like cert with mostly zero key and URL SAN `https://11..1.1`; stresses URI format checks and empty-entropy key material handling; risk is permissive URI acceptance.

### `9898e38b22e7838a90952d384bfc9146e2cff2d5`
- **Purpose/Symbols/Deps/Risk:** EMA intermediate mutation with corrupted SAN hostnames and duplicated payload tail; exercises punycode/SAN integrity checks; risk is mixed token parser confusion.

### `996f8a637ccdde204856521559f6498942d277ec`
- **Purpose/Symbols/Deps/Risk:** VeriSign SSP->FPKI cross cert with large policy/usage blocks and many federal OIDs; stresses uncommon policy OID families and cross cert structures; risk is OID table and policy parser robustness.

### `99a8e7797f11ae21b1aff35168c4e557166b0e63`
- **Purpose/Symbols/Deps/Risk:** KBG short cert variant with malformed extension text and NUL-like fields; integration is compact cert parser path; risk is private extension string parsing mistakes.

### `9a4f731adcf737af31f594f9037078916907b348`
- **Purpose/Symbols/Deps/Risk:** Minimal cert with near-empty subject/public key and malformed dates; tests baseline rejection path for under-specified TBSCertificate; risk is acceptance of degenerate keys.

### `9afde387fd42579ebd855cefc986e8ec1b786670`
- **Purpose/Symbols/Deps/Risk:** Short `a`-CN cert duplicate with alg/validity mutation; keeps tiny-object path coverage; risk is inconsistent behavior across near-identical malformed inputs.

### `9b02119273ce83f4a27396e74f5c31a8eabab9cf`
- **Purpose/Symbols/Deps/Risk:** ASA cert mutation with subject typo (`ASpe<<`) and otherwise baseline ECC body; tests DN parser under special chars; risk is printable/string escaping edge cases.

### `9b2b18f1bc1d7b871caacb51a864937f2840457b`
- **Purpose/Symbols/Deps/Risk:** EMA-family cert with severe SAN corruption and duplicated trailing fragments; role is SAN parser fuzzing for punycode-like junk; risk is invalid domain token loops.

### `9b7b34a76f596d7e4fc133ff09f531fda1734ee4`
- **Purpose/Symbols/Deps/Risk:** `a`-CN tiny cert with malformed custom OID in extension body; checks unknown OID extension handling; risk is dispatching to wrong extension parser.

### `9ba6cdf7d22800cef2f3adcb52253406d3ef4a83`
- **Purpose/Symbols/Deps/Risk:** Russian ADG cert with policy text corruption and mixed URL fields; stresses Cyrillic + policy parser; risk is encoding fallback bugs.

### `9c39f1b567b6b292db61683f3407934a98acf8b5`
- **Purpose/Symbols/Deps/Risk:** EMA cert near-duplicate with slight time/public-key mutation and corrupted SAN bytes; used for differential parser behavior checks; risk is non-deterministic SAN decoding.

### `9c5c3a027e8a01215eb9d20324b53e4ed7a6bce6`
- **Purpose/Symbols/Deps/Risk:** COMODO variant with repeated extension forms and malformed class/type bytes; tests ASN.1 tag handling in extensions; risk is tag confusion and incorrect skipping.

### `9c6162f35a4833f55f0013c854a3943a222dc64c`
- **Purpose/Symbols/Deps/Risk:** Short CAcert-derived host cert with large SAN/IP packed entries; checks SAN parsing with many encoded forms; risk is SAN element-type misclassification.

### `9c738fc7a494aaeb9ec626dda217bec0df5d040e`
- **Purpose/Symbols/Deps/Risk:** Russian Roskazna cert with GOST algorithms and rich Cyrillic DN/extension text; key for non-RSA/ECC algorithm support paths; risk is GOST OID routing and Unicode handling.

### `9d3ab5179d0965f0e1787765c29aaf1a26ced321`
- **Purpose/Symbols/Deps/Risk:** WISeKey large policy-text sample with extensive SAN-like constraints; stress input for long text and repeated extension blocks; risk is memory/time consumption in extension parser.

### `9d79689449784fc09a70efbec00fae7f5f91b47d`
- **Purpose/Symbols/Deps/Risk:** Extremely short malformed DER fragment, not a full cert; validates top-level parser guardrails; risk is crash on undersized sequence lengths.

### `9df7aa3812abf4b3fb45fc1bd71ddf5a3f2fac13`
- **Purpose/Symbols/Deps/Risk:** IDS/aDog oversized duplication sample with repeated extension subtrees; targeted at parser scalability and idempotence; risk is pathological runtime and heap churn.

### `9e942a7d6582d6d2df34646daab0e21d71671e07`
- **Purpose/Symbols/Deps/Risk:** Korean KISA/KICA accredited CA cert with policy/legal text and Korean org names; covers localized policy qualifier handling; risk is multi-byte string parsing errors.

### `9f054bf04308357c6dde1e3b8e5a070649dd694f`
- **Purpose/Symbols/Deps/Risk:** `cassa` mutation with odd validity dates and duplicate extension containers; checks date and extension parser consistency; risk is acceptance of contradictory validity windows.

### `9f1ad90938f59d0e81b02043e01a9593e3c4ea2b`
- **Purpose/Symbols/Deps/Risk:** EMA-family variant with damaged issuer OID bytes and SAN truncation; tests resilience to Name/extension crossover corruption; risk is DN parser misread causing wrong chain metadata.

### `9f522a24187262b2454cabc95cfd54c1a736870c`
- **Purpose/Symbols/Deps/Risk:** Phillips Foods cert with CMS/alg extension variety and AIA/CRL enterprise URLs; useful for enterprise AD CS-style extension coverage; risk is uncommon extension OID path bugs.

### `9f9dd7ee9543c7928baeb57c310f13838054e55b`
- **Purpose/Symbols/Deps/Risk:** KBG short cert mutation with SAN string corruption and odd signature header bytes; ensures compact-parser robustness; risk is malformed extension text ingestion.

### `9fb59a8c6630a2feda712a8822357f0d88e0d6d4`
- **Purpose/Symbols/Deps/Risk:** `postlunch services` issuing CA with mixed SAN entries and policy extensions; checks large RSA + enterprise extension handling; risk is malformed SAN and custom OID compatibility issues.

### `9fd52c76d98ac6b4b2828d01cae684a3b7e2dee4`
- **Purpose/Symbols/Deps/Risk:** SourceForge massive wildcard cert (less-corrupted baseline) with very high SAN cardinality; integration role is stress baseline for DNS SAN loops; risk is performance and memory pressure.

### `a00ec90855803329cfebd080468a0bf879de5232`
- **Purpose/Symbols/Deps/Risk:** ASA baseline-like cert with slight DN typo; tiny ECC fixture for simple parse paths; risk is lax DN validation acceptance.

### `a0897fe5bcac93ea76c1eb6dcacef5126c3fec2e`
- **Purpose/Symbols/Deps/Risk:** Short malformed cert with bizarre validity (`910905...`) and damaged signature algorithm fields; tests algorithm-time validation coupling; risk is invalid-era date acceptance.

### `a0f7fbdd4422cf692d4c5ceb43a3544789234c96`
- **Purpose/Symbols/Deps/Risk:** COMODO ECC cert with duplicated extension forests and SAN set including many wildcard domains; stresses SAN + policy parsing at scale; risk is duplicate extension and SAN overrun bugs.

### `a124315a5db3b611f7440e3933dcff594ad76db7`
- **Purpose/Symbols/Deps/Risk:** ZeroShell example cert with huge SAN binary list and repeated blocks; checks parser robustness on very large GeneralName sequences; risk is memory exhaustion and pointer arithmetic bugs.

### `a1c7cbed851feff7657bd3faab9880a10ec8e0b8`
- **Purpose/Symbols/Deps/Risk:** WISeKey large chain sample with extensive policy strings and constraints; duplicate heavy stress input; risk is long-sequence parse instability and encoding conversion issues.

### `a2289b7b7e4107ead249f83cb2cee73847e1f12b`
- **Purpose/Symbols/Deps/Risk:** HARICA CA variant with policy text corruption and malformed URL fragments; targets policy/AIA parser resilience; risk is qualifier text decode and URL tokenization errors.

### `a2762600ca77130edf61f8603ddad933c86fe035`
- **Purpose/Symbols/Deps/Risk:** IDS/aDog repeated-extension giant sample; pushes extension parser to worst-case repeated workload; risk is non-linear runtime and duplicated-tree parsing faults.

### `a2f16f4b9f4464d4f72e4c8f4db6611cdeba54cf`
- **Purpose/Symbols/Deps/Risk:** SourceForge gigantic SAN cert with small corruption differences from baseline; integration stresses high-cardinality SAN path; risk is SAN de-dup and normalization cost explosions.

### `a3e8a5a8b0cb1e441b9d1a9baf572c1e3f122b5f`
- **Purpose/Symbols/Deps/Risk:** Russian Roskazna GOST cert duplicate; ensures repeated coverage of Cyrillic DN + GOST OIDs; risk remains algorithm/OID mismatch and Unicode handling.

### `a402afaec9c9769cfed7ae0dc95c4638901ccf51`
- **Purpose/Symbols/Deps/Risk:** Tiny `a`-CN cert with malformed extension values and time references; compact malformed parser fixture; risk is extension-value length sanity checks.

### `a46b1367746cab66984fd5e215fc0a4a9f2acd7f`
- **Purpose/Symbols/Deps/Risk:** ASA mutation with heavy punctuation and null blocks, plus duplicated terminal signature/cert fragments; tests parser stop conditions; risk is accepting concatenated garbage after cert end.

### `a46c3f5d33f228faeb6235104c0b1d642a7f40db`
- **Purpose/Symbols/Deps/Risk:** Very small malformed cert with invalid version/issuer tags and broken extension IDs; targets strict tag validation; risk is permissive tag-class fallback.

### `a47c73e0fb27246ab0ab4f116582f93aa19816b3`
- **Purpose/Symbols/Deps/Risk:** ADG signing cert mutation with URL/policy corruption; keeps Russian/Cyrillic path active with malformed extensions; risk is cross-field corruption causing parser desync.

### `a4d69d553e138a6c8360d8213149347352566e25`
- **Purpose/Symbols/Deps/Risk:** ASA cert variant with subject typo (`ASpe<<`) and baseline ECC body; same family as other ASA seeds; risk is string sanitizer and subject parsing edge cases.

### `a50d78e14c0e210c7bd14a87012a85f854f4049b`
- **Purpose/Symbols/Deps/Risk:** DSA certificate (`dev.metrixmatrix.com`) with DSA params/signature; important for non-RSA/ECC signature path coverage; risk is DSA parameter/signature length validation issues.

### `a521da7b565dd245b303adca1c6eb928835ab7f6`
- **Purpose/Symbols/Deps/Risk:** COMODO cert with very large SAN list including wildcards and base domains; stresses SAN canonicalization and wildcard rules; risk is wildcard parsing bugs and high cardinality overhead.

### `a6744be3b00ba86be92bbb9d334774762d394bd6`
- **Purpose/Symbols/Deps/Risk:** COMODO duplicate with repeated malformed extension records and altered `oad.me` tail domain; exercises error recovery in extension chains; risk is parser continuing with stale offsets.

### `a770e012944905fd5112785f630a1cacb90c8632`
- **Purpose/Symbols/Deps/Risk:** Tiny `a`-CN cert mutation with minor authority extension corruption; compact corpus for deterministic failure behavior; risk is inconsistency in handling broken AKI.

### `a7b59d1a3b0089ed8b4e4a1eaa75c143eb5a89e4`
- **Purpose/Symbols/Deps/Risk:** HydrantID ECC short-lived server cert with AIA/CRL policy references; checks short validity + ECC + policy parsing; risk is expired/notYetValid edge handling under corruption.

### `a7bb24793fc5d5e4db72311f9daccd5c3809840a`
- **Purpose/Symbols/Deps/Risk:** `postlunch services` issuing CA duplicate with long custom extension block and SANs; enterprise-style extension compatibility test; risk is parser behavior on private OIDs and noisy extension payloads.

### `a8d9bc68d43d4b2d11586e935a605bccbd9f69ba`
- **Purpose/Symbols/Deps/Risk:** Synthetic zero cert with escaped backslash/zero-heavy SAN/policy values; designed to maximize repetitive low-entropy data; risk is slow-path scanning and invalid escape handling.

### `a8e97ec3a98a6dd0b9f3086495f8de4bf3db60b3`
- **Purpose/Symbols/Deps/Risk:** Another synthetic zero-heavy cert variant with duplicated extension region and huge zero signature body; integration for memory and bounds stress; risk is large allocation and loop behavior.

### `aab5513d1068e6477d7f674bb52639ffc08cf616`
- **Purpose/Symbols/Deps/Risk:** SourceForge giant SAN cert with many minor field corruptions; near-real large object for regression testing; risk is robustness to sparse corruption across huge SAN arrays.

### `aaba5fc534a8ef2ad5eee91a1a8d7e48bfde9b03`
- **Purpose/Symbols/Deps/Risk:** Equifax-like CA cert with tampered algorithm/extension bytes and near-duplicate issuer/subject; tests trust-anchor parsing under mutation; risk is malformed root acceptance.

### `aad444143b6d72624646b430cb6d40b1d39a5b24`
- **Purpose/Symbols/Deps/Risk:** Tiny malformed cert with altered string-type tags and near-empty extensions; used for strict DER type checks; risk is tag coercion bugs.

### `ab8dceb7ff22e96a784422b7b18239d67189eac2`
- **Purpose/Symbols/Deps/Risk:** SourceForge huge SAN variant with extra corruption in many SAN labels; stresses SAN parser resilience to random damage; risk is malformed label handling and parser drift.

### `abb39dc50fcbd53226e56df763c04dc16239ac1d`
- **Purpose/Symbols/Deps/Risk:** `cassa` family sample with duplicated validity extensions and date fragments; role is date/extension consistency fuzzing; risk is contradictory extension interpretation.

### `ac45f01a965f6491b08701dfe977fa020b3b73ea`
- **Purpose/Symbols/Deps/Risk:** Tiny `a`-CN cert with malformed AKI/SKI metadata; compact extension parser fixture; risk is improper defaulting when key identifiers malformed.

### `aca6209b2d99294d8961b620afe64cf27ec6f455`
- **Purpose/Symbols/Deps/Risk:** COMODO variant with heavy duplication and broken tag bytes inside extension sequences; integration tests extension parser resync logic; risk is class/tag confusion vulnerabilities.

### `acbdec97a62ded9d203066b697051e81dc1f3375`
- **Purpose/Symbols/Deps/Risk:** CAcert long SAN sample with mild corruption; baseline for long SAN traversal and policy parsing; risk is performance and long-string handling.

### `ad026a5da1080c55fad546ca2002d491c312bca4`
- **Purpose/Symbols/Deps/Risk:** Older Buehler Foods cert with short chain and simple RSA fields; acts as legacy-format regression seed; risk is old-style DN/date parsing regressions.

### `ad1c8e7fa8e5209e9d03b2de2260a8bff451a5c6`
- **Purpose/Symbols/Deps/Risk:** IDS/aDog massive duplicate with repeated extension payloads and corruption; intended to hit worst-case extension decode paths; risk is excessive CPU/memory and parser instability.

### `aed60e51fe0fec808b105dd674fd3db1e21bdc68`
- **Purpose/Symbols/Deps/Risk:** `postlunch services` duplicate with noisy extension payload and large SAN block; enterprise extension stress input; risk is private OID parse robustness.

### `aeed23dbbe92be0f13fc284a4e77aaf30cb04a41`
- **Purpose/Symbols/Deps/Risk:** KISA/KICA accredited CA variant (earlier validity) with long Korean policy text; coverage for locale-sensitive policy strings; risk is wide-string handling and policy parsing.

### `b0518b71bd76ba7fc5a8c9f7a4446c67b05d6004`
- **Purpose/Symbols/Deps/Risk:** ASA cert mutation with altered subject text markers (`>SA ...`); keeps tiny ECC parser path under unusual printable chars; risk is subject string validation bypass.

### `b111e55194ef8eb5250a9176a96476b9ccb737e4`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with duplicated extension OIDs and near-zero signature; tests strict duplicate extension handling in tiny objects; risk is silent duplicate overwrite.

### `b1dce3c85c32ea6f8ca05ac9bb27c3073c8f857a`
- **Purpose/Symbols/Deps/Risk:** KBG short cert baseline with custom text extension (“Signed Certificate”); regression seed for private text extensions; risk is non-standard extension parser assumptions.

### `b1ee301fbac734a2cdea938cb6c36ec19cadc533`
- **Purpose/Symbols/Deps/Risk:** `hongabar.org` cert with huge SAN and policy-style extension usage; medium-large realistic malformed leaf; risk is SAN decode and policy extension compatibility.

### `b218c7de688a46c0a70ec3245a9176df4f25287a`
- **Purpose/Symbols/Deps/Risk:** COMODO variant with malformed tag bytes and repeated extension spam; stresses parser under heavy duplication + corruption; risk is parse-state corruption.

### `b2653717c5aa32df47d8fbe0f2c88713d5871272`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with broken serial and extension IDs; tiny DER corruption test; risk is top-level state handling on malformed version/serial.

### `b2a917cbc231ab919feffdd164523a6b0baa1553`
- **Purpose/Symbols/Deps/Risk:** CAcert long SAN duplicate with mild corruption in SAN names and extension markers; used for long-path robustness checks; risk remains SAN scalability and malformed entry skipping.

### `b2bed13a6a5da6fc81ee86839fd7bcba778a653c`
- **Purpose/Symbols/Deps/Risk:** IPSCA/GoPC sample with repeated extension blocks and malformed OID/type tags; role is extension parser fuzz depth; risk is duplicate critical extension semantics.

### `b2cee9c30da5379b00653bee7e4d5f266dfdbdcc`
- **Purpose/Symbols/Deps/Risk:** ECA root duplicate with malformed URL text and repeated crossCert sections; integration stress on nested extension sequences; risk is parser exhaustion on repeated blocks.

### `b2d78cd491f549042f608d1e728b0a962eeae5c1`
- **Purpose/Symbols/Deps/Risk:** COMODO variant with tag corruptions and repetitive ext sections; tests parser recovery from class/tag errors; risk is incorrect skipping leading to mis-parse.

### `b383c0dac573f1e4067e0ec4f802687fa611f417`
- **Purpose/Symbols/Deps/Risk:** Roskazna GOST cert duplicate with rich Cyrillic DN and custom OID constraints; validates non-Western text + GOST path; risk is algorithm and encoding compatibility issues.

### `b39976acda7e1451d23c14b3f88827ff6340c8bd`
- **Purpose/Symbols/Deps/Risk:** `nsa221` tiny self-signed cert variant with slight DN/issuer corruption; compact regression for AKI/SKI + basicConstraints; risk is malformed issuer-chain metadata handling.

### `b3d4ffc3d5fb4c30a82be4fe690d34ed6746123a`
- **Purpose/Symbols/Deps/Risk:** IPSCA heavily duplicated extension cert; repeated KU/EKU/CRL data intended for parser stress; risk is worst-case repeated parse loops.

### `b3e169e24944112d2387e7726e90f9b70d4fb9db`
- **Purpose/Symbols/Deps/Risk:** CAcert variant with large SAN and inserted corrupted bytes in policy/SAN data; stresses string decode robustness; risk is malformed UTF/IA5 handling and iterator safety.

### `b42f401bb7bcd3a8e8496cb02ee2039d28911752`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with altered algorithm bytes and tiny extension set; parser smoke-test for bad AlgorithmIdentifier; risk is algorithm fallback errors.

### `b4f64c1f074d158f7990a5ef74b9f0966cb5a7bb`
- **Purpose/Symbols/Deps/Risk:** ADG Russian cert mutation with small extension/tag corruptions; keeps Cyrillic/policy path under fuzz; risk is extension decoding after corrupted tags.

### `b533e41117c5471ee251e34c83b4e7fbff758308`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with odd date and duplicated extension IDs; compact boundary test; risk is inconsistent date parser outcomes.

### `b64e9b0ea22ae1ec44527422a6ca209998496e3c`
- **Purpose/Symbols/Deps/Risk:** `hongabar.org` variant with malformed OIDs and policy fields plus large SAN area; stresses mixed corruption in realistic leaf layout; risk is desync in extension stream.

### `b769cad670c0e487c90b1d930ab8d5783f725145`
- **Purpose/Symbols/Deps/Risk:** IPSCA mutation with repeated extension clusters and subtle byte flips; integration checks parser stability under high duplication; risk is extension parser performance and correctness drift.

### `b78d281465fda6072f2da3ceb92583bb11076b99`
- **Purpose/Symbols/Deps/Risk:** Truncated `cassa` mutation with repeated partial extension chunks; targets parser handling of duplicate/incomplete validity blocks; risk is partial object acceptance.

### `b7f3be064e08e2e87a27eb82780a13282617b9e1`
- **Purpose/Symbols/Deps/Risk:** `scuad01` enterprise CA cert with multi-URI CRL/AIA (HTTP/file) and Microsoft-style extensions; covers AD CS profile parsing; risk is Windows-specific extension handling mismatches.

### `b7f3cdbd637cb12753f7e5fcb32c6183652b3bef`
- **Purpose/Symbols/Deps/Risk:** NGN huge SAN cert duplicate with many domain entries; performance-focused SAN stress object; risk is SAN parser throughput/memory limits.

### `b8a7b411110e77061e31ebc724762d324a4e8690`
- **Purpose/Symbols/Deps/Risk:** Short host cert (`mbox.ladurner.it`) with small SAN and malformed OID bytes; good mid-size malformed leaf; risk is private extension parsing and host SAN checks.

### `b8ac8bf052ff3767a1681b00d7d60da77d578588`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with broken algorithm and short extension chain; validates hard failures on malformed AlgorithmIdentifier; risk is incorrect parsing continuation.

### `b8f152730e56e0dd5a515c9ad4b1fd19ec3f662a`
- **Purpose/Symbols/Deps/Risk:** Synthetic mostly-zero cert with duplicated extension forests and gigantic zero signature; maximum low-entropy stress case; risk is parser time/memory abuse.

### `b918bcd293a8afa0ab9933ea751e3413e8020cc8`
- **Purpose/Symbols/Deps/Risk:** Tiny `a`-CN cert with malformed SAN-looking numeric domain and slight validity mutations; compact name parser edge test; risk is invalid domain token handling.

### `b92eed0a6fe8f09fa72e1c40b246d43195e21393`
- **Purpose/Symbols/Deps/Risk:** IPSCA duplication-heavy cert with repeated CRL/OCSP chunks; extension stress at scale; risk is repeated decode loops and inconsistent extension state.

### `b9872e073d8279224ec8ad98640000f292cd57d3`
- **Purpose/Symbols/Deps/Risk:** Minimal malformed cert with minor time/extension corruption; used to test small-certificate failfast behavior; risk is acceptance of malformed UTCTime and empty extensions.

### `b9d95d7d60831f9f681d404af41b6faac8ccb6c6`
- **Purpose/Symbols/Deps/Risk:** Tiny malformed cert with mostly empty key bytes and invalid times; stresses parser behavior on degenerate key material; risk is weak-key structural acceptance.

### `ba57bb7784e63f86f38c4b0530a4bbd7bf998fae`
- **Purpose/Symbols/Deps/Risk:** ECA root duplicate with malformed URL text and repeated extension blocks; integration for robust handling of large repeated sequences; risk is parser overwork and malformed URI handling.

### `bad8fe8b4be04399cd60e26f0149aa320062fd0c`
- **Purpose/Symbols/Deps/Risk:** ZeroShell example cert with minor subject/email corruption and huge SAN-like extension payload; stresses large SAN decoding with corrupted metadata; risk is SAN overrun and malformed entry skipping.

### `bb14de409834c04c827422622452b8e28053d8cc`
- **Purpose/Symbols/Deps/Risk:** Very short malformed cert with wide-char-like DN content and near-empty structure; targets parser’s minimal object and encoding assumptions; risk is wide-char parsing on invalid tags.

### `bb1d82bc717ac75bde628414cd29a67d4cbb9241`
- **Purpose/Symbols/Deps/Risk:** WISeKey large sample variant with massive policy text and constraints; repeated high-size extension stress; risk is long string decode performance and memory use.

### `bb28131a4092a84fd31e1c163e182316ac0342a4`
- **Purpose/Symbols/Deps/Risk:** COMODO duplicate with extremely repeated malformed extension sequence chain; intended for parser stress under pathological duplication; risk is runtime explosion and state desync.

### `bc2d9f2f9472880afcb6de6860bcd2e36381c672`
- **Purpose/Symbols/Deps/Risk:** Roskazna GOST duplicate (cleaner) with Cyrillic rich DN and constraints; coverage for GOST/cyrillic path; risk is consistent handling of non-ASCII + custom OIDs.

### `bd0de57f12f300209fc3d63057adc7c87b63b9b5`
- **Purpose/Symbols/Deps/Risk:** `hongabar.org` variant with broken validity start and large SAN extension; medium-size malformed realistic cert; risk is date parser tolerance and SAN handling.

### `bde9293e15df401c09a2895210e527715fcadd94`
- **Purpose/Symbols/Deps/Risk:** Enterprise `SBL-PKI-CA`/`SignGATESSTrust` cert with AD CS-style LDAP CRL/AIA and app policies; broad enterprise extension coverage; risk is private OID parser paths and LDAP DN decoding.

### `be181b9d9d9f37065ae3730beb23d79ade87bb52`
- **Purpose/Symbols/Deps/Risk:** Tiny malformed cert with broken algorithm bytes and empty-ish extension content; strict DER reject-path seed; risk is parser crash on malformed minimal sequence.

### `bf267bee488401231319b7d5bfd11cf91ac18fa3`
- **Purpose/Symbols/Deps/Risk:** Migros chain sample with huge EKU spray and LDAP CRL DP; extension-heavy legacy profile test; risk is OID parser bounds and EKU list handling.

### `c095bc8f20ef651adc01e2b381e760338af4448d`
- **Purpose/Symbols/Deps/Risk:** StartCom intermediate/server cert with strong policy/CPS/CRL/AIA structure and slight corruption; useful semi-real-world complexity baseline; risk is policy qualifier and CPS URI parsing edge cases.

### `c098f7a831401ef4eec55f2e23ec14dab6e3b165`
- **Purpose/Symbols/Deps/Risk:** HARICA root/intermediate sample with long legal policy text and malformed location strings; coverage for long policy text and localization; risk is large qualifier parsing and URL/text validation consistency.

If you want, I can do a second pass that groups these files into mutation families (e.g., `cassa`, `COMODO`, `IPSCA`, `WISeKey`, `SourceForge`, `synthetic-zero`) and map likely parser subsystems each family targets.

