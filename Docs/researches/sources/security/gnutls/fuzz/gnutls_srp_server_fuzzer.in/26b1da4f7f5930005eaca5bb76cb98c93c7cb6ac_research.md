# Research: sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.in/26b1da4f7f5930005eaca5bb76cb98c93c7cb6ac

Source group: `group-026606-fcefb2004567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `0001f94cf252408c7479fa329ba66b2bf5032b82`
Purpose: TLS ClientHello-like SRP seed with numeric edge values; Symbols/config: `8446744073709551615`, `1615`, cipher list bytes, repeated ext blocks; Dependencies/integration: record/handshake parser + SRP extension path in `gnutls_srp_server_fuzzer`; Risks/study: length/value boundary handling and duplicated extension-loop behavior.

### `003db86c11587a375830a6833260a0dffb415a19`
Purpose: cert/key-material-shaped payload mixed into TLS framing; Symbols/config: `DSAPrivateKey`, `1.3.14.3.2.29`, long zero-padded blobs; Dependencies/integration: ASN.1/text-to-struct parsing reachable from SRP server setup paths; Risks/study: malformed key parsing, oversized string fields, parser state confusion.

### `00e6dc8e9ca363c4fba4fc134c997f41b714e99f`
Purpose: extreme-size record flood and repeated TLS fragments; Symbols/config: huge runs of high-bytes, many `\x16\x03\x01`-style headers, massive padding; Dependencies/integration: record reassembly, fragmentation, memory allocation paths; Risks/study: OOM/timeouts, integer overflows in length accumulation, loop amplification.

### `01ee0cd6e22136abf324357cb86cad67b8ed1d17`
Purpose: multi-record handshake transcript with near-valid structure; Symbols/config: `localhost`, `test`, `SRP-DSS`, repeated `\x16\x03\x03` records; Dependencies/integration: full handshake state machine (ClientHello→server messages); Risks/study: transcript desync and duplicate-message acceptance.

### `0269fd1ceca559d4463075c3ab4b27508e84a2e0`
Purpose: malformed certificate-like SRP seed; Symbols/config: `DSAPrivateKey` variants, numeric OID text fragments, embedded corruption; Dependencies/integration: cert/key parser and SRP credential handling; Risks/study: malformed DER/text hybrid handling and offset miscalculation.

### `027251904eb74ae234d27c52465e649cdbe0cc2a`
Purpose: ClientHello mutation focusing on ext/cipher corruption; Symbols/config: `hhcahhost`, altered signature-algorithm bytes; Dependencies/integration: SNI/ext parser + cipher negotiation; Risks/study: tolerant parsing leading to state drift or OOB in extension scan.

### `028e1d2047fcd6d7b190dd275fe39b44fc712402`
Purpose: mostly valid handshake plus mutated server records; Symbols/config: `localhost`, `test`, full follow-up `\x16\x03\x03` data; Dependencies/integration: handshake + record decrypt/verify flow; Risks/study: malformed post-hello messages and transcript boundary checks.

### `048b913e8d24f2d9e0892789e79984f4c22d15f0`
Purpose: tiny input with repeated minimal record markers; Symbols/config: many `\x01\x00` style short chunks; Dependencies/integration: early record-length gatekeeping; Risks/study: degenerate loops on tiny records.

### `051b71cf0186fef98b2ccb01b63c778b0269a81a`
Purpose: structured seed with long repeated symbolic data for key fields; Symbols/config: `EEEE...`, `kkkk...`, hash-like substrings; Dependencies/integration: SRP parameter ingestion and text/number conversion paths; Risks/study: parser assumptions on alphabet/hex and field termination.

### `05c06eb7f4da2bd8fc707b111fe5917869f95fa1`
Purpose: handshake with poisoned SNI and altered tail records; Symbols/config: `NULLlhost`, abrupt trailing record bytes; Dependencies/integration: SNI parser + subsequent record handling; Risks/study: embedded NUL/string truncation and tail-length mismatch.

### `060d02cda8d1bf915fb93fd468d6bc0976b01427`
Purpose: handshake plus long train of short records; Symbols/config: injected token `SRP-DS`, many repeated 1-byte TLS records; Dependencies/integration: record dispatcher and handshake transition logic; Risks/study: parser livelock, state confusion under repetitive micro-records.

### `0615eb023cfb79d5e9c12c9306005d289bc0fd9f`
Purpose: very small nonconformant blob; Symbols/config: sparse control bytes and zeros; Dependencies/integration: top-level input prechecks; Risks/study: short-input bounds safety.

### `0639c07d0fe85353cbafe749fec91d810d33701c`
Purpose: duplicated partial ClientHello blocks; Symbols/config: repeated hello fragments and altered ext bytes; Dependencies/integration: duplicate message handling in handshake parser; Risks/study: re-entrance/state-reset edge cases.

### `06492828d06434f0e7e242f38676e28b2e70a1ae`
Purpose: near-valid hello with multiple field corruptions; Symbols/config: mutated SNI `lhmlQocsv`, odd version/cipher bytes; Dependencies/integration: version/cipher/ext validation; Risks/study: inconsistent validation order.

### `067775f1e6327e5fc4b2469e17ded5ec1895e6fe`
Purpose: short hello variant with malformed hostname and list ordering; Symbols/config: `locPlho...`, altered extension layout; Dependencies/integration: extension iteration and SNI parsing; Risks/study: off-by-one in ext-length traversal.

### `06c1ed43bcfca07621165d6f64d46e2e49d952eb`
Purpose: TLS-like skeleton with heavy zero padding; Symbols/config: mostly `0` fields and tiny ext vectors; Dependencies/integration: numeric-field parsing before deep handshake; Risks/study: zero-length semantics and accidental division/shift edge cases.

### `06cb3e62deb25e75db22b0c4686ed3acebb0cff7`
Purpose: certificate-text stress seed with repetitive alpha runs; Symbols/config: `TBSCe`, `2222...`, `NNNN...`, unusual version string; Dependencies/integration: cert blob parser in SRP context; Risks/study: oversized textual fields and corrupted object boundary markers.

### `07920896defcbe63b1c3eb717752c8cbff6883c6`
Purpose: structured repeated-char payload targeting deep field parsers; Symbols/config: large `J/E/T` runs and hash-like text; Dependencies/integration: parameter parsing after initial hello acceptance; Risks/study: heap pressure and assumptions on charset.

### `0813d8b2e49967c4dfa2335c00933c7970c9a058`
Purpose: short hello with malformed SNI and trailing truncation; Symbols/config: `GGGQlhn3t`, `t;et`; Dependencies/integration: SNI/ext + abrupt message end; Risks/study: truncated ext parsing.

### `092127e5406b5fc50551f9dda6837cccc8b5f785`
Purpose: hello with heavily corrupted extension bytes; Symbols/config: garbled sigalgs area, partial hostname-like token; Dependencies/integration: extension decoding robustness; Risks/study: invalid enum handling and overread on malformed vectors.

### `0a41d4020e25dc36a70f5f8737ca6ee1e162f617`
Purpose: non-handshake binary matrix seed; Symbols/config: repeated `V`, many `\x9f"`-like pairs; Dependencies/integration: generic fuzz entry and record discriminator; Risks/study: type confusion when non-TLS data enters TLS parser.

