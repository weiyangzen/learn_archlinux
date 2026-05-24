# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/b3f74b2cd6a6ff7a730fea72801addc212c0d12a

Source group: `group-026579-78474e1607e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `74f07431a72bddc58ec75a409adce435d49f2227`
- **Purpose:** Corpus seed for extreme TLS record-fragment repetition (`16 03 03 ...`) to stress PSK server record-loop/state handling.
- **Notables / integration / risks:** Long runs of near-identical short records with suspicious length/value pairs; consumed by `gnutls_psk_server_fuzzer` TLS record + handshake parser; high risk for O(n²) loops, counter overflow, or stuck state transitions.

### `7549a9bb7ee1d9dde6ace1b413fae4eb104b4d4f`
- **Purpose:** Mutated TLS ClientHello/handshake with mixed TLS1.2/1.3 artifacts.
- **Notables / integration / risks:** Duplicated/contradictory extensions, odd key-share/signature blocks, malformed lengths; exercises extension dispatch in PSK mode; risk of bounds/length desync and parser confusion.

### `76f0d6beecef925e7566ddc5b6a98be0d48e564f`
- **Purpose:** More complete multi-record handshake trace including follow-on encrypted/app records.
- **Notables / integration / risks:** Contains SNI `localhost`, key-share-like blob, and trailing `17 03 03` data; touches record layer + handshake + post-handshake state; risk of incorrect epoch/state transitions.

### `771988f491bdc79f0cef7d33df6db87149cf3dcd`
- **Purpose:** ASCII-heavy “zeroized” ClientHello skeleton.
- **Notables / integration / risks:** `000...` fields, malformed cipher/extension lengths, partial valid markers (`1616`); tests robustness to numeric-text payloads in binary fields; risk: unchecked conversions and malformed vector parsing.

### `77274d5336ed12694190c96e1523e4188a986d02`
- **Purpose:** Structured fuzz seed with long patterned extension payload.
- **Notables / integration / risks:** Repetitive `z/o/g` text blocks inside extension area; targets extension length accounting in PSK path; risk of over-read/over-skip when nested lengths disagree.

### `773acc4f6b97c73739c7118f9864662530a00dc9`
- **Purpose:** Non-conformant mostly-binary blob probing non-happy-path decoding.
- **Notables / integration / risks:** Repeating `V`/integer-like fields and sparse control bytes; likely reaches early reject/error paths; risk in defensive parsing and cleanup logic.

### `77506693fc5c59ab0fc853208b448cfc5de05393`
- **Purpose:** ClientHello variant with altered cipher naming/suite metadata.
- **Notables / integration / risks:** Contains text `ECDHE-PSK`, mutated hash label `88PEMD883`; exercises cipher-suite filtering + extension parse; risk of string/ID mismatch handling bugs.

### `77c038879fde99e1acc4c3d5609483abe67127fd`
- **Purpose:** Large padded ClientHello with duplicated long patterned regions.
- **Notables / integration / risks:** Massive `0`/`E` stretches and repeated hex-ish IDs; stresses input-size handling and repeated extension scanning; risk of memory/CPU blowups.

### `77d88ffd69122f38f9703a1f297eb90a6fe7b474`
- **Purpose:** Near-valid handshake with subtle field corruption.
- **Notables / integration / risks:** Hostname typo (`nncanhnst`), altered signature algorithm vectors, final alert/app bytes; useful for semantic rejection paths; risk of partial-accept state bugs.

### `78ef76a54ba48ea0d30126b33e76b16e008265cb`
- **Purpose:** Similar to baseline PSK hello with targeted corruption in sig-alg and follow-up record.
- **Notables / integration / risks:** Valid-ish SNI plus malformed later records; integration hits both initial parse and continuation handling; risk of trusting earlier validity too much.

### `79d4fdb39a96a495c35bdcf9f1611e77e7e530b3`
- **Purpose:** Record-flood seed (short TLS records repeated many times).
- **Notables / integration / risks:** Dense `16 03 03 00 0a` pattern with repeated body tokens; targets loop bounds and record reassembly assumptions; risk of parser starvation/DoS.

### `79dabb6633a5b1d7a4a8cd1c31b048b5a8479614`
- **Purpose:** Same flood family with sporadic in-stream token mutation.
- **Notables / integration / risks:** Mostly repeated records with a few mid-stream byte flips (`&`, reordered marker bytes); checks resilience to tiny drift amid bulk repetition; risk of latent state desync.

### `7ac1ba1f2718e484b0956b198532c04d906f0c72`
- **Purpose:** Semi-valid hello plus oversized repeated plaintext trailer.
- **Notables / integration / risks:** Repeated `P...` payload after handshake fragments; stresses post-hello data handling on PSK server; risk of unexpected data accepted in wrong phase.

### `7ac8224cb6de49228ba18dac7a2280b8a9d3d4bf`
- **Purpose:** Hello with explicit key-share/public-key block mutation.
- **Notables / integration / risks:** Contains EC point-like `A...` payload and malformed follow-up records; exercises key exchange parser; risk in key-share length validation.

### `7ae87833d006e4c87b65a4e79e1cafe3295724b3`
- **Purpose:** Baseline-like ClientHello with hostname mutation.
- **Notables / integration / risks:** `loeelhose` SNI typo, otherwise standard extension layout; targets semantic host parsing edge cases; low structural novelty, good differential reject case.

### `7b92f4cf9cdc02d9b1002bcee46d374e89fdece6`
- **Purpose:** Extension-amplification seed with many repeated tiny extensions.
- **Notables / integration / risks:** Long chains of `15 00 05 01...`-like repeated fields; stresses extension iteration and cumulative length accounting; risk of integer accumulation issues.

### `7c13cf899c404da3f79132b9983b443bc5673b20`
- **Purpose:** Header/cipher mutation with truncated tail.
- **Notables / integration / risks:** ClientHello-like start then abrupt malformed end bytes; exercises short-read/error unwind paths in PSK parser.

### `7c5fd7f8ff0d501b04f9b6fdaaa73f373ba4ef73`
- **Purpose:** Highly malformed length fields around extensions.
- **Notables / integration / risks:** Inconsistent extension sizes (`�f`, `�~`) and broken vectors; probes strict bounds checks; strong candidate for parser panic paths.

### `7cf0d411c064ddd1da8ac0c93d1582adc4dd5071`
- **Purpose:** Tiny minimal malformed fragment.
- **Notables / integration / risks:** Very short record with partial extension-like bytes; ensures harness catches ultra-short nonconformant inputs; risk mostly in early length guards.

### `7cfe3528ad6fcc549151d15b92ee0d271184170a`
- **Purpose:** Cipher-list heavy hello with odd extension duplication.
- **Notables / integration / risks:** Mixed suite IDs and unusual extension map; targets cipher filtering + extension parser interaction; risk of invalid-suite fallback behavior.

### `7d814e02f0e39dea223948e19404fddb034d58d0`
- **Purpose:** ASCII-template seed with giant patterned body and counter-like fields.
- **Notables / integration / risks:** Includes `73709551615`/`NORM...` strings and long repeated blobs; stresses text-in-binary parsing assumptions and large-field handling.

### `7d8650a84245a52fe7cbc0e8dc653d0704b47c69`
- **Purpose:** Same template family with `B`-filled payload.
- **Notables / integration / risks:** Repeated identifier substrings plus huge `B...` runs; integration path is hello decode + extension traversal; risk of large-memory copies.

### `7d9c72365a30ea2349dbc9759066cb4ea1fbc436`
- **Purpose:** Near-valid hello with small semantic corruptions and trailing garbage.
- **Notables / integration / risks:** SNI length oddity, `qest` instead of `test`, appended `i` block; good for “almost valid then break” state transitions.

### `7eb70b6bd57f80bbd114718cfc5baa0ce30c8fb2`
- **Purpose:** Hostname typo variant in otherwise baseline corpus.
- **Notables / integration / risks:** `leeelhose` and mostly standard suite/ext set; validates reject-path determinism.

### `7ef8a8861d891d2dccf11261f695d1f5f7bf58a8`
- **Purpose:** Very short malformed TLS-like frame with sparse fields.
- **Notables / integration / risks:** Minimal structural bytes and invalid protocol version markers; probes early dispatch/record classifier robustness.

### `7f02b41ec56b3ab1986cf254a0d6a4e3d7a28ca3`
- **Purpose:** Hash/cipher name mutation seed.
- **Notables / integration / risks:** Contains `RIPEMD111` and altered extension vectors; targets algorithm-name/id handling and reject logic consistency.

### `7fb377207d2cde9e251573e26617adcf2e2b2a98`
- **Purpose:** Truncated/misordered hello fields with preserved tail records.
- **Notables / integration / risks:** Broken suite section (`calhost` bleed into fields), but keeps later handshake-like records; risk of misaligned field parsing.

### `7fc7524f7801a7873465b01b950a2bb1450ba7c4`
- **Purpose:** SNI + algorithm vector corruption with partial tail.
- **Notables / integration / risks:** `localhwwt`, repeated `m` region, truncated end; exercises parse-abort boundaries.

### `7fdedfb053c3707617ddf4b2669806fe1339b281`
- **Purpose:** Extension/cipher label injection (`SHA224` text in wrong place).
- **Notables / integration / risks:** Misplaced literal algorithm token and length inconsistencies; risk of parser treating text as structured bytes.

### `7ff2859cf1e8b96e8cfb339f2cfbbbedcec81e92`
- **Purpose:** Mostly random/zeroed handshake-like blob.
- **Notables / integration / risks:** Dense `�`/zero pattern with fragmented TLS header; useful for broad crash surface in generic record decoder.

### `80231404fa3295dc1fa3f7140302260f1f6c4c90`
- **Purpose:** Mutated hello with malformed extension order and bad SNI.
- **Notables / integration / risks:** `lpcilhoso`, `SECURE1`, odd sig-alg vectors; targets semantic validation path coverage.

### `805ea9692cf9d0c8eacbc537d32777ec45da5b46`
- **Purpose:** Variant with intentionally broken extension length/type bytes.
- **Notables / integration / risks:** `locxlhost`, altered hash string, malformed extension composition; risk in extension parser recovery.

### `80807d2ea40950eba2714b32180655119388f6ce`
- **Purpose:** ASCII-pattern corpus with long mixed character runs.
- **Notables / integration / risks:** `o/g/X/W` pattern blocks + duplicated extension region; stresses large extension payload skipping.

### `808fa14f26c94e178318db9c2297f8110a6d2dc8`
- **Purpose:** Slightly corrupted baseline with `SHA224` token.
- **Notables / integration / risks:** Minor header flips and token placement changes; good differential seed for tolerance boundaries.

### `80f44edbb4cf9de27a2aed3860fceeee0a0d6096`
- **Purpose:** Template seed using certificate/key algorithm strings in payload.
- **Notables / integration / risks:** `DSAPrivateKey`, `RSA-PS...` text embedded in supposed binary vectors; tests text-heavy mutation effects on parser.

### `812fddce50794c968f507703c12c6af7327c2693`
- **Purpose:** Long-template seed with hash-like IDs and oversized filler.
- **Notables / integration / risks:** Repeated hex-like identifiers and huge `i...` padding; risk of heavy CPU/memory consumption during scan.

### `8130c31dbab5da34c446f184d1e449752e84fae3`
- **Purpose:** Tiny fragmented nonconformant record.
- **Notables / integration / risks:** Integer table-like preface then abrupt TLS start; useful for deserializer hardening.

### `813232e56a99a19e6734b405891f2733e64ab3d2`
- **Purpose:** ClientHello with mixed random zeros and suite corruption.
- **Notables / integration / risks:** Mutated MAC/cipher labels and malformed record continuation; hits handshake parse + early failure cleanup.

### `814cfd4065e5259f35744310963a1c0cb74672ec`
- **Purpose:** Key-share/public-key payload mutation with PSK context.
- **Notables / integration / risks:** `PFSPFRFFRM` SNI-like string, malformed EC point and follow-up records; risk in key exchange + transcript handling.

### `8189567254c32ad0851a4f5e157733d94ff7f09c`
- **Purpose:** Hostname/algorithm small-perturbation seed.
- **Notables / integration / risks:** `lncanhost`, sig-alg slight edits; mostly semantic edge-case coverage.

### `81db9bb7267a714725bae177f4bff27c3197a81c`
- **Purpose:** Composite seed: valid-ish hello + large appended binary blocks.
- **Notables / integration / risks:** Includes big encrypted-looking blob and nested additional hellos; exercises multi-message state machine and reentrancy.

### `827b47620e83a74e22304496c5f1b34e1e7abf52`
- **Purpose:** Short hello ending with malformed extension content.
- **Notables / integration / risks:** SNI `furr.borg`, then abrupt corrupted ext payload; good for ext parser exception paths.

### `827cd1940f69777b5033967de84ce3190cee70e3`
- **Purpose:** Repetition/padding variant (`P...`) with partial structural validity.
- **Notables / integration / risks:** Oversized repeated plaintext section after hello; probes phase enforcement on unexpected extra bytes.

### `827d92b55cb617351a2efeac65ac6a2b8d2f52de`
- **Purpose:** Minimal malformed alert/record combo.
- **Notables / integration / risks:** Tiny header with `!!!!!!` data and short record; valuable for constant-time reject path checks.

### `831b4553e40acfddc702b94669b5b02d397baf15`
- **Purpose:** ASCII-template with algorithm/OID-like strings.
- **Notables / integration / risks:** Corrupt protocol version, long patterned blocks (`M`,`s`,`X`), embedded IDs; risk in parser branch confusion.

### `8375719cf43860f7c8cea90df86a30109c217172`
- **Purpose:** Large numeric-template seed with repeated `NORM...` tokens.
- **Notables / integration / risks:** Huge patterned payload + duplicate chunks; targets buffer slicing and repeated-field parsing.

### `837e6c71439c904ea0bcf88e3bf49a800515e9f7`
- **Purpose:** Similar template with long `3...` run and inconsistent counters.
- **Notables / integration / risks:** Redundant massive strings + duplicated footer; risk of parser time blowup and offset drift.

### `8384d6719508fbee5e2459c7761ec194f381cc54`
- **Purpose:** DSA/RSA key-string injection with oversized filler.
- **Notables / integration / risks:** Multiple `PrivateKey` tokens, long numeric blocks; stresses non-binary-safe assumptions and length checks.

### `839348ed7d11058f636f4cf18fe5fad829a096da`
- **Purpose:** “NONE/OID” template mutation.
- **Notables / integration / risks:** `NONE406...` and identifier-like substrings in hello body; tests algorithm negotiation rejection robustness.

### `83dd787bac5b8b8634d3340dfc3537c62375e995`
- **Purpose:** Randomized handshake-like blob with sparse valid markers.
- **Notables / integration / risks:** Mostly malformed vectors and null blocks; broad negative-path coverage.

### `83ebd709946a48ac503346f3ffb3ee2101526de2`
- **Purpose:** Cipher name mutation (`MAC-RSA--`) around baseline hello.
- **Notables / integration / risks:** Algorithm label corruption + altered tail; useful for semantic parser hardening.

### `8464b801a2adb3841b55a15798f0d57f0688e512`
- **Purpose:** Multi-record template with interleaved fake TLS records and long fillers.
- **Notables / integration / risks:** `F/C/2` style runs, embedded fake record headers, large zero areas; stresses record boundary recovery.

### `847de93c98496047d2d88f948dd3a3192df9f7b6`
- **Purpose:** Very large numeric boundary seed (`18446744073709551615`).
- **Notables / integration / risks:** Massive `2/M` runs and overflow-like number fields; targets integer conversion/size checks.

### `8520fd58c493ab028db6456780b2ebaffb10b1d8`
- **Purpose:** Tiny mostly-random fragment with little TLS structure.
- **Notables / integration / risks:** Minimal bytes and abrupt EOF; validates robustness of shortest-path decoder exits.

### `853598da3e129d0c46e2515b8ccf66cd0f1de687`
- **Purpose:** Composite multi-record seed with many repeated post-handshake chunks.
- **Notables / integration / risks:** Starts baseline-like then appends many `15 03 03 00 1a` blocks; excellent for state machine and repeated-alert handling bugs.

### `85c1bb8499aa5583d55ef046f545c29bdcb66cb0`
- **Purpose:** Heavily corrupted hello with malformed suite/ext ordering.
- **Notables / integration / risks:** Broken version/cipher vectors and odd zero padding; risk in extension index trust and field alignment.

### `864626e2d651d0c115467a1aa9b83e90002bacf4`
- **Purpose:** Length-corruption variant (`�f`, `�~`) with extension repeats.
- **Notables / integration / risks:** Similar to `7c5fd7...` family; targets same bounds-check code paths.

### `86523b650aba4576759952f2f708d3c58fb9410a`
- **Purpose:** Minimal 1-record malformed probe.
- **Notables / integration / risks:** Very short field table + truncated body; checks early record parse guardrails.

### `8652920430f757054831a2237bed4beec3611ba2`
- **Purpose:** Baseline hello with giant inserted `0x04` run.
- **Notables / integration / risks:** Extreme padding in random/session area + altered trailing records; stresses max-length handling.

### `86c469b93a1afef0a603ac2858058b058af2b27d`
- **Purpose:** Numeric-template seed with extension and cipher drift.
- **Notables / integration / risks:** `1615` marker, mixed ext lists and duplicated vectors; good for index/length mismatch paths.

### `874a2ca98067aa02d9348ecf4bffd20c1810fdb5`
- **Purpose:** Large patterned template with local/hardcoded IDs and appended bytes.
- **Notables / integration / risks:** Alternating `-`, `q`, `X` blocks and trailing binary; risk of parser spending excessive time in invalid paths.

### `875f8accb290595cebbe324299216ffc8e2a37f2`
- **Purpose:** Mutated suite-name literal (`DHD-DSSS`) near valid structure.
- **Notables / integration / risks:** Good semantic-negotiation rejection case; minor structural damage with terminal malformed alert bytes.

### `8784a8cda0d77d902ea6f3cde0438605d6d4d24d`
- **Purpose:** Oversized payload stress after mostly valid hello.
- **Notables / integration / risks:** Very long zero-filled blocks in post-hello data; targets memory limits and record-size enforcement.

### `87f9333ea9933914bbddc725ca8fb823b3fe1beb`
- **Purpose:** Massive repeated-alert sequence with mutated hello header.
- **Notables / integration / risks:** Recurrent `15 03 03 00 1a` fragments and duplicated payloads; stresses repeated error handling and loop termination.

### `885863640179ea5b9dc9faa94296bdfe59a8e1af`
- **Purpose:** Cipher/hash literal mutation (`lPERFORFANC`) in baseline hello.
- **Notables / integration / risks:** Primarily semantic fuzzing of algorithm labels; low structural novelty, useful for deterministic reject behavior.

### `8945ae4d30f664adbb5f6da5443898c0b9e42a41`
- **Purpose:** Numeric-template with boundary-like constants and sparse trailing data.
- **Notables / integration / risks:** `18446744073709551615` and repeated `J/C` patterns; risk in integer parsing and copy lengths.

### `89d568457ad637feaa3edda6b0987f36aeadcdcf`
- **Purpose:** Ultra-short repeated-length anomaly seed.
- **Notables / integration / risks:** Dense repetition of small tuple `01 06 ...`; targets tiny-loop correctness and unexpected count exhaustion.

### `89e026f0113a659dd8d40df35e1e2c060f83e333`
- **Purpose:** DSA/private-key string injection with huge `H` padding.
- **Notables / integration / risks:** Similar to `8384...` but with different corruption points; stresses tokenizer assumptions in binary parser.

### `89e4c644f842873a66ef6599a00e2d1b7783622d`
- **Purpose:** Very large multi-cipher vector mutation seed.
- **Notables / integration / risks:** Huge repeated cipher-suite fragments and nested malformed record sections; targets deep parser loops and catastrophic backtracking-like behavior.

### `8a5a522383953c3263db9ddc7c6fba590158a37d`
- **Purpose:** Near-valid key-share seed with single-byte corruption.
- **Notables / integration / risks:** Corrupts EC point prefix (`�`), keeps rest mostly valid; good for focused key-share validation branch coverage.

### `8a75ff576ea9d90aa807ce8b06e306283abb6266`
- **Purpose:** ASCII template with `E/k` mass padding and embedded ID.
- **Notables / integration / risks:** Long repeated blocks + hash-like token; risk in large-copy and comparison code.

### `8ace89bdefc79ec79316144fe1d7aa1d23c93a74`
- **Purpose:** Slightly malformed baseline with SNI typo and abrupt truncation.
- **Notables / integration / risks:** `localh5st` plus damaged tail; checks graceful failure on partial parse.

### `8b8302e4b62f0fed72e8158a96c0f048effed8b1`
- **Purpose:** Template with `NONE`/`yyyy...` payload expansion.
- **Notables / integration / risks:** Very long repetitive alphabetic body in extension-like area; DoS-style parser stress.

### `8cc2d3b34331f444a32c19adc1638bf7761c6b2a`
- **Purpose:** Same `NONE` template family with extra high-byte garbage tail.
- **Notables / integration / risks:** Adds non-ASCII blocks to long repetition; tests robustness against mixed text/binary overflow candidates.

### `8d0f9208fc274997acfe0626d2b1ccab2b718df5`
- **Purpose:** Repeated tiny TLS1.0 record sequence fuzzer seed.
- **Notables / integration / risks:** Recurrent `16 03 01` / `00 2e` frames + toggled bodies; stresses repeated short-record handling and legacy-version branches.

### `8e301840e80cc852274de8d1e652c126605c63b7`
- **Purpose:** Template with OID-like + `I/x` padded body.
- **Notables / integration / risks:** Patterned repetitions plus corrupted metadata; risk in parser branch conditions keyed on content bytes.

### `8e3df0556be54cfda0c27453520f1a5114e7f632`
- **Purpose:** Duplicate-ClientHello-in-one-input stress case.
- **Notables / integration / risks:** Two large hello-like segments concatenated with huge repeated text; targets state reset and multi-message consistency.

### `8e876502cd1037d28417f37a72439094ac82ff63`
- **Purpose:** Minimal extension fragment.
- **Notables / integration / risks:** Very small malformed extension/record bytes; ensures shortest negative path remains safe.

### `8ead774419da9f317faef72cf66c90ed415903d1`
- **Purpose:** Baseline mutation with corrupted extension bytes and localxxst SNI.
- **Notables / integration / risks:** Small structure damage around sig-alg list; good edge for extension parser resilience.

### `8efb5269606348b657c5bfac9b07676b7d62b06e`
- **Purpose:** Patterned long-body seed with `K` flood and embedded IDs.
- **Notables / integration / risks:** Large repetitive payload + subtle internal byte edits; exercises long-buffer traversal.

### `8fb97f6b9bbef2f2769188e3ff50bf483093ddbd`
- **Purpose:** Very large composite corpus input (multiple handshakes + blobs).
- **Notables / integration / risks:** Contains full handshake-like chain, long binary chunk, and additional nested malformed hellos; broad integration stress across parser, state machine, and error unwinding.

### `9022f47c8c2b4f9018716c3665c8b993a4e01f42`
- **Purpose:** Baseline with explicit `NULL` token insertion.
- **Notables / integration / risks:** Injected text into extension/cipher path and altered tail; tests null/keyword handling in binary context.

### `9031fbca0fb9da65aca5e2423604341682d9d82a`
- **Purpose:** Template with `U/C/;` long runs and sparse structural bytes.
- **Notables / integration / risks:** Mostly padding-oriented, aimed at parser throughput and resilience under low-entropy huge input.

### `903937e412986cc4b4fefeda3eef1890ad5d3a88`
- **Purpose:** Header and extension corruption around otherwise baseline layout.
- **Notables / integration / risks:** Mutated host/extension delimiters and short trailing records; good for boundary validation checks.

### `90714d4d1ef61ad73787896b4e09fa64778e385f`
- **Purpose:** Repeated short-record flood with targeted mid-stream corruptions.
- **Notables / integration / risks:** Multiple `16 03 03 00 0a` records then anomalous lengths and junk suffix; targets recovery after malformed packet in long stream.

### `907c60ffc97a307a41fc703f1f74a716094e1f1d`
- **Purpose:** Dense compact repetition of malformed small tuples.
- **Notables / integration / risks:** Many repeated mini-record/length patterns; stresses tiny-loop accounting and integer underflow/overflow guards.

### `91309ecd933f81b4ea588f4ee7f134b263368479`
- **Purpose:** Patterned ASCII extension payload (`o/O/g`) variant.
- **Notables / integration / risks:** Similar to `77274d...` family with alternate block arrangement; extension length/skip robustness coverage.

### `91bf65eb9bc7f87d6ef6a5641fa333fc34878fb0`
- **Purpose:** Hash-name mutation (`8IPEMD883`) on near-valid hello.
- **Notables / integration / risks:** Semantic algorithm corruption plus small vector edits; good for deterministic reject behavior tests.

### `91e6dcf7e22c00fe98b637a7f0453e0ff9cf6d6c`
- **Purpose:** Template with mixed binary corruption and `i/H` repeats.
- **Notables / integration / risks:** Non-ASCII injections in header and large repeated sections; risk in signed/unsigned byte handling.

### `92d84fdafdd17eed9a9637792c15546ba974a6ad`
- **Purpose:** Near-valid hello with small textual corruption (`tset`).
- **Notables / integration / risks:** Minor field swap and altered follow-up record bytes; tests subtle semantic parse errors.

### `9316c85669235a765e305da0e0d757191b270a26`
- **Purpose:** Highly mutated large handshake containing repeated cipher vectors and injected text (`HEAD`).
- **Notables / integration / risks:** Multiple duplicated/overlapping suite lists and huge embedded structures; high complexity seed for deep parser branching and length consistency bugs.

### `937555916573158c5b2b7ea404ed7cad9f14009b`
- **Purpose:** Template with duplicated identifier blocks and `m` padding.
- **Notables / integration / risks:** Repetitive ID substrings and long padded fields; risk in scanning large repeated payloads.

### `9492799adf8e3330e09eda3c568d7b48d814aac0`
- **Purpose:** Short-record flood variant with one targeted corruption (`#` insertion).
- **Notables / integration / risks:** Similar to `90714d...` but shorter; validates consistent failure across close siblings.

