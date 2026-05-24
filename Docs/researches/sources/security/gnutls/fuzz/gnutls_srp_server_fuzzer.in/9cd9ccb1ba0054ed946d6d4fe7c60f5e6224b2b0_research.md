# Research: sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.in/9cd9ccb1ba0054ed946d6d4fe7c60f5e6224b2b0

Source group: `group-026608-093854a376a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

_All observations are inferred from raw corpus bytes only (no harness/source code shown)._

### `8223229ccd403494f9346163c0778d8dacbca8e2`
- **Purpose/role:** Extremely large TLS-looking seed (`16 03 ...`) for SRP server fuzzing; likely a stress input for oversized records and parser state recovery.
- **Symbols/config/deps:** Repeated TLS record framing bytes, sparse printable markers (`j`, `o`, `d`, `i`, etc.); depends on GnuTLS record layer, handshake parser, and allocator behavior under huge inputs.
- **Risks/study notes:** High OOM/timeout risk; useful for checking length accounting, loop termination, and partial-record handling under pathological corpus entries.

### `826b382c936cd69b1dba3a9e15efbaa9b0b59c78`
- **Purpose/role:** Structured ClientHello-like SRP seed with mostly valid framing and mutated fields.
- **Symbols/config/deps:** TLSv1-style header, SNI-like `locelhest`, username `test`, SRP-related extension block; exercises extension decoding and SRP ciphersuite negotiation.
- **Risks/study notes:** Good baseline “near-valid” handshake for differential behavior when small field mutations are applied.

### `8375719cf43860f7c8cea90df86a30109c217172`
- **Purpose/role:** Synthetic SRP handshake blob with numeric-boundary strings and long repeated tokens.
- **Symbols/config/deps:** Includes `18446744073709551615`, `1.3.13`, repeated `NORM`, `PPPP...`; likely targets integer parsing, string length checks, and ASN.1-ish/OID paths.
- **Risks/study notes:** Boundary-value-heavy; inspect for signed/unsigned conversions and truncation in SRP parameter parsing.

### `837e6c71439c904ea0bcf88e3bf49a800515e9f7`
- **Purpose/role:** Variant of previous synthetic SRP input with large repeated `3` runs.
- **Symbols/config/deps:** Similar TLS/SRP scaffolding, OID-like fragments, oversized repeated payload zones.
- **Risks/study notes:** Useful for comparing crash reproducibility vs. `837571...`; mutation seems tuned for length-field drift.

### `8384d6719508fbee5e2459c7761ec194f381cc54`
- **Purpose/role:** Fuzz seed targeting certificate/key text parsing paths during SRP/TLS handshake.
- **Symbols/config/deps:** Tokens `DSAPrivateKey`, `2.5.29.19`, `a3f255...`; suggests X.509 extension and key-material parser exposure via handshake payload.
- **Risks/study notes:** High value for parser confusion between opaque handshake bytes and certificate-like substrings.

### `838c84a6709118a874b924d300797a11088ff7a6`
- **Purpose/role:** Multi-record handshake seed combining ClientHello and subsequent TLS records.
- **Symbols/config/deps:** Mutated `loc*alhost`, appended `16 03 03` records, encrypted-looking payload tail.
- **Risks/study notes:** Good for state-machine transitions (hello -> next records) and reassembly correctness.

### `83a2b2cd04e44d85cefcab55d0819d97c5ba678e`
- **Purpose/role:** Minimal/degenerate input dominated by repeated short fragments.
- **Symbols/config/deps:** Repetitive `\x81\x01\x00...` patterns after tiny TLS header.
- **Risks/study notes:** Targets tight loops and parser progress guarantees; watch for non-advancing cursor bugs.

### `83bfd9171936047c017d0e06a586eaa10188e7cf`
- **Purpose/role:** Structured SRP handshake seed with long filler blocks.
- **Symbols/config/deps:** OID-like `1.3.132.0.33`, long `R...` runs, hash-like tokens (`ce5ab...`), null-heavy tail.
- **Risks/study notes:** Exercises mixed text/binary handling and fixed-size buffer assumptions.

### `83cb70809e41695cc481a2ef068839cfe1a680e8`
- **Purpose/role:** ClientHello plus additional TLS records with ciphertext-like bodies.
- **Symbols/config/deps:** Mutated host `locQlhost`, appended `16 03 02` records and short close-like record.
- **Risks/study notes:** Valuable for handshake-to-data transition edge cases and record type/version mismatch handling.

### `83dd787bac5b8b8634d3340dfc3537c62375e995`
- **Purpose/role:** Desynchronized binary seed (nonstandard prefix before TLS bytes).
- **Symbols/config/deps:** Starts with non-TLS marker then partial TLS structures and sparse length fields.
- **Risks/study notes:** Good for robustness against random preamble junk and partial frame alignment errors.

### `8464b801a2adb3841b55a15798f0d57f0688e512`
- **Purpose/role:** Boundary/overflow-oriented SRP seed with huge hex-like runs.
- **Symbols/config/deps:** Long `F...`, `C...`, `2...` regions; multiple short TLS records embedded later.
- **Risks/study notes:** Check integer overflow in parameter lengths and parser recovery after malformed embedded records.

### `84a6b6217950b505a4426c6a73a65bd132675cad`
- **Purpose/role:** Complex multi-record seed with many repeated `B` blocks.
- **Symbols/config/deps:** Contains SRP-like extension setup, repeated `\x17\x03\x01\x00\x32` application-data records, and final ciphersuite list.
- **Risks/study notes:** Strong state-machine stressor; likely targets repeated record ingestion and alert handling.

### `8504608ec8cf999b35c961de32c110c207d6a43a`
- **Purpose/role:** Header-duplication/field-reuse seed with repeated near-identical chunks.
- **Symbols/config/deps:** Repeated ClientHello-like prefixes and short tail (`08 05`).
- **Risks/study notes:** Useful for dedup/alias bugs where parser reuses stale state across repeated fragments.

### `853af65e4d2f06c7970bba9806836b0ddaaea848`
- **Purpose/role:** Numeric formatting mutation seed for SRP parameter paths.
- **Symbols/config/deps:** Corrupted number `18446744073709%51615`, OID text with `O` substitution, long `V/v/X` stretches.
- **Risks/study notes:** Tests strict numeric/OID validation and resilience to malformed textual parameters.

### `8560c2d899f26b3b729e7c2cc9901ca9d9cd43e8`
- **Purpose/role:** Rich, near-valid handshake transcript duplicated in one file.
- **Symbols/config/deps:** `localhost`, `test`, `SRP-DSS`, cipher/signature lists, multiple appended TLS records.
- **Risks/study notes:** High-coverage regression seed; good for bisecting crashes introduced by parser or state changes.

### `85785611c1a7b18082ce90dfe7eb421a5dcf0e85`
- **Purpose/role:** Truncated ClientHello-like SRP seed with malformed hostname and extension lengths.
- **Symbols/config/deps:** `lbbbSRP-t`, odd extension IDs/lengths, abrupt binary trailer.
- **Risks/study notes:** Checks bounds validation in extension walker and early-fail cleanup paths.

### `857f9d03f9442a80d6f069b465cc3c7212d13f19`
- **Purpose/role:** Ultra-short malformed handshake corpus entry.
- **Symbols/config/deps:** Tiny TLS header then abrupt EOF.
- **Risks/study notes:** Ensures no out-of-bounds reads on minimal inputs.

### `87024eb5ea06454a4d78e5a20f6a52b26443670b`
- **Purpose/role:** ClientHello + repeated tiny records (`14 03 02 00 01 01`) pattern.
- **Symbols/config/deps:** Mutated host `locQlhmst`, multiple ChangeCipherSpec-like records.
- **Risks/study notes:** Good for transition logic and repeated post-handshake control records.

### `874a2ca98067aa02d9348ecf4bffd20c1810fdb5`
- **Purpose/role:** Text-heavy synthetic SRP seed with delimiter noise.
- **Symbols/config/deps:** Dashes/`q` runs, `loca...`, hash-like token, appended `16 03 03` bytes.
- **Risks/study notes:** Targets mixed tokenizer behavior and lenient parser branches.

### `88ac8268354df668216e5bcfd63e02ac49848022`
- **Purpose/role:** Short malformed ClientHello variant.
- **Symbols/config/deps:** Host fragment `noNNNULL...`, altered cipher/extension vectors.
- **Risks/study notes:** Good for null-byte and odd-string handling in SNI/SRP name fields.

### `890ab40b253124c5f1bb4da8dfefbbb004536fb6`
- **Purpose/role:** Long repeated-record transcript seeded from a valid-ish hello.
- **Symbols/config/deps:** `lgcalgost`, `pest`, many repeated `16 03 03 00 44` records.
- **Risks/study notes:** Stresses cumulative-state growth and repeated decrypt/parse loops.

### `890e1123b7c65c368c54a93127636fa47e2a6037`
- **Purpose/role:** Corruption-focused seed with embedded duplicate hello fragments.
- **Symbols/config/deps:** `lkcalkkst`/`localkkst`, abrupt insertion of handshake headers mid-extension block.
- **Risks/study notes:** Checks re-synchronization when nested/overlapping records appear.

### `8945ae4d30f664adbb5f6da5443898c0b9e42a41`
- **Purpose/role:** Numeric-boundary SRP seed with `18446744073709551615` and repeated marker groups.
- **Symbols/config/deps:** `JJJ`, `CCCC...`, large zero runs.
- **Risks/study notes:** Boundary tests for decimal-to-integer conversion and large-field truncation.

### `897bffac360236cd1d778a109d0dd6ae92414810`
- **Purpose/role:** Short malformed hello variant using altered extension IDs.
- **Symbols/config/deps:** Host `noLNLULL...`, odd extension bytes (`0x1f` etc.).
- **Risks/study notes:** Useful for unknown-extension dispatch robustness.

### `89c21d1e8b41ba5a74f9a05b8266115a55e2082a`
- **Purpose/role:** Very small random/broken binary seed.
- **Symbols/config/deps:** No clear complete TLS framing; contains isolated length-like words.
- **Risks/study notes:** Pure parser-hardening input for immediate reject path correctness.

### `89d2f7902e10744e7187e818c4987b98990210ad`
- **Purpose/role:** ClientHello + ciphertext-like continuation with localized text mutation.
- **Symbols/config/deps:** Host `l666666st`, repeated `6666` in payload.
- **Risks/study notes:** Mutation tuned to check parser tolerance to repeated ASCII noise in binary records.

### `89e026f0113a659dd8d40df35e1e2c060f83e333`
- **Purpose/role:** DSA/certificate-text mutation seed similar to `8384...`.
- **Symbols/config/deps:** `DSAPrivateKey`, `2.5.29.19`, injected `H` runs and typo `PrivatAKey`.
- **Risks/study notes:** Good for testing certificate parsing error messages and recovery behavior.

### `8a75ff576ea9d90aa807ce8b06e306283abb6266`
- **Purpose/role:** Structured SRP seed with repeated symbolic blocks.
- **Symbols/config/deps:** `E...`, `k...`, `F...`, hash-like chunks, many zeros.
- **Risks/study notes:** Likely targets fixed-size buffers and substring scan assumptions.

### `8b12514ad59a3257bcde37963a87507291c5bd89`
- **Purpose/role:** Truncated/mutated hello with altered extension/cipher entries.
- **Symbols/config/deps:** Host `lLHHlVVWVV`, altered extension type `0x24`.
- **Risks/study notes:** Good for extension parser robustness with unexpected type ordering.

### `8b2cfe0ed15bdf8ced89f5f2f34d42a42080d8d3`
- **Purpose/role:** ClientHello plus application-like record, close to `87024...`.
- **Symbols/config/deps:** `locQlhmst`, appended `16 03 02 00 b0...`.
- **Risks/study notes:** Reuses known-good structure with subtle mutation for differential crash triage.

### `8b8a7faac6cef0a42b947a5fc97c86b001c1c75e`
- **Purpose/role:** Mostly post-hello TLS records (ciphertext-like), no full hello body.
- **Symbols/config/deps:** Starts with `16 03 01 00 b7`, then `14 03 03`, `16 03 03` blocks.
- **Risks/study notes:** Exercises record-layer parser independent of initial handshake setup.

### `8c4c11e7e226416473b23821492cd13e2e129d14`
- **Purpose/role:** Legacy-ciphersuite-focused hello seed.
- **Symbols/config/deps:** Mixed ciphersuite vector includes old IDs, extension list with unusual ordering.
- **Risks/study notes:** Good for negotiating deprecated suites and verifying graceful reject logic.

### `8c8927a65fd181212b053140ac5e80c8e97530a7`
- **Purpose/role:** Near-valid hello with minor extension vector corruption and appended records.
- **Symbols/config/deps:** Standard `localhost/test` plus malformed signature list and encrypted-like payload.
- **Risks/study notes:** Useful regression seed for subtle extension parsing changes.

### `8cc2d3b34331f444a32c19adc1638bf7761c6b2a`
- **Purpose/role:** SRP/cert-text hybrid seed with large `y` runs and hash-like tokens.
- **Symbols/config/deps:** `1.3.132.0.33`, `NONE`, `ce5ab...`, huge filler areas.
- **Risks/study notes:** Strong candidate for stressing string scanning and null-termination assumptions.

### `8d6a5ee234370e98db7c140c5f859bfca66f5883`
- **Purpose/role:** Repetitive short-pattern corpus entry similar to `83a2...`.
- **Symbols/config/deps:** Long series of repeated `\x81\x01\x00`-like units.
- **Risks/study notes:** Targets parser progress and potential quadratic behavior on repetitive tiny tokens.

### `8db23400acc3a94e58c35b58f3582225ee24d060`
- **Purpose/role:** Minimal seed explicitly containing `+SRP-DSS`.
- **Symbols/config/deps:** Tiny frame with SRP ciphersuite string and short extension body.
- **Risks/study notes:** Good for focused SRP-extension fast-path testing.

### `8dcab9c83f0b54762cd9c852b1479270bf27c382`
- **Purpose/role:** ClientHello variant with injected `SRP-DSs` text in record payload.
- **Symbols/config/deps:** Host `locQlhmst`, altered payload bytes and end truncation.
- **Risks/study notes:** Checks case-sensitivity and unsafe text matching in binary parse paths.

### `8e301840e80cc852274de8d1e652c126605c63b7`
- **Purpose/role:** SRP seed with repeated `x/u/I` runs and truncated tail.
- **Symbols/config/deps:** OID-like `1.3.14.3.2.14`, marker `f357cd2fef348b`.
- **Risks/study notes:** Useful for tests around repetitive parameter blobs and premature EOF.

### `8e3df0556be54cfda0c27453520f1a5114e7f632`
- **Purpose/role:** Concatenated duplicate SRP handshake structures in one file.
- **Symbols/config/deps:** Repeated OID/cert-hash-like substrings and embedded second handshake start.
- **Risks/study notes:** Strong state-reset test; catches parser that fails to isolate message boundaries.

### `8e929b2d640e6018efd5f1da602278423e3fae93`
- **Purpose/role:** Mutated hello with malformed extension types/lengths and altered strings.
- **Symbols/config/deps:** `+SRP-DSSalhost`, `tsot`, broken signature algorithm vector.
- **Risks/study notes:** Targets extension length validation and string field sanitizer behavior.

### `8efb5269606348b657c5bfac9b07676b7d62b06e`
- **Purpose/role:** Structured SRP seed with large `K` runs in key-like region.
- **Symbols/config/deps:** Hash-like anchor `d448d876...`, repeated `p018...`, malformed numeric insertions.
- **Risks/study notes:** Good for large payload handling and parser resilience to embedded high-entropy + repeated chars.

### `8f8b915d847f6d21ec1b2d66223cc9da68b52654`
- **Purpose/role:** Record-type corruption seed (`0x18` content type) with mostly hello-like body.
- **Symbols/config/deps:** Standard extensions plus unusual record type and repeated `(` bytes.
- **Risks/study notes:** Important for strict record-type validation and unexpected-content handling.

### `8f9f3f376df7efb7b1ae10cd63cd9a234c423577`
- **Purpose/role:** Short malformed hello with altered host/test fields.
- **Symbols/config/deps:** `loLNMMCD2`, `tesv`, sparse extension list.
- **Risks/study notes:** Small input for quick-path parser checks and regression minimization.

### `8faa2ec188f7a68ece8ccb2df7ba920b9b37b666`
- **Purpose/role:** Tiny binary fragment seed.
- **Symbols/config/deps:** Minimal TLS-like prefix then abrupt stop.
- **Risks/study notes:** Guards against out-of-bounds and assumes-nonempty-field bugs.

### `8feb6df12d981b0bdd13e763efe66526a222d2e3`
- **Purpose/role:** Hello plus long spray of tiny TLS records with varied one-byte payloads.
- **Symbols/config/deps:** Includes `RC2-40` text and many `16 03 03 00 01 xx` patterns.
- **Risks/study notes:** Excellent for record dispatch loops, alert handling, and repeated minimal record parsing.

### `9027a823db8b73285f653ef5455a550d94be156e`
- **Purpose/role:** Short malformed hello variant with numeric hostname-like token.
- **Symbols/config/deps:** `l883.8.9...`, odd extension type bytes.
- **Risks/study notes:** Tests host/SNI parser assumptions around numeric dotted strings.

### `9031fbca0fb9da65aca5e2423604341682d9d82a`
- **Purpose/role:** Synthetic SRP seed with long `U/C/;` repeated zones.
- **Symbols/config/deps:** Mostly structured preface then very repetitive filler sections.
- **Risks/study notes:** Aims at compression-like expansion paths and repeated-character performance.

### `904bcf77b0adf3f4b35f67c754f64ddee1a2aab0`
- **Purpose/role:** Near-valid hello with corrupted version/random bytes and truncated tail.
- **Symbols/config/deps:** Host `lwcXlhwww`, standard extension list, abrupt end.
- **Risks/study notes:** Useful for early decode error paths after partial successful parsing.

### `905f79337eabe55fbefba70dec8cea2070d01515`
- **Purpose/role:** Mixed-format synthetic handshake with abnormal version/length fields.
- **Symbols/config/deps:** Contains `0808`, many `0x01` runs, odd extension sizes.
- **Risks/study notes:** Targets parser assumptions about version consistency and extension-body entropy.

### `90b7989260054427accf80db14957800db65f3cb`
- **Purpose/role:** Non-ClientHello TLS fragment likely aimed at handshake-type switch logic.
- **Symbols/config/deps:** `16 03 04`, `16 0b ...`, certificate-like framing bytes.
- **Risks/study notes:** Checks parser behavior on unexpected handshake type at session start.

### `90da469215640bd81cc23d5021990b013a110203`
- **Purpose/role:** Short hello variant with partial trailing encrypted payload.
- **Symbols/config/deps:** Host `QocQnhost`, normal extension scaffold, abrupt ciphertext tail.
- **Risks/study notes:** Useful for validating safe failure on truncated post-hello records.

### `91309ecd933f81b4ea588f4ee7f134b263368479`
- **Purpose/role:** Text-pattern-heavy SRP seed with malformed OID/version strings.
- **Symbols/config/deps:** `013..95.3.3.29`, large `o/G/g/w` runs.
- **Risks/study notes:** Good for tokenizer resilience and non-numeric token rejection.

### `92318d1ab60ddeb16e53f09fe0226c855b6ed6b3`
- **Purpose/role:** Multi-record seed similar to `84a6...` with repeated `B` application-data records.
- **Symbols/config/deps:** TLSv1.0 hello, repeated `17 03 01 00 32`, final ciphersuite list.
- **Risks/study notes:** Valuable for repeated-record state handling and memory growth checks.

### `9271e11fee87a30b5bf4a57fc22b007f66a43b45`
- **Purpose/role:** Heavily mutated short hello with malformed lengths and host bytes.
- **Symbols/config/deps:** `DocPlho...`, mixed extension IDs, unusual flags.
- **Risks/study notes:** Targets strict length checking in extension list iteration.

### `92e67d48ab906dc6481280a4a6b359e079e29dec`
- **Purpose/role:** Near-valid hello with small mutations in random and SNI.
- **Symbols/config/deps:** Host `iociliowt`, standard SRP-like extension list, truncated trailer.
- **Risks/study notes:** Good for low-noise regression coverage of hello parsing.

### `93529a81e1913736e10debb6a9fcb6fc38fdb8c3`
- **Purpose/role:** SRP seed combining hash-like identifiers and long repetitive blocks.
- **Symbols/config/deps:** Contains `001bcdb299...`, `UUUU`, `CCCC...`.
- **Risks/study notes:** Tests parser behavior with mixed structured identifiers and repetitive payload.

### `936012b458d965d53b727b42ea3b5cb1d5fa385f`
- **Purpose/role:** Highly synthetic handshake-type matrix with many repeated `0x22`-style tokens.
- **Symbols/config/deps:** Dense sequence of small records/fields and repeated enum-like bytes.
- **Risks/study notes:** Good for fuzzing dispatch tables and unexpected handshake subtype combinations.

### `937555916573158c5b2b7ea404ed7cad9f14009b`
- **Purpose/role:** SRP/cert-marker mutation seed with inserted `m` runs.
- **Symbols/config/deps:** `992ac494...`, `f357cd2fef348b...`, many numeric-zero segments.
- **Risks/study notes:** Targets parser alignment when repetitive marker data appears in key-like fields.

### `93f469a0c3dc8fcc81aae1b1352b742b74765749`
- **Purpose/role:** Near-valid hello with subtle corruption in random/hostname/extension tail.
- **Symbols/config/deps:** Host `GoGiligwt`, swapped chars in `test`, altered signature-alg tail.
- **Risks/study notes:** Good candidate for differential parser behavior from tiny byte-level mutations.

### `94af6711e762fd53650910914038ebab8ceb9eb9`
- **Purpose/role:** Mutated hello with malformed hostname and extension type offsets.
- **Symbols/config/deps:** SNI-like `.1.1.21.18`, odd `M!` length region.
- **Risks/study notes:** Exercises SNI parsing and invalid-length cleanup logic.

### `94e4973ebbe269ed29c413876193e4c7b4e740c2`
- **Purpose/role:** Tiny nonconformant fragment seed.
- **Symbols/config/deps:** No clear full TLS record; random short bytes.
- **Risks/study notes:** Ensures parser safely rejects severely underspecified input.

### `95b7c7cd3e4ec4ad10bd58d711b4e9eb3d1fb160`
- **Purpose/role:** Very short malformed record with embedded ASCII `111`.
- **Symbols/config/deps:** Partial hello framing and abrupt termination.
- **Risks/study notes:** Minimal corpus item for quick fail-path coverage.

### `95dd55fa59013ecaacc4cd1b0fe63728ba20bfe2`
- **Purpose/role:** Ultra-minimal fragment (few bytes).
- **Symbols/config/deps:** Starts like TLS version/random prefix only.
- **Risks/study notes:** Pure bounds-check seed.

### `962c3eb4d71549569105f3fea66dca58f73b5ca1`
- **Purpose/role:** Short hello variant with dot-number hostname token.
- **Symbols/config/deps:** `Io.44.4.9`, modified server random and extension tail.
- **Risks/study notes:** Good for host parsing and unusual extension terminators.

### `96695e9f311638ce2716db792252e8c4ded9c744`
- **Purpose/role:** Long stream of tiny TLS records with one-byte payloads.
- **Symbols/config/deps:** Repeating `16 03 03 00 01 xx`/`16 03` patterns.
- **Risks/study notes:** High-value for loop stability, parser progress, and tiny-record flood handling.

### `9679829b125e3d1481bd3bd287fbdc5ad04b101d`
- **Purpose/role:** Synthetic DSA-key-text mutation with malformed numeric prefix.
- **Symbols/config/deps:** `1590897978359414785`, repeated `DSAPrivateKey` variants and typos.
- **Risks/study notes:** Targets string-based key parser assumptions and malformed key label handling.

### `97431bf3c63e42f07ac26f89b96902aedb014956`
- **Purpose/role:** Repetitive short-pattern seed with occasional anomalies.
- **Symbols/config/deps:** Many `\x81\x01\x00`-style chunks plus injected nonmatching segment.
- **Risks/study notes:** Useful for detecting parser desync after long repetitive runs.

### `97976bafb3b71ae0ef6c4517932be7e5aa2794b2`
- **Purpose/role:** Truncated hello with malformed extension vectors.
- **Symbols/config/deps:** Host `tocQdhmst`, unusual extension bytes (`0x20 ...`).
- **Risks/study notes:** Exercises robust handling of partially declared extension arrays.

### `97d7f651a1b84ee537971ed057c056bd11fab3f6`
- **Purpose/role:** Near-valid hello with mutated bytes and added `+SRP` text in payload.
- **Symbols/config/deps:** `lgcalgost`, `pest`, standard signature list, appended records.
- **Risks/study notes:** Good for verifying no text-triggered parser shortcuts in binary streams.

### `982e06aef3ac471d10dc626597ae8daffd9b6a79`
- **Purpose/role:** Hello with embedded recursive/duplicate header start.
- **Symbols/config/deps:** `localkkst`, inserted `16 03 01 00 b2 ...` mid-stream.
- **Risks/study notes:** Targets nested framing confusion and parser restart safety.

### `986236fe833ddfa2621626b8d552bce58919e39e`
- **Purpose/role:** Long near-valid transcript with mutated payload markers.
- **Symbols/config/deps:** `lgcalgost`, `pest`, many repeated record blocks, one record type flip (`15 03 03`).
- **Risks/study notes:** Valuable for state-machine and alert/data interleaving correctness.

### `986f6cece08753135e3762e1af8a07d4a88182ba`
- **Purpose/role:** Corrupted hello containing duplicated/misaligned tail fields.
- **Symbols/config/deps:** `lkkalkkst`, repeated `\x00k` and partial extension restart.
- **Risks/study notes:** Tests resilience to internal duplication and malformed truncation.

### `98cb877e185fcaad8f4534898b60d605ba2b3a24`
- **Purpose/role:** ClientHello + appended records with one extension type mutation (`0x3d`).
- **Symbols/config/deps:** Host `locQlhmst`, trailing repeated `0x14` bytes.
- **Risks/study notes:** Good for extension-type boundary checks and repeated fixed-byte payload handling.

### `98ecc82928ec6ca2be1d2f65aa8e12c7a55ef528`
- **Purpose/role:** Short malformed hello with numeric host token.
- **Symbols/config/deps:** `l86.0.5.8`, altered session/random and extension end.
- **Risks/study notes:** Useful for SNI parsing edge cases and abrupt EOF handling.

### `99a0a501db0674810eec892a4bd6855f826b5076`
- **Purpose/role:** Numeric-overflow-oriented SRP seed.
- **Symbols/config/deps:** Negative-looking decimal `-217337959792421`, huge `f...` runs, hash-like fragments.
- **Risks/study notes:** Targets signedness issues, decimal parsing overflow, and length/value confusion.

### `99d90b9b434395bd7c6e0949402579ca63b43c17`
- **Purpose/role:** Massive oversized binary seed with sparse TLS framing and huge filler.
- **Symbols/config/deps:** Starts `16 03 03 0c...`, then very long repeated bytes/characters.
- **Risks/study notes:** Critical stress test for memory limits, parse time, and fail-fast guards.

### `9a23d91106243dcbc55b272b7944918cd2f36849`
- **Purpose/role:** Non-hello fragment likely targeting alternate handshake parsers.
- **Symbols/config/deps:** `16 03 04`, handshake-type-like bytes, short extension-like trailer.
- **Risks/study notes:** Good for unexpected message-type entrypoint hardening.

### `9b9e3b6343af53810acee452421561cbae05d211`
- **Purpose/role:** Hello mutated with oversized `n...` block inside extension area.
- **Symbols/config/deps:** Corrupts around cipher/extension region; partially valid signature-alg bytes remain.
- **Risks/study notes:** Tests parser behavior when extension headers are replaced by long arbitrary text.

### `9bea23f4dbb3feeeb7bb6fb698915063c9fa553c`
- **Purpose/role:** Hello seed with heavily zero-padded hostname/extension area.
- **Symbols/config/deps:** `locFFFF...` then large null run and shortened tail.
- **Risks/study notes:** Useful for null-padding handling and extension-length mismatch detection.

### `9c12cf78c8fd0a2d9bfb4f3f87131b0d4330228f`
- **Purpose/role:** Synthetic SRP input with `printableString` marker and long zeros.
- **Symbols/config/deps:** Contains malformed numeric field (`000000z...`) and ASN.1-like text token.
- **Risks/study notes:** Targets ASN.1/text field crossover paths and invalid-char rejection.

### `9c49d532ebc839c2b4469ac2b5e4c742b67a7876`
- **Purpose/role:** Concatenation of two tiny malformed handshake fragments.
- **Symbols/config/deps:** Repeats `16 03 01 00 06 ...` twice then short tail.
- **Risks/study notes:** Good for multi-fragment parsing where each fragment is individually incomplete.

### `9cd9ccb1ba0054ed946d6d4fe7c60f5e6224b2b0`
- **Purpose/role:** Hello with mutated random/version and abrupt binary tail.
- **Symbols/config/deps:** Host typo `loBalhoso`, extension block ends in injected tiny record.
- **Risks/study notes:** Tests mixed-protocol bytes appearing mid-handshake.

### `9cdf463176e56a19e695305c691f931e552d6831`
- **Purpose/role:** Near-valid hello with small field transpositions and max-int marker.
- **Symbols/config/deps:** `lofafhOst`, split `tes`/`t`, payload includes `32767`.
- **Risks/study notes:** Useful for integer boundary checks and typo-level parser robustness.

### `9e14c100b540bc4218fe6e99494d44b0bcb7f6f8`
- **Purpose/role:** Short malformed hello with altered random and SNI-like token.
- **Symbols/config/deps:** Host `l83.3.4.9`, unusual punctuation in random/record bytes.
- **Risks/study notes:** Quick fail-path coverage for malformed session setup.

### `9e605349bf8dcd3f0cb917284f000c5927568c1b`
- **Purpose/role:** Tiny sequence of TLS records with inconsistent lengths/types.
- **Symbols/config/deps:** Repeated `15 03 03 00 02 ...` / `16 03` snippets and null padding.
- **Risks/study notes:** Strong minimal seed for record-layer length/type validation and alert parsing.