### `0b69bc6800f3b1312c226cdb3b8ecc8f4c945d08`
Purpose: minimal repeated short-record sequence; Symbols/config: many `\x16\x03\x03\x00\x01`-style units; Dependencies/integration: record-loop handling; Risks/study: infinite/expensive loops and state reuse bugs.

### `0c64b5405ce3cbc02f7c0c69f4b04bbf93e62ece`
Purpose: cert-like text payload with long `c` runs and hash fragments; Symbols/config: `kesp`, `...c0cccc...`, hash-like tail; Dependencies/integration: key/cert parser in SRP server path; Risks/study: parser recursion/length mismatches.

### `0c95f64d12f4e4e792c8b7fc82735245c3606560`
Purpose: malformed record header/value stress; Symbols/config: repeating `f\x9f` patterns and broken field boundaries; Dependencies/integration: low-level record decode; Risks/study: endian/length parsing errors.

### `0ccf601ef3f7ec1973bd5cfc934a64d931a0bd6c`
Purpose: mostly valid handshake with typoed SNI and mutated ciphertext; Symbols/config: `localhust`, standard ext suite; Dependencies/integration: end-to-end handshake parsing; Risks/study: tolerance to near-valid malformed records.

### `0d3ec681548103db4e5c77d4b8aa557ebefb232f`
Purpose: short hello with fragmented hostname fields; Symbols/config: split `loc...ho...`; Dependencies/integration: SNI parsing under discontinuity; Risks/study: pointer math on fragmented vectors.

### `0e2aed30f14dd9a2dadb8dc33e97d8b55e219423`
Purpose: binary table-like seed with repeated cipher-ish codes; Symbols/config: dense `\x9f"`/`\x9f\x01` patterns, mixed control bytes; Dependencies/integration: non-canonical path in parser front-end; Risks/study: unexpected codepoint handling and bounds checks.

### `0e3dcd01f3937989454fb3f892583515c5ca0ccd`
Purpose: structured long repeated-char corpus for deep parse; Symbols/config: large `Q/4/j` runs with numeric tail; Dependencies/integration: SRP credential/object decoding after hello acceptance; Risks/study: memory blowup on repeated token fields.

### `0e461aea635c562c7e58516ce35c35569e41e695`
Purpose: numeric-edge ClientHello variant; Symbols/config: `844674...`, `1616`, altered extension/cipher blocks; Dependencies/integration: parser of integer-looking text + extension scanner; Risks/study: integer bounds and repeated ext sections.

### `0e7e2c260f2a8c0a4de4fc6e4aa24448f813d74b`
Purpose: heavily mutated cert/key text with huge repeated runs; Symbols/config: `MMMM`, `RRRR`, `SSSS`, malformed OID string; Dependencies/integration: credential parser reachable via SRP negotiation; Risks/study: malformed textual ASN.1 analogs and long-run compression assumptions.

### `0ea3d65915dc13c24f0f302b5bb4dfe6d1000b5f`
Purpose: hello plus repeated short-record barrage, algorithm token swap; Symbols/config: `RC2-40`, many tiny `\x16\x03\x03\x00\x01` records; Dependencies/integration: cipher-name handling + record loop; Risks/study: unsupported algorithm fallback and state exhaustion.

### `0eb4e59059ba95ecfdb4e6437a4b2b16b0556c65`
Purpose: short hello mutation with ext/cipher shifts; Symbols/config: host `T7TTITEB1`, irregular ext bytes; Dependencies/integration: SNI/ext parsing; Risks/study: malformed list delimiters.

### `0f375ea7593bbf2d319e87324abedc3442759aec`
Purpose: very long sequence of minimal record markers; Symbols/config: repeated `\x9f\x01` plus inserted `KX-ALL` and control chars; Dependencies/integration: record framing and token lookup; Risks/study: pathological iteration and unsupported-token path coverage.

### `0ff3101110dd1532a6648e535968e1bcd7bf5f75`
Purpose: near-valid handshake with long repeated plaintext in payload; Symbols/config: `mommmhost`, many `m` bytes; Dependencies/integration: handshake + message body parser; Risks/study: compression of repeated bytes and truncation behavior.

### `10f545b5a2b12a26e4eda26a085989689766599d`
Purpose: cert-text stress with keyword embedding; Symbols/config: `universalString`, `SRP-DSS`, long `u/M` runs; Dependencies/integration: string/object parser coupled to SRP paths; Risks/study: keyword-triggered alternate parse branches.

### `11241a649bb9d82f066ee5dd5cdc0dd04b6c9a65`
Purpose: binary matrix variant with marker injection; Symbols/config: repeated `V`, `SECURE`, mixed control insertions; Dependencies/integration: pre-parser classification + fallback handlers; Risks/study: accidental parser mode switches from marker strings.

### `116514d8644b661f54ba129e0fd94534ef0037e7`
Purpose: large numeric-field/hex-like payload; Symbols/config: very long `f...e0638...` style runs; Dependencies/integration: SRP parameter decoding; Risks/study: big-number parsing limits.

### `1169db3c4222c89f9b0f287bae4c10ff63a79f64`
Purpose: repeated tiny records with abrupt terminator; Symbols/config: many `\x16\x03\x01\x00\x06` blocks; Dependencies/integration: record loop termination logic; Risks/study: cumulative offset arithmetic.

### `127e3fff225d2cfef873a42167ae874ca9c05b54`
Purpose: text-heavy malformed cert-like seed; Symbols/config: `zzz`, `ooo`, `ggg`, malformed version/OID text; Dependencies/integration: lenient text parser coverage; Risks/study: parser accepting invalid structural separators.

### `1351795db0b296f2d8cdb9b5093801cb9d150c71`
Purpose: hybrid text/cert payload with `TBSCe...` fragments; Symbols/config: `YYYY`, `BBBB`, `uuuu`; Dependencies/integration: cert path via SRP suite negotiation; Risks/study: structural marker corruption.

### `137045ca43ab2a5975450b7e6980c58824187480`
Purpose: high-entropy valid-ish ClientHello/ServerHello exchange sample; Symbols/config: SNI `test`, long binary blocks, signature algorithm vectors; Dependencies/integration: deeper handshake branch coverage; Risks/study: cryptographic message-length checks.