### `94f1c350ecc63de5c503d5a98784d048758cfcaa`
- **Purpose:** Long repeated TLS1.0 short-record pattern seed.
- **Notables / integration / risks:** Same family as `8d0f92...`, with extensive repetition; good for long-run stability and resource leak checks.

### `95b9a63bfa180d6ce532738abd000dcdda0c6ef4`
- **Purpose:** Mostly valid hello with tiny extension-length/value disturbances.
- **Notables / integration / risks:** Minimal corruption near extension headers; useful for pinpointing strictness thresholds.

### `95f881f28b48b0af09b7506ef3b84389ed16df89`
- **Purpose:** Micro-input truncation probe.
- **Notables / integration / risks:** Very short record fragment; ensures no assumptions about minimum handshake presence.

### `9679829b125e3d1481bd3bd287fbdc5ad04b101d`
- **Purpose:** Numeric-template with malformed key-string composites.
- **Notables / integration / risks:** Mixed `DSAPrivateKey` fragments and corrupted counters; tests parser tolerance to chopped symbolic substrings.

### `9697e6f119b3c2f2ac54a0281126b3481b9663b1`
- **Purpose:** Small malformed handshake shell with sparse extension list.
- **Notables / integration / risks:** Compact seed with few vectors and abrupt tail; good fast-fail regression input.

