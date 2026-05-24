# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/80d7f0229c4659bfade98fc81d60fc01ac7c033b

Source group: `group-026548-2e8880829f57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `7a560184cfd0e6f09f97d5adcd4a161df8372b63`
- **Purpose:** Maximal stress seed: very large, highly repetitive TLS record stream.
- **Notables:** Repeats `16 03 03` record framing, duplicated handshake/certificate-like blocks, long copy-paste loops.
- **Dependencies/role:** Exercises record parser, handshake state machine, X.509/ASN.1 decode, and reassembly logic in `gnutls_client_fuzzer`.
- **Risks/study notes:** High CPU/path-explosion risk, potential quadratic behavior and timeout sensitivity; useful for testing dedup/minimization quality.

### `7a5bb76db1e6e3e163bac659ed46a2e4c9270ead`
- **Purpose:** Small structured TLS handshake/certificate seed.
- **Notables:** Contains compact cert with `Acme Co`, EC key/signature-looking DER, short trailing fragments.
- **Dependencies/role:** Targets certificate parsing with mostly coherent framing plus truncation edges.
- **Risks/study notes:** Good for near-valid-path coverage and boundary checks around short/incomplete cert chains.

### `7a93aaaab1a550f3111dda810b3f766c80513ad7`
- **Purpose:** State-machine stress via many tiny TLS records.
- **Notables:** Dense repetition of 1-byte payload records (`16 03 03 00 01 ...`) with varied content bytes.
- **Dependencies/role:** Drives record dispatch, content-type handling, and fragmented handshake behavior.
- **Risks/study notes:** Can expose infinite/long loops or bad per-record overhead in tiny-fragment handling.

### `7aa5a85cdfeafc0bb6f6f3a4dbe30f67dc6969db`
- **Purpose:** Corrupted RSA-certificate handshake seed.
- **Notables:** ASN.1-looking cert material with duplicated/garbled segments and mixed valid/invalid fields.
- **Dependencies/role:** Exercises DER parser robustness and cert validation path pre-checks.
- **Risks/study notes:** Useful for detecting parser desync and over-read/length mismatch bugs.

### `7b5cb93a5ef97a8664c46ef31e4b6a9135ce4799`
- **Purpose:** Tiny-record mutation corpus entry.
- **Notables:** Repeated short TLS records with occasional unusual length insertions and altered bytes.
- **Dependencies/role:** Focuses on record boundary logic and incremental parser state updates.
- **Risks/study notes:** Good for off-by-one/state reset defects across many micro-records.

### `7bc9ebfaa7c11ea164ac824f44d26cdee287406e`
- **Purpose:** Minimal truncated handshake seed.
- **Notables:** Very short `16 03 03 00 39 ...` style fragment with almost no follow-up structure.
- **Dependencies/role:** Tests early-fail paths and defensive checks on undersized inputs.
- **Risks/study notes:** Important for null/short-buffer handling and graceful reject behavior.

### `7cb948461d34f535c934a84d5bc451d7e704b244`
- **Purpose:** Mutated near-valid ECDSA cert handshake.
- **Notables:** `Acme Co` cert body with OID/date/extension corruption and injected junk substrings.
- **Dependencies/role:** Hits cert extension parsing and parser recovery after malformed fields.
- **Risks/study notes:** Good for validating strict DER/OID checking without crashes.

### `7e30e0a4ccf896e24c4a650d68b44fb72f3bbb38`
- **Purpose:** Large mixed-validity TLS handshake transcript.
- **Notables:** Long certificate structures, extension blocks, and appended records with corruption.
- **Dependencies/role:** Broad coverage seed across record, handshake, cert, and extension parsers.
- **Risks/study notes:** High-value integration seed; can expose deep-state bugs and memory pressure paths.

### `7ebc08061e51a6fbfad100e67eb6b6677496274b`
- **Purpose:** Ultra-minimal malformed record.
- **Notables:** Tiny `16 03 00 ...` sequence with almost no coherent payload.
- **Dependencies/role:** Exercises very-early parsing and protocol-version gate checks.
- **Risks/study notes:** Useful for quick reject-path hardening.

### `7efea891fa1d6445c06e3d4c9d13c63d951383d5`
- **Purpose:** Large cert-heavy handshake mutation (variant of 7e30 class).
- **Notables:** Long RSA cert blob, corrupted signatures/extensions, mixed structured and random bytes.
- **Dependencies/role:** Stresses cert-chain and extension decode with partial-valid context.
- **Risks/study notes:** Good candidate for sanitizer runs due to deep parser traversal.

### `7fb9e2ca3a1dc00ef444749fd714002e6f524cfc`
- **Purpose:** Heavily damaged large handshake/cert seed.
- **Notables:** Distorted issuer/subject strings, broken dates, large zero/junk regions.
- **Dependencies/role:** Tests resilience of cert and handshake parsers to structurally plausible but invalid input.
- **Risks/study notes:** High crash-finding potential in error-recovery code.

### `808f0cdcb5d345a7c61b17a9e236b4d2c6e1ebb0`
- **Purpose:** Version/field-pattern mutation seed.
- **Notables:** Uses `16 03 02` framing and sequential byte patterns (`01..1f`) in key fields.
- **Dependencies/role:** Exercises version-specific parsing and assumptions about entropy/random fields.
- **Risks/study notes:** Good for catching hidden “must look random” assumptions in parser logic.

### `8099110ceaf7dcc513aa6dccdd68467dfefa4d92`
- **Purpose:** Zero-filled structured handshake/cert mutation.
- **Notables:** Many fields replaced with `'0'`/zero-like values while keeping rough DER/TLS shape.
- **Dependencies/role:** Targets parser behavior when semantic values are degenerate but lengths parse.
- **Risks/study notes:** Useful for logic bugs beyond pure syntax validation.

### `80bcb9231f1525a5ad92c81f78ef99c65a9b9a75`
- **Purpose:** Multi-part large corruption seed.
- **Notables:** Combines long cert material, repeated sections, and appended extra handshake chunks.
- **Dependencies/role:** Broad integration stress across multiple parser components in one input.
- **Risks/study notes:** Good for uncovering state carry-over bugs between concatenated fragments.

### `80c668ece8b4b505f0f7a2aa319f3b2f4e015084`
- **Purpose:** Minimal skeleton with mostly constant bytes.
- **Notables:** Very short zero-heavy TLS-looking frame.
- **Dependencies/role:** Early framing validation and short-length handling.
- **Risks/study notes:** Helps ensure cheap, deterministic rejection path.

### `80d7f0229c4659bfade98fc81d60fc01ac7c033b`
- **Purpose:** Large malformed cert transcript with pattern flooding.
- **Notables:** Corrupted subject/OID fields plus long repeated-character regions.
- **Dependencies/role:** Exercises deep ASN.1/cert parse and post-parse handling.
- **Risks/study notes:** Useful for worst-case parser performance and malformed-chain robustness.

### `81bf92815e401c53d6ecc50767dfe7adcd069f1b`
- **Purpose:** Tiny malformed handshake/record seed.
- **Notables:** Very short record set with odd content-type/version combinations.
- **Dependencies/role:** Tests strict record header validation.
- **Risks/study notes:** Good for ensuring no unsafe reads on undersized control records.

### `824922992f6ecc7716251903839bb0207aa07b81`
- **Purpose:** Compact, relatively coherent ECDSA cert handshake.
- **Notables:** `Acme Co` cert with plausible DER and signature blocks.
- **Dependencies/role:** Serves as near-valid baseline for cert path and extension parsing.
- **Risks/study notes:** Valuable contrast seed against heavily corrupted entries.

### `82f6d8f577367ebae4ea359a31da25d8a40e3be0`
- **Purpose:** Extension-focused short handshake mutation.
- **Notables:** Many short extension-like fields and length toggles in compact payload.
- **Dependencies/role:** Targets ClientHello/ServerHello extension parsing and bounds checks.
- **Risks/study notes:** High utility for extension-length mismatch bugs.

### `8372f0250e6a039b12c61e5c6423c19c03580a1e`
- **Purpose:** Hybrid seed: cert handshake plus tiny-record storm.
- **Notables:** Starts with RSA cert material, then long repetitive `16 03 03 00 01` sequences.
- **Dependencies/role:** Crosses deep cert parsing with prolonged state-machine churn.
- **Risks/study notes:** Useful for post-certificate state cleanup/transition defects.

### `83bc0473e4b8728fbb5a6e4a290919a544848f15`
- **Purpose:** Large cert corruption with appended extra fragments.
- **Notables:** Broken DN fields, inserted punctuation/backslashes, trailing mini-handshake.
- **Dependencies/role:** Exercises error handling in mixed-text/binary corrupted ASN.1.
- **Risks/study notes:** Good for parser recovery path audits.

### `83ea2cc4be8a51dc374261d7cbc8dd8b646ab9ba`
- **Purpose:** Aggressive mutation of cert and metadata fields.
- **Notables:** Altered OIDs, issuer/subject tags, large null/junk spans.
- **Dependencies/role:** Stresses ASN.1 tag/length/value consistency checks.
- **Risks/study notes:** Good for malformed DER rejection correctness.

### `846d7e8e966389b62560a11ca054143d605e3d9d`
- **Purpose:** RSA-certificate chain-style seed with follow-up records.
- **Notables:** Plausible cert structure plus modified issuer/subject and trailing tiny TLS records.
- **Dependencies/role:** Exercises chain parse and transition from cert messages to later records.
- **Risks/study notes:** Useful for state boundary and cert-handshake continuity checks.

### `85111d231a7e1ffcebc71fad2dfd5647bd82aca4`
- **Purpose:** Near-valid ECDSA cert with localized corruption.
- **Notables:** `Acme Co` cert body, extension bytes altered near middle/tail.
- **Dependencies/role:** Targets cert extension parser hardening.
- **Risks/study notes:** Good for “almost valid” edge-case behavior.

### `85216adb798f78cb40b1da51ceb0c9bdec6feec6`
- **Purpose:** Record-fragmentation/pathological framing seed.
- **Notables:** Many tiny `16 03 00`/`17 05`-like fragments and abrupt boundaries.
- **Dependencies/role:** Exercises record assembler and content-type transitions.
- **Risks/study notes:** Good at exposing fragmentation-state bugs.

### `85370c3eee32c31b36bcc8c5b9ba31605d8d471a`
- **Purpose:** ECDSA cert seed with date/field anomalies.
- **Notables:** `Acme Co` structure with malformed validity windows and minor byte corruptions.
- **Dependencies/role:** Hits cert validity parsing and date conversion paths.
- **Risks/study notes:** Useful for time-field validation robustness.

### `8546c4f548d865ec891a75e3e4cf07d9f4b453e6`
- **Purpose:** ECDSA384-oriented handshake/cert seed.
- **Notables:** `ecdsa384` identifiers, EC params/signature material, and extra trailing handshake/signature blocks.
- **Dependencies/role:** Exercises non-RSA cert parsing and EC-specific code paths.
- **Risks/study notes:** Important for algorithm-specific coverage beyond RSA defaults.

### `85a57205dfebaa5038bd3a45e9080e1cb7a6f373`
- **Purpose:** Cert handshake plus repeated alert-like tails.
- **Notables:** Acme-style cert followed by many repeated short `15 03 03` records.
- **Dependencies/role:** Combines cert parsing with alert processing loops.
- **Risks/study notes:** Good for alert handling/state-reset correctness.

### `85ae725f276868e0da3ac4b882c1392323fd6d78`
- **Purpose:** Large mixed corruption with embedded cert and trailing chunks.
- **Notables:** Distorted cert metadata and appended multi-record data.
- **Dependencies/role:** Broad stress over cert decode and downstream record processing.
- **Risks/study notes:** Good for integration-level fuzzing, especially after parse errors.

### `85d74230ef6b8001d8c0a75d4c7093c9c3fba256`
- **Purpose:** Multi-certificate chain stress seed.
- **Notables:** Contains `rsa_ca` / `rsa_chain`-like subjects, duplicated cert blocks, altered validity/OIDs.
- **Dependencies/role:** Targets chain-building and multi-cert handling logic.
- **Risks/study notes:** Useful for chain parser desync and trust-path edge cases.

### `863511e34f9dbb709165919fd803cb302dd08699`
- **Purpose:** Minimal one-record control seed.
- **Notables:** `14 03 00 00 01`-style tiny ChangeCipherSpec-like frame.
- **Dependencies/role:** Tests handling of standalone control records.
- **Risks/study notes:** Ensures clean behavior on isolated CCS-like input.

### `8675224b4056bfea2a9b06b33b5b8db3aa80c71d`
- **Purpose:** RSA cert seed with appended odd mini-handshake.
- **Notables:** Structured cert material followed by short malformed record cluster.
- **Dependencies/role:** Exercises transition from cert parsing to subsequent malformed records.
- **Risks/study notes:** Good for post-cert parser state integrity.

### `87003f02d7e7d271d01a7ff4157eecf9b328f427`
- **Purpose:** Realistic web PKI chain seed (Google-like) with mutations.
- **Notables:** Hostname/cert chain/AIA/OCSP-looking DER blocks; mostly structured but typo-corrupted.
- **Dependencies/role:** High-value coverage for full X.509 extension ecosystem (SAN, AIA, CRLDP, policies).
- **Risks/study notes:** Critical for realistic-path regression; good baseline for deep cert-extension logic.

### `872340e19bc24f261cf78c7f64de7df0ba253e5a`
- **Purpose:** Extreme repetition/throughput stress seed.
- **Notables:** Massive loops of short records with repeated `]d` payload pattern and minor flips.
- **Dependencies/role:** Focuses on record loop efficiency and repeated-state transitions.
- **Risks/study notes:** Strong candidate for performance pathologies, watchdog timeouts, and memory churn.

### `8752a1cbd7f6540f78c5cb2cf572e1d013101045`
- **Purpose:** Acme ECDSA cert mutation with altered metadata.
- **Notables:** Valid-looking structure with changed dates/OIDs and localized corruption.
- **Dependencies/role:** Cert parser and extension decoding under near-valid conditions.
- **Risks/study notes:** Useful for semantic validation checks after successful syntactic parse.

### `87e12e9fa03bf83d1d94afb0e2f4ea63dad0067a`
- **Purpose:** Very short tiny-record sequence.
- **Notables:** Repeated short records, early truncation.
- **Dependencies/role:** Exercises parser behavior on abruptly cut fragmented inputs.
- **Risks/study notes:** Good for EOF/partial-frame safety.

### `88511b3f316058ed50a31a29320941366993960c`
- **Purpose:** RSA cert seed with minor corruption and short tail.
- **Notables:** Mostly familiar rsa cert blob plus small appended record fragment.
- **Dependencies/role:** Cert parsing plus transition to trailing malformed data.
- **Risks/study notes:** Useful for mixed valid/invalid sequence handling.

### `8851d76d133d1966ad34493d9720bdf951a6967c`
- **Purpose:** Tiny-record storm variant.
- **Notables:** Similar 1-byte record repetition; includes atypical early `00 22` length fragment.
- **Dependencies/role:** Tests robustness of repeated short records with occasional malformed length jumps.
- **Risks/study notes:** Good for catching parser resync issues.

### `8855866fb96c949b1482835a2176da0dd231c4dc`
- **Purpose:** Pathological filler-pattern stress seed.
- **Notables:** Huge runs of `0x03` bytes, repeated malformed records, mixed random insertions.
- **Dependencies/role:** Exercises parser resilience when structure is mostly noise with sparse valid markers.
- **Risks/study notes:** Strong fuzzing value for worst-case scan behavior and memory safety.

### `8884b5b4c9bd27485299c830246cf44d512a0991`
- **Purpose:** Mutated RSA cert handshake with control-record ending.
- **Notables:** Corrupted cert fields (including tag/name mutations) and short trailing control-like record.
- **Dependencies/role:** Hits cert parse, signature handling, and final record-state transitions.
- **Risks/study notes:** Useful for end-of-input cleanup correctness after deep parse errors.