### `13ae5375d063529ee905369934785b7f5498ac8f`
Purpose: repetitive structured object with offset-like fields; Symbols/config: `YYUU...`, `XXXXXXXX`, repeated zeroed structs; Dependencies/integration: parser robustness to duplicated substructures; Risks/study: repeated-offset loops and sparse-data handling.

### `14020c0f6b4a49bccdbdb4589fb179c7e64adbf9`
Purpose: compact TLS sample with reduced extension set; Symbols/config: `test`, short vectors, nonstandard ordering; Dependencies/integration: lightweight handshake path; Risks/study: assumptions on mandatory extension presence.

### `142a3812b70222e662916911576aa176c117585a`
Purpose: handshake with many repeated application-data-like records; Symbols/config: repeated `\x15\x03\x03\x00D` chunks; Dependencies/integration: post-handshake record processing; Risks/study: replay/duplicate record handling.

### `1465bb78e297f515ad09011d53c483889d8d2013`
Purpose: structured repeated-block payload with OID-like text; Symbols/config: `1.2.840...`, `XXXXXXXX`, duplicated control blocks; Dependencies/integration: object parser with signature OID handling; Risks/study: malformed OID and duplicated block boundaries.

### `155e056b22293078bc9e66259398fe69d7f28953`
Purpose: truncated handshake with injected random ciphertext area; Symbols/config: early `\x16\x03\x01` then abrupt binary tail; Dependencies/integration: mid-stream parse recovery; Risks/study: truncated record rollback and bounds checks.

### `1569bd256487a61cdae80fa65134a8d5cd2381c6`
Purpose: short hello with broken extension ordering and control chars; Symbols/config: odd host bytes, malformed list values; Dependencies/integration: extension parser resilience; Risks/study: malformed varint lengths.

### `15b637af7d8d8083d4c96cfa98ba333d713ab0dd`
Purpose: near-valid hello with huge corrupted extension blob; Symbols/config: long high-byte run in ext section; Dependencies/integration: ext parser + fallback error paths; Risks/study: large malformed extension memory handling.

### `15e2258af9c4c1f945e2ba2f579743697875fa3f`
Purpose: tiny nonconformant control-byte sample; Symbols/config: sparse bytes around `\x9f!`; Dependencies/integration: front-door input validation; Risks/study: null/short path robustness.

### `16101de71362437b84fbd09e2899a62f2bb82146`
Purpose: realistic TLS1.0 ClientHello with broad ciphersuite list; Symbols/config: many suite IDs, `test`, compression/extensions; Dependencies/integration: baseline negotiation path for SRP fuzzer; Risks/study: long ciphersuite list parsing and extension ordering assumptions.

### `162b46e67b34f9a1c0c274529e791deaebcf1f88`
Purpose: small binary matrix fragment; Symbols/config: repeated `V` slots and short trailer; Dependencies/integration: classifier/discriminator path; Risks/study: handling of malformed non-handshake records.

### `1644e18e3aed7ce6a972eec8e151c51ff977e7f5`
Purpose: max-int textual field stress inside cert-like payload; Symbols/config: `18446744073709551615`, long `7/u/h` runs; Dependencies/integration: bigint/string conversion used by credential parsing; Risks/study: overflow and huge-token scanning.

### `1674876e28e38aa3e7d1f0c5dfec1fbafcebcb6b`
Purpose: very short mixed-header seed; Symbols/config: fragmented record starts + `111`; Dependencies/integration: early handshake dispatch; Risks/study: partial-header handling.

### `168dc7c811a37b0b938be66578e474a12d94c9bb`
Purpose: malformed duplicated-object text payload; Symbols/config: repeated `ooo/ggg/ZZZ/WWW`, embedded second object header; Dependencies/integration: repeated-object parse path; Risks/study: parser reset between concatenated malformed objects.

### `176d41039fe54b14fe8234f9db3e6369a8f52e5d`
Purpose: two-object concatenation with differing flags; Symbols/config: mixed `ooo/VVV/WWW`, second header with altered fields; Dependencies/integration: multi-object stream handling; Risks/study: cross-object state leakage.

### `178b4d2df5e398dd4a274bddec4b35638462017a`
Purpose: minimal 4-byte-ish control sample; Symbols/config: tiny length/type values; Dependencies/integration: strict precondition checks; Risks/study: underflow on header reads.

### `17f17579a064aa6f232baf61fbeedb61d3847b82`
Purpose: mostly valid handshake with one SNI/length mutation; Symbols/config: `locallost`, altered ext length around `)`; Dependencies/integration: normal path with minor corruption; Risks/study: graceful error path coverage.

### `181e3503fe0000fffe224d19ed36a9d948a5621a`
Purpose: cert-text payload with mixed hash/runs and duplicated blocks; Symbols/config: `kesp`, `hhhh...`, `cccc...`; Dependencies/integration: parser for textual key materials; Risks/study: duplicated-field precedence bugs.

### `18307ca2f7eb7fc28a234b213f47f7f1c99c626c`
Purpose: handshake with subtle extension-byte perturbations; Symbols/config: slightly corrupted ext vector (`...03 0b...`); Dependencies/integration: extension decode robustness; Risks/study: silent misparse vs hard fail behavior.

### `18d8e706fc6974ed92aafaaf111601317e2af212`
Purpose: large concatenated cipherlist/record stress corpus; Symbols/config: repeated suite arrays, multiple pseudo-record groups; Dependencies/integration: parser under long concatenated streams; Risks/study: offset drift and cumulative length overflow.

### `18d91f0e91819b116559ee7b45857bf7c68862e9`
Purpose: baseline handshake near known-good with slight tail mutation; Symbols/config: `localhost/test`, standard ext set; Dependencies/integration: control sample for SRP handshake path; Risks/study: confirm deterministic failure point with minor corruption.

### `18f62eb4b174a970eb59ca5b4ec4d3a4d128d5cd`
Purpose: hello with broken version/type and ext tokens; Symbols/config: `locylyowy`, changed ext IDs and trailer; Dependencies/integration: version/cipher/ext validators; Risks/study: invalid-protocol fallback paths.

### `18f645aa2d69d1e7f8935451ddacfa8c178e293a`
Purpose: DSA private-key text mutation set; Symbols/config: `DSAPrivateKey`, dot-padding, `PPPP`, `HHH`; Dependencies/integration: credential/key parser fuzzing; Risks/study: malformed tokenization and numeric-range bugs.

### `190954a6f1abe15388be38a1539fa61114e77b41`
Purpose: giant minimal-record repetition corpus (`KX-ALL` family); Symbols/config: repeated `\x9f\x01`, sporadic marker strings; Dependencies/integration: record-loop and keyword handling; Risks/study: worst-case parse-time behavior.

### `1915e5f8d4084880216f8f5e6dd086ab14770a47`
Purpose: long repeated numeric/dash payload with sparse fields; Symbols/config: `111...`, `970...`, large zero regions; Dependencies/integration: text-to-number and sparse-object parsing; Risks/study: long-token scanning performance.