### `9723c50ab9836c27356722b0f58e9fe02bf89856`
- **Purpose:** Baseline typo variant (`lncanhnst` etc.).
- **Notables / integration / risks:** Semantic mutations, limited structural edits; useful control case in corpus minimization.

### `97485dc803fd73fd9af5b4c6bb68a3f34b898a47`
- **Purpose:** Corrupted extension map with odd high bytes.
- **Notables / integration / risks:** Broken vector lengths and malformed alert tail; targets robust bounds checking.

### `975a2c5fedfe9816bc261e03371653af5262b42e`
- **Purpose:** Corrupted-key-share hello where structural bytes mostly intact.
- **Notables / integration / risks:** `te!st`, malformed EC/public-key payload, damaged follow-up; tests key-share parse hardening.

### `98f0feed12b7bbc433b9b12e90fc2a1ec168869e`
- **Purpose:** Payload-zeroing mutation in key-share block.
- **Notables / integration / risks:** EC point mostly zeroed and altered SNI (`LYGYCYost`); risk of accepting invalid all-zero keys.

### `990a80d09840dbf147fba04b7f287d9cc7b897cf`
- **Purpose:** Tiny non-TLS fragment.
- **Notables / integration / risks:** Minimal bytes for harness robustness; no deep protocol path, mostly decoder sanity.

