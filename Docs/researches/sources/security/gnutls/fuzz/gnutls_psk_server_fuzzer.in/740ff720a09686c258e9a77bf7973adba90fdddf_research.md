# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/740ff720a09686c258e9a77bf7973adba90fdddf

Source group: `group-026578-27ecc1b0a39d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `43775dbb5d6232899c90c58436e6dfbd386e890f`
- **Purpose/role:** Extremely large, repeated TLS record stream seed for `gnutls_psk_server_fuzzer`; likely targets parser/state-machine persistence under long replay-like input.
- **Key bytes/config + deps/risk/study:** Repeated `16 03 03` records and duplicated handshake-like blocks; depends on GnuTLS record/handshake parsing paths and libFuzzer corpus loading; main risk focus is O(n²) parsing, memory growth, and loop/timeout behavior.

## FILE: `440bb1e7fc77f38328e1e3db5aa51259709a31d0`
- **Purpose/role:** Structured-but-mutated ClientHello-style seed aimed at PSK server pre-auth parsing.
- **Key bytes/config + deps/risk/study:** Contains numeric-string padding, long `K...K` runs, and pseudo-certificate/ID fields; exercises extension length handling and text/number conversion assumptions; study for integer/length overflows and malformed identity parsing.

## FILE: `443e9ce5cdca7aca9b2ba855460d6aad7571d476`
- **Purpose/role:** Short ClientHello fragment with compressed extension/cipher layout, likely boundary probe.
- **Key bytes/config + deps/risk/study:** Has compact cipher list and abrupt tail; drives handshake decoder paths with undersized buffers; study truncation handling and alert generation correctness.

## FILE: `447cfe9705d24ed5583fbe06cc2eb036f5ca057c`
- **Purpose/role:** Seed mixing textual OID/cert-like strings into handshake fields to stress semantic confusion.
- **Key bytes/config + deps/risk/study:** Includes `1.2.840...` and large `X`-filled blocks plus repeated structures; hits extension and opaque-field consumers; study for type confusion and misinterpreted ASN.1-like payloads.

## FILE: `4502c9f96d48809fca0e6c892addd9c89800cc9e`
- **Purpose/role:** Near-valid PSK handshake flow seed with follow-up records after ClientHello.
- **Key bytes/config + deps/risk/study:** Contains `localhost`, extension suites, and `PSK` marker plus extra records; useful for deeper path coverage beyond first parse; study state transitions across multi-record input.

## FILE: `45451861b6ac2dd8f420ce445769c9291c6fd61f`
- **Purpose/role:** Mutated variant of a normal PSK ClientHello focusing on extension corruption.
- **Key bytes/config + deps/risk/study:** Corrupts SNI (`loSHA444t`) and duplicates extension vectors; exercises name parsing and algorithm negotiation checks; study robustness to invalid hostname and malformed extension sets.

## FILE: `456ed3549cfad7190103fd690f0380e8d5caffe3`
- **Purpose/role:** ClientHello-like seed with heavy randomization in extension bytes.
- **Key bytes/config + deps/risk/study:** Mixed printable text (`Ed66466 s`) with binary noise and malformed extension lists; drives parser fallback/error paths; study malformed length-chain propagation.

## FILE: `458f32864a8a788c60ef6cc7e1cf0d07a9322398`
- **Purpose/role:** Repetitive short-record sequence seed targeting record-layer reassembly/state churn.
- **Key bytes/config + deps/risk/study:** Many tiny `16 03 01` records with recurring blocks; stresses fragmentation handling and repeated context resets; study for CPU hotspots and record-queue growth.

## FILE: `4605cb576ba34f491d7777698c812a295100cb51`
- **Purpose/role:** Multi-record seed that appends repeated trailing handshake chunks.
- **Key bytes/config + deps/risk/study:** Has `localhost`, typical extension list, then recurring `16 03 03 00 1a` fragments; targets repeated post-hello parsing; study duplicate-message tolerance and state desync.

## FILE: `46258cc40fe8162850c300a5b89aa69d50fdc74c`
- **Purpose/role:** ClientHello with mostly valid shape plus altered extension internals.
- **Key bytes/config + deps/risk/study:** Includes `test` and full signature_algorithms-like bytes with mutated values; hits negotiation filters; study acceptance/rejection boundaries for algorithm vectors.

## FILE: `474318f71a5d24a229e5743fe071192e0e01dd13`
- **Purpose/role:** Highly malformed binary seed likely targeting generic buffer/offset checks rather than protocol semantics.
- **Key bytes/config + deps/risk/study:** Repeated `V` markers and sparse structure with many null-like regions; stresses low-level bounds checking; study parser recovery from non-TLS-like layouts.

## FILE: `474c52493322f2142aa955e23101df9978e94e65`
- **Purpose/role:** Text-injected handshake seed mixing key-label strings and oversized lists.
- **Key bytes/config + deps/risk/study:** Contains `RSAPrivateKey`/`PERFORM` tokens and long repeated bytes; exercises opaque field treatment and extension iterator safety; study accidental keyword-triggered code paths.

## FILE: `47c09cf7166e782125d2a112fd87332a6e7f5f2c`
- **Purpose/role:** Corrupted hello with malformed `localhost` and extension table offsets.
- **Key bytes/config + deps/risk/study:** Extension list appears shifted and partly duplicated; targets parser alignment assumptions; study for off-by-one and misaligned read behavior.

## FILE: `490f3d1a84c33def36d15f30092bf7e98eb3eb60`
- **Purpose/role:** Seed emphasizing legacy/invalid cipher naming in SNI-like area.
- **Key bytes/config + deps/risk/study:** Includes `NULL` and `RSA-PS` text plus zero-heavy tails; probes rejection of insecure/invalid options; study downgrade and legacy-branch handling.

## FILE: `49e1fb679138bdceeca4f172302d9adbbe0084fd`
- **Purpose/role:** ClientHello mutation with algorithm-name injection.
- **Key bytes/config + deps/risk/study:** Contains `DHD-DSSMD2`, odd extension bytes, and short completion; drives cipher/signature validation errors; study strictness of legacy algorithm filters.

## FILE: `49ebcea4747cb5745f96969938011f716c6749de`
- **Purpose/role:** Variant with altered host string and partially corrupted negotiation list.
- **Key bytes/config + deps/risk/study:** `locilioso` plus malformed extension/cipher data; targets hostname and extension parser resilience; study for graceful failure sequencing.

## FILE: `4a3e018767935be5d38b63ad051f64afe31d047c`
- **Purpose/role:** Almost-valid full handshake seed with substantial encrypted/opaque payload.
- **Key bytes/config + deps/risk/study:** Includes `test` and large follow-on data; useful for deeper state traversal; study transition from clear handshake to subsequent records.

## FILE: `4acf3cd91a9ffb79381f5a08ff4505b0f1bcd75a`
- **Purpose/role:** Numeric-string-heavy mutation around certificate-like fields.
- **Key bytes/config + deps/risk/study:** Uses long decimal/hex-like runs and duplicated record blocks; stresses length parsing and repeated message handling; study integer conversion and boundary checks.

## FILE: `4af428655a80261722c553924abbfa992a463052`
- **Purpose/role:** Extreme-value numeric corpus entry for overflow hunting.
- **Key bytes/config + deps/risk/study:** Contains `18446744073761595015`-style values and massive `9/W` runs; targets 64-bit overflow, allocation size miscalculation; study sanitizer hits on size arithmetic.

## FILE: `4b4c68791d5dab4a5b873009f345b79cbc3f5a86`
- **Purpose/role:** Patterned filler seed with mixed punctuation/letters in structured fields.
- **Key bytes/config + deps/risk/study:** Long symbol runs (`-`, `i`, `q`) and cert-like substrings; drives parser through unusual but printable inputs; study tokenization assumptions in debug/trace paths.

## FILE: `4b81d7722468a45bbc4782d80794a1188bfdc01f`
- **Purpose/role:** Minimal truncated seed for early-exit/short-input checks.
- **Key bytes/config + deps/risk/study:** Very short data (`SHA224` token); ensures parser rejects incomplete records safely; study null deref and short-buffer guards.

## FILE: `4c114d78819d7b45fb42d833394b9bc8167ffb0a`
- **Purpose/role:** Structured hello with repeated long lowercase blocks and malformed metadata.
- **Key bytes/config + deps/risk/study:** Features duplicate `l...` runs and pseudo-hash strings; tests repetitive content handling and parser stamina; study memory-copy hotspots.

## FILE: `4c3621e620c03fb7c4287ee515c0fc6dc4631fc1`
- **Purpose/role:** Massive repeated `16 03 03 00 0a` / fragment storm seed for record loop stress.
- **Key bytes/config + deps/risk/study:** Thousands of near-identical tiny fragments; exercises per-record overhead and loop termination; study denial-of-service style CPU amplification.

## FILE: `4c9db7b5dceb8783d574b22ae429aa1d0bf22ea4`
- **Purpose/role:** Near-valid handshake with slight tail corruption.
- **Key bytes/config + deps/risk/study:** Mostly canonical `localhost` + extension vector; final bytes altered; good for late-stage boundary checks in finished-message parsing.

## FILE: `4cbc50f4012cd36bf54a9844ef495bef7b111328`
- **Purpose/role:** Printable-pattern mutation with duplicated extension segments.
- **Key bytes/config + deps/risk/study:** Repeated `o/g/X` motifs and partial structure replay; targets parser resynchronization after malformed spans; study stuck-state risks.

## FILE: `4ccda4c820e1f4aab7bfa58666305d172dec3e05`
- **Purpose/role:** Cipher/algorithm-string injection seed (`ECDHES`, `R1PEMD111`).
- **Key bytes/config + deps/risk/study:** Corrupts known identifiers and interleaves nested record starts; tests strict parser behavior on malformed negotiated IDs.

## FILE: `4d09230c82e15786214792b2e17fadbc4e987d57`
- **Purpose/role:** DSA-private-key token injection across repeated segments.
- **Key bytes/config + deps/risk/study:** Contains `DSAPrivateKey` fragments and huge numeric fields; exercises text-like artifacts inside binary protocol; study parser branch confusion.

## FILE: `4d41b58a1084ca1ef87c7480308f41d524546cab`
- **Purpose/role:** Truncated hello/cipher seed with host typo and cut-off extension chain.
- **Key bytes/config + deps/risk/study:** `lobalhbbt`, malformed cipher bytes, abrupt record end; targets abrupt EOF and partial extension decoding.

## FILE: `4d6deb98397c17b0aae1e5f0c9742136257e999d`
- **Purpose/role:** Max-int plus repetitive filler seed for size/loop pressure.
- **Key bytes/config + deps/risk/study:** Includes `18446744073709551615`, long `H/B` runs; stresses allocation and repeated-copy behavior.

## FILE: `4df11bb8cf0c8b742ddafdab31a5b9fff5e1c40a`
- **Purpose/role:** Multi-handshake splice seed mixing valid and corrupted sequences.
- **Key bytes/config + deps/risk/study:** Replays several `ClientHello`/record blocks in one input; good for state-reset bugs and parser re-entry checks.

## FILE: `4e0067a816f48303d0bf254ece910de00f5c81a8`
- **Purpose/role:** Small mutation around cipher extension bytes and suite name text.
- **Key bytes/config + deps/risk/study:** `lSUIUEB77` token and abrupt payload corruption; targets early extension validation.

## FILE: `4e0a81a7ca680b397926b34e7b67cc21a59064f5`
- **Purpose/role:** DSA-keyword and long-zero field mutation with sparse binary table.
- **Key bytes/config + deps/risk/study:** Mixed huge null regions and pointer-like values; study robustness of skipping unknown/garbage fields.

## FILE: `4ea2d89303be796278fdf96468ff55eaa8b217b7`
- **Purpose/role:** Repetition-heavy corpus entry with large `Q` blocks.
- **Key bytes/config + deps/risk/study:** Duplicate long bodies and hash-like tail; stresses duplicate-structure handling and buffer reuse correctness.

## FILE: `4f10bea6100f90da9fe6959f5b12b7a694e59648`
- **Purpose/role:** Printable mutation sibling of `4cbc50...` emphasizing repeated filler runs.
- **Key bytes/config + deps/risk/study:** Adds large `D` block inside patterned payload; study parser throughput and recovery.

## FILE: `4fd76de50257d0b344e2f16e49a55599f81ff536`
- **Purpose/role:** Nearly canonical PSK handshake seed with tiny field corruption.
- **Key bytes/config + deps/risk/study:** `localhost`, signature list, `test`, and alert tail; baseline regression seed for parser hardening.

## FILE: `4ffa9e70a35ac4498895e2affffb737de15ef719`
- **Purpose/role:** Shortened/trimmed hello with missing middle extension content.
- **Key bytes/config + deps/risk/study:** Ends soon after extension header; probes underflow in extension-length walkers.

## FILE: `50c2b735cac2d6eb10b967255971fe37a0e0ab3a`
- **Purpose/role:** Very short nonconformant fragment seed.
- **Key bytes/config + deps/risk/study:** Minimal bytes with isolated marker fields; validates graceful rejection for random fragments.

## FILE: `50fb58f79ed8657aa9733c4a77d73d7b51531dc4`
- **Purpose/role:** Hello variant with dense `I` padding and malformed extension continuation.
- **Key bytes/config + deps/risk/study:** Repeated `IIII...` blocks, partial lists; targets repeated-byte compression assumptions and parser edge checks.

## FILE: `516b1d568946a15a50027f4c87acb6c4e92c539e`
- **Purpose/role:** Input containing duplicated hello substreams inside one record train.
- **Key bytes/config + deps/risk/study:** Two similar handshake sections back-to-back; probes state-machine reinitialization and message boundary handling.

## FILE: `516d5fb5ac0878cb9913e8b90cf27d19670d0954`
- **Purpose/role:** Cipher-list stress seed with duplicated/variant ciphers in a compact frame.
- **Key bytes/config + deps/risk/study:** Dense suite IDs and odd extension markers; good for negotiation table bounds testing.

## FILE: `51be809ad8d27b2fdd62934f00f8467b1a1cb5be`
- **Purpose/role:** Numeric-plus-`S` flood mutation around otherwise structured handshake.
- **Key bytes/config + deps/risk/study:** Long `S` runs and embedded cert-like hashes; tests parser resilience to huge repetitive opaque fields.

## FILE: `51c33fbdf901f3e1fbfa49055baba369c687169f`
- **Purpose/role:** Large, high-entropy ClientKeyExchange-like payload seed.
- **Key bytes/config + deps/risk/study:** Contains very long random-like blob after extension headers; targets big-int/EC parsing and deep crypto input validation paths.

## FILE: `51fba8782abf0bab923ae66576981f000443a845`
- **Purpose/role:** Truncated near-valid flow with corruption concentrated near end.
- **Key bytes/config + deps/risk/study:** Has normal opening plus heavily mutated final verify/alert bytes; tests late-stage error paths.

## FILE: `534b7d49bf6ad62a55bd1253d38fccdf4d1c843f`
- **Purpose/role:** Long follow-up record payload seed after canonical hello.
- **Key bytes/config + deps/risk/study:** Includes large opaque segment (`test` + long random bytes); exercises post-handshake parsing and fragmentation.

## FILE: `53e5d9e895350908feea07222ded8c0b5c82438b`
- **Purpose/role:** Cipher/name-injection mutation (`oPKK-PKKt`) with broken extension chain.
- **Key bytes/config + deps/risk/study:** Corrupts identifiers and alters suite bytes; useful for strict parser validation.

## FILE: `546873ee88ff3bbf1c442a084ced3d5cd092c623`
- **Purpose/role:** Legacy-hash string injection (`SHA448`) into hello fields.
- **Key bytes/config + deps/risk/study:** Mutates host/extension bytes and terminates early; probes algorithm-name confusion and incomplete parse behavior.

## FILE: `547bc10140602a4470f8beb8bf76911b1f5fb415`
- **Purpose/role:** Minimal tiny fragment corpus item.
- **Key bytes/config + deps/risk/study:** Almost empty input; validates short-read guard paths.

## FILE: `5489a3d5781e16dcfc1ddfea1e91b43a55b6831b`
- **Purpose/role:** Repeated composite payload with duplicated long block structure.
- **Key bytes/config + deps/risk/study:** Two similar oversized patterned bodies; targets dedup/reparse logic and large-copy safety.

## FILE: `54ede67ce3d699a3fe103e37964b217e50b8b36a`
- **Purpose/role:** Multi-tail repetition of short records after normal hello.
- **Key bytes/config + deps/risk/study:** Repeated `16 03 03 00 1a` payloads; stress test for repeated message acceptance and state drift.

## FILE: `5668958be4dd0c8d8cdf60f07167ac9150ab51fb`
- **Purpose/role:** Patterned `J/T/E` filler with embedded hash-like bytes.
- **Key bytes/config + deps/risk/study:** Structured but synthetic body in extension-like area; study parser behavior on oversized printable runs.

## FILE: `5694716ee7bb47b630b52e054a1b6b9e4942eaea`
- **Purpose/role:** Repetitive control-byte stream likely for decoder loop stress.
- **Key bytes/config + deps/risk/study:** Long alternation of similar byte pairs; targets finite-state loop efficiency and malformed record rejection.

## FILE: `57120ffe67d2eb746b7c299ffa345b37a9579adb`
- **Purpose/role:** Deep-path seed with multiple subsequent records and repeated tails.
- **Key bytes/config + deps/risk/study:** Starts near-valid, then appends several similar chunks; good for regression of post-hello transitions.

## FILE: `577cf4c461f9137eb5339bc04401753c01d0dbca`
- **Purpose/role:** Slightly corrupted canonical handshake (`mocalhoct`) seed.
- **Key bytes/config + deps/risk/study:** Mostly valid layout with altered SNI; tests strict SNI parsing while preserving broad path coverage.

## FILE: `58abfe6c2b0b3ef8ff98223e782f65029b60e90e`
- **Purpose/role:** TLS1.3-style richer seed with key_share-like and extension-heavy content.
- **Key bytes/config + deps/risk/study:** Contains `13 02/13 03/13 01`, named groups, key_share-looking blob, and multiple encrypted records; strong integration seed for modern handshake paths.

## FILE: `591112e8eb9b92b800699152f2605c95803d582c`
- **Purpose/role:** Mixed binary/text short hello variant with malformed ASN.1-like bytes.
- **Key bytes/config + deps/risk/study:** Includes `Y332` and partial structures; targets parser tolerance to broken field lengths.

## FILE: `5916ddef88653bf290bd6f04dbb50874878f2049`
- **Purpose/role:** Near-valid seed with duplicated extension headers and slight truncation.
- **Key bytes/config + deps/risk/study:** Extension list appears repeated/overlapping; stresses duplicated extension handling.

## FILE: `59c67e19434f8f621a7e781ebbdceca0a1bdd22d`
- **Purpose/role:** Legacy algorithm-name injection (`LAC-NULL`) into SNI-like bytes.
- **Key bytes/config + deps/risk/study:** Mostly canonical otherwise; useful to verify rejection paths for malformed/insecure labels.

## FILE: `59e6bb0d8dd416aeb0a3b66cd96102e3ed3b048f`
- **Purpose/role:** Mixed-text mutation (`l99ITEB99`) with midstream record corruption.
- **Key bytes/config + deps/risk/study:** Breaks extension encodings and inserts random delimiters; targets parser resilience to internal record splits.

## FILE: `5a7d7e349a314aeda7f137e5ccf8efeb18736181`
- **Purpose/role:** RSA-PSK keyword mutation with null-heavy payload.
- **Key bytes/config + deps/risk/study:** `RSA-PS` plus zeroed extension vectors; tests legacy branch behavior and empty-list handling.

## FILE: `5ad572cf1287547ddd935e13f3946661dfd17216`
- **Purpose/role:** Corrupted hello with altered host and truncated follow-up records.
- **Key bytes/config + deps/risk/study:** `kokalhost`, broken tail; probes robust termination on malformed continuation.

## FILE: `5af2e1833fa9c529efbf4099782b405317871578`
- **Purpose/role:** Similar to `490f...`/`5a7d...` RSA-PSK-style invalid seed.
- **Key bytes/config + deps/risk/study:** `NULL` and `RSA-PS` tokens with abrupt end; emphasizes defensive parsing for legacy hints.

## FILE: `5af9087514a94b3c6c6acbf1eb2c6da95a980a56`
- **Purpose/role:** Extension/cipher list mutation with repeated `0x13`-like values.
- **Key bytes/config + deps/risk/study:** Uses unusual suite vector and truncated final records; targets list cardinality and bounds checks.

## FILE: `5b657417cd22029ad24d289df3069dd2f2e5d96a`
- **Purpose/role:** Patterned `J/E` filler corpus case with oversized structured body.
- **Key bytes/config + deps/risk/study:** Similar large opaque-field stress as sibling seeds; useful for allocation and scanning performance checks.

## FILE: `5b762764f35624217ebee51db1a38f2985e5aeef`
- **Purpose/role:** Cipher-list mutation with duplicated suite chunks and odd extension flags.
- **Key bytes/config + deps/risk/study:** Dense suite IDs plus abnormal extension encodings; tests parser normalization of repeated values.

## FILE: `5baccd38a58e7c2a7a327c9fbac082a65249ee16`
- **Purpose/role:** Small structured seed with altered `test` token (`uest`) and truncated tail.
- **Key bytes/config + deps/risk/study:** Compact but mostly shaped like hello; good for short-path sanity around name/length checks.

## FILE: `5bee615df09cdbd162ee65c3acfec745e4c3f9f5`
- **Purpose/role:** Near-canonical hello with tiny protocol-field perturbation.
- **Key bytes/config + deps/risk/study:** Minor record/version anomalies around `test`; exercises tolerant-vs-strict parser paths.

## FILE: `5c22c9458ebc60717f1196c4bf47cbfbfa117740`
- **Purpose/role:** Mutated seed with early corruption near extension and truncated data.
- **Key bytes/config + deps/risk/study:** Ends around `test`/alert region; targets error cleanup on partial message.

## FILE: `5c3fa3dd861f28647c087d365e26290c09748547`
- **Purpose/role:** Opaque-field stress with `utcTime`/`DSAPrivateKey` string artifacts.
- **Key bytes/config + deps/risk/study:** Large mixed printable blocks in binary structure; probes parser assumptions about certificate-like content.

## FILE: `5c58c38748fbe10ebc0218cc51f7288f747c54d3`
- **Purpose/role:** TLS1.3-style rich seed with long key_share-like data.
- **Key bytes/config + deps/risk/study:** Extensive extension set + large EC point-like payloads; valuable for deep modern-handshake coverage and big input validation.

## FILE: `5ca805da6fd9587da185f19bdc3c02d0a38a376e`
- **Purpose/role:** Nonstandard frame with short binary control fields.
- **Key bytes/config + deps/risk/study:** Looks like malformed record headers and tiny payload; checks hardening of top-level record dispatcher.

## FILE: `5ce9aba1944b5990279309e4a8813b25d49dd654`
- **Purpose/role:** Mostly valid hello with modified payload lengths and shortened encrypted chunk.
- **Key bytes/config + deps/risk/study:** `test` present but following data shorter/shifted; targets length-validation across nested structures.

## FILE: `5cfdd0d2e6563f91e9c958d30f83e47f455d850b`
- **Purpose/role:** Repetition-heavy tiny-record barrage after hello.
- **Key bytes/config + deps/risk/study:** Many recurring `16 03 03 00 0a` snippets and altered hostname token; stresses repeated alert/message processing loops.

## FILE: `5d93b9df199505e962ad0807d382669e8d1e00a7`
- **Purpose/role:** Numeric and long-run filler seed targeting integer and scanning paths.
- **Key bytes/config + deps/risk/study:** Huge blocks of `0/2/U/C`; likely overflow/perf probe in field parsing.

## FILE: `5da3c807d393967b358f9474d2129fb02589a64e`
- **Purpose/role:** Short repeated-record pattern with tiny variations.
- **Key bytes/config + deps/risk/study:** Repeats `16 03 03 00 0a` with altered follow bytes; targets record-loop safety and consistency checks.

## FILE: `5da8daa9e00605702ef3f51055f081b10a3a6a7a`
- **Purpose/role:** Canonical hello with whitespace/tab-like byte injection in cipher/extension area.
- **Key bytes/config + deps/risk/study:** Mostly valid sequence but polluted middle bytes; tests parser handling of unexpected control characters.

## FILE: `5dad55170adf30a46e11eec1e7241666e10fe7e3`
- **Purpose/role:** Concatenated duplicate handshake flow in one file.
- **Key bytes/config + deps/risk/study:** Two near-identical full sections plus repeated `test`/opaque payload; strong for state reset and duplicate-message handling.

## FILE: `5e1e37f867f46ba3b34692a91a585f250de2718a`
- **Purpose/role:** Deep-path seed with long encrypted-like continuation and repeated endings.
- **Key bytes/config + deps/risk/study:** Full hello then large data and repeated trailing records; useful for memory lifetime and sequence integrity checks.

## FILE: `5e32bf7109d7790290d43bf2253a1f4550c19664`
- **Purpose/role:** ECDHE-PSK label mutation with slight extension corruption.
- **Key bytes/config + deps/risk/study:** Token `3IPEMD883` and altered extension bytes; checks strict algorithm parsing in near-valid flow.

## FILE: `5e3a03f2708897c6274bbd021a00604a25295b1f`
- **Purpose/role:** Large mixed filler plus cert/hash-like tokens for parser stress.
- **Key bytes/config + deps/risk/study:** Extensive `J` blocks and embedded hash strings; targets large opaque-field traversal safety.

## FILE: `5ec43457284cabe4598f114357aae15d8f0031f3`
- **Purpose/role:** Corrupted extension-map seed with duplicated/overlapping headers.
- **Key bytes/config + deps/risk/study:** `localllst` and malformed extension continuations; probes extension iterator robustness.

## FILE: `5f367cdb5e9fedc498a532b99400cf490c0077c6`
- **Purpose/role:** Highly structured cipher/extension matrix seed (more grammar-like than random).
- **Key bytes/config + deps/risk/study:** Broad cipher suites + signature/group lists, custom ordering; good for combinatorial negotiation coverage and parser cross-field consistency checks.

## FILE: `5f6337f68cef83eb25e95d5d51929d4081841b1d`
- **Purpose/role:** Hostname typo plus short-tail mutation.
- **Key bytes/config + deps/risk/study:** `localhort`, partial trailing alert bytes; validates cleanup on malformed but near-valid input.

## FILE: `5f64eecef5da42a40d9933a9346d0c67abd933fc`
- **Purpose/role:** Near-valid hello with targeted corruption in signature_algorithms and record tail.
- **Key bytes/config + deps/risk/study:** Contains `LEG`/misaligned fields and short trailing record; tests branch hardening for partially valid vectors.

## FILE: `5fdc95198c5ade44344ad04b5f0e6bb1e94fb924`
- **Purpose/role:** TLS1.3-style minimal complex seed with unusual extension bytes.
- **Key bytes/config + deps/risk/study:** Includes `0x1301/1302`-like markers and sparse extension table; useful for modern-path rejection robustness.

## FILE: `6004d983e0885feceb731046282630dae5ebb45c`
- **Purpose/role:** Corrupted TLS1.3-like seed with keyword insertion (`RSA-PS`).
- **Key bytes/config + deps/risk/study:** Mixes modern and legacy hints in same input; tests protocol-version/cipher cross-validation.

## FILE: `605be9be0b474f834de89603a08ce717959916bb`
- **Purpose/role:** Small malformed control frame.
- **Key bytes/config + deps/risk/study:** Short header-like bytes and sparse payload; targets top-level framing guards.

## FILE: `60c898abe5e3b338e2948236904a497405fad6c3`
- **Purpose/role:** Legacy label mutation (`MAC-NUNN`) in otherwise standard hello.
- **Key bytes/config + deps/risk/study:** Good regression seed for algorithm-name validation without losing baseline handshake structure.

## FILE: `60f8145416b05aa4789c6fdb2ba7b367d179d796`
- **Purpose/role:** Mostly valid flow with targeted alterations in extension ordering and payload bytes.
- **Key bytes/config + deps/risk/study:** Preserves deep path while mutating key bytes (`testA` block altered); useful for differential parser checks.

## FILE: `60fd031de5ec103b2276b915a2ad5c607e9c073e`
- **Purpose/role:** Pattern-filler seed with repeated `go...` motifs and malformed record headers.
- **Key bytes/config + deps/risk/study:** Tries parser resync after noisy printable runs; study robustness of record boundary recovery.

## FILE: `614911b6293aa4709f82b15aacd45664d9455216`
- **Purpose/role:** Strongly corrupted short hello with altered suite/extension bytes.
- **Key bytes/config + deps/risk/study:** Inserts unusual control values into core lists; targets strict bounds and enum validation.

## FILE: `61b3d6ae0f42df31c9cc57dd7839993a58f4b344`
- **Purpose/role:** Large repeated-`Q/E` opaque field stress seed.
- **Key bytes/config + deps/risk/study:** Similar long filler strategy as other bulk corpus files; tests memory handling and parse-time scaling.

## FILE: `61cb52b0c50de8266a9c2d8b80367d1c8cf87a7b`
- **Purpose/role:** Near-valid handshake with mid-field corruption near cipher list and host location.
- **Key bytes/config + deps/risk/study:** Maintains enough structure for deep path then perturbs key offsets; useful for subtle boundary bugs.

## FILE: `6211f3f29914cd6bf3a3f38e495265eab85494bf`
- **Purpose/role:** Canonical-ish seed with minor list corruption and preserved follow-up records.
- **Key bytes/config + deps/risk/study:** Good baseline mutant for regression around extension parsing and alert handling.

## FILE: `626119311e64ed958604f96fbc417069bdaf4924`
- **Purpose/role:** Repeated-cipher-value mutation (`0x13` runs) and shortened tail.
- **Key bytes/config + deps/risk/study:** Targets dedup/count logic in cipher processing and extension bounds.

## FILE: `6279c8be83cedb95a73c73bce9f1fd3f0ce009f5`
- **Purpose/role:** Algorithm-name text injection (`SHE-DSSS`) with otherwise normal hello.
- **Key bytes/config + deps/risk/study:** Checks parser behavior on invalid labels while keeping path depth.

## FILE: `62a22f75e1e73d49b099c709e5f62870a930ccac`
- **Purpose/role:** Truncated/garbled hello with malformed host and extension header.
- **Key bytes/config + deps/risk/study:** Useful for testing mid-parse abort safety and error-code stability.

## FILE: `62df67040426ed151c6f4f37921700cff22255b4`
- **Purpose/role:** Repetitive small-record matrix seed with alternating tiny variations.
- **Key bytes/config + deps/risk/study:** Many `16 03 03 00 0a` units plus occasional longer forms; stresses loop control and parser jitter tolerance.

## FILE: `6307eedf3b5904bf2eab07f7a695b5f475fe415a`
- **Purpose/role:** Heavily corrupted hello header with malformed host/cipher fields.
- **Key bytes/config + deps/risk/study:** `locQQhost` and odd signature vector; tests early parser rejection and branch hardening.

## FILE: `6368991cc98cd4ab8029e547833cf56f08c1a740`
- **Purpose/role:** Numeric-extreme seed with long `D` padding and inflated counters.
- **Key bytes/config + deps/risk/study:** Uses max-like integers and repetitive body; targets size arithmetic and parser throughput.

## FILE: `63d4c95a359b74b5164f2deb77c12e4d14e53c3a`
- **Purpose/role:** Tiny malformed handshake fragment.
- **Key bytes/config + deps/risk/study:** Short record with minimal fields; validates parser resilience to undersized first message.

## FILE: `63ed510f47cc8877c38cc7f98f08fb68f630b759`
- **Purpose/role:** Numeric/`R/C` patterned bulk seed with sparse valid framing.
- **Key bytes/config + deps/risk/study:** Emphasizes long opaque runs and huge counts; checks DoS-style parsing resilience.

## FILE: `64304033a0aa471065f4a7a3fd679aae2abc97b4`
- **Purpose/role:** Valid hello prefixed by large zero-padding region.
- **Key bytes/config + deps/risk/study:** Tests ability to reject or safely handle leading garbage before protocol-like bytes.

## FILE: `64c45f5746bc642fe072f0cd153bb1d72053e6d3`
- **Purpose/role:** Structured mutation with long `K` runs and repeated hash-like segments.
- **Key bytes/config + deps/risk/study:** Similar to `440bb...`; probes extension length and repeated opaque field handling.

## FILE: `64f42d60c443667ec1a9fbc88d8047e195b82a84`
- **Purpose/role:** Near-valid handshake with slight identifier corruption.
- **Key bytes/config + deps/risk/study:** `lohalhost` and mostly intact tail; good for subtle parsing diff tests.

## FILE: `651ecdc2f3d27b04ebe593faf2dd19d8b1445811`
- **Purpose/role:** Pattern-heavy printable mutation around cert/hash strings and long null pads.
- **Key bytes/config + deps/risk/study:** Mixes `- / i / q` runs with hash-like fields; targets parser robustness under semi-structured noise.

## FILE: `653272e0864465d4ab2e017964ef1a374a38fc2d`
- **Purpose/role:** Corrupted cipher bytes and extension list with mostly valid framing.
- **Key bytes/config + deps/risk/study:** Useful for negotiation-list validation and malformed enum handling.

## FILE: `666cfc2f35b0941cc7ca2c5abf874c363472808d`
- **Purpose/role:** Extremely short malformed record header.
- **Key bytes/config + deps/risk/study:** Tests earliest parser guard rails.

## FILE: `66857c67639978120a566dfbd45fd60838bdcc36`
- **Purpose/role:** DSA-keyword mutation with large integer-like tail.
- **Key bytes/config + deps/risk/study:** Contains `DSAPrivateKey` fragments and `18446744073709551615`; overflow and textual artifact stress.

## FILE: `669969629ab361f5fad9115d865173350c9506ee`
- **Purpose/role:** Record/version corruption plus hash-name injection (`SHA350`) in data path.
- **Key bytes/config + deps/risk/study:** Mixes near-valid handshake and malformed follow-up; tests version checks and robust continuation failure.

## FILE: `66a1342ec2c34088ce9c1295eb0c558e5d297a33`
- **Purpose/role:** ECDHE-PSK label typo mutation with short tail.
- **Key bytes/config + deps/risk/study:** `lECEHE-PS` + altered list bytes; checks parser strictness on negotiated method labels.

## FILE: `66b8fe5b92da19a4f11cfbcc67ea57dd21499eff`
- **Purpose/role:** Hash-label mutation (`SHA222`) in mostly standard hello.
- **Key bytes/config + deps/risk/study:** Good for algorithm-string rejection without losing broader path coverage.

## FILE: `66d7ecd76a315842dcad6cd233dd2391daaee390`
- **Purpose/role:** Minimal random fragment.
- **Key bytes/config + deps/risk/study:** Pure short fuzz bytes; ensures safe fail-fast behavior.

## FILE: `673e05639f1c6ab51c7505e8ee81bae2cd4550a8`
- **Purpose/role:** Rich cipher-list corpus entry with broad suite coverage.
- **Key bytes/config + deps/risk/study:** Includes many suite IDs and EC params; useful for combinational negotiation path exploration and bounds checks.

## FILE: `68203943df9aa9239bfb63cbdab8207396823589`
- **Purpose/role:** Host/cipher corruption seed with repeated numeric blocks.
- **Key bytes/config + deps/risk/study:** `oocalsoht` and repeated decimal sequences; probes parser on odd text + binary mixing.

## FILE: `683845a173776e018483218e7fa6355c5437aca1`
- **Purpose/role:** Multi-record complex seed with repeated large encrypted-like blocks.
- **Key bytes/config + deps/risk/study:** Contains duplicated substantial payload segments and suite list; strong for deep-state and memory stress.

## FILE: `68a32c26c9a380a15641752d2ccc1c92e50dd973`
- **Purpose/role:** Hash-name mutation (`LUGACSHJ448`) with corrupted signature list.
- **Key bytes/config + deps/risk/study:** Tests algorithm parsing and partial vector recovery.

## FILE: `68c6e2d63c2301e3f8bc9aee4f108dc86de927b2`
- **Purpose/role:** Structured random seed with binary-table-like internals and long `1` runs.
- **Key bytes/config + deps/risk/study:** Appears to target parser assumptions about extension block regularity.

## FILE: `68d48196bc8fa2933c20a19de0d78d7359a9f358`
- **Purpose/role:** Corrupted-host near-valid hello variant.
- **Key bytes/config + deps/risk/study:** `lggalhost` and altered extension bytes; good for hostname parsing edge handling.

## FILE: `68e3627946e5576ec05ea8e87b5856b6bb8854ce`
- **Purpose/role:** Hyphen-run filler seed with long repeated separators.
- **Key bytes/config + deps/risk/study:** Large opaque punctuation blocks; stresses scanning and skip logic in parser pipelines.

## FILE: `691203496af4e698ac3aaa10a94f6dd07498a646`
- **Purpose/role:** Tiny malformed fragment with repeated `h` bytes.
- **Key bytes/config + deps/risk/study:** Boundary-condition input for short-buffer error paths.

## FILE: `692fa70a511d3f8ec813dbdaf3d4a5acc74d5d87`
- **Purpose/role:** Very large TLS-like seed with repeated substructures and many copied segments.
- **Key bytes/config + deps/risk/study:** Has extensive recurring blocks and duplicated tables; targets allocator pressure, dedup logic, and parser loop efficiency.

## FILE: `695f3f1145883d0b9bdc5a7368ceb12b3de0733f`
- **Purpose/role:** Multi-tail repeated-record mutation focused on post-hello handling.
- **Key bytes/config + deps/risk/study:** Replays similar short records with slight payload changes; good for state consistency under repeated messages.

## FILE: `69c037e99fd2bbca003d165a6e5bbceda8883813`
- **Purpose/role:** Corrupted suite-name (`lSUITEB00`) and mixed legacy values.
- **Key bytes/config + deps/risk/study:** Targets algorithm negotiation parser with malformed identifiers.

## FILE: `69c3fab4a9ea9073b3bc3a1505b90124567f073a`
- **Purpose/role:** Hostname/domain mutation (`furr.rorg`) with altered extension payload.
- **Key bytes/config + deps/risk/study:** Near-valid framing with changed SNI and corrupted tail; useful for SNI validation and late parse errors.

## FILE: `69cc094a84cd5985e2a65db0833d6b30a5bf1804`
- **Purpose/role:** Structured random hello with malformed version/order fields.
- **Key bytes/config + deps/risk/study:** Mixed record/version bytes plus textual inserts; probes strict protocol-version enforcement.

## FILE: `69ed410d92d464e7805a460f3c32b0e751313d52`
- **Purpose/role:** Numeric/filler bulk stress seed similar to `63ed...`.
- **Key bytes/config + deps/risk/study:** Long repeated digits and `C` runs; tests performance and overflow defenses.

## FILE: `6a39fc4ba6f2ec1573f21bf5b9ba98734f00d667`
- **Purpose/role:** ECDHE-PSK label mutation with algorithm-string corruption.
- **Key bytes/config + deps/risk/study:** Includes `7IPEM777D`; checks parser resilience to malformed textual algorithm artifacts.

## FILE: `6ab3d7315ec2f18c0d5f2c9398ff738c3f59b6db`
- **Purpose/role:** Large mixed-format seed combining handshake-like sections and huge repeated tails.
- **Key bytes/config + deps/risk/study:** Contains many duplicated structures and `S` floods; strong for state-machine, allocation, and truncation-edge testing.

## FILE: `6af1cc9d541dd0ec4e88a9e05518b7907a663536`
- **Purpose/role:** Repetitive tiny-record corpus item (similar family to `458f...`).
- **Key bytes/config + deps/risk/study:** Many short `16 03 01` fragments; stress record fragmentation and parser loop behavior.

## FILE: `6b0b93db73cbc9f57b523468a0485c8661f370c7`
- **Purpose/role:** Highly malformed mixed binary stream with repeated control opcodes.
- **Key bytes/config + deps/risk/study:** Non-hello structure with many repeated `0x10`-like fields; targets low-level decoder hardening and resilience to garbage.

## FILE: `6b15406844c43ddad83f347aba2edaf41d14e37d`
- **Purpose/role:** TLS1.3-like short seed with heavy byte-pattern injection.
- **Key bytes/config + deps/risk/study:** Repetitive `0x02` patterns in extension block; tests list parsing and anti-hang behavior.

## FILE: `6b3f17513b932b817eb84c2b57617398d006a129`
- **Purpose/role:** Hostname typo and algorithm vector mutation with short tail.
- **Key bytes/config + deps/risk/study:** `localho6t5` + slight list corruption; validates graceful parse failure.

## FILE: `6bcf2b7a4d318bf559470e0376ec31c824614499`
- **Purpose/role:** Repeated extension-block replay seed.
- **Key bytes/config + deps/risk/study:** Multiple duplicated signature/ext vectors and repeated short records; targets duplicate-extension and repeated-message handling.

## FILE: `6c995be60be32d9a8a8669cb674f72fdee06e5e4`
- **Purpose/role:** ECDHE-PSK/RIPEMD mutation with mostly normal framing.
- **Key bytes/config + deps/risk/study:** Textual algorithm substitutions; checks strict validation of declared algorithms.

## FILE: `6ca8f22918fdf5630ae49939226cc5abebd12eac`
- **Purpose/role:** Tiny malformed fragment.
- **Key bytes/config + deps/risk/study:** Minimal random bytes for early failure path coverage.

## FILE: `6d0c8fbc2ca5c5ba7eee8093beccacd5a42f11a0`
- **Purpose/role:** Legacy-name mutation (`LUGACYost`) with near-empty algorithm vectors.
- **Key bytes/config + deps/risk/study:** Null-heavy body and malformed list lengths; tests sparse input handling.

## FILE: `6d7240bff61a26f072a7f087273d42d3df61299d`
- **Purpose/role:** Mostly valid handshake with one-byte corruption in opaque payload.
- **Key bytes/config + deps/risk/study:** Good for subtle robustness/regression checks near deep parse regions.

## FILE: `6d9da8dd897f4b2f4b7355426ec013627a984866`
- **Purpose/role:** Repetition-heavy `Q/4` filler seed with large opaque fields.
- **Key bytes/config + deps/risk/study:** Targets memory and loop behavior on huge repetitive contents.

## FILE: `6df279708d31760865fab0417581c9c0c016407d`
- **Purpose/role:** Truncated hello with `RSA-PSK` token near tail.
- **Key bytes/config + deps/risk/study:** Tests legacy-branch checks plus EOF handling.

## FILE: `6e9ad81d62038de17a7fb8f9bc328bde9331e5d7`
- **Purpose/role:** Very short malformed control-like fragment.
- **Key bytes/config + deps/risk/study:** Ensures parser fails safely on non-handshake starts.

## FILE: `6ea2c9676d4976b454a276824ebf2bb412410d9e`
- **Purpose/role:** Corrupted suite/extension seed with partial normal framing.
- **Key bytes/config + deps/risk/study:** Mismatched small vectors in hello; good for list length and enum validation.

## FILE: `6ee1fea574257721235288ea9039b1425826b832`
- **Purpose/role:** Suite-name mutation (`lSNIUEB54`) and altered pre-master-like tail bytes.
- **Key bytes/config + deps/risk/study:** Exercises parser strictness for cipher labels and malformed follow-up payloads.

## FILE: `6f2ed6585654c0f6369a81886d4c7cb3c963028f`
- **Purpose/role:** Max-int + repetitive character flood (`r/d`) seed.
- **Key bytes/config + deps/risk/study:** Targets integer overflow and large-run scanning performance.

## FILE: `6f5b8c541859ebda4215774f36dab79f397fd059`
- **Purpose/role:** Self-referential/re-embedded record fragments in one stream.
- **Key bytes/config + deps/risk/study:** Nested-looking `16 03 0...` sequences and duplicated headers; stress parser resynchronization and recursion-like logic.

## FILE: `6f87aa12fa5376581f3881cc9a0df3d4630e2790`
- **Purpose/role:** Patterned filler with cert OID-like insertion.
- **Key bytes/config + deps/risk/study:** Mixes long `y` runs and `N6gOEN...` strings; tests parser under semi-structured garbage.

## FILE: `706755d11d5886b5b2593fa244935ac5d0539ba7`
- **Purpose/role:** Large filler seed with `NONE`/OID-like strings and extensive zero regions.
- **Key bytes/config + deps/risk/study:** Designed to probe parser behavior on giant opaque fields and sparse metadata.

## FILE: `70d6e587dd9d3285fa5ea65183a7d0cb9b34f868`
- **Purpose/role:** Numeric-extreme and repeated-block seed with duplicated long patterns.
- **Key bytes/config + deps/risk/study:** Max-value counters + long `w/g` runs; overflow and DoS-resilience probe.

## FILE: `713a551ece9fa70e74a14e5d868607e2dcfddc03`
- **Purpose/role:** Separator-heavy filler mutation with embedded hash-like fields.
- **Key bytes/config + deps/risk/study:** Long `-`/`G` runs and huge padding; tests parser throughput and defensive limits.

## FILE: `7141ae812d3ab71adfa65dcf5699e865ad86aefc`
- **Purpose/role:** Aggressive field-splicing mutation across repeated partial headers.
- **Key bytes/config + deps/risk/study:** Interleaves many partial `01.3.14...` segments and huge numbers; targets desync handling and bounds checks.

## FILE: `720ea404cdc7f6f095202f6659a7345db278d929`
- **Purpose/role:** Corrupted host/suite seed with partial extension damage.
- **Key bytes/config + deps/risk/study:** `qocalnoqt` and invalid extension bytes; validates robust parser rejection.

## FILE: `7225a554c6299c46faf101edec5b8036b3909057`
- **Purpose/role:** Tiny malformed record snippet.
- **Key bytes/config + deps/risk/study:** Early fail-fast guard coverage.

## FILE: `723c82c8a62d79b9873d96b424636815ffeba5dd`
- **Purpose/role:** Huge `E`-run filler seed in structured hello envelope.
- **Key bytes/config + deps/risk/study:** Opaque field amplification for memory/copy stress and runtime limits.

## FILE: `7287ffc6c5f0d1f6793eb7f50773aa82a4efb286`
- **Purpose/role:** Printable `T/U/X/Y` patterned seed with duplicated internal blocks.
- **Key bytes/config + deps/risk/study:** Multiple repeated binary-table sections; targets repeated parse paths and offset safety.

## FILE: `738e429269ad5826ea8d6da32aee8671754b4fd7`
- **Purpose/role:** Suite-name typo mutation (`lSUITIB19`) with partial tail.
- **Key bytes/config + deps/risk/study:** Near-valid frame useful for strictness checks on algorithm identifiers.

## FILE: `740ff720a09686c258e9a77bf7973adba90fdddf`
- **Purpose/role:** Deep-path repeated-tail seed similar to `57120f...`.
- **Key bytes/config + deps/risk/study:** Valid hello + long payload + repeated short records; strong for state consistency and memory lifetime bugs.

## FILE: `741dfd651e57e9410ed8a93df6ca3ce0f602bf10`
- **Purpose/role:** Same deep-path family, with giant repeated `0x0b` section in payload.
- **Key bytes/config + deps/risk/study:** Specifically stresses decompression/scan loops over long repeated bytes before normal tail parsing.

## FILE: `7459d46e9d2e0dd4ede29783fcdd4d85c5bd2ef7`
- **Purpose/role:** Repeated tiny-record storm with many identical payload markers.
- **Key bytes/config + deps/risk/study:** Dense recurrence of one fragment value; likely crafted for loop and saturation behavior testing.

## FILE: `7460fbb9842a1b83650635f4682286385e5fc011`
- **Purpose/role:** Near-valid handshake with reordered signature algorithms and slight version mutation.
- **Key bytes/config + deps/risk/study:** Preserves full path while perturbing critical lists; good regression seed for strict parsers.

## FILE: `748b029098e8c8a6871c8d5e5c57f111852866a9`
- **Purpose/role:** Corrupted ECDHE-PSK label + duplicate/truncated record splice.
- **Key bytes/config + deps/risk/study:** Mixed valid and broken chunks in one stream; targets parser recovery and duplicate-message handling.

## FILE: `74c7c97cc1695a7676c2483a869b01dcf44e09f0`
- **Purpose/role:** Canonical-seeming handshake with targeted corruption in middle and tail payloads.
- **Key bytes/config + deps/risk/study:** Very long altered opaque bytes and malformed endings; good for deep parser robustness, especially late-stage bounds and alert paths.

**Study note across this group:** these inputs are corpus seeds, not executable logic; they depend on the `gnutls_psk_server_fuzzer` harness and GnuTLS TLS record/handshake parsing code. High-value review points are length-field trust boundaries, repeated-record loop limits, extension vector validation, and state reset between concatenated or replayed record sequences.