### `19168be61b1a82af2e7b0577666482e077c4f805`
Purpose: malformed object text with `32768` and long repeated char runs; Symbols/config: `oooo...`, `XXXX...`, `nnn...`; Dependencies/integration: boundary numeric value path; Risks/study: signed/unsigned interpretation around 32768.

### `19912f070f92b6597112b95c433a933df8a95a6b`
Purpose: handshake with duplicated encrypted payload blocks; Symbols/config: repeated ciphertext segment insertion; Dependencies/integration: record integrity and message sequencing; Risks/study: duplicate-fragment handling.

### `19d0f17f73eb77fbce30da182ac2ee5c1623ae36`
Purpose: hello with heavily mangled ext vectors and hostname; Symbols/config: `loBalhooo`, `YYYYYY` run, ext ID corruption; Dependencies/integration: ext parser tolerance; Risks/study: malformed vector lengths causing OOB.

### `1a36d897d862309183dd77d988fca1d261ae3870`
Purpose: near-valid hello with token insertion in ciphers/sigalgs; Symbols/config: `jocalhost`, literal `SRP-DS`; Dependencies/integration: name/cipher string handling; Risks/study: mixed binary/text token parsing.

### `1abcf21d8df06d7297656decad9867cc37fb3521`
Purpose: malformed cert-text stream with embedded hash-like digest; Symbols/config: long `ooo`, `DDDD`, hex-like `bcb060...`; Dependencies/integration: textual certificate object parsing; Risks/study: field-boundary recovery after injected hash text.

### `1b6bd139c5de17ffbdb0508b4d11493b979fd94a`
Purpose: oversized repeated-char key-like payload; Symbols/config: many `d` runs, `992ac...`, short `BBBB...` tail; Dependencies/integration: SRP credential parser stress; Risks/study: giant contiguous field handling.

### `1b7e5062fdbd0385346282910aa5d03c7f96cea6`
Purpose: short hello with numeric-hostname SNI mutation; Symbols/config: `l77.5.4.9`, altered ext bytes; Dependencies/integration: SNI syntax handling; Risks/study: dotted-numeric host parsing path.

### `1b82b4866bb52fec1c82251c5870a844d4e8bdf9`
Purpose: minimally tiny binary sample; Symbols/config: only `\x9f\x04\x01\x11...`; Dependencies/integration: top-level boundary checks; Risks/study: avoid undefined behavior on tiny inputs.

### `1b9cfee034dc06cf1c5705775bc0fcb7fe34fe39`
Purpose: large binary matrix (same family as `0e2a/24a999`); Symbols/config: repeated `\x9f"` slots plus embedded long-record preamble; Dependencies/integration: parser front-end and fallback branches; Risks/study: mode confusion from mixed framing styles.

### `1bf4460aedb67f84d6358a69acd2de5ea5eb16ff`
Purpose: handshake with subtle algorithm-list mutation; Symbols/config: `uocalhosu`, sigalg bytes changed (`...07...06...`); Dependencies/integration: signature algorithm parser; Risks/study: enum validation and unsupported combo behavior.

### `1d1846cd3d9b103ae0e230ac25fa712777b6f5a3`
Purpose: long dashed text payload with duplicated locator fields; Symbols/config: `loca00`, `992ac...`, heavy padding; Dependencies/integration: linear scanners in text-object parser; Risks/study: worst-case scan complexity.

### `1d19546ad0d4f9174267bfcc942e7f9893f4634a`
Purpose: chained malformed objects with max-int variants; Symbols/config: `18446744073761595015`, repeated blocks, `yyyy...`; Dependencies/integration: stream parser for concatenated malformed objects; Risks/study: cumulative length/offset overflow.

### `1da9310b04d0a8dd6e477a42a2df19c9669ec67e`
Purpose: compact mostly-valid TLS1.0 sample with small ext set; Symbols/config: `tes7`/`test`, short extensions; Dependencies/integration: minimal handshake parse route; Risks/study: typoed field validation.

### `1de81aeb14da2b79efa8f559d434c3ea90c2116f`
Purpose: malformed multi-object text stream with altered protocol version byte (`\x16\x03\x31`); Symbols/config: `ooo/ttt/VVV`; Dependencies/integration: version gating + object parser; Risks/study: wrong-version acceptance.

### `1e4abec247a151a80b623f9f21ae2d79881e7440`
Purpose: repetitive object payload with long bracket/char runs; Symbols/config: `QQQQ`, `[[[[`, `jjjj`; Dependencies/integration: repeated-field parse path; Risks/study: runaway memory in repeated token buffers.

### `1e75bdc98f020ed9416e6e417bf3a5e9c0872093`
Purpose: long tiny-record corpus with one altered marker (`\x10`); Symbols/config: repetitive `\x9f\x01` stream; Dependencies/integration: tight record loop; Risks/study: branch divergence on single anomalous marker.

### `1e85416892020dede08c847cd74c04ae96dbbcf0`
Purpose: numeric-heavy mutated object with dense `v/C` runs; Symbols/config: giant decimal sequence `4975542244881494360`; Dependencies/integration: numeric parser stress; Risks/study: decimal conversion overflow and truncation.

### `1ed50a97820dfd639fc0d27fbf62661cb65f25e6`
Purpose: hello with custom token insertion and altered ext IDs; Symbols/config: `PFS`, hostname `lLHHlVVVVV`, changed ext vector; Dependencies/integration: extension decoder under token contamination; Risks/study: malformed ext-type handling.

### `1eee1d97fc3a3b76b3931405ef1fffe33a156de5`
Purpose: DSA key text mutation with punctuation/comma runs; Symbols/config: `DSAPrivateKey`, `ssss...`, comma flood; Dependencies/integration: key parser lexing; Risks/study: delimiter confusion in parser.

### `1f59c49e1326984f43b65a255b4fbedd71ceda09`
Purpose: duplicated hello+payload within one input; Symbols/config: repeated `test`/extension blocks and duplicated ciphertext; Dependencies/integration: handshake re-entry behavior; Risks/study: state reset bugs when second ClientHello appears.

### `202a4488cc0e220974e7eca147c33f4844751b20`
Purpose: tiny control sample; Symbols/config: short header-like bytes only; Dependencies/integration: pre-parser bounds checks; Risks/study: minimal-input robustness.

### `203855674b78da545bfbe27f12bee0f2ccf50491`
Purpose: hello with ext corruption and constant-byte fill; Symbols/config: hostname `XocXlXost`, run of `0x10`; Dependencies/integration: ext parser + binary payload handling; Risks/study: malformed ext value loops.

### `21226748b162b4cf2808dbb8b56a0b13f2b0e766`
Purpose: nonstandard TLS record type/version sample; Symbols/config: starts `\x16\x03\x34`, short mixed fields; Dependencies/integration: protocol version/type guards; Risks/study: unexpected record-type path safety.