### `993dfca786e9fba1ce835a9fe1b6bfcab2dc14f2`
- **Purpose:** Another extensive TLS1.0 short-record repetition seed.
- **Notables / integration / risks:** Similar stress target as `8d0f92.../94f1c3...`; valuable for regression consistency.

### `994e3782810e315910c86688181bf1bcbe964ae6`
- **Purpose:** Rich ClientHello with many suites and key-share block.
- **Notables / integration / risks:** Mixed valid-looking fields plus malformed exts and odd tail bytes; broad parser/state coverage with moderate realism.

### `99a0a501db0674810eec892a4bd6855f826b5076`
- **Purpose:** Template with negative-like numeric field (`-217337...`) and long `f` runs.
- **Notables / integration / risks:** Out-of-range textual numbers in binary contexts; potential integer-conversion edge cases.

### `99a778d49f1de222ad0032824d83c68c364198e5`
- **Purpose:** Very large duplicated cipher-vector mutation seed.
- **Notables / integration / risks:** Similar to `89e4c6.../9513e4...` family; high-risk for parser performance and deep-loop errors.

### `99bdfee27a6d559214a635cf0d0e8d1afd381239`
- **Purpose:** Repeated malformed alert/record mini-blocks.
- **Notables / integration / risks:** Continuous alert-like chunks with varying fragments; exercises repeated-failure path stability.

