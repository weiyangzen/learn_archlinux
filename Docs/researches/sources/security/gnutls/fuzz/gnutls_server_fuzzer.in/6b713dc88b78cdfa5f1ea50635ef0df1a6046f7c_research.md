# Research: sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6b713dc88b78cdfa5f1ea50635ef0df1a6046f7c

Source group: `group-026585-d75daa2c603b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5e515722301cd039918d885de6be8754dbc64c47`
- **Purpose:** Extreme-size ClientHello-like corpus seed; stresses maximum input size, repeated-field handling, and allocator behavior.
- **Important symbols/config:** Starts with TLS record/handshake bytes (`16 03 30 ... 01`), then massive repeated filler (`0`, `�`, long runs), and scattered numeric markers like `551614`.
- **Dependencies / integration role:** Drives GnuTLS server-side record + ClientHello parsers, extension scanners, and length accounting paths.
- **Risks / study notes:** High risk of integer overflow, OOM, pathological loop time, and parser desync due to oversized repeated segments.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5e968477f28cd382f2baf594744e767e58d67ca5`
- **Purpose:** Short malformed ClientHello variant for fast-path parser failures.
- **Important symbols/config:** Truncated TLS framing; extension area includes `st`, and long `>` run in payload.
- **Dependencies / integration role:** Exercises minimal handshake decode, extension length checks, and early reject logic.
- **Risks / study notes:** Good for off-by-one/truncation bugs in extension iteration.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5e9c0a7787a838a64a577980d20dea8f168a0236`
- **Purpose:** ASCII-heavy ClientHello mutation with repeated token blocks.
- **Important symbols/config:** OID-like string `1.3.95.3.3.29`, repeated `ooo/ttt/VVV` runs, duplicated substructures.
- **Dependencies / integration role:** Hits handshake core plus string-ish extension payload handling.
- **Risks / study notes:** Targets parser state confusion from duplicated and partially repeated extension content.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5ea18142474e69db302955477c2b4d707c79cb52`
- **Purpose:** Mixed-valid/invalid ClientHello with embedded second fragment.
- **Important symbols/config:** Inconsistent lengths/versions; odd token `univering`; late embedded handshake bytes.
- **Dependencies / integration role:** Tests boundary checks across record-to-handshake transition and multi-fragment handling.
- **Risks / study notes:** Useful for discovering “continue parsing after fatal mismatch” issues.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5ef0df17445fb4098d15536a1195a47cb55b6845`
- **Purpose:** Relatively realistic TLS 1.2 ClientHello + subsequent records.
- **Important symbols/config:** Typical cipher suites/extensions, SNI `localhost`, followed by extra TLS records (`14/17` style traffic).
- **Dependencies / integration role:** Integrates handshake parser with later record-layer/state-machine paths.
- **Risks / study notes:** Strong seed for state-transition bugs after a near-valid handshake.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5ef8836c44daad1c0900d641c021e9b2e5c0a9ac`
- **Purpose:** Compact TLS 1.0-style handshake seed with short trailer.
- **Important symbols/config:** Small ClientHello body, short extension set, trailing partial record.
- **Dependencies / integration role:** Exercises compatibility parsing for older protocol layout.
- **Risks / study notes:** Truncation at tail can expose improper EOF/error propagation.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5f486372e7f0146ebe332d34a30368a94f6aadc6`
- **Purpose:** ClientHello with oversized repeated extension payload.
- **Important symbols/config:** Repeated `06a3`-like sequence many times; broad extension block.
- **Dependencies / integration role:** Stresses extension looping and per-entry length validation.
- **Risks / study notes:** Candidate for quadratic parse time or extension-count overflows.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5fe1f63062ff676b4602ed91b41d2908a1dc6bcb`
- **Purpose:** Structured TLS 1.2 seed with mutated extension semantics.
- **Important symbols/config:** Normal-looking cipher block plus altered extension ordering/content.
- **Dependencies / integration role:** Tests handshake parser assumptions about extension coherence.
- **Risks / study notes:** Good at surfacing logic bugs where individually valid fields are inconsistent together.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/5fecaab1536d2d7bf8aa28ba4c1bf8497fee4b14`
- **Purpose:** Same family as previous, but with appended high-entropy junk and trailer text.
- **Important symbols/config:** Valid-looking header then long noisy payload and `RUT` marker.
- **Dependencies / integration role:** Exercises robustness after nominal parse completion.
- **Risks / study notes:** Targets over-read/under-validated trailing-bytes handling.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/60fd031de5ec103b2276b915a2ad5c607e9c073e`
- **Purpose:** ASCII-mutated ClientHello with duplicated structures.
- **Important symbols/config:** Repeated `gogo/XXXX/WWW/loca` patterns; second handshake-like block near end.
- **Dependencies / integration role:** Hits extension parser plus reparse/resync behavior.
- **Risks / study notes:** Useful for parser recovery-path bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/611c52f157e83b04839802b4a7910f32926d60d7`
- **Purpose:** Numeric boundary-value stress seed.
- **Important symbols/config:** Contains `170141183460469231731687303715884105728` and long `C...` regions.
- **Dependencies / integration role:** Exercises text-to-number or size-like field handling in extension payload consumers.
- **Risks / study notes:** High-value for integer overflow and sign/width conversion faults.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/61b3d6ae0f42df31c9cc57dd7839993a58f4b344`
- **Purpose:** Token-rich mutation with hash-like strings and large padding.
- **Important symbols/config:** Repeated `Q`, `E`, hex-like chunks (`1578...`), large zeroed spans.
- **Dependencies / integration role:** Stresses payload scanning and bounds checks in certificate/name-related extensions.
- **Risks / study notes:** Good for CPU-heavy scans and missed terminator assumptions.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/61e2d1a8b8cc4f3f0d59dc38be6e26032a9ab86a`
- **Purpose:** Minimal malformed record sample.
- **Important symbols/config:** Very short binary blob with invalid framing.
- **Dependencies / integration role:** Tests earliest record-header sanity checks.
- **Risks / study notes:** Ensures no crash on tiny nonconformant packets.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/627bd6a19f85a8a989c244e64d4b1ac1131b7f65`
- **Purpose:** Mostly-valid TLS 1.2 ClientHello with slight extension corruption.
- **Important symbols/config:** SNI-like `Xest`, short extension vectors, odd group bytes.
- **Dependencies / integration role:** Handshake + extension parser integration seed.
- **Risks / study notes:** Good for subtle extension length/type mismatch bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/63ac0406ecae1137ce984c0f3f94f7f72f5be946`
- **Purpose:** Multi-record concatenation with repeated mutated ClientHello blocks.
- **Important symbols/config:** Two near-duplicate large hellos plus third altered block; mixed TLS versions.
- **Dependencies / integration role:** Exercises state-machine behavior on back-to-back malformed handshakes.
- **Risks / study notes:** High potential for state desync and stale-buffer reuse bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/63ed510f47cc8877c38cc7f98f08fb68f630b759`
- **Purpose:** Structured ASCII mutation focusing on long repeated class markers.
- **Important symbols/config:** `JJJ`, large `C`/`R` runs, many zeros.
- **Dependencies / integration role:** Extension/payload scanning under repetitive data.
- **Risks / study notes:** Good for loop bounds and compression-like repetition edge cases.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/643ce0f1de534097de5de3a68d56434a94fb5329`
- **Purpose:** Overflow-style numeric mutation with duplicated handshake stream.
- **Important symbols/config:** `u44073709551615`, `129031184`, malformed version/OID text; second embedded hello.
- **Dependencies / integration role:** Targets numeric parsing and re-entrant handshake decode.
- **Risks / study notes:** Candidate for unsigned wrap/parse confusion.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6488ec31beffa3004fa758172476b76b9659168c`
- **Purpose:** Near-valid hello with suspiciously zero/empty key-share-like structures.
- **Important symbols/config:** Normal cipher list; extension field carries mostly null bytes.
- **Dependencies / integration role:** Tests key exchange extension validation.
- **Risks / study notes:** Useful for null-parameter acceptance bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/64c45f5746bc642fe072f0cd153bb1d72053e6d3`
- **Purpose:** Hash-like token mutation with long repeated blocks.
- **Important symbols/config:** Hex-ish IDs, long `K` runs, inserted binary corruption in middle.
- **Dependencies / integration role:** Stresses parsers that consume opaque extension payloads.
- **Risks / study notes:** Good for boundary checks when payload appears semantically structured.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/651ecdc2f3d27b04ebe593faf2dd19d8b1445811`
- **Purpose:** Hybrid input: ASCII-heavy hello then additional TLS records.
- **Important symbols/config:** OID-like text, `loca`, long dashes, appended second record sequence.
- **Dependencies / integration role:** Connects initial parse to subsequent record processing.
- **Risks / study notes:** Targets parser assumptions that one input contains one logical message.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/65a518d979ccf2594619bc44e130ab25f421654f`
- **Purpose:** ClientHello followed by longer encrypted/opaque TLS record.
- **Important symbols/config:** Typical hello preface; trailing `16 03 03 00 66` block with high-entropy bytes.
- **Dependencies / integration role:** Exercises transition from hello parse to record decryption/validation path.
- **Risks / study notes:** Strong for state-machine hardening around unexpected early encrypted data.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/66959e507c167df372289fb6a4d822d1f6f71477`
- **Purpose:** Very short hello with mostly empty fields.
- **Important symbols/config:** Sparse extension list, many zeros, tiny terminal blob.
- **Dependencies / integration role:** Hits minimal-case parser and default-value handling.
- **Risks / study notes:** Good for null/empty vector edge handling.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/673e05639f1c6ab51c7505e8ee81bae2cd4550a8`
- **Purpose:** Broad-coverage near-valid TLS 1.2 ClientHello seed.
- **Important symbols/config:** Large cipher suite list, EC key_share-like extension, SNI `test`, supported versions/signature algorithms.
- **Dependencies / integration role:** High-value “realistic baseline” driving deep handshake branches.
- **Risks / study notes:** Good anchor seed for mutation-based discovery beyond trivial parse failures.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/674f51225e05789328a46cf55894c4092560be90`
- **Purpose:** Repeated tiny-record storm.
- **Important symbols/config:** Many `16 03 01 00 02 01 3a`-style micro-records.
- **Dependencies / integration role:** Exercises record loop/control flow and reassembly logic.
- **Risks / study notes:** Useful for infinite-loop and per-record overhead DoS conditions.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6772811b5e15e65f0ac549ac281e0cbcaef71d0c`
- **Purpose:** Standard hello with unusual group/extension byte pattern.
- **Important symbols/config:** Typical cipher list; group bytes include `02 06 01 02 03 04 05 06`.
- **Dependencies / integration role:** Targets supported-groups and extension semantic validation.
- **Risks / study notes:** Detects weak validation of EC group lists.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/677ac8d2630e2f30822607e9565235036dabc622`
- **Purpose:** Dual-stage malformed handshake with second hello prefix.
- **Important symbols/config:** First hello has `Xest` and odd length fields; then another hello starts midstream.
- **Dependencies / integration role:** Stresses state reset between partially consumed messages.
- **Risks / study notes:** Candidate for leftover-buffer misuse.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/67a8fc9490bd834455a9fa942becfc6c25a6d206`
- **Purpose:** Fragmented tiny TLS records with weird version/content bytes.
- **Important symbols/config:** Many short `16 03 xx 00 01 yy` fragments.
- **Dependencies / integration role:** Record parser robustness for fragmented nonsense streams.
- **Risks / study notes:** Good for bounds checks and “unexpected content type” paths.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/689a43228d22785c117fc9616aacff268eac980b`
- **Purpose:** Compact mutated hello with short extensions.
- **Important symbols/config:** SNI-like `tesp`; small signature algorithms vector.
- **Dependencies / integration role:** Fast path through ClientHello + extension parser.
- **Risks / study notes:** Useful for coverage in concise inputs where mutation density is high.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/68e3627946e5576ec05ea8e87b5856b6bb8854ce`
- **Purpose:** Long ASCII-heavy hello with massive delimiter runs.
- **Important symbols/config:** Repeated `-` and `n`, `loca`, plus long zero padding.
- **Dependencies / integration role:** Exercises parser under highly compressible/repetitive payload.
- **Risks / study notes:** Stress for scan loops and timeout/perf behavior.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/68e5738892cae727072ead2a3423bbe4c1afae66`
- **Purpose:** Two consecutive mutated hello blocks.
- **Important symbols/config:** First mostly standard; second perturbs field ordering/values (e.g., group IDs, extension reshuffle).
- **Dependencies / integration role:** State-machine continuity and multi-message input handling.
- **Risks / study notes:** High value for catching non-idempotent parser state.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/69c6fab00d932b1773a2b49aac8f4e6fc688b6ba`
- **Purpose:** Single hello with subtle extension corruption and abrupt tail.
- **Important symbols/config:** Signature algorithms field altered (`04 21 ...`), extension tail truncated.
- **Dependencies / integration role:** Validates defensive length checks in extension decoding.
- **Risks / study notes:** Targets “accept partially parsed extension” flaws.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/69ed410d92d464e7805a460f3c32b0e751313d52`
- **Purpose:** Boundary numeric mutation in ASCII payload.
- **Important symbols/config:** Includes `8446744073709551615` and long repeated `2/C` zones.
- **Dependencies / integration role:** Opaque extension parsing under huge numeric-like tokens.
- **Risks / study notes:** Overflow and numeric normalization edge-case seed.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6a1598c300c67f249cad349f6de64b4c59fe78e2`
- **Purpose:** Mixed protocol/version mutation with embedded second hello template.
- **Important symbols/config:** First hello uses altered version bytes; second block includes rich cipher/extensions and `POS` marker.
- **Dependencies / integration role:** Cross-version parser behavior and chained message parsing.
- **Risks / study notes:** Good for protocol-version gating bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6a2db567b872b738604a3ee7123d96a1c9d6e08c`
- **Purpose:** Heavily mutated hello with dense random and repetitive vectors.
- **Important symbols/config:** Large repeated `01` vector, unusual cipher ordering, opaque blobs.
- **Dependencies / integration role:** Deep fuzz of extension parsers and vector length arithmetic.
- **Risks / study notes:** Strong crash candidate for malformed nested-length structures.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6ab00c030cd8eb999815a966209affa7c547438a`
- **Purpose:** Synthetic stream of many one-byte records encoding a hello piecemeal.
- **Important symbols/config:** Repeated pattern `16 03 01 00 01 xx` across many bytes.
- **Dependencies / integration role:** Record reassembly and per-record state progression.
- **Risks / study notes:** Tests excessive fragmentation handling and loop efficiency.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6b713dc88b78cdfa5f1ea50635ef0df1a6046f7c`
- **Purpose:** Numeric-boundary + repeated marker mutation similar to other ASCII seeds.
- **Important symbols/config:** Includes `186744073709551615`, long `V/C/2` runs, random symbol insertions.
- **Dependencies / integration role:** Opaque data scanning in extension/certificate-related paths.
- **Risks / study notes:** Useful for signed/unsigned conversion and token parsing stress.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6ba5d092fa9270605091e20721da0c12ce871fd3`
- **Purpose:** Short server-flight-like record sequence.
- **Important symbols/config:** Begins with `+` record content-type and small `16 03 03` follow-up frames.
- **Dependencies / integration role:** Exercises handling of unexpected server-side handshake fragments in input stream.
- **Risks / study notes:** Good for state-machine validation against invalid message direction/order.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6ba60c067d4b186b390c58ff6c9f5895ed4d0c79`
- **Purpose:** Tiny SSLv3/TLS-style hello stub.
- **Important symbols/config:** Minimal header, short cipher bytes only.
- **Dependencies / integration role:** Earliest-stage handshake parser coverage.
- **Risks / study notes:** Verifies graceful rejection of underspecified hellos.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6c247c5a7fb4d97353fb12b9a75dcaae2d2e3200`
- **Purpose:** Two-stage malformed hello similar to `677ac8...` family.
- **Important symbols/config:** `tYst` SNI variant, altered extension lengths, second hello prefix appended.
- **Dependencies / integration role:** Parser reset and trailing-bytes handling.
- **Risks / study notes:** Targets stale-state reuse across parse failures.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6c5f41f3f06fb251be0129f9a9fcf5331fa5a41e`
- **Purpose:** Ultra-small repeated-record mutation.
- **Important symbols/config:** Sequence of short `15 03 01 ...`-style packets, truncated end.
- **Dependencies / integration role:** Alert/content-type handling with minimal payload.
- **Risks / study notes:** Good for corner-case EOF and loop termination.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6cc8a15fbedddb3ee2193bbabd60bed90b3f2874`
- **Purpose:** Complex near-valid hello with explicit application marker.
- **Important symbols/config:** Includes `VERS-T` token, many ciphers, key-share-like block, `localhost`.
- **Dependencies / integration role:** Drives broad TLS 1.2 feature parsing and extension interplay.
- **Risks / study notes:** High coverage seed; useful for semantic consistency checks.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6ce244807af352baf4da0af910cf2555c089afad`
- **Purpose:** Skeletonized hello where many fields are ASCII `0`.
- **Important symbols/config:** Placeholder-heavy vectors and extension bytes with minimal entropy.
- **Dependencies / integration role:** Ensures parser doesn’t rely on randomness/non-zero values.
- **Risks / study notes:** Useful for default/zero-value edge behavior.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6da9021736ba3698b2831db6bd2794c203acaae8`
- **Purpose:** DTLS-like malformed record sample.
- **Important symbols/config:** Starts `16 03 04`; nonstandard sequencing for TLS server hello path.
- **Dependencies / integration role:** Protocol version dispatch and DTLS/TLS separation checks.
- **Risks / study notes:** Good for wrong-protocol parsing bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6e06d1762c819dc3614d07f704bb81de3577d784`
- **Purpose:** Mutated hello with altered random/version bytes and irregular signature list.
- **Important symbols/config:** Byte-level corruption inside normally structured fields.
- **Dependencies / integration role:** Exercises robust field-level validation in ClientHello decode.
- **Risks / study notes:** Targets logic bugs where parser accepts structurally valid but semantically invalid combinations.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6e15f927a33df344e62ac66b4e82760587137597`
- **Purpose:** Degenerate minimal token (`�0000`) for crash-resistant front-end parsing.
- **Important symbols/config:** No coherent TLS framing.
- **Dependencies / integration role:** Earliest input sanitization path.
- **Risks / study notes:** Guards against assumptions that input length is at least record-header size.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6f2af1f82aeeda0189d52141072ab1e5556c9ba2`
- **Purpose:** Short repeated-record sequence with one variant byte (`@`).
- **Important symbols/config:** Multiple tiny alert-like records, truncated terminator.
- **Dependencies / integration role:** Content-type parser and loop control.
- **Risks / study notes:** Useful for edge-case state transitions caused by tiny alternating frames.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6f2ed6585654c0f6369a81886d4c7cb3c963028f`
- **Purpose:** Overflow-style ASCII seed with extreme numeric text.
- **Important symbols/config:** `18446744073761595015`, long `9/r/d` runs, malformed OID-like text.
- **Dependencies / integration role:** Opaque payload consumers and length-like interpretation paths.
- **Risks / study notes:** High-value for integer parsing/normalization faults.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6f5e4c8c655a517d576a345024322687b5ba5777`
- **Purpose:** Short hello with malformed textual extension (`1.2.840.100test`).
- **Important symbols/config:** Minimal cipher list and corrupted OID/token field.
- **Dependencies / integration role:** Extension text parsing and format validation.
- **Risks / study notes:** Good for mixed numeric/text OID parser bugs.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6f72cef5b6970d3c58ef2d9463fcef0e0ebc82d2`
- **Purpose:** ASCII-heavy hello with wrong version/cipher fields and large repeated classes.
- **Important symbols/config:** `01.3.14.3.:.29`, long `M/X/s/-` runs, altered handshake bytes.
- **Dependencies / integration role:** Tests strictness of version/OID/extension field checks.
- **Risks / study notes:** Good for parser acceptance of syntactically close but invalid identifiers.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/6fb30f797e1cb0a2b1466049a39c9f44b5ba418e`
- **Purpose:** Alert/CCS-like repetition stress stream.
- **Important symbols/config:** Begins with `+` record then many repeated `15 03 03 00 05 00 03 00 01 01`.
- **Dependencies / integration role:** Exercises repeated alert handling and state progression after errors.
- **Risks / study notes:** Useful for alert-flood robustness and potential infinite-loop behavior.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/706755d11d5886b5b2593fa244935ac5d0539ba7`
- **Purpose:** Long structured ASCII mutation with OID and hash-like tokens.
- **Important symbols/config:** `1.3.132.0.33`, `NONE`, very long `y` runs, long hex-ish tails.
- **Dependencies / integration role:** Extension and certificate-name payload paths.
- **Risks / study notes:** Candidate for expensive token scanning and malformed identity handling.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/706f54bf24538976566b61e852b1c4d9ae1119f4`
- **Purpose:** Older-style TLS hello with broad cipher list and altered extension bytes.
- **Important symbols/config:** Dense suite list, signature algorithms vector, malformed tail.
- **Dependencies / integration role:** Cipher-suite and signature-algorithm negotiation parsing.
- **Risks / study notes:** Useful for compatibility-branch bugs in legacy handshake parsing.

## FILE: `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/713a551ece9fa70e74a14e5d868607e2dcfddc03`
- **Purpose:** Boundary-number and repetitive-token mutation.
- **Important symbols/config:** Contains `16397105843297379214`, long `-` and `G` runs, hash-like suffix.
- **Dependencies / integration role:** Opaque extension payload handling under large textual numerics.
- **Risks / study notes:** Good overflow/performance seed, especially in any numeric interpretation paths.