### `21a1571d60953b74de06f9862954ab2631aa59f9`
Purpose: object stream with repeated named fragments and numeric extremes; Symbols/config: `73709551615`, `NORM4067612`, repeated identifiers; Dependencies/integration: textual object parser and dedup logic; Risks/study: aliasing collisions and overflow.

### `222f6b98dd5c7d53e750940982588e405bd9ed6d`
Purpose: hash-like repeated field payload; Symbols/config: repeating `dba13fdd...`, `rd034...`, malformed punctuation; Dependencies/integration: parser for long hash/text fields; Risks/study: token boundary ambiguity.

### `225f164368ba04280de1ddc481feb0036e07d18a`
Purpose: very long minimal-record repetition corpus; Symbols/config: thousands of `\x9f\x01`; Dependencies/integration: loop/perf stress in record handler; Risks/study: CPU-time blowup and watchdog behavior.

### `22634364e81950327f511e3955ff1ce65178e3ae`
Purpose: mixed hello + binary matrix splice; Symbols/config: `lgcagggst`, malformed ext then `\x9f(\x01\x04T...`; Dependencies/integration: path crossover between handshake and binary-table parser; Risks/study: state contamination across parser modes.

### `22f3c5364d139f31312c2789c5cb4a42de4a9cac`
Purpose: oversized repeated-char object with key-like markers; Symbols/config: huge `d/H` runs, `992ac...`, `wwww...`; Dependencies/integration: long-field parsing; Risks/study: memory/scan complexity.

### `22ff2f059acfe354e627c24e62aef40441d3e2a9`
Purpose: matrix-like non-TLS data with `-32768` sentinel; Symbols/config: repeated `V` slots and flag bits; Dependencies/integration: fallback parsing paths; Risks/study: signed boundary handling and struct misalignment.

### `237b5a0bd47573b2f0e6d678aceba440e88565a9`
Purpose: tiny header fragment; Symbols/config: few bytes only (`\x9f...`); Dependencies/integration: early reject logic; Risks/study: avoid read-before-length-check.

### `23a4408e571d4bc941bc9a1d153149717d97d12a`
Purpose: hash/`e`-run object stress; Symbols/config: `eeee...`, repeated `92ac...`; Dependencies/integration: text-field parser; Risks/study: repetitive-token dedup and offset drift.

### `23ae02b34877cabbab5db864fe9e8ec139d2f385`
Purpose: long concatenated TLS-like transcript with repeated blocks; Symbols/config: repeated `SSSS`, duplicated extension/trailer sequences; Dependencies/integration: multi-record stream parser; Risks/study: repeated submessage handling and re-synchronization.

### `23f202b04d27fe833abf575a129442f44d89898a`
Purpose: short hello with broken extension lengths and type bytes; Symbols/config: `pocQdhmsp`, malformed ext IDs; Dependencies/integration: ext length decoding; Risks/study: malformed-length abort correctness.

### `240d62eb992fb3ad558ffc98e93bfe2b4d4637dd`
Purpose: near-valid hello with SNI/test typos and tail mutation; Symbols/config: `pest`, `pest` token in ext/test field; Dependencies/integration: normal handshake parser + error paths; Risks/study: typo-induced branch coverage.

### `24101d2d03adbc3bf78379b257b63291ce8ef3f1`
Purpose: repeated tiny records with occasional altered length nibble; Symbols/config: alternating `\x00\x06`/`\x00\x08` chunks; Dependencies/integration: iterative record decode; Risks/study: cumulative index corruption.

### `241291b3a191f3bd52a492f6572b9dc4b228a46a`
Purpose: very long short-record chain ending in partial ClientHello; Symbols/config: many `\x16\x03\x03\x00\x01` variants then abrupt hello start; Dependencies/integration: state transition from junk records to handshake; Risks/study: stale state carryover.

### `24a28b361774ee633c7759a7a09d182283b3b8ca`
Purpose: binary matrix with sparse sentinel values; Symbols/config: many `\x9f`-prefixed entries and zeros; Dependencies/integration: noncanonical parser branch; Risks/study: table-size interpretation bugs.

### `24a999caf1b02dc732f891b77344a65377d06b12`
Purpose: dense mixed matrix/cipher-code corpus; Symbols/config: repeated `\x9f"` codes, fragmented control fields; Dependencies/integration: fallback parse routines with mixed framing; Risks/study: ambiguous structure leading to type confusion.

### `24c3505a39db45fa5c8439a2c11e4c4e46ad7e57`
Purpose: hello with extreme ext corruption and short malformed tail; Symbols/config: hostname `lsdddhosd`, many high-byte ext values; Dependencies/integration: ext parser hardening; Risks/study: error handling for nested malformed vectors.

### `25292a98baf3a74c9d4c2fc14f16cf4414c79e47`
Purpose: object stream with `NORM` tokens and mixed binary noise; Symbols/config: `6eddN6gOEN...NORM4067612`; Dependencies/integration: textual parser with embedded control bytes; Risks/study: parser confusion on mixed encoding.

### `2548853e20a7028c0064b8d2b6813a380bcbbc6b`
Purpose: short hello with typoed fields and malformed ext terminator; Symbols/config: `loMNMMcD2`, `tesv`; Dependencies/integration: lightweight hello path; Risks/study: partial-ext termination.

### `260c7fd152e169c8bb4eb5ea7984781eae0063c8`
Purpose: compact hello variant with malformed SNI; Symbols/config: `locQZhmsy`; Dependencies/integration: SNI + extension decode; Risks/study: malformed character sets in hostname.

### `26751abc63bbd09e27e2a4f600b6dbbad0b0081c`
Purpose: short hello with numeric-text host token and trailing zeros; Symbols/config: `l7TTITEB1`; Dependencies/integration: SNI parse + trailing record handling; Risks/study: acceptance of invalid host labels.

### `268a57a4f5fc1eb6cc027b93ac539481423c71d0`
Purpose: huge repeated `w/2`-run object payload; Symbols/config: `993ac...`, massive `2` runs; Dependencies/integration: long-token scanning in credential parser; Risks/study: parser runtime/memory spikes.

### `26b1da4f7f5930005eaca5bb76cb98c93c7cb6ac`
Purpose: object payload with repeated `A` and malformed identifier strings; Symbols/config: `6eddNOFEc6...`, large `A...` runs; Dependencies/integration: string-field extraction path; Risks/study: incorrect delimiter recovery.

### `271fd5c219c76a776e60e4aae76adcb775c919e4`
Purpose: duplicate short-hello headers concatenated; Symbols/config: repeated `\x04\x9f!@...` fragments; Dependencies/integration: parser resync after duplicate headers; Risks/study: header reparse loops.