### `9a0cc3caa86f0a8d338c03cbbb7bf4648957057e`
- **Purpose:** Corrupted baseline with embedded `PERFORM` token and malformed tails.
- **Notables / integration / risks:** Mid-record textual injection; useful for parser robustness to junk in cryptographic fields.

### `9a745f4bdd8d0b58cfe2cb1d37573fa1deff9704`
- **Purpose:** Baseline with MAC-name mutation (`MAC-NNNN`) and altered tail.
- **Notables / integration / risks:** Mostly semantic corruption; good low-entropy reject-path seed.

### `9a7fbd1c7749723fa51f947b706ec2d7c6c79a21`
- **Purpose:** Boundary-number template + repeated `2`/`M` blocks.
- **Notables / integration / risks:** Includes max-int-like number and long repeated identifiers; stresses numeric handling and large-body scanning.

### `9a9a1a30d9465403ff3100ff7a9388a0e67544ff`
- **Purpose:** Non-TLS binary table-like blob.
- **Notables / integration / risks:** Many `V`/small ints and pointer-like patterns; targets generic memory-safe reject paths.

### `9aa4a72c7c9ca40e171200e4399041746cc0ddca`
- **Purpose:** Baseline + repeated short record insertion loop.
- **Notables / integration / risks:** Many duplicated `16 03 03 00 0a` slices after hello; stress tests repeated record processing.

