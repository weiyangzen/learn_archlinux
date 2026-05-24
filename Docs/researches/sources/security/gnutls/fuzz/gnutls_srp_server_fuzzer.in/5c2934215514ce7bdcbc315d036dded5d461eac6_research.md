# Research: sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.in/5c2934215514ce7bdcbc315d036dded5d461eac6

Source group: `group-026607-e4e79fba0899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `43775dbb5d6232899c90c58436e6dfbd386e890f`
- **Purpose/Integration:** Mega-seed for `gnutls_srp_server_fuzzer`, dominated by repeated TLS record fragments (`0x16 0x03 0x03`) to drive deep state-machine paths and replay/loop handling in SRP server handshake parsing.
- **Symbols/Config/Deps/Risks/Study:** Repeated handshake+application-like blobs, duplicated blocks, and partial boundaries depend on GnuTLS record decoder + SRP auth path; key risk is parser desynchronization, excessive CPU/memory from repeated frames, and integer/state exhaustion; study with record-boundary tracing and corpus minimization to isolate the minimal crashing transition.

### `4402acae24c79535966c6c17b50f82e447566e82`
- **Purpose/Integration:** Mostly valid TLS ClientHello seed with SRP-ish extension layout and follow-on encrypted/handshake records to reach post-hello paths.
- **Symbols/Config/Deps/Risks/Study:** `localhost`-style SNI, `test` token, common cipher list and extension blocks; depends on TLSv1.0/1.1 parser and SRP credential callback path; risks include malformed continuation record handling and transcript-length mismatches; useful baseline “near-valid” seed.

### `440bb1e7fc77f38328e1e3db5aa51259709a31d0`
- **Purpose/Integration:** Structured ASCII-heavy TLS-like seed targeting certificate/SRP parameter parsing with oversized text fields.
- **Symbols/Config/Deps/Risks/Study:** Contains OID-like text (`1.3.14.3.2.29`), long `K` runs, and numeric blobs (`d448...`); depends on handshake message decoders and certificate-like field parsing; risks are length/offset bugs and big-field allocations; good for boundary checks around variable-length vectors.

### `447cfe9705d24ed5583fbe06cc2eb036f5ca057c`
- **Purpose/Integration:** Mutated TLS handshake carrying OID/text and repeated pseudo-certificate blocks to stress cert/SRP mixed parsing.
- **Symbols/Config/Deps/Risks/Study:** Includes `1.2.840.113549.1.1.11`, `X` padding, and repeated serialized chunks; depends on extension + certificate parser interaction; risks include duplicated structure confusion and parser recursion; study with message-type-aware slicing.

### `44c595443c6ada3dcb4be6e95579f0cb8cc500ef`
- **Purpose/Integration:** Tiny non-conformant binary seed for fast reject-path coverage.
- **Symbols/Config/Deps/Risks/Study:** No stable TLS framing, likely heap-structure mutation artifact; depends on top-level input gatekeeping; risk is OOB read before protocol validation; keep as “invalid-format sentinel.”

### `44ecca821912c43ee64847a2c95f73596ca1e7a2`
- **Purpose/Integration:** TLS ClientHello + many trailing record fragments to exercise reassembly and repeated record consumption.
- **Symbols/Config/Deps/Risks/Study:** Long cipher vector, repeated `BBBB...` payload blocks, mixed record versions; depends on record layer and handshake dispatcher; risks include infinite-loop/partial-read issues and transcript corruption; study with per-record parse outcome logging.

### `4504221ea5762f43a08a7fb178883468d51a8b0f`
- **Purpose/Integration:** Near-valid ClientHello with modified SNI/user strings for extension parsing coverage.
- **Symbols/Config/Deps/Risks/Study:** `locqqhoqq`, `rest`, and signature/hash extension-like bytes; depends on hello extension parser + SRP negotiation; risks are malformed extension length and unsupported algorithm fallback bugs.

### `45321d5877e4894f8e2842124293a64b8542cb5a`
- **Purpose/Integration:** Minimal repetitive alert/record-ID stream for table/enum handling paths.
- **Symbols/Config/Deps/Risks/Study:** Repeated `0x01xx` patterns under TLS record header; depends on alert/cipher parsing loops; risk is unchecked iteration and index overflow; good for fuzzing “many IDs in tiny frame.”

### `45a41caf7c25cd39d95443de576f45f9b833cac6`
- **Purpose/Integration:** Hybrid seed with duplicated ClientHello-style payload and malformed continuation.
- **Symbols/Config/Deps/Risks/Study:** Repeated random/session chunks and partial second hello; depends on handshake restart/error recovery; risks include stale-state reuse after parse failure.

### `4610ec9e129b4406258c78f19abe18f9fc26fd19`
- **Purpose/Integration:** Short ClientHello variant with corrupted hostname and extension IDs.
- **Symbols/Config/Deps/Risks/Study:** `loMNMMMD...`, `tesv`, altered version bytes; depends on SNI/extension parser; risk is null/length misuse in string-based extension decoding.

### `465236a5db2b2c3c93aa8180b4aed49f477b870f`
- **Purpose/Integration:** ASCII-structured long-field seed to stress SRP/certificate parameter buffers.
- **Symbols/Config/Deps/Risks/Study:** `SRP-DSS`, long `t`/`4` runs and repeated pseudo-keys; depends on SRP suite negotiation and cert-like block handling; risks are large allocation and truncation errors.

### `46a88b34828aa399c278730944cfc1a5dd93ab3a`
- **Purpose/Integration:** Very small malformed TLS-like hello for shallow parser robustness.
- **Symbols/Config/Deps/Risks/Study:** Short frame with repeated `1`; depends on initial record/handshake dispatch; risk is underflow in fixed-field reads.

### `46e715dfc742188b9950610852ea24f856a4dcbb`
- **Purpose/Integration:** ClientHello mutation emphasizing odd cipher IDs and hostname mutation.
- **Symbols/Config/Deps/Risks/Study:** `noLNNULL...`, cipher bytes include edge values (`0x7f`); depends on cipher-suite filtering logic; risk is invalid-suite handling bugs and signed/unsigned confusion.

### `470b0c22ee1b12bede24f4f0d4d5e927fecce03a`
- **Purpose/Integration:** Valid-ish hello followed by oversized compressed-looking record chunk.
- **Symbols/Config/Deps/Risks/Study:** Huge repeated byte run after `0x16 0x03 0x02`; depends on record length enforcement; risks include decompression-like bombs and read amplification.

### `471bdf4e32e33d0d85a2e7091a57bbb44a94bc8e`
- **Purpose/Integration:** Hello with one-byte extension corruption and altered suite metadata.
- **Symbols/Config/Deps/Risks/Study:** `locylyowt`, odd extension `0x01`/`0x7f`; depends on extension vector parser; risk is off-by-one in extension iteration.

### `471c5330ef00d477265d4f79425dbb7e4a81e27d`
- **Purpose/Integration:** Multi-record seed including ChangeCipherSpec/Finished-like transitions.
- **Symbols/Config/Deps/Risks/Study:** Includes repeated encrypted-record style blocks and short control records; depends on handshake state transitions beyond ClientHello; risks are illegal-state acceptance and transcript desync.

### `476c711ae268f46f23594045f28a756879107672`
- **Purpose/Integration:** Full path seed (hello + extra records) with duplicated extension blocks.
- **Symbols/Config/Deps/Risks/Study:** Repeated `localhost/test` extension bundles and encrypted-like payload; depends on multi-record parser + SRP auth flow; risk is duplicate-extension handling and state rollback bugs.

### `4868c259bd62f4127e985a25e8f7b151d2d599fc`
- **Purpose/Integration:** Short malformed hello with unusual version/cipher and numeric SNI.
- **Symbols/Config/Deps/Risks/Study:** `l33.3.3.8`, nonstandard fields; depends on strict version checking; risk is permissive downgrade path errors.

### `49a6da2330bfdf53f42e07d27cc1d2a78d63ee95`
- **Purpose/Integration:** Hello + follow-up record with heavily altered signature-algorithm extension.
- **Symbols/Config/Deps/Risks/Study:** Corrupt extension bytes inside otherwise standard seed; depends on signature/hash preference parser; risk is invalid enum propagation into crypto selection.

### `49a7f02b4bd38fa57296ab5f0a98b85868535dbf`
- **Purpose/Integration:** Truncated hello with mutated SNI and reduced extension set.
- **Symbols/Config/Deps/Risks/Study:** `lkcaSPP-t`, shortened tails; depends on partial-input handling; risk is parser reading beyond provided handshake length.

### `49e972e0c25ebd4822b516acb4967f66e55a5e10`
- **Purpose/Integration:** High-entropy multi-record seed for record-layer resilience under mixed valid/invalid chunks.
- **Symbols/Config/Deps/Risks/Study:** Repeated `B` blocks, long padding and nested fragments; depends on record framing + handshake parser; risks are CPU blowup and state corruption from noisy tails.

### `4acf3cd91a9ffb79381f5a08ff4505b0f1bcd75a`
- **Purpose/Integration:** Certificate-like oversized field seed with duplicated handshake segments.
- **Symbols/Config/Deps/Risks/Study:** Contains pseudo-hex cert fields and duplicated subrecords; depends on cert parser and SRP-cipher interaction; risks include bigint/string parse overflow and duplicated-message confusion.

### `4b4c68791d5dab4a5b873009f345b79cbc3f5a86`
- **Purpose/Integration:** Long ASCII pattern seed targeting parser tolerance of symbolic runs and inserted metadata.
- **Symbols/Config/Deps/Risks/Study:** Heavy `- i p q` patterning and large zero zones; depends on length-field validation; risk is accidental quadratic scans in delimiter-heavy data.

### `4bc1036748c3fe1e1ef23440d63ec0c6a7c00fd9`
- **Purpose/Integration:** Minimal binary fragment for non-TLS fast-fail path.
- **Symbols/Config/Deps/Risks/Study:** Starts with short control-like bytes, lacks coherent TLS frame; depends on input precheck; risk is unchecked struct casts on tiny buffers.

### `4c114d78819d7b45fb42d833394b9bc8167ffb0a`
- **Purpose/Integration:** Large fixed-width textual seed with repeated `l` fields and pseudo-key chunks.
- **Symbols/Config/Deps/Risks/Study:** Embedded long numeric and `BBBB...` blobs; depends on cert/SRP field parsing; risks are integer conversion corner cases and truncation bugs.

### `4c9727c460feed58a6f1eb375bf607eb8bfcf04b`
- **Purpose/Integration:** Repeating short TLS records to stress record loop and fragment stitching.
- **Symbols/Config/Deps/Risks/Study:** Many tiny `0x16 0x03 0x01` + `loca/lo?a` snippets; depends on repeated record header parsing; risks include loop starvation, stale-buffer reuse.

### `4cbc50f4012cd36bf54a9844ef495bef7b111328`
- **Purpose/Integration:** Structured hello + second malformed vector to hit secondary parse paths.
- **Symbols/Config/Deps/Risks/Study:** `o/m/g/w` long pattern runs and nested hello fields; depends on extension parser and continuation handling; risk is parser branch confusion with near-duplicate payloads.

### `4cf58c6312d8fb764f48aed6eb48fe3adcde63f0`
- **Purpose/Integration:** OID-mutated hello with large symbol runs and sparse tail controls.
- **Symbols/Config/Deps/Risks/Study:** Corrupted `1.3.14.3.:.29`, `M/s/X` expansions; depends on tolerant text/binary parsing in cert-like area; risks are bad OID tokenizer assumptions.

### `4d09230c82e15786214792b2e17fadbc4e987d57`
- **Purpose/Integration:** Numeric-overflow themed seed with huge decimal fields and DSA key strings.
- **Symbols/Config/Deps/Risks/Study:** `1590897978359414785`, repeated `DSAPrivateKey`; depends on integer parsing and key-identifier handling; risks are 64-bit overflow and pathological string scans.

### `4db5ac9ed9bd045f50b602210f2a82c2c2b55bff`
- **Purpose/Integration:** Hello with subtly corrupted extension bytes to test graceful reject.
- **Symbols/Config/Deps/Risks/Study:** `lMHHlWWWWV`, nonstandard sig/hash list; depends on extension parser; risk is mis-sized extension read.

### `4dbcb672ffd77c17daf9afa20f9327a4488617ab`
- **Purpose/Integration:** Tiny binary non-protocol seed for reject-path coverage.
- **Symbols/Config/Deps/Risks/Study:** Short control block only; depends on earliest input guards; risk is uninitialized-state use on early return.

### `4dbd3b8e07686c79d5ecefded59cdb20aeeed23e`
- **Purpose/Integration:** Full handshake-style seed with `LEGACY` SNI mutation and many encrypted-like records.
- **Symbols/Config/Deps/Risks/Study:** Standard hello scaffold + large post-hello blobs; depends on legacy-version compatibility paths; risks include downgrade/state mismatch and duplicate encrypted-record handling.

### `4dcfc366077a2b68126789ed37d3804943ec44fe`
- **Purpose/Integration:** Short binary block likely from structure fuzzer, not full TLS.
- **Symbols/Config/Deps/Risks/Study:** Pointer-like offsets and little-endian-looking integers; depends on top-level demux robustness; risk is accidental interpretation as valid length headers.

### `4de4e75cbbec19fe081450df794ce4a6547eff17`
- **Purpose/Integration:** Truncated hello with SRP token mutation (`lkcaSRP-t`) to hit auth suite parsing.
- **Symbols/Config/Deps/Risks/Study:** Altered ext/cipher bytes and shortened tail; depends on SRP extension extraction; risk is partial-field dereference.

### `4e0a81a7ca680b397926b34e7b67cc21a59064f5`
- **Purpose/Integration:** Certificate-ish long-field mutation with `DSAP...PrivateKey` text and large zeroed regions.
- **Symbols/Config/Deps/Risks/Study:** Mixed OID-like numbers and huge sparse blocks; depends on cert parser + memory handling; risks include large-copy costs and parse fallback bugs.

### `4ea2d89303be796278fdf96468ff55eaa8b217b7`
- **Purpose/Integration:** Boundary-value seed using `73709551615` and repetitive payload to trigger integer edge behavior.
- **Symbols/Config/Deps/Risks/Study:** Long `Q` runs, duplicated key-like chunks; depends on numeric conversion and vector length checks; risks are wraparound and oversized allocation.

### `4f10bea6100f90da9fe6959f5b12b7a694e59648`
- **Purpose/Integration:** Similar to `4cbc50...` pattern-run seed for parser resilience under high redundancy.
- **Symbols/Config/Deps/Risks/Study:** `o/g/w/X/W` runs with duplicated extension scaffold; depends on length-controlled loops; risk is quadratic behavior on repetitive content.

### `4f1b6663bc200c8b5172c1448d05eaeb9986106a`
- **Purpose/Integration:** Small malformed hello with odd SNI (`l00.5.4.0`) and cipher mutation.
- **Symbols/Config/Deps/Risks/Study:** Few fields valid, many byte-level corruptions; depends on cipher and SNI parser; risk is input sanitation bypass.

### `4faecbc17ecd03ae4cc4db6b89b453013246f206`
- **Purpose/Integration:** Large DSA/private-key themed structured seed targeting cert/SRP parsers.
- **Symbols/Config/Deps/Risks/Study:** Repeated `DSAPrivateKey` strings, numeric OID-like tails, giant paddings; depends on key format handling; risks include parser confusion between textual and binary encodings.

### `4fd315932647247f2ba3fea90b22ba48fe95984f`
- **Purpose/Integration:** DTLS-like short header fragment to hit alternative record-path validation.
- **Symbols/Config/Deps/Risks/Study:** `0x16 0x03 0x04`-style framing with tiny body; depends on version/epoch parsing guards; risk is assuming TLS layout in DTLS-ish input.

### `506097ea7b24801057ef59947d3958b183008b91`
- **Purpose/Integration:** Full-path seed with duplicate hello/encrypted transitions and injected long garbage sequence.
- **Symbols/Config/Deps/Risks/Study:** Standard hello scaffold, repeated finished-like records, large filler bytes; depends on state machine after key-change; risks are post-auth parser desync and overflow in transcript accumulation.

### `51be809ad8d27b2fdd62934f00f8467b1a1cb5be`
- **Purpose/Integration:** Oversized symbol-run certificate-style seed with duplicated handshake blocks.
- **Symbols/Config/Deps/Risks/Study:** Massive `S` fields and duplicated cert-ish chunks; depends on cert chain parsing and handshake continuation; risk is memory pressure and duplicate-message misclassification.

### `51c9dfd61311dc86a85226d9ffb9ec0b31c132fc`
- **Purpose/Integration:** Short hello + abrupt record cut to test EOF behavior mid-flow.
- **Symbols/Config/Deps/Risks/Study:** `loBBBhost`, abrupt tail after server-record header; depends on streaming parse logic; risk is use-after-partial-parse state.

### `537aebbc900962f7a3fab44c909a7f4605e5379c`
- **Purpose/Integration:** Duplicate ClientHello blocks in one input to stress replay and duplicate-extension handling.
- **Symbols/Config/Deps/Risks/Study:** Repeated `localhost/tesu` sections and duplicated encrypted payloads; depends on parser reset logic; risk is duplicated vector accumulation bugs.

### `54287f9153b7f2b7ec05c42c8d21f010e5d0ddf5`
- **Purpose/Integration:** SRP-DS token seed with long series of one-byte TLS records to stress state churn.
- **Symbols/Config/Deps/Risks/Study:** Repeating `0x16 0x03 0x03 0x00 0x01` style fragments; depends on state transitions for many tiny records; risks include tight-loop performance bugs and missed termination conditions.

### `5441b17c7aefe85a0108906d023afdfc2123e24c`
- **Purpose/Integration:** Heavy repeated encrypted-record corpus entry for post-hello parser robustness.
- **Symbols/Config/Deps/Risks/Study:** Many nearly identical `0x16 0x03 0x03` chunks; depends on record-layer loop and decrypt-failure handling; risks are replay amplification and CPU exhaustion.

### `5489a3d5781e16dcfc1ddfea1e91b43a55b6831b`
- **Purpose/Integration:** Structured numeric/OID seed duplicated in-place to test repeated large message handling.
- **Symbols/Config/Deps/Risks/Study:** `NORM`, long `3` runs, duplicated body + trailing `0x12 0x00 0x00 0x30`; depends on parser idempotency for duplicated chunks; risk is cumulative length overflow.

### `54ad09171bb66f85c0597e4edc638773d9ff8154`
- **Purpose/Integration:** Minimal repetitive alert-style seed for alert parser boundaries.
- **Symbols/Config/Deps/Risks/Study:** Repeated short `0x15 0x03` patterns; depends on alert decoder; risk is repeated-alert infinite processing.

### `55a710223fd304c0c920e1f78808497d06f2ed96`
- **Purpose/Integration:** Compact malformed hello with bad random/session formatting.
- **Symbols/Config/Deps/Risks/Study:** `loNNRMA...`, odd version/cipher bytes; depends on strict ClientHello field validation; risk is mis-sized random/session parsing.

### `5654e6764601aa240716f1e6a74ac8ca370b63e7`
- **Purpose/Integration:** Corrupted hello followed by mutated encrypted-like payload.
- **Symbols/Config/Deps/Risks/Study:** Weird host `lFFFFFFFFF`, broken `test` field, long high-entropy tail; depends on robust fallback after malformed hello; risk is stale-state carryover.

### `5668958be4dd0c8d8cdf60f07167ac9150ab51fb`
- **Purpose/Integration:** Large fixed-pattern cert-like seed (`J/T/E`) for vector-length and copy operations.
- **Symbols/Config/Deps/Risks/Study:** Repeated runs + embedded key-like hex text; depends on certificate/SRP parameter parsing; risks include buffer overrun and slow-path scans.

### `56a032582f5dfb8bf57323ac57132b3a702b5b79`
- **Purpose/Integration:** Tiny non-TLS fragment for invalid-format gate testing.
- **Symbols/Config/Deps/Risks/Study:** Minimal binary offsets and counters; depends on top-level magic/version checks; risk is accidental deep parse on random bytes.

### `575ad487b3bf1fd0630a07fe04fe4199dc2e6d52`
- **Purpose/Integration:** Slightly corrupted hello focused on extension-field bit flips.
- **Symbols/Config/Deps/Risks/Study:** `nocalhnst`, altered extension list bytes; depends on extension dispatch; risk is incorrect bounds on short extension data.

### `58945d3429136017edef5bf24bbaa9630a17f4e3`
- **Purpose/Integration:** Very long repeated short IDs under tiny TLS frame for stressing loop counters.
- **Symbols/Config/Deps/Risks/Study:** Repeated `0x01xx` entries with minor anomalies; depends on iteration limits; risks include O(n²) or overflow in item-counting logic.

### `58f0aff0a898576840f5f02f9acd36d8c6428eed`
- **Purpose/Integration:** Minimal variant of `58945...` for quick coverage of same parser.
- **Symbols/Config/Deps/Risks/Study:** Tiny repeated-ID payload; depends on same table parser; risk is early-exit inconsistency vs long variant.

### `59841ecb9a33923b166c99b48e6d37f3856e6f34`
- **Purpose/Integration:** Massive repeated-ID corpus entry for maximal iteration stress.
- **Symbols/Config/Deps/Risks/Study:** Long monotonic `0x01xx` stream with interruptions; depends on bounds checks and loop termination; risks include integer overflow and watchdog-triggering workloads.

### `59f81b93a8dfdcfc448f9e7c51439f7bde103fdd`
- **Purpose/Integration:** SRP/RC2-40 themed tiny-record storm after hello.
- **Symbols/Config/Deps/Risks/Study:** `RC2-40` token plus many one-byte records; depends on suite-name handling and record loop; risk is rare-cipher path bugs plus loop churn.

### `5b657417cd22029ad24d289df3069dd2f2e5d96a`
- **Purpose/Integration:** `J/E` repetition cert-like seed variant.
- **Symbols/Config/Deps/Risks/Study:** Same structural class as `566895...` with slight field mutations; depends on cert vector parser; risk is near-duplicate corpus bloat (candidate for minimization).

### `5b7cc246a7d8982c93db38737bde4b68a6170e76`
- **Purpose/Integration:** Corrupt hello with repeated `0x02` blocks in extension area.
- **Symbols/Config/Deps/Risks/Study:** Dense low-entropy extension body; depends on extension length parser; risk is degenerate loops on homogeneous bytes.

### `5bbf78a99278cab64e0c4cf3e0131538b07614f5`
- **Purpose/Integration:** Hello mutation with hostname and extension nibble flips.
- **Symbols/Config/Deps/Risks/Study:** `loalaaost`, altered extension bytes; depends on SNI and signature-list parser; risk is off-by-one in compact extension lists.

### `5bff3d29a639317391c094f8fb2766ee08690887`
- **Purpose/Integration:** Composite seed concatenating multiple hello/record sequences.
- **Symbols/Config/Deps/Risks/Study:** Inlined second ClientHello and mixed `SRP-DSS`/`localhost` chunks; depends on parser behavior with concatenated sessions; risk is cross-session state leakage.

### `5c171f429eb8f554c8d6a3565f885e536d870df5`
- **Purpose/Integration:** SRP-DS tiny-record storm seed (variant of `54287...`).
- **Symbols/Config/Deps/Risks/Study:** Repeated one-byte records and long sequence chains; depends on record loop hardening; risks are high CPU and state machine drift.

### `5c2934215514ce7bdcbc315d036dded5d461eac6`
- **Purpose/Integration:** Corrupted hello with `RC2-40` token and embedded partial second flow.
- **Symbols/Config/Deps/Risks/Study:** Mixed fragments (`SECURED`-like snippets), partial records; depends on error recovery; risk is parse continuation after fatal decode errors.

### `5c2d02789138d55441db73e694f00c0990f4d323`
- **Purpose/Integration:** Small hello mutation for extension-length edge cases.
- **Symbols/Config/Deps/Risks/Study:** `llcallost`, `tess` and short tail; depends on text field length handling; risk is null-termination assumptions.

### `5cd2ea506532a3b40f7ab352d3c9bf96e1b6a9da`
- **Purpose/Integration:** Hello with mostly-zero random/session fields for atypical entropy path.
- **Symbols/Config/Deps/Risks/Study:** Zero-heavy headers, odd host `ppp?lhost`; depends on random/session validation logic; risk is unexpected acceptance of invalid randomness.

### `5cec73abbc04ccd0e29848b2112320f186c56bc6`
- **Purpose/Integration:** Compact hello mutation with changed host and cipher bytes.
- **Symbols/Config/Deps/Risks/Study:** `l77.7.7.9`, altered version/cipher list; depends on cipher filtering and SNI parsing; risk is lenient parser accepting malformed host names.

### `5d104ebf143f03100035506b65ce8b9372cf4ff8`
- **Purpose/Integration:** Hello with corrupted random and numeric overflow-like text (`922337...`).
- **Symbols/Config/Deps/Risks/Study:** Contains huge decimal token in tail; depends on text-to-int conversion if reached; risk is signed overflow path bugs.

### `5d12ae7831772a8847622dd816358cd4d5e37223`
- **Purpose/Integration:** Near-valid full handshake with corrupted encrypted record payload and suite label injection.
- **Symbols/Config/Deps/Risks/Study:** Includes `SRP-DSS` inside encrypted-like region; depends on parser robustness under ciphertext garbage; risk is decrypt-failure path memory safety issues.

### `5d93b9df199505e962ad0807d382669e8d1e00a7`
- **Purpose/Integration:** Numeric-extreme ASCII seed with giant repeated digits/chars.
- **Symbols/Config/Deps/Risks/Study:** Long `2/U/C` sequences and sparse control bytes; depends on vector-length parsing; risk is expensive scans and conversion overflow.

### `5e0b90b24785bbdd0991e545f0c067b63274e17f`
- **Purpose/Integration:** DTLS-like short control fragment for alternate protocol path rejection.
- **Symbols/Config/Deps/Risks/Study:** `0x16 0x03 0x04` + tiny headers; depends on version demux; risk is wrong parser chosen for DTLS-ish input.

### `5e3a03f2708897c6274bbd021a00604a25295b1f`
- **Purpose/Integration:** Large textual certificate-style blob with repeated key-like hex strings.
- **Symbols/Config/Deps/Risks/Study:** Extensive `J` runs and pseudo-cert hashes; depends on cert parsing memory management; risks include oversize vector allocation and parser timeout.

### `5e45d17c85beca7209427c64971ecb11a386c55f`
- **Purpose/Integration:** Truncated post-hello seed with immediate server-record-like bytes.
- **Symbols/Config/Deps/Risks/Study:** Missing clean handshake boundaries; depends on robust EOF handling mid-state; risk is partially initialized crypto state use.

### `5e63ccffb8a0873e6644af91c5de3f462e1f1860`
- **Purpose/Integration:** TLS seed with massive `0x02` padding and malformed cipher list to stress length validation.
- **Symbols/Config/Deps/Risks/Study:** Huge homogeneous extension body and trailing record switch; depends on extension parser limits; risk is large-copy OOB and parser stalls.

### `5ed1b2c83f8287403e8bbbdb8bc98fed47a4e179`
- **Purpose/Integration:** Tiny duplicated-short-record seed for handshake header edge behavior.
- **Symbols/Config/Deps/Risks/Study:** Repeats short hello fragments with malformed counters; depends on record-length sanity checks; risk is inconsistent short-frame handling.

### `5f1fe7d2c785f52edf6e988d5e7a19450aa52fba`
- **Purpose/Integration:** Hello mutation containing explicit small integer token (`32767`) near extension tail.
- **Symbols/Config/Deps/Risks/Study:** Corrupt `tes` field and shortened metadata; depends on integer parsing in extension/callback code; risk is signed boundary mishandling.

### `5fd221945e2c8446781490697d7658fc900d5c03`
- **Purpose/Integration:** Hello + large malformed follow-up record with repeated `G` and mixed valid-like encrypted record tail.
- **Symbols/Config/Deps/Risks/Study:** Hostname corruption and long junk payload; depends on transition from hello to next record; risk is parser continuation into garbage.

### `603e03fc9d223717d87bf06141423ee31201791d`
- **Purpose/Integration:** Hello mutation embedding `SRP-DSS` in random area to test protocol-field contamination.
- **Symbols/Config/Deps/Risks/Study:** Mostly standard scaffold with altered bytes; depends on random/session integrity assumptions; risk is accidental string parsing of binary fields.

### `606b30609bd2a63ccf49a449ae8a643f6ac28140`
- **Purpose/Integration:** Minimal opaque binary sample for generic reject path.
- **Symbols/Config/Deps/Risks/Study:** Very short packet, no TLS coherence; depends on input validation front end; risk is tiny-buffer OOB read.

### `609813b6a6078b047b782c8f8bc7fe5107dd39e3`
- **Purpose/Integration:** Small structured binary with repeated 32-bit-like fields.
- **Symbols/Config/Deps/Risks/Study:** Appears like serialized object, not full TLS; depends on parser’s ability to reject non-protocol shapes safely; risk is misinterpreting binary as length headers.

### `60eb649e5d700ac53f5997984ee7f441fbba47a5`
- **Purpose/Integration:** Composite long seed mixing full hello+records and enormous zero padding.
- **Symbols/Config/Deps/Risks/Study:** Includes both valid-like handshake sections and huge trailing empties; depends on stream parser reset across concatenated flows; risk is resource waste and stale-state reuse.

### `60fd031de5ec103b2276b915a2ad5c607e9c073e`
- **Purpose/Integration:** Pattern-run hello seed (`o/g/W`) with malformed nested second block.
- **Symbols/Config/Deps/Risks/Study:** Altered record header byte in first frame and long repeats; depends on header strictness and nested parse aborts; risk is accepting invalid content type/version.

### `6125408297f621ee73564421f57f424bc0d87750`
- **Purpose/Integration:** Hello with one-byte corruption in extension area and abbreviated tail.
- **Symbols/Config/Deps/Risks/Study:** Mostly standard `localhost/test` scaffold; depends on extension parser resilience; risk is partial decode with inconsistent internal state.

### `61b3d6ae0f42df31c9cc57dd7839993a58f4b344`
- **Purpose/Integration:** Large `E/Q` run seed for oversized vector handling.
- **Symbols/Config/Deps/Risks/Study:** Repeated placeholders and large zero-padding; depends on length-bounded copy logic; risk is allocator pressure and slow scans.

### `62153edf2f36681fef321a73ec28fb1f7e6b2966`
- **Purpose/Integration:** Corrupted hello + malformed server record with repeated `0x14` bytes.
- **Symbols/Config/Deps/Risks/Study:** Cipher list mutation (`0x3d`), noisy tail; depends on post-hello transition safety; risk is incorrect control-message parsing.

### `63ed510f47cc8877c38cc7f98f08fb68f630b759`
- **Purpose/Integration:** Numeric-max themed ASCII seed with large `R/C` runs.
- **Symbols/Config/Deps/Risks/Study:** Includes huge decimal (`551615`) patterns and long repeats; depends on parsers that decode textual numeric fields; risk is overflow and time-heavy parsing.

### `6455b8b64c02ebc34b6167c096a660088fc1ec24`
- **Purpose/Integration:** Extremely long repeated-ID stream (stress variant).
- **Symbols/Config/Deps/Risks/Study:** Thousands of `0x01xx`-like entries; depends on iteration guards; risk is loop counter overflow/DoS-style runtimes.

### `6482b863e2759174d5d07f079722113447951433`
- **Purpose/Integration:** Medium repeated-ID stream with a malformed token in the middle.
- **Symbols/Config/Deps/Risks/Study:** Similar to `6455...` but with injected anomaly (`@`/non-seq byte); depends on robust malformed-item handling; risk is parser abort inconsistency.

### `64c45f5746bc642fe072f0cd153bb1d72053e6d3`
- **Purpose/Integration:** Duplicate of `440bb...` class (long K-runs and pseudo-cert fields).
- **Symbols/Config/Deps/Risks/Study:** Targets large textual vectors and OID-like parsing; depends on cert/SRP field decoders; risk is allocation/bounds faults.

### `651ecdc2f3d27b04ebe593faf2dd19d8b1445811`
- **Purpose/Integration:** ASCII-run seed emphasizing sparse meaningful tokens among large filler.
- **Symbols/Config/Deps/Risks/Study:** Mix of `- i q` runs plus embedded hash-like values; depends on parser skipping unknown/garbage areas; risk is accidental deep parse from garbage.

### `657485f4317feb2f5e2c454652090c312c3f2a63`
- **Purpose/Integration:** Hello mutation with extension-length corruption and odd cipher list.
- **Symbols/Config/Deps/Risks/Study:** `lommmhost`, altered extension bytes; depends on extension table parser; risk is out-of-range extension IDs causing invalid jumps.

### `65871c455eeaa47881532356c77def9e52ea7666`
- **Purpose/Integration:** Hello with broken random/cipher fields and abrupt malformed follow-up.
- **Symbols/Config/Deps/Risks/Study:** `lssQlhsst`, broken `test` token bytes; depends on string/extension parser robustness; risk is UTF/binary confusion in SNI-like fields.

### `6594d5b8c5d3e9991815fe8faadcc96db876e77a`
- **Purpose/Integration:** TLS-like configuration seed with huge low-entropy extension body (`0x02` runs).
- **Symbols/Config/Deps/Risks/Study:** Contains full cipher vector + massive extension payload; depends on extension size checks; risk is oversized vector allocation and parser slowdown.

### `66500fbd5d4bf2df510af2df4a336e0fb05424fe`
- **Purpose/Integration:** Truncated hello variant with SRP hostname mutation.
- **Symbols/Config/Deps/Risks/Study:** `RkcaRRR-t`, short extension tail; depends on early parse error handling; risk is partial object lifetime bugs.

### `66dc4b2b4b416a3457ca7c4c50a5c26f747a3543`
- **Purpose/Integration:** Multi-record seed with very large homogeneous payload and repeated transition markers.
- **Symbols/Config/Deps/Risks/Study:** Long repeated bytes before `BBBB...` record; depends on record split/continuation logic; risk is length mismatch and memory thrash.

### `673e05639f1c6ab51c7505e8ee81bae2cd4550a8`
- **Purpose/Integration:** Relatively valid TLS1.2-style ClientHello with modern cipher list and ECDH key-share-like extension.
- **Symbols/Config/Deps/Risks/Study:** Includes many standard suites, supported groups, key-share block; depends on broader TLS hello parser even in SRP target; risk is cross-feature interaction (SRP target receiving non-SRP TLS1.2 features).

### `67584032086890aa0502d9c818954a26b34c2f98`
- **Purpose/Integration:** Record-flood seed with tiny records and giant repeated junk body.
- **Symbols/Config/Deps/Risks/Study:** Repeated `0x16 0x03 0x03 0x00 0x0a` fragments followed by massive padding; depends on record-loop limits; risk is DoS-like parsing time.

### `67adc480a3fd8a90a039c396ec74ca5867c4ab84`
- **Purpose/Integration:** Small malformed hello (`l55.5.5.9`) for SNI/cipher edge coverage.
- **Symbols/Config/Deps/Risks/Study:** Minor field flips only; depends on strict hello validation; risk is inconsistent validation between similar seeds.

### `6807797176ffef6a1208d87882e2d5a07240f2bc`
- **Purpose/Integration:** DTLS-like short frame with odd counters and trailing bytes.
- **Symbols/Config/Deps/Risks/Study:** Mixed header values and little data; depends on version/content-type reject logic; risk is misparsed record header lengths.

### `681c1936cb53da39c922499f37c17f732dcc803a`
- **Purpose/Integration:** Hello mutation with one-byte corruption in cipher vector.
- **Symbols/Config/Deps/Risks/Study:** `hhcalhost`, odd byte in suite list; depends on suite parsing; risk is index errors on malformed suite vector.

### `683845a173776e018483218e7fa6355c5437aca1`
- **Purpose/Integration:** High-structure TLS1.0/1.1 hybrid with multiple hellos and large random keying payload.
- **Symbols/Config/Deps/Risks/Study:** Sequential hellos, long crypto-like blob, rich extension/cipher variety; depends on multi-hello/session-reset behavior; risk is parser confusion across concatenated valid sessions.

### `68e3627946e5576ec05ea8e87b5856b6bb8854ce`
- **Purpose/Integration:** Delimiter-heavy ASCII seed with long dash runs and sparse meaningful tokens.
- **Symbols/Config/Deps/Risks/Study:** Large `-` segments + embedded hash-like fields; depends on parser’s rejection efficiency; risk is pathological scanning in repeated delimiters.

### `6924bb0ce3de27ad6cff90b5fabfd5ab6be48c63`
- **Purpose/Integration:** Binary object-like seed with repeated `0x22` patterns and nested small frames.
- **Symbols/Config/Deps/Risks/Study:** Looks like serialized structure, not canonical TLS; depends on safe invalid-input handling; risk is interpreting repeated control bytes as lengths.

### `69ed410d92d464e7805a460f3c32b0e751313d52`
- **Purpose/Integration:** Numeric boundary seed with huge decimal tokens and repeated char blocks.
- **Symbols/Config/Deps/Risks/Study:** `8446744073709551615` style content; depends on numeric parsing safeguards; risks are overflow and truncation.

### `6a10b296fa1027039812661bc5d5c009b855fe99`
- **Purpose/Integration:** Tiny malformed handshake with duplicated short hello tokens.
- **Symbols/Config/Deps/Risks/Study:** Minimal bytes, repeated partial lengths; depends on small-buffer parsing; risk is underflow/overread.

### `6ab7cbe5c1071a8da1bf519f19c7bd60457cf22a`
- **Purpose/Integration:** Hello mutation with heavily corrupted suite vector.
- **Symbols/Config/Deps/Risks/Study:** `lecelhest` and broken suite bytes; depends on suite-vector iteration; risk is uneven handling of invalid pair alignment.

### `6abd102e2ae07b399f176a3eb5b8026e1673dcd0`
- **Purpose/Integration:** Short mixed binary+hello fragment to test parser synchronization.
- **Symbols/Config/Deps/Risks/Study:** Starts with non-TLS header then embeds hello-like bytes; depends on start-of-frame sync logic; risk is false-positive protocol detection.

### `6b125ff4287a45b41cd133f5553a811def9d9ead`
- **Purpose/Integration:** TLS-like config seed with huge repeated `0x1d` entries.
- **Symbols/Config/Deps/Risks/Study:** Emphasizes extension/suite repetition counts; depends on dedup/iteration limits; risk is large linear scans and duplicate handling bugs.

### `6b15406844c43ddad83f347aba2edaf41d14e37d`
- **Purpose/Integration:** Corrupted hello with dense `0x02` padding and short trailer.
- **Symbols/Config/Deps/Risks/Study:** Similar class to `5b7cc...`; depends on extension-length validators; risk is accepted malformed extension bodies.

### `6bb248be39d3bec7a6dada656e640b71bbdb9f3c`
- **Purpose/Integration:** Minimal binary blob for reject-path.
- **Symbols/Config/Deps/Risks/Study:** No complete TLS framing; depends on outer input sanity checks; risk is unsafe short-buffer handling.

### `6d15bc520174e69044deff444e6b02722f1a7ba5`
- **Purpose/Integration:** Full hello + encrypted records prefixed by long zero pad to test skipping/realignment.
- **Symbols/Config/Deps/Risks/Study:** Leading null block before normal scaffold; depends on parser reset at first valid record; risk is time wasted on zero runs and state confusion.

### `6db57a95acb0c6891b581504d0eb822fef3f8c60`
- **Purpose/Integration:** Hello mutation + embedded secondary hello fragment.
- **Symbols/Config/Deps/Risks/Study:** Corrupted hostname and mixed nested records; depends on nested/concatenated message handling; risk is recursive parse without proper boundaries.

### `6e2dfe2d2ae8b320fb815a888482ce7441ca9846`
- **Purpose/Integration:** Extremely long repeated-ID stream with injected text marker (`KX-ALL`).
- **Symbols/Config/Deps/Risks/Study:** Same stress family as `6455...` but with midstream perturbations; depends on stable item parsing under corruption; risk is parser lockup and state corruption.

### `6e5fff66361547461fe0a71b805eefb1f763a3c7`
- **Purpose/Integration:** Binary record with huge repeated `V` fields and mixed control bytes.
- **Symbols/Config/Deps/Risks/Study:** Not valid TLS session framing; depends on robust non-protocol rejection; risk is accidental array-length explosion from repeated markers.

### `6f108168939060b022c8d991986170d0a259d016`
- **Purpose/Integration:** Hello with repeated encrypted records intended to hammer post-hello record loop.
- **Symbols/Config/Deps/Risks/Study:** Many identical `0x15/0x16 0x03 0x03 0x00 0x44`-style chunks; depends on error handling in encrypted record path; risk is repetitive-failure loops and memory churn.

### `6f5b8c541859ebda4215774f36dab79f397fd059`
- **Purpose/Integration:** Hybrid structured seed with nested pseudo-hello and excessive zero fields.
- **Symbols/Config/Deps/Risks/Study:** Conflicting version fields and repeated header tokens; depends on strict message-boundary checks; risk is parser accepting nested malformed handshake.

### `6f72cef5b6970d3c58ef2d9463fcef0e0ebc82d2`
- **Purpose/Integration:** OID-mutated ASCII-heavy seed (`M/s/X` family).
- **Symbols/Config/Deps/Risks/Study:** Corrupt OID and massive repeated symbolic runs; depends on cert-like parser branches; risk is text parser robustness and memory usage.

### `6fb36cb78087abccf2524e1d99559b08486a19bf`
- **Purpose/Integration:** Short malformed hello with abrupt truncation near second record start.
- **Symbols/Config/Deps/Risks/Study:** `locQvhmsv`, altered lengths; depends on truncation-safe parser; risk is read-past-end at boundary.

### `6fbe21533c34d660cb117f093d2b268baadcffef`
- **Purpose/Integration:** Binary/object-like fragment with mixed control headers and embedded partial TLS bytes.
- **Symbols/Config/Deps/Risks/Study:** Little coherent TLS structure; depends on demux robustness; risk is misclassification into deeper parser.

### `6fe3e4fb1d0e4fc38037f718ee871201522237cf`
- **Purpose/Integration:** Short hello with truncated cipher list/extension end.
- **Symbols/Config/Deps/Risks/Study:** Ends near `0x2f` fragment; depends on EOF-safe extension parsing; risk is unterminated vector handling.

### `701d3b598b92f1043c2733a04f54ef83cb86175b`
- **Purpose/Integration:** Binary heap-structure-like seed containing repeated offset/value pairs.
- **Symbols/Config/Deps/Risks/Study:** No clean TLS semantics, many `V` and size-like fields; depends on front-end rejection; risk is unsafe assumptions on alignment/size.

### `7040123efffa074d5096cafd010b7a601453d850`
- **Purpose/Integration:** Boundary-value ASCII seed with `18446744073709551615` and huge repeated runs.
- **Symbols/Config/Deps/Risks/Study:** Includes `SRP-DSS` and long `t/r/B` sequences; depends on integer and string-bound checks; risk is overflow and huge-copy behavior.

### `704080df27310f8757c1461d2b8a845d43e54433`
- **Purpose/Integration:** Compact malformed hello variant for shallow coverage.
- **Symbols/Config/Deps/Risks/Study:** Host `GGGGlhn3t`, truncated tail; depends on hello parser early checks; risk is inconsistent error codes across similar malformed inputs.

### `706755d11d5886b5b2593fa244935ac5d0539ba7`
- **Purpose/Integration:** Long structured seed with `NONE`/OID-like text and large repeated payload.
- **Symbols/Config/Deps/Risks/Study:** Repeated `y` blocks and embedded cert-ish identifiers; depends on cert/SRP algorithm-name handling; risk is algorithm-name parser confusion.

### `70ac8f531ec4211485aacf014ad167e86b418d40`
- **Purpose/Integration:** TLS1.2-style ClientHello with long low-entropy extension body (`0x01` runs).
- **Symbols/Config/Deps/Risks/Study:** Modern suite list and large extension padding; depends on extension parser and max length checks; risk is slow parsing and extension-overflow.

### `70dd650bf466e5e55ae5d49f5a2593c70b16ae33`
- **Purpose/Integration:** Short hello with malformed hostname prefix and abrupt `0x14` tail.
- **Symbols/Config/Deps/Risks/Study:** `mocQlhmst`, partial footer; depends on parser recovery after malformed extension; risk is wrong state transition into CCS/finished handling.

### `713a551ece9fa70e74a14e5d868607e2dcfddc03`
- **Purpose/Integration:** Large delimiter-heavy structured seed with embedded huge numeric token.
- **Symbols/Config/Deps/Risks/Study:** Long `-` and `G` runs + big decimal-like ID; depends on parser ignoring filler efficiently; risk is slow-path scanning.

### `7140ee14df5fdefbd6ad5d4a8cad2922390fbc4e`
- **Purpose/Integration:** Tiny DTLS-like fragment for alternative path checks.
- **Symbols/Config/Deps/Risks/Study:** Minimal bytes and odd tail flag; depends on strict header validation; risk is decoder assuming complete header.

### `71b1d5fe3be220a8e3cb0d280b5353025a31e02c`
- **Purpose/Integration:** Full-path hello plus several mutated encrypted records.
- **Symbols/Config/Deps/Risks/Study:** `lgcalgost/pest` and multiple `0x44` encrypted-like records; depends on repeated decrypt-failure path; risk is memory/state instability under repeated near-identical failures.

### `723c82c8a62d79b9873d96b424636815ffeba5dd`
- **Purpose/Integration:** Very large `E`-run payload seed for oversized vectors.
- **Symbols/Config/Deps/Risks/Study:** Multiple giant repeated blocks and large zero padding; depends on max-vector caps; risk is allocator stress and timeouts.

### `72448b03b57f5682351c7eaeec62e3533e0b57cf`
- **Purpose/Integration:** Short DTLS-ish header variant with tiny trailing payload.
- **Symbols/Config/Deps/Risks/Study:** Similar to other `0x16 0x03 0x04` microseeds; depends on version/content-length guards; risk is partial-header parse flaws.

### `725448e4d357395706f4c23eb2361605f45228d0`
- **Purpose/Integration:** Huge repeated-ID corpus seed (maximal table iteration stress).
- **Symbols/Config/Deps/Risks/Study:** Extremely long monotonic `0x01xx` run; depends on parser hard limits and counter types; risks are integer wrap and CPU exhaustion.

### `727c6877a2fd0735dcf94bf95e7701ce9d10a0f4`
- **Purpose/Integration:** Mixed symbolic payload (`T/U/X`) with duplicated pseudo-certificate blocks.
- **Symbols/Config/Deps/Risks/Study:** Long repeats and mirrored structures; depends on cert/vector parser correctness with repeated blocks; risk is duplicate-structure merge bugs.

### `7287ffc6c5f0d1f6793eb7f50773aa82a4efb286`
- **Purpose/Integration:** Variant of `447cfe...` with `T/U/X` dominant payload.
- **Symbols/Config/Deps/Risks/Study:** OID-like tokens + repeated object-like sections; depends on same cert/SRP parser paths; risk is parser quadratic behavior from repetitive fields.

### `73063b5adc5f4d9c791bba25f4b051d37c3175b8`
- **Purpose/Integration:** Hello + many repeated encrypted records with subtle corruption.
- **Symbols/Config/Deps/Risks/Study:** Alternating `0x44` record blocks and broken tail bytes; depends on post-hello record loop; risk is repeated-failure state drift.

### `73f6a5393b993753138d4d416936948eeaa04f1e`
- **Purpose/Integration:** Numeric-boundary + repeated-char seed with duplicated header fragments.
- **Symbols/Config/Deps/Risks/Study:** `...61595015`, long `r/u/y` runs, partial duplicated protocol headers; depends on strict framing and integer safety; risk is wrap and misframing.

### `7447d38d17104e5d5fa93aa74f6a55d9a4885307`
- **Purpose/Integration:** Near-valid hello with slight extension-list perturbation.
- **Symbols/Config/Deps/Risks/Study:** `localhosr`, duplicated small extension block; depends on extension parser robustness; risk is wrong handling of duplicate/invalid ext items.

### `74538ff8738003e584362dbc0eb3aea8cb69a3bc`
- **Purpose/Integration:** Corrupted hello with repetitive `0x21` control markers and short tail.
- **Symbols/Config/Deps/Risks/Study:** Dense repeated control bytes in handshake body; depends on field-size checks; risk is parser losing sync on repeated control markers.

### `7557a89bb8903e78e6b3a053b835fdbcea6d9fb7`
- **Purpose/Integration:** TLS1.2-ish hello with custom cipher set and unusual random/session values.
- **Symbols/Config/Deps/Risks/Study:** Contains many modern suite IDs and opaque ticket-like tail; depends on broader hello parser compatibility; risk is uncommon extension interaction bugs.

### `755a516982e8e822d98a06157a0350cfdb3c4eb4`
- **Purpose/Integration:** Minimal opaque binary seed for reject-path.
- **Symbols/Config/Deps/Risks/Study:** Tiny non-TLS structure; depends on input guards; risk is short-buffer safety.

### `75830cf93ff80dc04d5d009732a527d4c3c6eec0`
- **Purpose/Integration:** Hello + malformed oversized follow-up with repeated copied chunks.
- **Symbols/Config/Deps/Risks/Study:** Duplicated long payload and partial replay of prior bytes; depends on continuation parsing; risk is boundary confusion across duplicated fragments.

### `75a8be26c095538a8b38ca87e65b594e04a81136`
- **Purpose/Integration:** Complex TLS1.2 hello with very large repeated certificate-like extension content.
- **Symbols/Config/Deps/Risks/Study:** Large repeated `: ...` entries and key-share/group fields; depends on extension memory management; risk is huge allocation and duplicate-entry handling bugs.

### `75c04e535883ad4765e0468fc895e86060e7b74a`
- **Purpose/Integration:** Concatenated hello fragments (duplicate `localhost/test`) inside one seed.
- **Symbols/Config/Deps/Risks/Study:** Two extension blocks back-to-back with slight corruption; depends on parser re-entry and duplicate extension semantics; risk is accidental cross-block merge.

### `771988f491bdc79f0cef7d33df6db87149cf3dcd`
- **Purpose/Integration:** Sparse TLS-like config seed with many zero regions.
- **Symbols/Config/Deps/Risks/Study:** Minimal meaningful fields among long zeros; depends on parser fast-path rejects; risk is wasted cycles scanning empties.

### `77274d5336ed12694190c96e1523e4188a986d02`
- **Purpose/Integration:** Pattern-heavy variant of `4cbc50/80807d` family.
- **Symbols/Config/Deps/Risks/Study:** `z/o/g/w/X/W` runs and malformed tail; depends on robustness against repeated symbolic payload; risk is quadratic parse time.

### `776a735a11e8749ae69b5322aa0d30fd6612d4a3`
- **Purpose/Integration:** Small hello mutation with invalid suite bytes and Unicode-like noise.
- **Symbols/Config/Deps/Risks/Study:** `lsdadhosd`, corrupted extension sequence; depends on byte-level suite parser; risk is unexpected UTF/encoding assumptions.

### `77c038879fde99e1acc4c3d5609483abe67127fd`
- **Purpose/Integration:** Very large duplicated `E` block seed for extreme memory/loop coverage.
- **Symbols/Config/Deps/Risks/Study:** Two huge repeated segments plus large zero areas; depends on dedup-aware parser behavior; risk is memory blowup and repeated-work inefficiency.

### `7870915fc5c65ca2628912bb8d1b24a86023d692`
- **Purpose/Integration:** Short hello with corrupted random and reduced extension payload.
- **Symbols/Config/Deps/Risks/Study:** `lwcXlhwwt`, abrupt short trailer; depends on field-size guards; risk is partial read of extension vector.

### `787a1b0073148ac7df358c149560ec71e2353cc8`
- **Purpose/Integration:** TLS-like config seed with duplicated extension lists and control-byte runs.
- **Symbols/Config/Deps/Risks/Study:** Repeats `1616` and suite/group lists with padding; depends on dedup and list iteration; risk is inconsistent duplicate handling.

### `78c6dd913b30c1c176661368a6dc0ee228d33eb6`
- **Purpose/Integration:** Tiny malformed hello with null-heavy random/session and broken host.
- **Symbols/Config/Deps/Risks/Study:** `loNNPIAL...`, shortened body; depends on robust initialization checks; risk is trusting missing entropy/session fields.

### `7ad329d46719e4cb1436d9cec096676c7992a423`
- **Purpose/Integration:** Hello + encrypted-like record with slight field corruption.
- **Symbols/Config/Deps/Risks/Study:** `Ed11216 s` host mutation and altered payload bytes; depends on decrypt-failure handling; risk is corrupted-state continuation.

### `7b18d505a60b71d4aca7c5bb8a53ebac52c08bd1`
- **Purpose/Integration:** Hello mutation with changed extension family and numeric tail.
- **Symbols/Config/Deps/Risks/Study:** `lHHHlhost`, modified ext bytes; depends on signature/hash parser; risk is malformed list traversal.

### `7b92f4cf9cdc02d9b1002bcee46d374e89fdece6`
- **Purpose/Integration:** Alert-heavy seed with many repeated short alert records.
- **Symbols/Config/Deps/Risks/Study:** Repeated `0x15` records and duplicated localhost blocks; depends on alert loop and extension parser; risks are alert-loop abuse and repeated tiny allocations.

### `7b9e2322a884a9cba2be8ec79d4b967d5baf7c8e`
- **Purpose/Integration:** Small mostly-valid hello with duplicated `test` extension and compact tail.
- **Symbols/Config/Deps/Risks/Study:** Duplicate extension keys and minimal payload; depends on duplicate-extension policy; risk is inconsistent overwrite/append semantics.

### `7bf592179971a9ec0a3570b33dcff7aea7707285`
- **Purpose/Integration:** Hello + malformed server payload (shortened vs `75830c` family).
- **Symbols/Config/Deps/Risks/Study:** Truncated long payload with valid-like tail records; depends on partial payload resilience; risk is buffer-boundary miscalculations.

### `7c2b985182ccb51e359f8ed67505d6c9b80da1bb`
- **Purpose/Integration:** Delimiter-heavy ASCII seed with embedded cert/hash chunks.
- **Symbols/Config/Deps/Risks/Study:** `- i q` runs + hash-like tokens and certificate OID fragments; depends on large text-field handling; risk is pathological parsing of repetitive delimiters.

### `7c5d8f81191508b05f3de39e7ac98df2167d7b46`
- **Purpose/Integration:** Cert-text seed with inserted `DSAPrivateKey`-like and long `c` runs.
- **Symbols/Config/Deps/Risks/Study:** Mix of key text and huge homogeneous blocks; depends on cert parser and string scanning; risk is high memory/time and overflow on derived lengths.

### `7c6d5b9a261f67fd72a14c0dddeee4ae4b00814f`
- **Purpose/Integration:** Another very long repeated-ID stream for parser stress.
- **Symbols/Config/Deps/Risks/Study:** Thousands of sequential IDs under tiny record header; depends on loop bounds; risk is arithmetic overflow and watchdog timeouts.

### `7c6edbeb9adc6678f6861ad73b9998a0d9274e8b`
- **Purpose/Integration:** Small malformed hello (`ZoZQZhmsy`) for shallow-state fuzzing.
- **Symbols/Config/Deps/Risks/Study:** Corrupt version/random with short body; depends on early hello validation; risk is underflow on missing fields.

### `7cc5b4a9d6f6c3296798cde4a3629d137d65a3dc`
- **Purpose/Integration:** Hello with encoding corruption (non-ASCII inserted) in extension area.
- **Symbols/Config/Deps/Risks/Study:** `upcalhouu` plus malformed signature list; depends on binary-safe extension parsing; risk is locale/encoding-sensitive bugs.

### `7cd8ccbcd50616d53f46396549abc36b04a7b7d7`
- **Purpose/Integration:** Full-path seed with subtle record corruption and duplicated hello scaffolding.
- **Symbols/Config/Deps/Risks/Study:** Mixed valid/invalid `0x16/0x14` sequence and altered encrypted blocks; depends on post-hello transition safety; risk is transcript mismatch handling bugs.

### `7cfe3528ad6fcc549151d15b92ee0d271184170a`
- **Purpose/Integration:** TLS1.2-like hello with richer cipher set and compact extension set.
- **Symbols/Config/Deps/Risks/Study:** Modern suite IDs + short custom extensions; depends on cipher negotiation parsing; risk is unsupported-suite fallback defects in SRP-focused target.

### `7d1054f4966ec8d81390a785167e5167f260f97a`
- **Purpose/Integration:** Minimal alert/record micro-seed for edge-length checks.
- **Symbols/Config/Deps/Risks/Study:** Tiny `0x15 0x03` structure with null tail; depends on alert parser; risk is fixed-size read on too-short packet.

### `7d24c21b661a1f91d3275fd069ab3b0300c0bf7c`
- **Purpose/Integration:** Opaque tiny binary (`0x8e 0x0e...`) for reject-path.
- **Symbols/Config/Deps/Risks/Study:** No TLS structure; depends on pre-parse sanity checks; risk is accidental deep parse due to random magic match.

### `7d6692b68e36a5e66d1cdbad01a6b8b9eba516a1`
- **Purpose/Integration:** Truncated hello variant in `lkcaSPP-t` family.
- **Symbols/Config/Deps/Risks/Study:** Minimal tail and altered extension bytes; depends on truncation handling; risk is inconsistent parse failure paths.

### `7d814e02f0e39dea223948e19404fddb034d58d0`
- **Purpose/Integration:** Numeric-boundary + `NORM` structured seed (overflow-targeted).
- **Symbols/Config/Deps/Risks/Study:** `73709551615`, repeated `N6gOEN` blocks and big zero areas; depends on integer and length-field parsing; risk is wraparound and huge vector interpretation.

### `7d8650a84245a52fe7cbc0e8dc653d0704b47c69`
- **Purpose/Integration:** Cert-like `B` run seed with duplicated hash-like fields.
- **Symbols/Config/Deps/Risks/Study:** Long `B` payload and repeated pseudo-hash chunks; depends on large text block parsing; risk is memory overhead and slow scans.

### `7de9b4e0a362ea5dcc6bd773ad9008aab5de9061`
- **Purpose/Integration:** Alert/extension duplication stress seed with repeated tiny blocks.
- **Symbols/Config/Deps/Risks/Study:** Many repeated `0x16/0x05` mini-fields and duplicated localhost entries; depends on dedup and loop controls; risk is repeated tiny parse operations causing performance cliffs.

### `7e03b800b424da98039de401f7345ce385ba88d6`
- **Purpose/Integration:** DTLS-like micro seed variant.
- **Symbols/Config/Deps/Risks/Study:** Short header with minor byte differences vs similar seeds; depends on version/content-type gating; risk is divergent behavior on near-identical invalid headers.

### `7e61856ee575ba7262aea01cf2f7a27d3e52dae5`
- **Purpose/Integration:** Numeric-boundary config seed with repeated `0x1d` list and inserted malformed spacing/zeros.
- **Symbols/Config/Deps/Risks/Study:** `...073709551615...` and long repeated list entries; depends on list parser robustness; risks include numeric overflow and parser desync.

### `7e628c3379ea9378cb88c0a860518aaffb806202`
- **Purpose/Integration:** Concatenated hello + encrypted record fragment with inserted text token (`SECURED`).
- **Symbols/Config/Deps/Risks/Study:** Duplicate `localhost/test` sections and mixed payloads; depends on multi-session parsing in single input; risk is session boundary confusion.

### `7ed7c9d9a4c4871c31a2ea14efcfcfac82ba95a6`
- **Purpose/Integration:** Highly mutated TLS-like seed with many repeated cipher/control combos and large binary tail.
- **Symbols/Config/Deps/Risks/Study:** Repeated suite tokens, malformed record headers, appended high-entropy block; depends on robust parser recovery after repeated malformed chunks; risk is deep-state corruption and long runtime.

### `7ede553ba4b49e1b0175e0aec341552615996789`
- **Purpose/Integration:** Same stress class as `5c171f/54287f` with massive tiny-record flood.
- **Symbols/Config/Deps/Risks/Study:** Repeated one-byte TLS records and long `V` padding sequence near end; depends on record processing loop caps; risk is CPU denial-of-service style behavior.

### `7f57f17b5d0cf90e00b952e484b02ef0d64cfae4`
- **Purpose/Integration:** Compact hello with small key/cert extension payload.
- **Symbols/Config/Deps/Risks/Study:** Includes concise cert-like substructure after extensions; depends on normal hello-to-cert parsing; risk is short-payload assumptions in cert extension path.

### `7fbfed705a66c35db708a0f62ec03dec8d876e01`
- **Purpose/Integration:** Numeric-edge structured seed with massive repeated `V/F/2/n` runs.
- **Symbols/Config/Deps/Risks/Study:** Corrupted OID/version and huge symbolic payload; depends on length parsing and unknown extension skips; risk is integer/length mismatch and memory pressure.

### `80807d2ea40950eba2714b32180655119388f6ce`
- **Purpose/Integration:** Same patterned ASCII stress seed family as `4cbc50/4f10/77274d`.
- **Symbols/Config/Deps/Risks/Study:** Repeated `o/g/w/X/W` layouts; depends on robust rejection of repetitive malformed inputs; risk is wasted cycles (corpus dedup candidate).

### `81235b019913ec6af5f5351c086bdebd7bab2029`
- **Purpose/Integration:** Binary object-like seed containing literal `SRP-DSS` token and internal counters.
- **Symbols/Config/Deps/Risks/Study:** Mixed control fields and embedded textual token; depends on safe handling when non-TLS bytes accidentally include protocol strings; risk is false-positive deep parsing.

### `812fddce50794c968f507703c12c6af7327c2693`
- **Purpose/Integration:** Structured seed with long `i` runs and embedded cert/hash-like values.
- **Symbols/Config/Deps/Risks/Study:** Mostly hello scaffold then large textual body; depends on handshake parser skipping/handling oversized fields; risk is allocation growth and scan cost.

### `8180036b50ed008f254db251f60fba01f67814bf`
- **Purpose/Integration:** Large `E/Q` pattern seed variant for oversized-vector and cert-field stress.
- **Symbols/Config/Deps/Risks/Study:** Repetitive blocks with pseudo key material and `DSAPrivateKey` hint; depends on cert/SRP parsing branches and memory guards; risks are overflow, OOM, and redundant corpus inflation (good minimization target).