### `2745656c59e28e14257c27e14a0ea5f457169f5c`
Purpose: tiny binary seed with long zero run; Symbols/config: mostly zero payload and short trailer; Dependencies/integration: minimal path checks; Risks/study: degenerate zero-buffer behavior.

### `281eb87d23f7403241a4f581a2ad3db8dd25b855`
Purpose: repeated-char object with embedded TLS header fragment; Symbols/config: `F...`, `J...`, `C...`, `\x16\x03\x00` injection; Dependencies/integration: mixed-mode parser robustness; Risks/study: accidental parser-mode switches.

### `283c91ccba290fdcd79062739622ce074ad433dc`
Purpose: hash-ish duplicated-field object with minor numeric mutation; Symbols/config: repeated `...1ae196a3f25u...`; Dependencies/integration: textual credential parser; Risks/study: duplicate-field precedence.

### `285e489f77ba2d91c1711374e201a17c7abfd83f`
Purpose: tiny mixed control and TLS short-record sample; Symbols/config: includes `\x16\x03\x03\x00\x07`; Dependencies/integration: pre-parser + mini-record parser; Risks/study: short-frame correctness.

### `28a274e3e67a3757d5f9073fffa09328ac00c2ba`
Purpose: handshake prefixed by long zero run and token injection; Symbols/config: inserted `SRP` text near random area; Dependencies/integration: parser recovery after junk prefix; Risks/study: resynchronization correctness.

### `28da7046c60547b0403e63cee4ec375ee8c3e24f`
Purpose: tiny matrix with repeated small integers; Symbols/config: repeated `;` and `\x04` values; Dependencies/integration: fallback data-path; Risks/study: fixed-size struct bounds.

### `29319cc08ff3fef3757fb33f1bf715329e5b4ae0`
Purpose: numeric-edge ClientHello variant with extension duplication; Symbols/config: `844674...`, repeated `h` ext markers; Dependencies/integration: extension iterator robustness; Risks/study: duplicate/recursive ext parsing.

### `29b07c0b653b27dd16221219fd23ce36ede967e7`
Purpose: truncated near-valid handshake; Symbols/config: `loBaBhost`, record abruptly ends post-extension; Dependencies/integration: normal path then early EOF handling; Risks/study: partial-message cleanup.

### `29ed40f767aac7ce22bd45c31875adfb361fb2ba`
Purpose: strongly corrupted hello with mixed text token splits; Symbols/config: `lOcaOhOOt`, `tes`/`#t` split, noisy sigalg bytes; Dependencies/integration: token/extension parser; Risks/study: mis-tokenization and OOB in ext scan.

### `2a33ce8eeb7e63f9184fcdebb53527e347a85619`
Purpose: tiny matrix with sparse sentinels; Symbols/config: `V` and `:` markers plus binary noise; Dependencies/integration: front-end classification; Risks/study: malformed matrix-length handling.

### `2a35544e29a1f2f71351678b1b2dd1c1c8653298`
Purpose: structured repeated-char object (Q/4/j) with slight suite mutation (`0x38`); Symbols/config: long runs + hash text; Dependencies/integration: object parser and suite validation; Risks/study: noncanonical suite acceptance.

### `2b49affd017c45506532650315f7366777652daa`
Purpose: hash text object with huge `G` run; Symbols/config: repeated digest-like substrings and `GGGG...`; Dependencies/integration: long-field parser stress; Risks/study: memory/time due giant uniform runs.

### `2b823a4747d61a846825d0f3546fc4740feb895b`
Purpose: minimal 2-byte-ish seed; Symbols/config: `\x9f\x04\x01\x11`; Dependencies/integration: shortest-path input rejection; Risks/study: guard coverage for zero/near-zero lengths.

### `2bc31557eb32f7075e0aabe0dd151fbc694212a1`
Purpose: tiny `V`-matrix with trailer; Symbols/config: repeating `V` and `:` markers; Dependencies/integration: alternative parser path; Risks/study: array-index safety.

### `2bca65d949c508064da864d05cd171ea1ead64f2`
Purpose: repeated short-record mini corpus; Symbols/config: four `\x16\x03\x01\x00\x06` units then short end; Dependencies/integration: repeated-header handling; Risks/study: termination state correctness.

### `2bde27645de054b45a4f6be8890db878c9c17489`
Purpose: ClientHello-like sample with dense low-value extension vectors; Symbols/config: many `0x02` fills, `test`; Dependencies/integration: extension vector parsing under homogeneous values; Risks/study: assumptions about diversity/nonzero data.

### `2ec346d17efb0c379b1627bd8976ea83cae042b6`
Purpose: concatenated multiple full handshakes plus corruption; Symbols/config: repeated `localhost/test`, duplicated records, mixed junk; Dependencies/integration: stream parser across back-to-back sessions; Risks/study: cross-session state leakage and resync bugs.

### `2f6a58fa47186d1ba6d057ede720f6c58a533b93`
Purpose: long TLS-like transcript with duplicated middle blocks and padding `S`; Symbols/config: repeated cipher lists, `SSSS...`, repeated appdata; Dependencies/integration: deep handshake + record parser stress; Risks/study: duplicate-flight handling and parser reentrancy.

### `2f7a9db8867fcd2f604e0c46854e91fd6dfd2d87`
Purpose: duplicate short-hello sample (same family as `271f/3737`); Symbols/config: repeated header bytes and malformed host token; Dependencies/integration: short-path handshake parser; Risks/study: duplicate preamble behavior.

### `3004cd89c9445b7e66ed4633a984c477a098fe22`
Purpose: handshake with duplicated prefix and inserted cleartext token; Symbols/config: repeated hello start, `MAC-NUL` text, extra `T` blocks; Dependencies/integration: handshake decode with injected algorithm string; Risks/study: unsupported MAC token path and parser mode confusion.

### `30c35967ff13456c04adf717f4e576134fa0fb90`
Purpose: max-int text object with huge repetitive runs; Symbols/config: `18446744073709551615`, large `u/h` runs; Dependencies/integration: bigint/string parsing paths; Risks/study: numeric overflow and scanning cost.

### `312b1e2cadd51d0871cb6600b90c078d80e9d90c`
Purpose: dashed textual object with embedded random TLS fragment; Symbols/config: `iiii/pppp/qqqq`, injected `\x16\x03\x03...` sequence; Dependencies/integration: parser resilience to embedded binary; Risks/study: mixed-encoding branch confusion.

### `3225bb205e7af60e6255033bbe9f84026abf458e`
Purpose: malformed header start followed by partial near-valid handshake; Symbols/config: starts `\x16\x08...`, then `localhost/test`; Dependencies/integration: resync from invalid type/version; Risks/study: skipping malformed prefix safely.

### `32a90b0f52275dffdfaa3536b6af0b1a11e0219d`
Purpose: TLS-like sample with mostly `0x02` extension payloads; Symbols/config: dense `02` vectors, `test`; Dependencies/integration: extension parser low-entropy-path; Risks/study: parser assumptions on ext semantic values.