### `9aa9971cb8313a7cb338a88097832d6bf7acc184`
- **Purpose:** Repeated alert-heavy mutation with hostname typo.
- **Notables / integration / risks:** Similar to `87f933...` family but with different offsets; high value for state machine robustness.

### `9b0da10a7da5048b685a29827e0f02ca7d584467`
- **Purpose:** Corrupted PSK hello with token-like `oPKK-PSK`.
- **Notables / integration / risks:** Semantic and structural ext mutations mixed; risk in partially recognized cipher labels.

### `9b2076ef04c780418ec34c74c7a2a95bc2ae09a8`
- **Purpose:** Header/version perturbation with malformed extensions.
- **Notables / integration / risks:** Corrupted protocol bytes and localhusu SNI; tests strict protocol-version and ext decoding.

### `9bb6ac2501a3f74a74a6fe95b814149c1b56e033`
- **Purpose:** Record-flood variant with long repetitive sequence.
- **Notables / integration / risks:** Same family as `74f074...`; verifies stability across slightly different run lengths.

### `9bb8c788516a6cdcd313dcba0ac955dd04d374cc`
- **Purpose:** Baseline-style hello followed by malformed short payload.
- **Notables / integration / risks:** `MAC-NUMM` mutation and truncated trailer; low-complexity semantic + tail corruption.

### `9bbbb29d3822fdd38698892d3d1c11c7240de377`
- **Purpose:** Severely truncated/overwritten baseline seed.
- **Notables / integration / risks:** Partially overwritten fields and broken ordering; strong early-fail path coverage.

### `9c6b3e79f2bea4319677d128889ea8f48bd771bd`
- **Purpose:** Ultra-minimal 4-byte-ish malformed record.
- **Notables / integration / risks:** Designed for minimal parser guard validation.

### `9cd027194caf9237a8426e83913e4d0597f6aa3a`
- **Purpose:** Repetition-heavy TLS1.0 short-record family member.
- **Notables / integration / risks:** Long-run short frames; regression for repeated-record memory/CPU behavior.

### `9e1df91939cb018176b1ee50012b6d0731da27b1`
- **Purpose:** TLS1.3-ish short hello with repeated signature algorithm patterns.
- **Notables / integration / risks:** Compact but malformed ext vectors (`SECURE` token); tests modern-version path and sig-alg parsing.

### `9e8e54c8fdd14bc17eeb2f93730dbe155af374a4`
- **Purpose:** Baseline with version marker corruption and `lOcalhost` SNI.
- **Notables / integration / risks:** Slight legacy/version confusion + malformed tail; good compatibility branch coverage.

### `9f3972d3c4840cf59b94e4547b70f0cbb57ccf09`
- **Purpose:** Template with `NOFE...` and large `A` run.
- **Notables / integration / risks:** Long homogeneous payload in extension-like region; parser performance and length skip stress.

### `9f4ce5c575829c7702d1028718c60ce844b3f333`
- **Purpose:** Baseline with localized SNI and extension mutations.
- **Notables / integration / risks:** `loaaa\x00ost`, altered ext/cipher boundaries, partial duplicate tail; tests recovery from mid-field null/text corruption.

### `9fb1999e186969d7c5bf810664e64bcf971b5102`
- **Purpose:** Patterned ASCII seed with repeated structured blocks and duplicated ext header.
- **Notables / integration / risks:** Mixes huge repeated text and malformed extension restart; risk in parser restart logic.

### `a019c771741a78b0f4c2926d932d03b87cf6dc17`
- **Purpose:** Duplicate baseline blocks in one input with localdosd hostnames.
- **Notables / integration / risks:** Concatenated near-identical malformed hellos; checks state reset between consecutive parses.

### `a06888d16eed492f3029cca24313282fc7b84bb8`
- **Purpose:** Boundary-number template with huge `u/B` runs.
- **Notables / integration / risks:** `18446744073709551615`, very long repeated chars; stress for max-size/pathological-input behavior.

### `a07e45f2242c696a5570a53c6905fc6677e9786e`
- **Purpose:** Corrupted baseline with mixed binary/text tail.
- **Notables / integration / risks:** `lSUI0EB00` token and damaged cryptographic block; exercises parser + transcript corruption handling.

### `a08fcd1d1084b566a5dee09af09e47515760f37d`
- **Purpose:** Tiny malformed TLS fragment with odd version bytes.
- **Notables / integration / risks:** Useful for protocol-version edge guards and short-frame handling.

### `a16b21e2a285851a29420a3c15f1997a5e70cc4c`
- **Purpose:** Corrupted handshake with altered `oocalsoht` and mixed ext bytes.
- **Notables / integration / risks:** Inconsistent lengths and duplicated fields; likely to probe extension parser robustness.

### `a1a6fbd7d7940ad43632bff5478f39b94de97ce2`
- **Purpose:** TLS1.2 style seed with mixed suite list and malformed ext lengths.
- **Notables / integration / risks:** Cipher vector corruption and abrupt finish; targets legacy parse path.

### `a1d05bea85d6d04cdd98aadf40acae742a1a5d81`
- **Purpose:** Semantic suite-name mutation (`DHE-DSSS`) case.
- **Notables / integration / risks:** Similar to `875f8a...`; good for consistency of algorithm rejection.

### `a229fccfeffc1b2fde0dc187a4d23e584b838dc5`
- **Purpose:** Short record-flood seed with abrupt terminal sequence.
- **Notables / integration / risks:** Compact version of flood family; tests parser stop conditions.

### `a28b39c24e8382ddc4b7393aea1c8974a46f3007`
- **Purpose:** Template with huge `j/D/Z` padding and boundary-like numeric fields.
- **Notables / integration / risks:** Long homogeneous blocks and repeated identifiers; stress for large-buffer traversal.

