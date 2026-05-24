# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/fa5daac47f0ec59465493ef2d629b8a50a9d0ef8

Source group: `group-026580-70187dce51fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `b47eb6efb06daa15bacdaf7601edcece667cabc8`
Purpose: oversized TLS-like `0x16 0x03` seed with decimal overflows (`184467...`) and repeated extension blocks. Symbols/config: fake OIDs and huge numeric fields. Integration: PSK ClientHello parser path. Risks/study: integer-length/loop bounds.

### `b491d4a75a7c20e16bf7a9f41ed2c9881d2e78ef`
Purpose: malformed ClientHello using mixed UTF-8 (`RSA-PS対`) and duplicated fragments. Symbols: odd cipher/extension bytes. Integration: handshake decode + name handling. Risks: encoding assumptions and offset drift.

### `b4c3c0605b3efe8f082e154d730f590df6bd05a8`
Purpose: tiny TLS1.2 record-fragment stress case (`0x16 0x03 0x03`). Symbols: repeated short length tuples. Integration: record layer framing. Risks: short-read handling and state desync.

### `b4ea0653fee00e91e434d8b327f4d3eae2ec1e0f`
Purpose: near-valid ClientHello with mutated SNI (`oocalsoht`) and signature/algo lists. Symbols: extension-heavy block. Integration: extensions parser. Risks: list length mismatch and invalid host bytes.

### `b57f0da3495d6564b12cecd8d2021a3091df8029`
Purpose: PSK/ECDHE-PSK themed hello with weak/invalid hash label (`RIPEMD112`). Symbols: cipher text mentions ECDHE-PSK. Integration: ciphersuite negotiation. Risks: unsupported-hash branches.

### `b600d57ec7a4f9a1c19ae6931bfb7ed67229af96`
Purpose: multi-record seed: ClientHello + appdata-like payloads + repeats. Symbols: `test` label and duplicated ciphertext-looking blocks. Integration: full handshake state machine. Risks: state transitions after partial success.

### `b64cf243fadc62e4d6348e4d14c0d60c27570e05`
Purpose: ClientHello with corrupted extension grammar (`+`, malformed versions). Symbols: `oocalsoht`. Integration: extension decoding pipeline. Risks: parser recovery and bounds checks.

### `b68f5e642b8e08b139250bb75961043efbdf3b65`
Purpose: classic mutated hello with typo host (`fofalhfst`) and truncated algorithm list. Symbols: broken ext terminator. Integration: SNI + signature alg parsing. Risks: unterminated vector handling.

### `b6cda6b0bdc4f8ab6061736eec9c6fad26bf93a5`
Purpose: short TLS1.0 hello variant with unusual compression/cipher entries. Symbols: `Xest` SNI-like text. Integration: legacy ClientHello parser. Risks: legacy-path assumptions.

### `b749f6a565612dbf4cc7d6aa667612b11e5dc10f`
Purpose: ClientHello with banner-like mutation (`AEAD` in version region). Symbols: malformed extension body and random trailer. Integration: version/cipher parsing. Risks: version confusion.

### `b75c88717b8d0cdfa13cc5db962ef8a33dd9fd1f`
Purpose: very long repeated handshake body, likely duplication-loop stress. Symbols: repeated keyshare-like byte runs. Integration: transcript accumulation logic. Risks: O(n²) copies, memory growth.

### `b77682ddc5ad03f2ab059d97736b5d70fb6fb61d`
Purpose: multi-record chain with repeated Finished-like chunks and multiple alerts. Symbols: many `0x16 0x03 0x03` frames. Integration: post-handshake record processing. Risks: reentrancy/state exhaustion.

### `b790b982ac97dca837d9b56ae27902027942b9a9`
Purpose: high-count repeated tiny records (`...0x0a 0x10...`) after hello. Symbols: long repetition loop. Integration: record loop. Risks: CPU spin, loop termination bugs.

### `b7f2203068a9d7609555125f279e45717a82c3c3`
Purpose: mutated hello with odd SNI (`LAC-LULLt`) plus short follow-up records. Symbols: `test` appdata marker. Integration: SNI parse then data path. Risks: mixed valid/invalid sequencing.

### `b8853fe2ee5d45b76cadcaac629b21aa62547324`
Purpose: DER/OID-looking ASCII seed embedding `DSAPrivateKey` text repeatedly. Symbols: OID-like `1.3.14...2.29`. Integration: shared ASN.1-ish parsing reachable via malformed handshake (inferred). Risks: huge object lengths.

### `b8cf264dc7f4c79949ffa93553884bc2d613aae8`
Purpose: hello with policy-like string `PFSPPERFORM`; altered sig-alg bytes. Symbols: one-byte field corruption near extensions. Integration: ext decode. Risks: misaligned reads.

### `b90f64a023fe2a7f78aba85833b8e4ddd786de8f`
Purpose: minimal nonstandard record starting with high-bit bytes. Symbols: tiny payload `SUI`. Integration: top-level input dispatcher. Risks: early parser assumptions on first byte/type.

### `ba30fd4836b55dce501e93f588909631788a9e88`
Purpose: very large ciphersuite-vector mutation with repeated TLS1.3 IDs and injected text (`HEAD`). Symbols: massive duplicated lists. Integration: ciphersuite selection path. Risks: list iteration bounds and dedup logic.

### `bade68bdf12a9c24035fa1f8126e39b0aba4bbc9`
Purpose: oversized extension-bomb seed with many repeated fixed-length entries and long `m...` tail. Symbols: recurring `: 00 00` vectors. Integration: extension parsing loops. Risks: memory/time amplification.

### `bbc13f4d7cf8964bcde2cacd50d62ce415a02689`
Purpose: ASCII-pattern stress (`z/o/g/w`) in cert-like template with TLS wrapper. Symbols: malformed OID strings and filler runs. Integration: generic structured-field parser. Risks: tokenization edge cases.

### `bc750f0da3d2d1e4bf7bb22026d251d89c3082c0`
Purpose: template seed with long `Q`/`4` fillers and pseudo-hash segments. Symbols: fixed ASN.1-like scaffold. Integration: structured-field length parser. Risks: mistaken trust in delimiters.

### `bca5044353128cdbd4186a39acc1db1c8eb66943`
Purpose: hello + repeated small records with `26391542251Vi` motif. Symbols: many repeated TLS record headers. Integration: post-hello stream handling. Risks: state churn and repeated-parse leaks.

### `bcb4a4d9647bc5918b58125cbadea565c3ac2428`
Purpose: pattern-heavy `o/X/-` payload over cert-like skeleton. Symbols: bogus OID text and long runs. Integration: field scanner resilience. Risks: pathological scan time.

### `bcb95e984543a655c0935565c9a02ade65fffbe6`
Purpose: hello mutated around policy string `lQERFORMANC`; slightly invalid ext map. Symbols: altered algo vector. Integration: extension parser. Risks: invalid enum handling.

### `bcc67966dd8cef03f92ddbf35dd45825f071bf34`
Purpose: hostname `furz.bori` + malformed tail mixing `test` and binary. Symbols: partial extension length corruption. Integration: SNI and trailing ext decode. Risks: read-past-end.

### `bcf33efee8763c19abf78f0177f6dbf1d0eaa0c2`
Purpose: hello plus huge high-entropy blob in application-data region. Symbols: duplicated handshake prefixes inside payload. Integration: record demux under nested-like bytes. Risks: recursive misclassification.

### `bd2becf29b675eda1a5868e88d51949d10989145`
Purpose: hello with nearly all-zero large follow-up fragment. Symbols: oversized zero block after `0x16 0x03 0x03 0x01 0x0c`. Integration: alloc/copy path. Risks: large zero-copy boundary cases.

### `bd6b2669e16a11fe9121c81af5258e72fdaf76ce`
Purpose: certificate-text mutation around `DSAPrivateKey` tokens with broken overlaps. Symbols: repeated key-name substrings. Integration: textual token + length parser. Risks: parser confusion on repeated markers.

### `bd91431820eb106b9fd22112c8c60037fefe9e62`
Purpose: max-int numeric field plus long patterned payload (`NORM...`). Symbols: `73709551615` and repeated IDs. Integration: integer parse + nested length interpretation. Risks: overflow and wraparound.

### `bdb1ec43d0c10f186a8213446d27d2af649b4b0c`
Purpose: duplicated handshake blocks with slight drift and trailing `B` padding. Symbols: twin `test` sections. Integration: replay/duplicate message handling. Risks: transcript mismatch logic.

### `be8484bea0ea02cf7bcdf722471e59d48473b2dd`
Purpose: binary-noise start then midstream valid-looking TLS1.2 records. Symbols: abrupt mode shift. Integration: robust resync from garbage to framed records. Risks: false-positive framing.

### `beaa93ff3adca6cf81bf31b12c4ba3ce6f49d157`
Purpose: hello with weak label mutation (`lKX-lhgKX-`) and odd extension formatting. Symbols: truncated vectors. Integration: extension len validation. Risks: underflowed lengths.

### `beb1bf90f5102fce21903c4a6d6ba917c50a7f1c`
Purpose: compact record containing repeated malformed length pairs. Symbols: repetitive `0x01 0x06` pattern. Integration: short-record decode. Risks: infinite loop on repeated minimal units.

### `beb2c06ef381e687852e97007a9a97be86c5d73d`
Purpose: OID-heavy cert-like template with long zero paddings. Symbols: `1.2.840.10045.2.1` text insertion. Integration: object-ID and blob length handling. Risks: mixed numeric/text parse ambiguity.

### `bef705ac44e0e52c35ba56c3ece11123846f129d`
Purpose: tiny mixed-protocol fragment (`0x16 0x03 0x04`) with short control tuples. Symbols: multiple mini headers. Integration: protocol-version gate. Risks: unsupported-version paths.

### `bf8db5a11864b0a7561e8ce5dfa29cbdc772e271`
Purpose: hello with altered random/session bytes and malformed signature-alg list. Symbols: host `localjosv`. Integration: ClientHello field checks. Risks: partial-list parsing.

### `c03484195b8e187245fc12487e18503bd9987f0b`
Purpose: hello plus oversized ASCII `a` tail record. Symbols: SNI `MAC-MUMM`. Integration: transition from structured hello to bulk data. Risks: large-fragment handling.

### `c081b974e153d0105a7cda6ca7719bad09a13a5f`
Purpose: cipher-list mutation with duplicated GREASE-like entries and malformed ext. Symbols: odd `@P` patterns. Integration: ciphersuite decode. Risks: unsupported/duplicate cipher behavior.

### `c10589641339687775fe3000207fcae8ff608337`
Purpose: duplicated cert-like template concatenated twice. Symbols: repeated long pseudo-hash strings and OIDs. Integration: parser restart behavior after first object. Risks: concatenation boundary bugs.

### `c1848d0b822cccb2d1b5febaa7cb1a876463d454`
Purpose: repeated tiny TLS1.0 headers with minimal payload. Symbols: many `0x16 0x03 0x01 0x00 0x01`. Integration: record loop + EOF handling. Risks: tiny-record storms.

### `c20885c932ab26eff0a48d177b4cf6882dd1f185`
Purpose: nested-like hello prefix embedded in another hello. Symbols: duplicated ClientHello starts. Integration: resync on embedded handshake markers. Risks: accidental recursion-like parse.

### `c21d08824e64122ce58d3ab45dd7e5ea589e8ece`
Purpose: mostly valid hello with truncated signature-alg tail. Symbols: abrupt cut after algo bytes. Integration: extension vector end checks. Risks: off-by-one on list reads.

### `c24065d57cb7bab28ae40875718c908b5b2a9cc4`
Purpose: dual SNI extension corruption (two host blocks, one invalid). Symbols: `localho1t` and empty second host block. Integration: SNI list parser. Risks: duplicate-entry handling.

### `c251b9f90a771b2a53270633600bb6b7a3cd8134`
Purpose: hello with byte-level corruption in handshake/random and ext types. Symbols: mixed `0x03 0x25` etc. Integration: strict field-size enforcement. Risks: parser state pollution.

### `c28050b4da1fa2655f58deec2462364fd41341fa`
Purpose: tiny TLS1.3-looking frame with malformed option tuple. Symbols: short header plus `;` extension code. Integration: parser dispatch. Risks: invalid type fallback paths.

### `c295a79951241edbee6b76936fb51f3d614fbff9`
Purpose: hello with duplicated SNI blocks and huge `$` filler tail. Symbols: `locTTTTTT` + `l$$$$...`. Integration: SNI and trailing extension scanner. Risks: scan-time blowup.

### `c34607b2e9001319a0e810e1d677d875fd7023b2`
Purpose: same extension-bomb family as `bade...` with massive repeated vectors. Symbols: repeated `: 00 00` entries. Integration: long extension-loop path. Risks: heap growth/timeout.

### `c35521f5ca0f64b155208f9988428efb4fb87930`
Purpose: hello with corrupted ciphersuite/extension region and `oPSK-PSK`. Symbols: invalid bytes in sig-alg list. Integration: PSK ciphersuite branch. Risks: branch assumption violations.

### `c37c6d7df23ae170eb101f98116fe9fecc6e98cb`
Purpose: typo-SNI hello (`lofalhfst`) with shortened algorithm vector. Symbols: altered extension lengths. Integration: SNI + sig-alg decode. Risks: truncation handling.

### `c3c09808edee1a6d316b1802bfc235a3139b24e5`
Purpose: cert-like template with punctuation-heavy numeric preamble (`Q/B/@`). Symbols: oversized dot/filler tail. Integration: numeric token parser. Risks: delimiter confusion.

### `c3cf3ef820566bc9eca5a06d4944cbb525cd34b5`
Purpose: duplicated legacy hello sections with repeated `test` markers. Symbols: two near-identical extension sets. Integration: repeated-clienthello handling. Risks: parser reset correctness.

### `c3d6b97487667e0818964915a766713a0a54051b`
Purpose: hello with malformed extension type ordering and shortened host block length. Symbols: shifted bytes near `0x04 0x17`. Integration: extension table walk. Risks: incorrect pointer advance.

### `c47196268023fd7079bf327a787d25e1fa40c1c8`
Purpose: ECDHE/RIPEMD-themed hello with invalid hash label `RIPEM777D`. Symbols: ciphersuite name mutation. Integration: algo capability checks. Risks: unsupported hash path bugs.

### `c4ec2c7ae889de79ee085b891bf75aceeff3fa8e`
Purpose: integer-overflow styled seed with `73709551615` and repeated `NORM` tags. Symbols: long numeric/text hybrids. Integration: integer + object length parsing. Risks: wraparound.

### `c4ed11bd63fe3fb72daa4c03577d890e3a948524`
Purpose: cert-template mutation with very long `J` runs and pseudo-key IDs. Symbols: many embedded hash-like tokens. Integration: structured blob parser. Risks: token overlap/length trust.

### `c505a7742f38c084bb8940f4b8589ebb1197438a`
Purpose: long repeated ASCII blocks with OID tail `2.5.29.35`. Symbols: `L` run and numeric fields. Integration: extension/OID string parsing (inferred). Risks: giant repeated fields.

### `c5c4f478f61e6d3f6fee433409b7620b725c4ff6`
Purpose: hello mutating `LEGACY` indicator and odd extension types. Symbols: `LYGACYost` SNI mutation. Integration: legacy compatibility branch. Risks: legacy-mode toggles.

### `c5c60306f2b6255b46b66bc418f294eb2a8c7cdb`
Purpose: hello with hash-label mutation `LUGAASHA224` and malformed trailing records. Symbols: altered extension lengths. Integration: sig/hash alg negotiation. Risks: bad enum + short frame.

### `c5f034cc70c1198d3ff9bf8a5a3f66fe949f605b`
Purpose: hello followed by many repeated tiny records (`...1Vi`). Symbols: recurring short TLS record motif. Integration: repeated post-hello record processing. Risks: resource exhaustion.

### `c6087103d6d1e0be3dc5f6ea8cdd6670f536ed7d`
Purpose: very short mixed-version stream (`0x03 0x0A/0x03 0x09`). Symbols: slash-filled bytes. Integration: version parsing and record sanity checks. Risks: invalid-version handling.

### `c64739ebba11df464353dd454b19165062a018f1`
Purpose: hello with malformed SNI length and partial binary trailer. Symbols: `localhos` truncated. Integration: SNI parse + keyshare ext. Risks: short vector reads.

### `c6eb055124bec2084504a8733c526ce8ae3c2684`
Purpose: policy-label mutation (`PFSRERFORM`) plus appended data record. Symbols: injected `65536` in payload. Integration: extension parser then appdata path. Risks: integer edge around 2^16.

### `c73fd320cffbac45c3944390c747825fb9932ea4`
Purpose: cert-template with extreme fillers (`F`, `C`, `2`) and repeated blocks. Symbols: malformed lengths and pseudo-certs. Integration: large-field parse behavior. Risks: allocation pressure.

### `c78ed9e539290b16a482c41744a90f960dbb62c1`
Purpose: hello with duplicated extension blocks and random trailer record start. Symbols: `kkkalhkst` SNI typo. Integration: extension replay handling. Risks: duplicate extension semantics.

### `c7f5591871ab0614452870949e6eccf62b8b1c06`
Purpose: hello with malformed ext-type bytes and short `testA` tail. Symbols: host `localhbbt`. Integration: extension parser robustness. Risks: wrong type-length coupling.

### `c7fff1b5638fa1e2926c0e8851636ad561e929b7`
Purpose: hello with severe truncation/midstream control injection (`IT`, `-e`). Symbols: corrupted record boundaries. Integration: error recovery path. Risks: parser desynchronization.

### `c81263fb0871569ac73bb1bc6ce36da4369e6050`
Purpose: hello with small field offsets and altered alg vectors. Symbols: `loYalho1t` SNI mutation. Integration: extension list scanning. Risks: partial vector parse.

### `c89a3810e693eca7565ca94b04b2703eb8b01629`
Purpose: hash/cipher label mutation (`MAC-RSA-`) on standard hello skeleton. Symbols: slight algo byte flips. Integration: ciphersuite + hash negotiation checks. Risks: invalid combo paths.

### `c8cafbb8cbfcdd7f96a2f47317570d4faf3f4fe9`
Purpose: minimal/truncated double-header artifact. Symbols: `0x16 0x03 0x01` repeated with abrupt end. Integration: early framing checks. Risks: short-buffer handling.

### `c920ed2cd456f5ddd477957d87e58457ed2adddc`
Purpose: hello with corrupted extension type (`0x58`) and long `l` run near finish. Symbols: abnormal ext ID. Integration: unknown extension handling. Risks: parser fallback correctness.

### `c937d7055661c373cdd757eae96cc942674b7ba9`
Purpose: massive repetition of short TLS1.2 record units. Symbols: endless `0x16 0x03 0x03 0x00 0x0a` blocks. Integration: record receive loop. Risks: loop/CPU exhaustion.

### `c949ca05ad28214011486b2c0c1d926946d742a4`
Purpose: cert-template with max-like decimal and duplicated vector chunks. Symbols: `8446744073709551615`, `NN`. Integration: numeric field parser. Risks: overflow and delimiter errors.

### `c9b1498c31e19393d7dfa775f741ed5ba17a84b0`
Purpose: compact TLS-like stub with ASN.1-looking trailer. Symbols: short cert-like blob `0x30 0e 31`. Integration: minimal object decode path. Risks: underfilled structures.

### `c9caa0b29fa8ad714b42d105dd1ef84e425b278b`
Purpose: hello with duplicated/embedded second extension sequence and abrupt cutoff. Symbols: `PFZWlhost` typo. Integration: nested extension handling. Risks: overlap parsing bugs.

### `ca3a0ce05de718763786274ee71e61ce87723d89`
Purpose: extremely large binary-noise corpus with many fake TLS headers. Symbols: repeated `XTXXX`, huge high-byte regions. Integration: robustness against arbitrary-stream garbage. Risks: worst-case scanning and memory stress.

### `ca51fb50d2dc381417619ab6bb738ed86bffd03c`
Purpose: long cipher-matrix mutation with repeated suites and random binary tail. Symbols: many `0xC0/0xCC`-like patterns. Integration: ciphersuite vector decode. Risks: large-list handling.

### `cade79dad6f13d5e909e3f8b41eee8dae3024c85`
Purpose: hello with malformed random/extensions and synthetic label `lSUIUUB7U`. Symbols: corrupted post-extension bytes. Integration: late ClientHello parse. Risks: state corruption.

### `cb162aff8aa38aed0ed33a43472671f19614619d`
Purpose: tiny TLS1.3-ish frame with malformed short option. Symbols: minimal lengths, abrupt end. Integration: top-level parser guards. Risks: tiny packet edge handling.

### `cb3e5193e9363e59136e1b8f5dac082656463f9c`
Purpose: hello with altered version/random and appended short record `0x7f...`. Symbols: `localhost` + malformed tail. Integration: hello-to-record transition. Risks: boundary condition errors.

### `cb534728159f575fe4fe5da871a6d1177b2990ab`
Purpose: duplicate full hello concatenation with partial overlap. Symbols: second hello starts mid-extension. Integration: stream parser resync logic. Risks: overlapping frame decode.

### `cb9aa67d82611378702cf43f37d72d81cb92313f`
Purpose: mostly valid hello + short encrypted fragment. Symbols: SNI typo `VVcalhost`, `test` marker. Integration: normal path with slight mutations. Risks: latent assumptions on SNI chars.

### `cbf135a1fc2a146407dffa62f034fcb88e12d747`
Purpose: hello followed by many repeated tiny records and then second full hello duplication. Symbols: repeated `0x00 0x0a 0x10` blocks. Integration: long stream handling. Risks: record storm behavior.

### `ccddd6dfa2abe0303265b096c18d2b94bc0b0884`
Purpose: hello with malformed compression/hash and SNI `liiilioso`. Symbols: broken ext IDs and lengths. Integration: extension parser. Risks: parser branching on invalid type.

### `cd36a85ac8dcb8adf3739c64ddf03aa9c5d2542e`
Purpose: hello concatenated with second partial hello; label `lBBITEB19`. Symbols: midstream restart. Integration: parser restart behavior. Risks: stale state after error.

### `cd6ca8614c5ceba16416d85b9e10733c3c6199d6`
Purpose: large zero-heavy structured seed with repeated numeric fields. Symbols: many `0000` and huge vectors. Integration: vector length parsing. Risks: degenerate all-zero paths.

### `cdad0fba9a904659c08b6079aa042f439adcb782`
Purpose: cert-template with repeated `Y/U/X` patterns and fake OID pieces. Symbols: long twin substructures. Integration: repeated-object parse path. Risks: quadratic scans.

### `cde71547aca4e365f35a61741b097dee32853373`
Purpose: tiny TLS1.3-like malformed control packet. Symbols: short `0x05 0x01` tail. Integration: record header validation. Risks: short control packet bug.

### `cde916cd93c7fa8b1cb72363806e688e60c4ede7`
Purpose: hello with duplicated SNI-like extension and very long high-byte tail. Symbols: `locTTT...` and repeated block. Integration: ext parsing under payload inflation. Risks: memory pressure.

### `ce304479ee923fc4ddaf9fdad13835fde8566979`
Purpose: miniature TLS1.2 record with suspicious `0x06 0xFD` lengths. Symbols: short fragmented sequence. Integration: fragment reassembly checks. Risks: invalid-length acceptance.

### `ce4b1c96e34bdba6609710bd3742e90499467031`
Purpose: huge ciphersuite-vector permutation with repeated TLS1.3 IDs and inserted text. Symbols: many duplicate suite runs. Integration: suite list parser + dedup logic. Risks: large vector complexity.

### `ce52c3645292a08415f05a5706d3aeb650280487`
Purpose: pattern-stress variant (`o/s/G/X`) over cert-like frame. Symbols: repeated motif families. Integration: token scanners in malformed structured data. Risks: pattern-driven hotspot loops.

### `ce7d1ad1a0999b843f90a652e5be18c6314f9744`
Purpose: binary table-like seed with many `V` entries and sparse control bytes. Symbols: repeated fixed-width slots. Integration: robustness to non-TLS binary inputs. Risks: accidental table walk on garbage.

### `cecc33de9b8b45a6ffc05a75a8b745f5aa8b5892`
Purpose: hello with SNI typo (`sosalhost`) and modified ext order. Symbols: one malformed algo byte. Integration: extension ordering handling. Risks: order-dependent parsing bugs.

### `cee1af1456490706a76560bca0ffe4a1dbcc6168`
Purpose: near-valid hello + appdata/final records, one field offset mutation. Symbols: mixed normal and mutated record chain. Integration: full handshake stream path. Risks: late-stage state inconsistencies.

### `cee95e6bf9010f6236eb1ce140926c33ce6e8219`
Purpose: long chain with repeated short records (`1Vi`) after handshake-style payloads. Symbols: many small TLS1.2 records. Integration: record loop resilience. Risks: cumulative state leakage.

### `cef5da28caff04388167fe880f01ac39149e9dff`
Purpose: hello with malformed host and corrupted extension bytes. Symbols: `lociohoso` and altered algorithm flags. Integration: SNI/ext decode. Risks: invalid character and length interactions.

### `cefd6014d462e763258639ad3b92a58e22b017e2`
Purpose: long filler/OID template similar to `c505...` but truncated. Symbols: `2.5.29.35` tail. Integration: structured field parser. Risks: truncated long-object handling.

### `cf3241dba28939401a924c9ce709b25e5f9e5497`
Purpose: hello plus many short repeated records ending with malformed length (`65539`). Symbols: repetition motif. Integration: stream record parser. Risks: length > 16-bit boundary behavior.

### `cf793e33ccef630a55b8175af8f12c4fa8ab34e7`
Purpose: hello with weird text label (`Ed33353 s`) and duplicated extension fragment. Symbols: partial replay inside seed. Integration: ext parser replay handling. Risks: duplicate parse state.

### `cf83c75cfe651c5cb437e636f70b56feed80cf37`
Purpose: hello with malformed supported_versions/psk extensions and `llllll` run. Symbols: corrupted `+` extension values. Integration: TLS1.3 extension checks. Risks: version negotiation edge cases.

### `cfa545c4812e7de63789354d85084509a457b638`
Purpose: hello with injected literal `MD2` near extension type area. Symbols: parser sees text where type bytes expected. Integration: extension dispatch table. Risks: invalid-type error paths.

### `cfef55ef9e411f088ed38709beedd4f7cf31ef61`
Purpose: repetitive short-record flood with alternating payload marker blocks. Symbols: repeated `0x00 0x0a` + occasional `0x40`. Integration: record processing loop. Risks: CPU-heavy repeated parse.

### `d076bc8993d531f4d03005a1b460b564b61d210d`
Purpose: cert-like template with repeated long pseudo-hash strings. Symbols: duplicated hash/OID fragments. Integration: large textual blob parse. Risks: copy-heavy operations.

### `d1d6e2f5e0c343deb8db55c7aa05a6d25b4586fb`
Purpose: hello containing duplicated SHA-labeled host strings (`loSHA443/442`). Symbols: back-to-back ext blocks. Integration: duplicate extension handling. Risks: conflicting values behavior.

### `d1f7c377c5b4963acf29d2cb6e7fe28629f8ef2d`
Purpose: hello with GREASE-like and malformed version/cipher pairs. Symbols: repeated `@`/`?j` patterns. Integration: ciphersuite/version validation. Risks: unsupported version cross-over.

### `d2460eb2e7b39e14025d11143834049fbbdcd837`
Purpose: duplicated pattern-template with inserted second handshake skeleton. Symbols: repeated `o/G/X/W` motifs. Integration: multi-object stream parsing. Risks: desync after malformed first object.

### `d272385f2a0f7a7ce4686c8539a55902fff926e5`
Purpose: hello with SNI case perturbation (`lOcalhOsO`) and `LEG` injection in algo list. Symbols: malformed extension bytes. Integration: SNI normalization path. Risks: case/ASCII assumptions.

### `d282156f2450d16c28356161257a32ae1f1491dc`
Purpose: hello truncated into random trailer with long `e` run. Symbols: missing normal closure records. Integration: abrupt EOF error path. Risks: cleanup on partial parse.

### `d28c00c739c99c9a8c9c47c664244393f26a9fbc`
Purpose: extension-bomb variant with duplicated huge repeated vectors and embedded restart. Symbols: recurring `test`, `: 00 00`, long `m` tail. Integration: long ext-loop behavior. Risks: memory/time exhaustion.

### `d2b8cebe7379abc2f5452b54b0834623ceea503e`
Purpose: hello with SNI replaced by long digit run and abrupt binary end. Symbols: `p666...` host-like field. Integration: SNI bounds + termination checks. Risks: long untrusted names.

### `d3100b690d835e66eb1ccedaa694f3d1a4686867`
Purpose: ultra-short nonconforming blob. Symbols: isolated control bytes only. Integration: top-level reject path. Risks: assumptions that minimum TLS header exists.

### `d328c8dad6010b3e5cabc072976e1927f6271320`
Purpose: hello with malformed extension encoding and zero-padded numeric blocks. Symbols: broken `+`/supported_versions fields. Integration: TLS1.3 ext parse. Risks: zero-length vector confusion.

### `d3358182630aaf8cc748edb28865f6704690ed62`
Purpose: binary-noise seed bridging random bytes to one TLS record marker. Symbols: `!!!!!!` in payload. Integration: resync and payload handling. Risks: false framing in noise.

### `d3699390917ebbe403cd83bf8d5b40af986a832b`
Purpose: extreme multi-duplicate overflow seed (`184467...`, repeated blocks). Symbols: chained repeated cert-like objects. Integration: parser loop over concatenated malformed objects. Risks: overflow + long-loop amplification.

### `d43426f0a3e0ce8533df24e8052cc0a2bee731b5`
Purpose: hello with heavily corrupted extension map and malformed bitfields. Symbols: host `locafwost`. Integration: extension/keyshare decode. Risks: bitflag parsing errors.

### `d445197cbfdcbdedc994378dd1756a1c9db889d9`
Purpose: repeated tiny TLS1.0 headers similar to `c184...` with slight suffix mutation. Symbols: many short frames. Integration: tiny-record processing. Risks: throughput/loop corner cases.

### `d472a2c39a0cd5b5a095662daea694772960015b`
Purpose: tiny malformed TLS1.3 control record with unusual tail bytes. Symbols: short option tuples. Integration: header/value validation. Risks: invalid option-length behavior.

### `d47e8aefd62918feef42b476ef725612190e66d7`
Purpose: giant garbage payload prefixed by short TLS1.2 fragments. Symbols: long repeated high-byte runs. Integration: handling of huge appdata-like blobs. Risks: memory pressure and slow scanning.

### `d4cc1bf54470ebfd03e560de56b41f117cceeac0`
Purpose: cert-like long `J`/hash token template (variant of `c4ed...`). Symbols: pseudo-key IDs + huge fillers. Integration: structured parse under large text blobs. Risks: length trust issues.

### `d4d6db1d6827a6455ad485f8339c41381de0abe2`
Purpose: hello with `lSUITEB99` mutation and massive binary trailer. Symbols: abrupt switch to high-entropy data. Integration: late-extension parse then record payload path. Risks: transition robustness.

### `d4e08416fd5b5e6ae29d40855a214af09d50b176`
Purpose: comparatively valid TLS1.3-like handshake chain with keyshare/signature/finished records. Symbols: realistic ext set (`supported_groups`, keyshare). Integration: deeper handshake paths. Risks: semantic consistency checks.

### `d5227aad558e5e672a43cf989d4b76ef650f2452`
Purpose: numeric-overflow template plus duplicated vector fields and repeated `0x02` bytes. Symbols: `844674...`, repeated extension masks. Integration: numeric/vector parsing. Risks: overflow and huge loops.

### `d53c6ce7bc14ee51379d20f51d093dbf248b11a9`
Purpose: cert-template with X.509 extension-like text `2.5.29.19` and repeated substructures. Symbols: twin object patterns. Integration: object/extension parser (inferred). Risks: repeated-structure memory cost.

### `d570a1e9e04ab871a850f5c609525eeaf6ed0f8b`
Purpose: long filler-run template (`E/k/x`) with duplicated giant blocks. Symbols: repeated pseudo-hex chunks and huge zeros. Integration: large field scanner. Risks: expensive memcpy/compare.

### `d6321dff04b41c37b5ddfeceb675b291c6c6283a`
Purpose: tiny record with mixed control bytes and short trailer. Symbols: minimal `0x16 0x03` usage. Integration: minimal-frame reject path. Risks: malformed short-size parsing.

### `d63d6ae290138a501e4f45d53047e693a155c313`
Purpose: hello with truncated/noisy tail after extension list. Symbols: abrupt non-TLS bytes near end. Integration: EOF/error cleanup. Risks: stale buffers after parse abort.

### `d6c5ddbe023ffa9181f9b0016e56f1e2dc8b3ea7`
Purpose: overlapping concatenated hellos with split extension region. Symbols: partial duplicate start inside previous block. Integration: resync on midstream handshake marker. Risks: pointer drift.

### `d74e6c70d2cc4dc7f0fc63f7722782402ba32b7f`
Purpose: cert-like blob with pseudo-hash strings and lower-case `l` runs. Symbols: deliberate near-hex perturbations. Integration: structured token parsing. Risks: malformed-but-plausible field trust.

### `d7907e794ebab9f7cadcb942506512096db0d48d`
Purpose: repeated short TLS1.2 ciphertext-like records with slight byte edits. Symbols: same 32-byte payload echoed. Integration: decryption/error path repetition. Risks: repeated-failure state leakage.

### `d852bfbd0439fdfeefb72553bb75e289c751393f`
Purpose: very large repetition of tiny TLS1.2 record payloads. Symbols: thousands of identical `0x06 fd 03` units. Integration: record loop and buffering. Risks: CPU/memory exhaustion.

### `d9247f6e0d7e8452f21c17a080bfdc8f676b1e31`
Purpose: cert-like long `I`/`b` filler template with truncation. Symbols: pseudo-key IDs partially removed. Integration: structured parse with long runs. Risks: poor compression/pathological scans.

### `d9969f0e1509dcc7f44925d29cff3e4c4eb14524`
Purpose: numeric template with repeated extension snippets and duplicated sublists. Symbols: multiple `1615` tokens. Integration: repeated vector parser. Risks: duplicate list-entry handling.

### `d9b8fb668b1f4bce9de3a5eea391c706b5717f68`
Purpose: short malformed TLS1.3-like packet with odd option byte `0x31`. Symbols: tiny frame. Integration: short control decoding. Risks: unknown-option fallback.

### `da1a475be2b8b6539a87fce3497d332e9e7d62bc`
Purpose: hello with heavily corrupted extension tables and odd host/length fields. Symbols: malformed random+SNI; unusual `;` values. Integration: extension dispatch robustness. Risks: mis-sized vectors.

### `da8ebab5ab9f6a5dd9a1cd4bbe2834472f504a48`
Purpose: hello with ciphersuite name mutation `lECDHE-PX`. Symbols: otherwise standard record flow. Integration: ciphersuite selection logic. Risks: invalid suite ID branch coverage.

### `dbdaed15857abbf07c0ecae50070f59f17618d80`
Purpose: hello plus semi-structured follow-up record with mixed handshake/content-type bytes. Symbols: altered random and ext orders. Integration: cross-record state tracking. Risks: inconsistent content-type transitions.

### `dbe0e1a655e23f6ae32df93140f17dfc1b1e08dc`
Purpose: overflow-like numeric template with large garbage tail and `NORM` tokens. Symbols: `73709551615`, repeated identifiers. Integration: integer and blob-length parsing. Risks: wraparound + tail overread.

### `dbe9648eb0b5b0dc935c67dead1a05882ad5f423`
Purpose: compact malformed legacy hello with altered subject-like text. Symbols: short ASN.1-ish trailer and `M` run. Integration: legacy parser. Risks: malformed legacy compatibility paths.

### `dc1906e1c4d396a5c7dc7fa94024ea0c92d109f1`
Purpose: ultra-minimal 5-byte-ish noise. Symbols: no complete TLS frame. Integration: input validation front door. Risks: assumptions about minimum buffer length.

### `dc783446c9fd5eadc5edcdef318bc00dc4629b59`
Purpose: pattern-template with duplicated malformed inner object and tokenized words (`loca`). Symbols: `o/X/W` motifs. Integration: repeated malformed object scanning. Risks: parser reset defects.

### `dce27dd2984a668b02ce9bea01aff53f0daf407d`
Purpose: very long repetition of tiny TLS1.0 record blocks. Symbols: recurring `0x16 0x03 0x01 0x00 0x01`. Integration: sustained tiny-record loop path. Risks: degenerate performance.

### `dd07d41e118aa0752c4f4f065a9a2802efb04ae9`
Purpose: hybrid of simple hello and long repeated short-record chain with `SECURE` text injection. Symbols: duplicate hello starts. Integration: mixed valid/invalid stream handling. Risks: parser confusion under mixed modes.

### `dd4f60208b2b4568c2c4dc455d99dc983df58f1d`
Purpose: concatenated cert-template variants with overlap and missing delimiters. Symbols: `J/N/l` fillers and hash-like text. Integration: boundary detection between objects. Risks: object-splitting bugs.

### `ddd7fc8903e83959eda568c55525b8ac8ffaac7f`
Purpose: hello with corrupted signature/hash vectors and slight random edits. Symbols: altered `pesK!s` and extension bytes. Integration: sig-alg parse path. Risks: invalid enum interactions.

### `dddfc6eb10c42c5d1c90a8be1da3a60e66ad3855`
Purpose: long multi-record hello sequence with duplicated handshake tails and corrupted ext vectors. Symbols: repeated `H...test` chains. Integration: stateful stream parser. Risks: transcript/state divergence.

### `ddfdec492524b74efa6a7385e3d3ddc7b2afe666`
Purpose: hello with suite-label mutation `lSUIUEB7U` and short binary tail. Symbols: broken extension closure. Integration: extension parser end conditions. Risks: incomplete parse cleanup.

### `de44ed9b6f34eec3a0c9ed96c1421d1049b386cc`
Purpose: overflow template (`18446744073709551615`) with long `u` runs and embedded IDs. Symbols: max-int style fields. Integration: decimal-to-length conversion. Risks: overflow/DoS.

### `de8ff36acfbebdd60d81876434987703ac3585e6`
Purpose: long handshake chain with repeated tiny records and malformed middle block. Symbols: repeated `263915...Vi` frames. Integration: prolonged stream processing. Risks: cumulative state/resource issues.

### `deef5206cc748ce4f021e4612cd8bcc39c00c7e8`
Purpose: tiny binary-noise seed with partial TLS markers only. Symbols: fragmented `0x16` bytes. Integration: parser front-end reject path. Risks: short malformed preamble handling.

### `dfb0a5ccdc797f071b57f6c3320844fc0b51ef45`
Purpose: mostly valid hello with minor SNI typo `Vocalhost` and short tail. Symbols: normal extension set retained. Integration: near-valid regression coverage. Risks: tolerance to slight host corruption.

### `dfc71d786bcc962a525680ae6b6c1384a44f8eeb`
Purpose: binary table-like object with sparse TLS-like token near end (`tjT4z`). Symbols: fixed-size slots and large garbage spans. Integration: non-TLS input hardening. Risks: accidental deep parse.

### `dfeba356d0b68cf1f9d1662c3f168ab06154f402`
Purpose: hello + repeated tiny record chain variant (same motif as `bca5...`). Symbols: multiple `1Vi` mini-records. Integration: repeated post-handshake parsing. Risks: loop exhaustion.

### `e04944532953ddb079d84fcdbfe720fd53f6e8e2`
Purpose: huge ciphersuite/vector template with dense repeated IDs and zero padding. Symbols: repeated `0xC0/0xCC`-style patterns. Integration: massive list parsing. Risks: quadratic dedup/lookup.

### `e06560be3e56af4433d5891bf808a4edc9cb929d`
Purpose: malformed compact hello with duplicated short sections and random bytes. Symbols: multiple mini starts. Integration: compact/legacy parse path. Risks: partial-structure acceptance.

### `e0bae415e8cf9d9983d5c7aad8effd93f5143f71`
Purpose: hello with hash label mutation `LUGACSJJ448` and odd ext-map. Symbols: altered signature-alg bytes. Integration: hash-algo negotiation. Risks: unknown hash enums.

### `e147f73b99e57efe6b8d063e8cf1e9ab8db0ee2e`
Purpose: long hello chain with duplicated extension sections and corrupted midstream records. Symbols: `lvcalhovt` typo, repeated `test`. Integration: state continuity across corrupted frames. Risks: parser resync.

### `e1a8a2fa63456b6c0b25dadd7557cabd7f5ffab4`
Purpose: binary-noise preamble then partial ClientHello start. Symbols: abrupt transition from non-TLS to TLS bytes. Integration: input resync behavior. Risks: incorrect offset recovery.

### `e2200fe1a916b15adf14872cdb1b897c726bfcac`
Purpose: hello with malformed SNI vector and odd suite IDs. Symbols: host fragment `alhost`; shifted extension fields. Integration: SNI/vector bounds checks. Risks: truncated-name handling.

### `e24bdb4073fc49adb135653dbaf0a971b040cd4d`
Purpose: duplicated pattern-template object with midstream re-entry. Symbols: repeated `o/X/W` motifs and embedded second block. Integration: concatenated malformed object handling. Risks: split-boundary bugs.

### `e2adfce56f1a6be43360778403e02a5bffbc8cfc`
Purpose: hello plus nested second hello fragment and altered host (`locilhoso`). Symbols: duplicated structures and mixed-length records. Integration: stream resync and duplicate parse logic. Risks: nested marker confusion.

### `e2d2952c7230b2c8429c723b8c972059b9e96ac8`
Purpose: hello with extension-type mutation and long `l` run before short record. Symbols: odd ext ID. Integration: extension dispatch robustness. Risks: unknown-extension edge cases.

### `e2f7440798aafdc375e9c852fb50f87e81c69423`
Purpose: hello with altered random/cipher bytes and typo SNI `VVValhoVt`. Symbols: malformed tail vector. Integration: field validation path. Risks: partial-valid parse inconsistencies.

### `e3ea8f1ba8dcfc5aa2334c921dc13a89df25562e`
Purpose: hello with reduced/invalid extension closure and short trailing bytes. Symbols: semi-empty cipher fields. Integration: extension end-of-list handling. Risks: unexpected EOF near end.

### `e3fffa77099f462c699a678692034fa1459158ec`
Purpose: very long duplicated filler-template (`E/k/x`) with repeated giant tails. Symbols: repeated massive blocks and `p129` markers. Integration: large blob handling. Risks: memory/time amplification.

### `e523efad9b7ab8ff9d2299ab628b403d3b09fd22`
Purpose: malformed TLS record with huge symbolic garbage and embedded long random text. Symbols: mixed SSLv3/TLS-like headers. Integration: version/content-type validators. Risks: parser confusion across protocol eras.

### `e52a0b477923b0b78ec21f020274201876202a7b`
Purpose: hello with malformed middle record (`...SUI...`) and shifted lengths. Symbols: host `mocalhomt`. Integration: transition to following records. Risks: bad-length propagation.

### `e5a9867d30d7f7b54dcf2a180e15816c561e767e`
Purpose: numeric template with mutated `NORM` tokens and long object IDs. Symbols: random numeric insertions. Integration: numeric field and identifier parsing. Risks: invalid-number overflow.

### `e5c5c15f9520ad59e8091138950fb7e3670d023c`
Purpose: hello with malformed extension-length and huge garbage continuation. Symbols: `tIst` marker and long high-byte region. Integration: extension length validation under payload bloat. Risks: overread/DoS.

### `e630510c776ad47c212882991655c1700f1a7089`
Purpose: compact malformed extension packet with hostname and immediate cut. Symbols: odd leading byte `0xA7`. Integration: extension-only parser paths. Risks: partial-structure assumptions.

### `e830b56c6df46547d47f8ae252de8dd7ef321fd7`
Purpose: hello with injected text `PFS` in extension type area. Symbols: malformed ext tags and truncated tail. Integration: extension dispatch. Risks: tag corruption handling.

### `e84b3a996d8c501709f15d62911765a891142b0e`
Purpose: nested hello prelude (`Z 03 01 ...`) inside another hello. Symbols: duplicated starts and short record chain. Integration: embedded-handshake marker handling. Risks: false restart.

### `e8786e15d25246c272809490624caff82acc2591`
Purpose: high-fidelity TLS1.3-style full handshake seed (ClientHello->Finished->AppData). Symbols: rich ext set, keyshare, supported_versions. Integration: deep success-path coverage. Risks/study: semantic invariants across stages.

### `e87adb654450fcd5a2008d03fd3f402eb14734ef`
Purpose: hello with hash label mutation `loSHA448t` and small ext corruption. Symbols: slightly altered signature-alg list. Integration: hash/cipher compatibility checks. Risks: unsupported hash IDs.

### `e9597d6bf1e80fee64f4b64f90e0601b07f8f1a2`
Purpose: hello + long noisy record chain including repeated `RIPEMD2` text. Symbols: duplicated short records and labels. Integration: post-hello parsing under noisy payloads. Risks: parser performance.

### `e971df0807e5f1d8363013e92eba804db0472e75`
Purpose: template with long `-`,`1`,`u` runs and embedded cert-like IDs. Symbols: pseudo-key hashes and huge padding. Integration: scanner robustness on repetitive text. Risks: slow-path loops.

### `e979600433449646b00ab1fdcd4554c20be5c47f`
Purpose: hello with malformed record-length and long `P` tail data block. Symbols: shifted content type after hello. Integration: appdata frame parsing. Risks: oversized payload accounting.

### `e987ca9e880234d9383e27c79ff47899d10f8209`
Purpose: pattern-template with duplicate inner handshake snippet and corruption near end. Symbols: `o/G/Z/X` runs and `W`. Integration: concatenated malformed parse. Risks: parser reset behavior.

### `e99698c4bc5a55730997c4e67bd3f63c87c88b45`
Purpose: compact malformed legacy hello with random text/numeric mix. Symbols: short ASN.1-like suffix. Integration: legacy parser rejection. Risks: weird small-object acceptance.

### `ea2b72679920f1628dc72064c0a1e38edec925dc`
Purpose: pattern variant emphasizing long `s` runs in same template family. Symbols: duplicated motif blocks. Integration: repetitive token scanning path. Risks: pathological string processing cost.

### `ea30985398533f7bd13b5052cd9a21b2516a3a9e`
Purpose: short malformed handshake with massive `V` run in ciphersuite area. Symbols: `VVVV...` vector and odd ext tuple. Integration: ciphersuite list parse. Risks: declared-length vs actual-length mismatch.

### `ea42a05c7ab5f2e47bc232fa54382f3778d83a87`
Purpose: near-duplicate of `bcc679...` with host `fuzz.bori`. Symbols: malformed tail after `test`. Integration: SNI/ext parsing. Risks: same truncated-tail bugs.

### `ead5b6feef7175e77202a1bb72c284d2082bd0ce`
Purpose: near-duplicate of `cf793...` family (`Ed33352 s`) with repeated extension fragment. Symbols: partial replay. Integration: duplicate ext handling. Risks: state overwrite.

### `ead9d2b7d0ca7006140b5facf67774365c6eacb1`
Purpose: hybrid seed mixing structured hello, cipher vectors, and legacy fragment append. Symbols: multiple protocol epochs in one blob. Integration: parser dispatch boundaries. Risks: cross-protocol confusion.

### `eb0343722a0853d356a9641aa4ae912a20acea6d`
Purpose: tiny TLS1.3-like frame with duplicated mini header and abrupt cut. Symbols: conflicting lengths. Integration: header consistency checks. Risks: partial-frame acceptance.

### `ebae4779b03816d7ad279e970c5f9fbe0e212528`
Purpose: hello with malformed extension label insertion (`ECDH` in type area) and short valid tail. Symbols: injected text into ext table. Integration: extension dispatcher robustness. Risks: non-numeric tag handling.

### `ebf7d174754ab3ee5660ba007c371a8f48b57b19`
Purpose: short-record repetition corpus with long run of identical payload units. Symbols: dense `0x06 FD 03` vectors. Integration: repeated record parse loop. Risks: throughput exhaustion.

### `ec3db3780080df112d7d5ccd17edb0be5a77099f`
Purpose: pattern-template (`z/o/g`) almost identical to `bbc1...`. Symbols: long repeated alphabetic runs and fake OID text. Integration: token parser robustness. Risks: scan hotspots.

### `ed3b53dd58cfcb54f3d06d22badedda1988d2a8d`
Purpose: hello with mutated suite label `lSUHDHE-HE` and corrupted continuation. Symbols: altered handshake type bytes. Integration: ciphersuite + extension parsing. Risks: incorrect branch selection.

### `ed965c3b66f5efd82bfd6622b7ea5103068bf42e`
Purpose: overflow template with gigantic `V`/`D` runs and malformed decimal fields. Symbols: `184467...`-style numbers and repeated IDs. Integration: numeric-length parse. Risks: wraparound/DoS.

### `ede47ec1703e9a4b7d493f2d8d0fd02b385b7b20`
Purpose: hello with modified content-type/length bytes midstream. Symbols: host `localhojt`, ext order flip. Integration: extension decode + next-record parse. Risks: content-type mismatch handling.

### `ee1788300b644e3ce49e50f7b63e4263fe9e06f9`
Purpose: tiny nonconforming control bytes only. Symbols: no valid TLS header. Integration: rejection fast-path. Risks: tiny-input assumptions.

### `ee1d433bf43b2c8a0f5f607158fcd294377e107e`
Purpose: near-duplicate `fuzz.boz` variant of the `fuzz.bori` malformed-host seed. Symbols: same tail truncation pattern. Integration: SNI/ext parser. Risks: hostname parsing edge behavior.

### `ee6397c52a5359be218f18522ea0fa3cb3b387f0`
Purpose: hello with very long `e` run inserted into random area, then normal record chain. Symbols: oversized random-like field. Integration: ClientHello random/session parsing. Risks: field-length trust.

### `ef8306250d9bd57da52db6f5b26cf72f8c2ca290`
Purpose: repeated tiny TLS1.0 header blocks with irregular interruptions. Symbols: many `0x16 0x03 0x01` starts. Integration: tiny frame loop path. Risks: excessive loop iterations.

### `efb24fc5e86feefbc86b9987a4b08c4797d026d5`
Purpose: cert-template with punctuation corruption in version/OID fields. Symbols: mixed `M/s/X` runs and malformed separators. Integration: structured token parse. Risks: delimiter/grammar assumptions.

### `efe4818e850d6fffdea671185d8ba820cbd79e20`
Purpose: hello with mutated suite label and appended second long hello-like block with `0x16` floods. Symbols: long repeated `0x16` run. Integration: stream parser under huge repetitive content. Risks: memory/time stress.

### `f06581b3fe222c8b6b70892e4850bbd5b1d0e002`
Purpose: heavily truncated hello with abnormal record lengths and `!` payload. Symbols: tiny ext and short random. Integration: minimum-length checks. Risks: underflow on fixed-field reads.

### `f09a63de040a3894db728a39bca49b784b100b5f`
Purpose: binary table-like seed with many `V` placeholders and sparse control markers. Symbols: repeated slot-like layout. Integration: non-TLS noise hardening. Risks: accidental structured interpretation.

### `f14d8fc0eab1c4ddff730ad04dc6bbc98f40fbb4`
Purpose: overflow template variant with long `u/h` runs and huge numeric headers. Symbols: `184467440779...` style number. Integration: decimal parsing and bounds. Risks: overflow and truncation.

### `f1ab6f7d7b01c90fe3c891a702669684a1f82546`
Purpose: cert-like template with long `5`/`e` runs and altered OID punctuation. Symbols: fake key-id string segments. Integration: structured-field scanner. Risks: malformed numeric token handling.

### `f2464a5b36cb60f0ba5a5fa5e523acd682d54b9d`
Purpose: numeric-overflow template with dense duplicated extension vectors. Symbols: repeated `h` length markers and many duplicated pairs. Integration: vector parser robustness. Risks: nested length confusion.

### `f2b365ea6068d71453bc571493eca8cf467e60da`
Purpose: short legacy hello with repeated `uest/test` snippets. Symbols: duplicated SNI/name fields. Integration: legacy extension parser. Risks: duplicate-name handling.

### `f34053ef177b6755a2b2355bc89fcf6739d5be4b`
Purpose: hello with suite label mutation `lRSA-PSK` and mostly valid chain. Symbols: one altered payload byte in handshake follow-up. Integration: PSK suite negotiation path. Risks: subtle semantic mismatches.

### `f3cad6314bacbfc120d441226371f9788b939bef`
Purpose: giant corruption corpus with repeated embedded hello fragments and long garbage stretches. Symbols: many duplicated `pes...NSy` substrings. Integration: robustness against nested-garbage streams. Risks: pathological scanning/memory use.

### `f48fae53da669453843cfa8810f773860969c2ed`
Purpose: overflow template with huge `M/u` runs and embedded pseudo-hash tail. Symbols: `184467...` max-like header. Integration: length interpretation on giant text fields. Risks: overflow + heavy copy.

### `f5519060d4c369feb75c975317138f8dc595346e`
Purpose: near-valid hello with subtle field corruption in follow-up record. Symbols: minor random/cipher byte edits. Integration: normal path negative testing. Risks: hidden assumptions in near-valid flows.

### `f555a4588286ad593621b98bded129902df07a74`
Purpose: hello with abrupt truncation after short trailing record. Symbols: malformed version/random mix. Integration: EOF handling after partial hello. Risks: cleanup and error returns.

### `f5d899fad4b9cea1c8d7c17a09906d9a438dbc34`
Purpose: pattern-template with duplicated segment and early cutoff. Symbols: repeated `z` runs + second header injection. Integration: concatenation boundary checks. Risks: desync on partial duplicate.

### `f5ea0b03cfdf5393b1df205fb8ce4dac05c5bc79`
Purpose: hello with host typo `loeelhost` and altered ext bytes around signature algs. Symbols: minor bit flips. Integration: SNI + sig-alg parser. Risks: mixed valid/invalid vector lengths.

### `f6a884d41a63f57126893bc6f247f99ac08d0351`
Purpose: cert-template embedding `DSAPrivateKey` and OID-like strings with corrupted key labels. Symbols: repeated key-name variants. Integration: structured text parse (inferred). Risks: parser confusion on near-miss tokens.

### `f6e3075111c159f791e07975ece5997902ec23d0`
Purpose: legacy-style handshake with huge `V` runs and repeated vector markers. Symbols: duplicated short control sections. Integration: legacy parser and ciphersuite vector handling. Risks: inconsistent length fields.

### `f6efd42b23d532b3e6c2c9559b575f30c7e9eade`
Purpose: long filler template (`C/E/y`) with partial structural fields. Symbols: pseudo-hash and numeric tags. Integration: large-field scanner. Risks: heavy processing on repetitive input.

### `f70f5285e477f6b1bc9e9331d91c432018e6de92`
Purpose: near-duplicate of `d522...` numeric template with repeated `0x02` blocks. Symbols: max-like number field. Integration: numeric/vector parsing. Risks: same overflow/list-loop issues.

### `f77a1bc0a277486a52c9ee7ee8c4f3fa94021f15`
Purpose: hello + repeated tiny-record chain (`1Vi`) variant. Symbols: many short record repetitions after ext parse. Integration: sustained stream handling. Risks: loop/resource exhaustion.

### `f794183381c7d45ad2eeb34e2c948c151385e2e9`
Purpose: hello with very large post-hello payload (`0x013c`) and extensive binary body. Symbols: `test` marker then big ciphertext-like block. Integration: deep post-handshake processing. Risks: large-frame memory handling.

### `f7e4b6bae3169ff02b8b486691d2faf09ba62e97`
Purpose: bizarre mixed-protocol seed (binary control + TLS-ish vectors + text `CONN`). Symbols: multiple framing styles in one stream. Integration: protocol-dispatch robustness. Risks: cross-parser confusion.

### `f81024bc097aa32f30235318c8931775b8c57ccc`
Purpose: 3-byte malformed stub. Symbols: incomplete header only. Integration: earliest reject path. Risks: unsafe fixed-width reads.

### `f81d5e699c288cbb07987cb8ed6cd2610cc8bdd1`
Purpose: repetitive short-record corpus with occasional corrupted marker (`Y` insertion). Symbols: long `0x06 FD 03` runs. Integration: record loop robustness. Risks: repeated-parse performance.

### `f8b7e129d3c0af3b9512b8db67642f49798fef70`
Purpose: tiny malformed seed with short control tuple and partial TLS marker. Symbols: no complete frame. Integration: input sanitizer. Risks: assumption violations on tiny payloads.

### `f936afa7f8b020b2bb5f42881c65bbdcea114876`
Purpose: hello plus nested duplicate hello segments and corrupted interleaving. Symbols: repeated `localhost/test` blocks. Integration: stream resynchronization after embedded starts. Risks: state machine confusion.

### `f93fdf23134b5aeb157e52e5fc0401bec2bd3fbc`
Purpose: hello with `ECDHE-PS` text mutation and truncated extension body. Symbols: broken SNI/hash area. Integration: ciphersuite/ext parsing. Risks: short vector and bogus text tags.

### `f9e42a5cbb3eb00287e4a097203da5292de54afb`
Purpose: hello with altered cipher list bytes and truncated trailing record. Symbols: malformed host/extension length. Integration: near-valid parse with abrupt EOF. Risks: tail cleanup and error propagation.

### `fa1eda45b9fbc5dff41287f2f6e0671823c310cc`
Purpose: hello where big record body is mostly zeros before a valid-looking `test` payload. Symbols: large zero-padding inside handshake frame. Integration: large frame buffer handling. Risks: sparse data corner cases.

### `fa5daac47f0ec59465493ef2d629b8a50a9d0ef8`
Purpose: short binary-noise packet with repeated `p` bytes. Symbols: non-TLS framing. Integration: generic fuzzer input front-end. Risks: parser should fail fast without deep work.

### `fb6806dcdbaa828f3d5d5591f7f34d13834fa784`
Purpose: repetitive short-record flood with alternating marker chunks (`0x40` insertions). Symbols: many `0x16 0x03 0x03 0x00 0x0a` frames. Integration: record loop stress. Risks: CPU-heavy degenerate streams.

### `fb92eb35a26eebf143ccf4abc872ec9dd76b232e`
Purpose: hello with malformed host (`loiilioso`) and invalid extension tuple. Symbols: corrupted hash/cipher fields. Integration: extension validator. Risks: malformed enum branches.

### `fb95a4a1808e2123a389755c34aa8133a52b5a2d`
Purpose: hello with altered ext lengths/types and partial truncation. Symbols: host `locAlhostV`, malformed ext map. Integration: ext parser strictness. Risks: type/length mismatch bugs.

### `fbb5502788607cb86d3fb694fac564fc50d74491`
Purpose: repeated identical 32-byte record payloads with minor mutations. Symbols: duplicated ciphertext-like records then short tail. Integration: repeated decrypt/error path coverage. Risks: repeated-failure state leaks.

### `fbe6e5467db0e4ca19578b7f6efd1878fdf0e4c0`
Purpose: short-record repetition corpus with one abnormal record length (`0x20`) early. Symbols: many tiny TLS1.2 frames. Integration: fragment length handling. Risks: inconsistent short-record size checks.

### `fc0751811916228c5ffff85eaf6c31e5f033b671`
Purpose: overflow-template with long `8` runs, max-int header, and pseudo-key tail; final byte count changed (`...0x31`). Symbols: `184467...` numeric pressure. Integration: integer/length parser. Risks: boundary off-by-one, overflow.