### `32fa03f783c702c4191c23cfdc51005891e21c1e`
Purpose: TLS1.0-ish handshake + complete binary response blocks; Symbols/config: mutated host `locxxxa`, full response frames; Dependencies/integration: end-to-end record/handshake path; Risks/study: handling when response uses unexpected version/cipher bytes.

### `334fb0e5cbe83cf2756e1973552dffb32ee93e84`
Purpose: short handshake with midstream truncation and altered ciphers; Symbols/config: `cocQlhcct`, incomplete tail; Dependencies/integration: partial-response parse; Risks/study: EOF cleanup correctness.

### `3389f44eb75f6d83d91dca8a6f7da91aefc7fd55`
Purpose: hello with SNI field replaced by huge null-padded region; Symbols/config: `locFF` + long zeros; Dependencies/integration: SNI extraction and bounds checks; Risks/study: oversized name length vs actual bytes.

### `33e41b157f8af6d113c177bfcef0200bacccdfa4`
Purpose: text-heavy malformed object (z/o/g families); Symbols/config: `zzzz`, `oOoooo`, `gggg`; Dependencies/integration: textual parser stress; Risks/study: repeated-token normalization bugs.

### `33e5f82bb73a01c3b9df5e089d026affaa8d7db3`
Purpose: handshake with small typos and truncated app data; Symbols/config: `iiciliowt`, altered control bytes; Dependencies/integration: standard hello path + error tail; Risks/study: typo tolerance and malformed tail handling.

### `33ff7a4d9e656556aa510a2ef02d4dcb241a6f06`
Purpose: repeated-char object with long `i` runs and embedded hash-like fragment; Symbols/config: `992ac...`, `iii...`; Dependencies/integration: large field parser; Risks/study: scanning/memory pressure.

### `3448aaa4a3390e17608b5bedfa8208020baf1528`
Purpose: duplicated full handshake transcript in one sample; Symbols/config: two near-identical sequences back-to-back; Dependencies/integration: multi-session stream handling; Risks/study: state reset between consecutive sessions.

### `34cc2bfcc548db1948be9d311eefba5606b87de3`
Purpose: hello with malformed ext and bogus SNI/test fields; Symbols/config: `lgcalgost`, `pest`, short zero tail; Dependencies/integration: ext parser error path; Risks/study: malformed ext header causing parser bailout correctness.

### `34d0078c500aea5f8ae8c7c25692033ba25e7bc6`
Purpose: short hello with altered leading chars in host; Symbols/config: `ZoZZZhmsy`; Dependencies/integration: SNI parser; Risks/study: non-alpha hostname handling.

### `3507b32f326d338f34078de125f8b94972e30050`
Purpose: baseline near-valid handshake seed; Symbols/config: canonical `localhost/test` + standard ext set; Dependencies/integration: control path for regression comparison; Risks/study: use as baseline when triaging mutated siblings.

### `358428f430d679ddcc1ec2e2f93b754ffad06deb`
Purpose: short malformed hello with tokenized host and partial ext; Symbols/config: `RoNNRvgLt`; Dependencies/integration: SNI/ext path; Risks/study: incomplete ext list behavior.

### `359d8741c4bd0b6dfab573ba00f936b1b0eb6956`
Purpose: hello with malformed lengths and altered cipher bytes; Symbols/config: `locaaaaaaa`, odd record type `\x16\x07...`; Dependencies/integration: version/type validation; Risks/study: reject-path consistency.

### `35ad58592c38b294a960d0b05ce4fb544d762803`
Purpose: long tiny-record flood with `RC2-40` token and repeated short records; Symbols/config: many `\x16\x03\x03\x00\x01` chunks, algorithm string; Dependencies/integration: token lookup + record loop; Risks/study: unsupported cipher token + loop exhaustion.

### `360f52599cb13ddc9e0ed5b75fa77b4413a071a0`
Purpose: near-valid handshake with injected `KX-ALL` in hostname field; Symbols/config: `locaKX-ALL`; Dependencies/integration: SNI parser + token sanitization; Risks/study: string token affecting config-like lookups.

### `363f276910747a42d5616aa8b38b5647ebf44da2`
Purpose: handshake with SRP token inserted into hostname and truncated tail; Symbols/config: `SSP-DSSst`, `32768` marker near end; Dependencies/integration: SNI/ext parsing and numeric boundary path; Risks/study: mixed semantic fields causing parser confusion.

### `36cfe108a4771caf066b052cfdadc5bba5ae6741`
Purpose: handshake with many duplicated app-data records; Symbols/config: repeated `\x15\x03\x03\x00D` blocks; Dependencies/integration: post-handshake record processing; Risks/study: replay-like duplicate handling.

### `36ee57fb860b8cc29e3e5f9649be578927020b29`
Purpose: hello whose SNI is replaced by huge zero-padded blob; Symbols/config: `loFFF` and long null region; Dependencies/integration: SNI/extension length handling; Risks/study: overlong name vectors.

### `3700d278364d26db7ea0f86e29dc408f7513b6eb`
Purpose: complex transcript with many repeated alert/app-data fragments; Symbols/config: `VVVV...`, many `\x15\x03\x03` and `\x14\x03\x03` blocks; Dependencies/integration: alert/change-cipher-spec/application-data sequencing; Risks/study: state machine transitions under repetitive alerts.

### `3737134469ff94d06bba510dc08705b391e18ac0`
Purpose: duplicate short-hello family sample; Symbols/config: `locQCJPJER`, repeated preamble; Dependencies/integration: compact handshake path; Risks/study: repeated header parsing.

### `379c3d836555149116ecfeef85cb93a19a061522`
Purpose: max-int-like text object with long `F/O` runs; Symbols/config: `1844674407370y551615`, `FFFF...`, `OOOO...`; Dependencies/integration: textual numeric parser; Risks/study: malformed max-int and large run performance.

### `37a09a9a5d74160ea0b47b74a72245f9d3eaa0a5`
Purpose: short hello with corrupted preamble and trailing injected bytes; Symbols/config: `loNNRMA`, abrupt `\x16\x03\x01...` splice; Dependencies/integration: short-path parser + resync; Risks/study: partial second-header handling.

### `37ba70d6f3bd85f9394281091a547a6e2f68274c`
Purpose: tiny sparse binary seed; Symbols/config: minimal control bytes and `;/:` markers; Dependencies/integration: non-handshake fallback; Risks/study: struct length sanity.

### `37d47c089c075fda60dd2cecc1464cca3cac1323`
Purpose: 3-byte minimal sample; Symbols/config: `\x16\x7f\x00`; Dependencies/integration: first-byte classifier; Risks/study: hardening against ultra-short malformed version.