### `a2a436b36aa9232cc5f93610fcab077276a5c377`
- **Purpose:** Mixed TLS1.2/1.3 handshake with repeated extension blocks and pseudo-record recursion.
- **Notables / integration / risks:** Multiple duplicated ext fragments (`lo:B`, repeated encrypted chunks); targets recursive/iterative parse interplay.

### `a2ac20acc7fc977ce894f9d8b96f86ca98d62a2a`
- **Purpose:** Baseline with `lOcalhOst` and legacy token mutation.
- **Notables / integration / risks:** Minor semantic + ext-map corruption; low complexity but useful reject baseline.

### `a374a42d2705980090374275d9bbe6c58ad195a0`
- **Purpose:** Hello with enormous trailing garbage block.
- **Notables / integration / risks:** Starts plausibly then appends very large high-entropy/padded data; good for parser boundary enforcement after finished hello.

### `a37844aa9b178cb21ecbe824ba995d4794d227a6`
- **Purpose:** Ultra-short malformed control fragment.
- **Notables / integration / risks:** Minimal data for earliest reject path.

### `a3d3fdf1d2312edc426dc348d5395681007a2401`
- **Purpose:** Numeric-template with embedded long `w` run and truncated IDs.
- **Notables / integration / risks:** Repetition + malformed identifiers; parser offset resilience test.

### `a404cd424ed79c5cc4f0f95d3d659e5962e0f878`
- **Purpose:** Corrupted baseline with low-entropy textual host token (`QocQQhost`).
- **Notables / integration / risks:** Broken ext/sig-alg bytes and malformed tail; good semantic reject case.

### `a4280486d0831cabb7bd4c2a84c81594c29316ec`
- **Purpose:** Patterned `o/g/X/W` extension-body stress case.
- **Notables / integration / risks:** Similar to other ASCII-pattern seeds; targets length accounting and skip logic.

### `a4b1467f700417aab81a98e8c236bb6c27e8f7e6`
- **Purpose:** Dense repeated malformed mini-record tuples.
- **Notables / integration / risks:** Like `907c60.../a7d7e9...`; excellent for counter/loop edge tests.

### `a606d2572f9efb1e195e36975a881ef371344cf5`
- **Purpose:** Template with duplicated identifiers and long `c` run.
- **Notables / integration / risks:** Mixed hash-like tokens and huge homogeneous regions; risk of heavy scan/copy workloads.

### `a61f96f4a94fb831f1c3667737161d8901d8b5fe`
- **Purpose:** Multi-record composite (baseline + long binary + repeated alerts).
- **Notables / integration / risks:** Similar class to `853598...` and `81db9b...`; strong end-to-end state-machine stress.

### `a70a7faff4e862fbcb7e56fda555d341306ff510`
- **Purpose:** Baseline duplication with localho1t mutation and partial reinserted hello.
- **Notables / integration / risks:** Two corrupted handshake chunks in one input; tests parser restart behavior after failure.

### `a70f73949c7ce1bdd33895ba4e03379ff473bc36`
- **Purpose:** Corrupted hello with `RSA-PSK` token placement/length damage.
- **Notables / integration / risks:** Broken ext vectors and short trailing records; good for cipher-suite specific branches.

### `a774de6e5e25a62a3064a521d73ca0d81c0b2210`
- **Purpose:** Template with repeated ID substrings and numeric markers.
- **Notables / integration / risks:** Long `p0...`/hash-like content; stress for large, mostly-structured garbage input.

### `a78403ce37531b309159cee32af375843dcf442d`
- **Purpose:** Mostly valid hello with local minimal corruption and big internal zero region.
- **Notables / integration / risks:** Good for transition from valid parse into malformed key material area.

### `a7d7e9b95508fa8fabfc12f0b9a745f6805f3209`
- **Purpose:** Repeated malformed mini-record tuple family member.
- **Notables / integration / risks:** Tiny repeated structures; parser loop and bounds stress.

### `a825d28dd1f97bad9b4bece4171b49783ca6cf18`
- **Purpose:** Baseline plus cipher-name injection (`RSA-EX...`) and minor SNI typo.
- **Notables / integration / risks:** Structural mostly intact; semantic and post-hello corruption coverage.

### `a841e36bbcfae5394f360b494472d24206c18128`
- **Purpose:** Large nonconformant binary table with repeated `V` fields.
- **Notables / integration / risks:** Likely reaches generic reject/error handling only; useful for memory-safety in non-protocol data.

### `a8eea57b58c43d7ef31279e2b2092134fb889f61`
- **Purpose:** Baseline-like hello with huge MAC-name/zero padding region.
- **Notables / integration / risks:** Contains `MAC-NqMM`; tests long trailing junk behavior after near-valid parse.

### `a9b73e49e2a509d19e79cb3a9f1914c72625ce96`
- **Purpose:** Tiny malformed control fragment.
- **Notables / integration / risks:** Minimal bytes; early reject path coverage.

### `a9bca4443a25ca7bac6e4f8e09d89f1005cbbcdf`
- **Purpose:** Isolated extension/record tail fragment.
- **Notables / integration / risks:** Starts mid-extension (`16 00 1c ...`) and jumps to record tail; tests parser assumptions about starting offset.

### `a9da8edaa04c84686df57c96a801f3162fe4de6f`
- **Purpose:** Patterned ASCII `o/g/W/X` seed with duplicated headers.
- **Notables / integration / risks:** Similar to other patterned extension-body cases; length and restart logic stress.

### `aa156f1b94a438a39f078c4b12b6b126a3f5f891`
- **Purpose:** Very short custom-fragment with token strings (`RC2-40` etc.).
- **Notables / integration / risks:** Probes parser behavior when cipher-name text appears outside expected struct context.

### `aa807010327ce18a22858adef3a307486bcba751`
- **Purpose:** Extremely short repeated TLS1.0 fragment.
- **Notables / integration / risks:** Compression of repetition-family for fast crash triage.

### `aaf663765e33e26e5e361c2ce96cf60304285b93`
- **Purpose:** Template with duplicated identifier blocks and malformed numeric/alpha mix.
- **Notables / integration / risks:** Similar to `937555...`; parser robustness to long mixed symbolic fields.

### `aafffd9c3ba344ea064aca2bef53a6b26649c4ff`
- **Purpose:** Baseline with local SNI typo and truncated post-hello data.
- **Notables / integration / risks:** Good small semantic edge case (`localxxsx`).

### `ab1c2830de3bfcc93e47116bba5d4ec594128803`
- **Purpose:** Template with large `R/C/J` sections and sparse footer.
- **Notables / integration / risks:** DoS-like large homogeneous payload; tests size checks and parser throughput.

### `ab3b8999e0a365331503171f78f02efe1fa5c88f`
- **Purpose:** Baseline with injected `MD2` token and altered record tail.
- **Notables / integration / risks:** Semantic algorithm mutation + structural drift; useful reject-path case.

### `ab4f092e1291dc46ebffaaa2d9ef57cd33ed33a0`
- **Purpose:** Baseline with minor version/field byte flips.
- **Notables / integration / risks:** Subtle corruption around SNI and test payload; checks tolerance thresholds.

### `abcae796a6e3c679d26273c93a9b7f9bdb7947ee`
- **Purpose:** Large composite with repeated alert chunks and duplicated headers.
- **Notables / integration / risks:** Multi-segment malformed conversation including nested hellos; high-value state-machine stress.

### `ac7b00e7ba07eea77fd1da662cf5ce44e5c96164`
- **Purpose:** Long patterned template (`-`, `q`, `X`) with appended binary tail.
- **Notables / integration / risks:** Similar to `874a2c.../acac93...`; parser performance + phase enforcement testing.

### `acac93bf8ced37b3e08a28c68a464a7273c1f816`
- **Purpose:** Template with `J/E/T` padding and identifier injection.
- **Notables / integration / risks:** Huge homogeneous zones; risk in large-input handling and memory pressure.

### `ad2fc40296a0dc7636dcfc3b0beb5c3e0daf0249`
- **Purpose:** Baseline with extension-order corruption and zeroed key-share.
- **Notables / integration / risks:** Good targeted key/material validation case in PSK path.

### `ad5d6d0f689469348847a4c3788694e11b63d550`
- **Purpose:** Small corruption of baseline around extension/key-share bytes.
- **Notables / integration / risks:** Low-entropy mutation; useful for deterministic parser behavior checks.

### `ae09eee7c432a63d4e4169212f6e0e9e4924c767`
- **Purpose:** Patterned `Y/U/X` template with algorithm OID-like string insertion.
- **Notables / integration / risks:** Duplicated header blocks and long repeated payload; stresses parser recovery and skip logic.

### `ae2b2ce0d6ff4d4744d55342010bacb7de04b145`
- **Purpose:** Corrupted hello with odd identity string (`Ed16676 s`) and ext mutations.
- **Notables / integration / risks:** Mixed structural and semantic corruption; exercises reject path with partially valid envelope.

### `ae4a2b5ce4c34ca829b84a705bf0d07f625907d8`
- **Purpose:** Tiny malformed record carrying invalid embedded lengths.
- **Notables / integration / risks:** Good early bounds-check coverage.

### `aeabc370e1677ead61f9d2ecca67362da3f06150`
- **Purpose:** Template with huge `v/C/2` runs.
- **Notables / integration / risks:** Large low-entropy body to stress parser throughput and memory operations.

### `b0e06be42d99253a91692593f7b3c656c2998a1e`
- **Purpose:** Minimal malformed control seed.
- **Notables / integration / risks:** Fast-path reject robustness only.

### `b0f1dd42bcf88c76009a4e42a955fd9c5f57e5e7`
- **Purpose:** Baseline with injected `DHE-PS` text in random field.
- **Notables / integration / risks:** Semantic corruption near client-random area; tests strict field validation.

### `b15dbe865b47acf7eaadb235ce9ec2560e8946a3`
- **Purpose:** Alert + partial hello splice.
- **Notables / integration / risks:** Starts with alert then embedded/duplicated extension blocks; exercises unexpected message-order handling.

### `b2a5e774f13350096d0078806bd9e8668a72bd3f`
- **Purpose:** Complex TLS1.3-ish hello with many repeated structured blocks.
- **Notables / integration / risks:** Duplicated extension/cipher vectors and long repeated `0x01` padding; deep parser/state stress.

### `b2ac2684dcdcc2ce411bd7f6ec5f45176b6a4298`
- **Purpose:** Boundary-number template with repeated `k/h` runs and malformed restart.
- **Notables / integration / risks:** Very long repetitive bodies; risk in desynchronizing parser offsets.

### `b2c3c6a0bc70604a69d0819b3bbef98e9305a5f6`
- **Purpose:** Extremely large corrupted composite with heavy duplication.
- **Notables / integration / risks:** Multiple repeated baseline blocks + massive non-ASCII payloads; high crash/DoS potential, especially in cumulative-length tracking.

### `b2d7d6e6d8bad248c5a7f9b443f9e0626788b6fa`
- **Purpose:** TLS1.2-style hello with complex certificate/key-share block mutations.
- **Notables / integration / risks:** Mixed valid-looking handshake + malformed ext vectors and binary tails; broad high-value parser coverage.

### `b3bbf24d6112184e2a7b01348783369777c2ef0b`
- **Purpose:** Template with long `b` padding and repeated ID fragments.
- **Notables / integration / risks:** Large repeated payload + malformed suffix; parser performance and bounds stress.

### `b3f74b2cd6a6ff7a730fea72801addc212c0d12a`
- **Purpose:** Tiny malformed binary fragment (`V`-like table).
- **Notables / integration / risks:** Early reject path only.

### `b40abbd7842aa5d07579a6a7496495231548c40e`
- **Purpose:** Baseline with moderate SNI typo and malformed extension encoding.
- **Notables / integration / risks:** `loealHozt`, odd ext bytes, short tail corruption; useful mid-complexity negative case.

### `b423e2e02de2131d6a8a3dda3dbebd45a81010b9`
- **Purpose:** Baseline with suite-list drift and preserved trailing records.
- **Notables / integration / risks:** Good case for extension/cipher boundary validation plus state continuation checks.

### `b4322592ee9c2a59a7b7d9ac5fc7ddf8dce72456`
- **Purpose:** Baseline with small SNI and vector corruption (`localho7t`).
- **Notables / integration / risks:** Light mutation seed for deterministic parser rejection and regression checks.

If you want, next pass I can cluster these into deduplicated seed families (record-flood, template-ascii, near-valid semantic mutation, huge composite) and suggest minimization priorities for faster fuzz cycles.