### `37d4b1eaff36bd5d77fe217198c6c92d7bcbe63e`
Purpose: handshake with altered sigalg list and malformed encrypted tail; Symbols/config: `lgcalgost`, `pest`, changed ext vector; Dependencies/integration: sigalg parser and follow-up record decode; Risks/study: malformed sigalg acceptance.

### `381eba52617d6bf64faf74a6cdca1027d066fb17`
Purpose: large concatenated cipherlist stream (variant of `18d8/3df1`); Symbols/config: many suite arrays and repeated record groups; Dependencies/integration: bulk stream parser; Risks/study: cumulative state/offset corruption over long inputs.

### `39118bb2dbc5f2374cb5bf886afa729c482a3f40`
Purpose: DSA private-key text mutation with inserted noise and zero islands; Symbols/config: `PrivateKey`, `...f357c58d2bdc...`, long null runs; Dependencies/integration: key parsing path; Risks/study: malformed key token boundaries.

### `39adc28691c8f7bc88b32005c4f5a707b686e773`
Purpose: heavily corrupted DSA-key corpus with malformed headers/versions; Symbols/config: broken OID text, `AAAAAAAA...`, `PPPP...`; Dependencies/integration: robust key/cert parser fallback; Risks/study: decode attempts on semi-random text.

### `39dd011c7e78c1f560536903fdc28e7a215a519a`
Purpose: tiny malformed header sample; Symbols/config: `\x9f\x11...` plus `\x16\x03\x00..`; Dependencies/integration: boundary checks for mixed tiny records; Risks/study: partial-header reads.

### `3b0a18579c4c33ef7e064604faa98a2d5224be94`
Purpose: near-valid handshake with one payload-byte mutation; Symbols/config: `localhxst`; Dependencies/integration: baseline path variant; Risks/study: pinpoint brittle assumptions via single-byte perturbation.

### `3b0e1f4a961cffcb9ef2a0617eb3c899dfa15acd`
Purpose: short hello with numeric-like host token and broken tail; Symbols/config: `l43.5.4.9`; Dependencies/integration: SNI parser and truncation handling; Risks/study: malformed termination.

### `3b970de42b59e6d4e1a0dd370745a77f4f6e2cd0`
Purpose: short hello with high-byte anomalies in ext list; Symbols/config: `l883.8.8t`, altered extension id bytes; Dependencies/integration: extension parser; Risks/study: invalid ext-id handling.

### `3bda86f71b93eb4e068aec0389538d2b94a89887`
Purpose: long duplicated TLS-like transcript with repeated `S` blocks; Symbols/config: repeated ciphersuite arrays and app-data patterns; Dependencies/integration: deep state machine and reassembly; Risks/study: duplicate-flight replay/state confusion.

### `3cc54c0ae2f0ed3f0f7505b3625b226409148fc3`
Purpose: nonstandard record-type sample with sparse body; Symbols/config: starts `\x16\x03\x34`; Dependencies/integration: version/type rejection path; Risks/study: malformed type/version branch safety.

### `3d04eb231cc41161c226b6e35ec39e0970005797`
Purpose: near-valid handshake with subtle ciphertext mutation; Symbols/config: canonical fields plus one altered encrypted byte group; Dependencies/integration: baseline comparator for mutation triage; Risks/study: strictness of message-integrity parsing.

### `3da8917feb96e675df47cb3539a65afbcbfb36ef`
Purpose: minimal control-only seed; Symbols/config: few bytes around `\x9f\x0b`; Dependencies/integration: shortest rejection path; Risks/study: no-crash guarantee on tiny malformed buffers.

### `3df1c1557e5e63cc3b771063b6890b7fb6c549be`
Purpose: large concatenated cipherlist/record stress stream (close to `18d8/381e`); Symbols/config: repeated suite tables and pseudo-transcripts; Dependencies/integration: long-stream parser robustness; Risks/study: offset and state drift over very long inputs.

### `3e4a37e4ad1d0323d2978efb1fe287abc7108fcf`
Purpose: near-valid handshake with SNI typo; Symbols/config: `lochlhost`; Dependencies/integration: baseline parser with slight SNI mutation; Risks/study: comparison point for acceptance/reject behavior.

### `3e4de6aae612c649447b81ef1c88f0f28a50fa8a`
Purpose: DSA-key text mutation with heavy `H` block corruption; Symbols/config: `DSAPrivateKey`, large `H` runs, malformed delimiters; Dependencies/integration: key parser robustness; Risks/study: parser performance on large repeated invalid substrings.

### `3e5146a5eee8d2b8afde08d14d994149b89d9dd1`
Purpose: tiny sparse binary sample; Symbols/config: small count fields and punctuation bytes; Dependencies/integration: non-handshake fallback path; Risks/study: struct-size checks.

### `3ea6e88bb7af09951ff1ad6d2ff3b6bdb09b8b57`
Purpose: handshake with malformed ext IDs and corrupted `localhost`; Symbols/config: `locelhest`, `\x9f...` ext-like bytes; Dependencies/integration: extension parser negative testing; Risks/study: malformed ext-to-alert mapping.

### `3f8b3d0d0861ce76c57355d4e11eec2004e53c79`
Purpose: duplicated-field hash-like object with `m` insertion mutation; Symbols/config: repeated `...1ae196...`, `mmmm...`; Dependencies/integration: textual object parser; Risks/study: duplicate plus typo interactions.

### `40236113b408c652c1f4599e83e1a995ea8a4d7c`
Purpose: short hello variant with host token `l0TUITSUIT`; Symbols/config: malformed ext spacing; Dependencies/integration: SNI/ext parser; Risks/study: unusual host token character handling.

### `40da02cd142d8d48ad42494f4c845886fff31831`
Purpose: malformed version byte (`\x03c`) short hello; Symbols/config: `mocQmhmst`, abrupt cryptographic tail bytes; Dependencies/integration: protocol-version validation; Risks/study: wrong-version path plus truncated payload.

### `41a526dfaff39cee9c3de4db3e9748af5f3ccdba`
Purpose: TLS1.0-style handshake plus full response blocks (similar to `32fa`); Symbols/config: `locxxxax`, `GGGGG` marker, full binary tail; Dependencies/integration: client/server message flow parser; Risks/study: mixed-version response handling.

### `42c1030109c565c1bd797d9ff7948bb9e684330f`
Purpose: large non-TLS matrix with repeating `V` and flag bytes; Symbols/config: many `V`, sparse `?`, long zeros; Dependencies/integration: parser front-end/fallback robustness; Risks/study: malformed structured-binary handling.

### `4364d017f25489e1fcf53ad8baf20800ff36b661`
Purpose: truncated near-valid handshake with SNI typo and cut binary tail; Symbols/config: `loYYlhost`, partial post-hello record; Dependencies/integration: handshake parser truncation behavior; Risks/study: safe unwind on mid-message EOF.



