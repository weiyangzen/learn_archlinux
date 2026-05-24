# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/b601dcb412a63b13ef14d9ae6c041acf7a7716a1

Source group: `group-026549-c310495a0268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `8908b15a12c0c0ad12867f0c1c1a982b374b56c7`
- **Purpose/role:** Large TLS 1.2 server-flight style corpus entry for `gnutls_client_fuzzer`; stresses certificate parsing plus long trailing record stream handling.
- **Key bytes/config:** Starts with `16 03 03`; contains DER X.509 (`Internet Widgits Pty Ltd`) and many short follow-up records (`16/15 03 03`).
- **Risks/study notes:** High risk of length/state desync, cert-field overread, and post-handshake state bugs; good seed for parser + record-machine differential tracing.

### `891f8365e7b6211f67adcd514c3416bc4b2837c3`
- **Purpose/role:** TLS 1.2 handshake + RSA cert + ECDHE material variant, likely targeting mixed-key-exchange handling.
- **Key bytes/config:** `16 03 03` records, RSA cert chain fragments, later key-share-like/random EC blobs.
- **Risks/study notes:** Watch certificate-to-key-exchange transition and transcript accounting; useful for handshake message boundary checks.

### `893b8becaab22da6bf7a1391e977699bf31ddb35`
- **Purpose/role:** Small handshake followed by dense repeated tiny records/alerts.
- **Key bytes/config:** Alternating `16 03 03 00 01 ...` and many `15 03 03 00 02 00 03`.
- **Risks/study notes:** Targets alert-loop robustness and shutdown-path idempotence; check for infinite loops or repeated-error leaks.

### `8a0336adc8fa224f28dda9199ee57d44bd752d2f`
- **Purpose/role:** Very large, heavily corrupted/repeated cert payload exercising reassembly and duplication tolerance.
- **Key bytes/config:** Multiple repeated TLS handshake blocks, malformed OIDs/subject strings, duplicated large cert chunks.
- **Risks/study notes:** Good for allocator pressure, duplicate-message logic, and malformed-DER recovery behavior.

### `8a0a1acb4555bb71d629e16539f6d42236f8e784`
- **Purpose/role:** RSA-cert handshake with appended plaintext marker payload (`NONE`, `127.0.0.1`-like bytes) to test parser contamination.
- **Key bytes/config:** TLS 1.2 cert flow plus trailing non-handshake text/garbage.
- **Risks/study notes:** Checks strict framing boundaries and whether non-TLS tail bytes improperly affect state.

### `8a55592cdfdf1fb697534397e97b77d603fe5031`
- **Purpose/role:** Oversized certificate flight with inserted junk and huge malformed extension/text regions.
- **Key bytes/config:** `16 03 03 05 3c` length, corrupted names, injected punctuation runs and repeated blocks.
- **Risks/study notes:** DER/ext parser hardening target; watch integer/length abuse and UTF/ASN.1 fallback paths.

### `8a9916b999ac70d6c6b32f1f2676f729a8b4f058`
- **Purpose/role:** TLS 1.1/1.2 mix with EdDSA-like cert OIDs; targets version/cipher/profile cross-handling.
- **Key bytes/config:** `16 03 02`, cert with `+ep` OID fragments, short trailing partial record.
- **Risks/study notes:** Validate version-gated algorithms; ensure unsupported sig-alg paths fail cleanly.

### `8ad96c51ae9eba1576553b48f273aa1c8c309202`
- **Purpose/role:** ECDSA cert chain with intentionally zeroed subject/issuer fields and extra handshake records.
- **Key bytes/config:** `16 03 03`, EC OIDs (`*H*=...` style), many `000...` textual substitutions.
- **Risks/study notes:** Tests cert semantic validation vs parser acceptance; inspect null/blank DN handling.

### `8b65361079a1b66ebf4529a7c9aa203f838ec941`
- **Purpose/role:** Real-world-like Google/GeoTrust chain blob for deep cert-chain parsing path coverage.
- **Key bytes/config:** Large DER chain, OCSP/CRL URLs, multiple certs in one input.
- **Risks/study notes:** Good regression seed for trust-chain parser resilience; heavy on extension decoding and URL ASN.1 fields.

### `8bc24f2d318fd8a23e521f92dd699b7bc0130155`
- **Purpose/role:** EC cert flow with inconsistent validity and padding plus alert tail.
- **Key bytes/config:** `Acme Co/Qcme Co` mismatch, malformed extension bytes, repeated `15 03 03 00 02`.
- **Risks/study notes:** Tests date/order checks and extension decoding robustness; alert handling after cert failure.

### `8bc60f90aea4d97d3ad268217a510423259d1906`
- **Purpose/role:** Minimal structured TLS skeleton with zero-filled random/session fields.
- **Key bytes/config:** `16 03 00` record, many ASCII `0` bytes, very short handshake body.
- **Risks/study notes:** State-machine sanity seed for short/incomplete hello parsing.

### `8beeb46b3ddb2d407ddd9ce3a74765c0352047bf`
- **Purpose/role:** Massive repeated tiny-record storm (`]d` pattern) for throughput and loop safety.
- **Key bytes/config:** Thousands of repeating short records (`16/15 03 03 00 02 ...`-like).
- **Risks/study notes:** Prime for CPU spin, O(n²) parser behavior, and repeated-error memory growth checks.

### `8c1ebb1aa713954ca5e91e00c4770fbab6f157e4`
- **Purpose/role:** Another Google/GeoTrust chain variant with corruption in extension and date strings.
- **Key bytes/config:** Big cert chain + malformed CRL/OCSP/issuer fields + trailing short records.
- **Risks/study notes:** Exercise resilient ASN.1 parser behavior with nearly-valid web PKI material.

### `8c2e5bf7cf55ce7e6706a8a10a1b41674288c2b9`
- **Purpose/role:** Repeated tiny alert/app records with near-identical payload.
- **Key bytes/config:** Long sequence of `15 03 03 00 01/00 3a` style packets.
- **Risks/study notes:** Tests termination and duplicate-record handling; ensure no alert recursion/path blowup.

### `8c80bd1a091e6d4b349a84dbe63177260dbd9607`
- **Purpose/role:** ECDSA cert + short follow-up records, cleaner than many malformed corpus entries.
- **Key bytes/config:** `16 03 03` handshake, EC cert fields, then tiny `0x0c`/`0x0e` record tails.
- **Risks/study notes:** Useful baseline for valid-ish EC path plus abrupt end handling.

### `8cbc9c35398e9e4adf5d9ddb623dae7a03abcee0`
- **Purpose/role:** Corrupted EC cert with invalid OIDs/timestamps and mixed extensions.
- **Key bytes/config:** Damaged ASN.1 tag lengths, altered strings (`Acm' Co`), odd extension bytes.
- **Risks/study notes:** Targets DER strictness and recovery; watch parser confusion when tags/lengths disagree.

### `8cbdf59203690d9e060101ce37ffaa31e6eecdc4`
- **Purpose/role:** RSA cert chain plus injected textual OID fragments in signature area.
- **Key bytes/config:** Standard rsa cert body with inserted `"1.2.0.0..."` text in later bytes.
- **Risks/study notes:** Good for resilience to non-binary contamination inside expected DER payload.

### `8cf4543fcafd8d1f4c927296b984176c80483aa5`
- **Purpose/role:** Long cert flight with malformed subject fields and duplicate/truncated chunks.
- **Key bytes/config:** TLS 1.2 cert chain, broken country/state attributes, random tail noise.
- **Risks/study notes:** Focus on extension and DN parsing edge cases; detect partial-object reuse bugs.

### `8d4ef6dff2143cc4d4fa6ae5cabdd0e6aaa98536`
- **Purpose/role:** Very short malformed handshake/control mix.
- **Key bytes/config:** Begins `16 03 01`, includes repeated tiny `03 05` substructures and zeros.
- **Risks/study notes:** Strict bounds-check seed for tiny malformed records.

### `8dd69735ff68a6f654fb37deb8f48c4fc42a4f73`
- **Purpose/role:** Mini handshake plus repeated alerts.
- **Key bytes/config:** Initial `16 03 01` frame followed by many `15 03 03 00 02 00 03`.
- **Risks/study notes:** Alert flood after partial handshake; tests fail-fast behavior.

### `8df34aba444e5ae4b19138ae8bb06e7838e45965`
- **Purpose/role:** Dense pattern of tiny TLS records with repeated codepoints.
- **Key bytes/config:** Mostly 1-byte payload records (`16 03 03 00 01 xx`) repeated.
- **Risks/study notes:** Designed for state-machine permutation coverage and repeated transition stability.

### `8e2cd300408928f1889b1de4e2b8d2e2b20b82c8`
- **Purpose/role:** TLS 1.3-like transcript with `DOWNGRD` sentinel and large encrypted payload blocks.
- **Key bytes/config:** Contains `"DOWNGRD"` marker, `17 03 03` application-data records, long ciphertext-like bodies.
- **Risks/study notes:** Critical for downgrade-detection logic, TLS1.3 record flow, and AEAD record length handling.

### `8eeba5a371d851296f327cc3158b3f2aecc7cfec`
- **Purpose/role:** Same family as `8beeb...`: huge repeated short-record stress corpus.
- **Key bytes/config:** Recurring `]d` short records with periodic alert inserts.
- **Risks/study notes:** CPU/memory stability and duplicate-error handling target.

### `8f3b7a78616c2163295f3b28eb43e9885650da0e`
- **Purpose/role:** Corrupted EC certificate handshake with mutated DN/content and trailing signature garbage.
- **Key bytes/config:** `Acme &o`, invalid OIDs, damaged signature segment.
- **Risks/study notes:** Tests tolerant vs strict cert parsing boundaries in EC path.

### `8f626070ad82966a8b0d1cf5ddb3481d7764cbb7`
- **Purpose/role:** Tiny/truncated ClientHello-like header only.
- **Key bytes/config:** `16 03 01 00 2a` with minimal body.
- **Risks/study notes:** Bounds-check must reject cleanly without state corruption.

### `8fed3a0c8628590d2126f4d6057813cec305bbdd`
- **Purpose/role:** RSA cert chain followed by tiny trailing records.
- **Key bytes/config:** Standard `rsa` cert body, then `14/16 03 03 00 01` tiny frames.
- **Risks/study notes:** Handshake-complete + tiny follow-up handling.

### `905c175ed2e0d33224fd540521c9c69b69a1493e`
- **Purpose/role:** Corrupted Acme EC cert variant with malformed OID/string splice.
- **Key bytes/config:** Broken subject and OID text plus abnormal tail frame.
- **Risks/study notes:** Good for malformed extension sanitization checks.

### `916f78a8ec904b30e25abb2d890e5f62a7cf38ce`
- **Purpose/role:** Large repeated single-byte record corpus (transition fuzzer).
- **Key bytes/config:** Long run of `16 03 03 00 01 xx` variants.
- **Risks/study notes:** Ensures stable handling of repeated legal-but-unhelpful records.

### `916ffbfc426123007c7e23b7f1cff28aeda8a3cb`
- **Purpose/role:** RSA cert input with multiple structural corruptions (issuer/time/length bytes).
- **Key bytes/config:** Broken fields (`I609...`), odd zero/range insertions.
- **Risks/study notes:** Malformed-cert error-path robustness and parser rollback correctness.

### `91a3672535495bc09a41671c78afd52b893e1213`
- **Purpose/role:** RSA chain with altered DNs and validity period; classic cert parser stressor.
- **Key bytes/config:** `Internet WidgiTs`, altered subject fields, valid-looking but edited signature region.
- **Risks/study notes:** Verify signature/metadata mismatch handling without parser crash.

### `91b944f5e404de820f700d2bb5478c07acd41349`
- **Purpose/role:** Similar to prior but with appended additional corrupted flight.
- **Key bytes/config:** Initial cert block plus second embedded partial block.
- **Risks/study notes:** Re-entrancy and mid-stream restart handling after parse failure.

### `9270ee0c3bcbd95810d636af1a24ad986a7b4ef2`
- **Purpose/role:** Zeroed TLS skeleton with tiny tail.
- **Key bytes/config:** `16 03 00`, many ASCII `0` fields, short end record.
- **Risks/study notes:** Minimal-state parser sanity case.

### `92fb2774c1361fb084180642b07d030b5fc543b4`
- **Purpose/role:** Very short malformed ServerHello-like fragment.
- **Key bytes/config:** `16 03 03 00 34` then truncated fields.
- **Risks/study notes:** Immediate EOF/underflow handling.

### `93adcd37f1241adbc23c3886de99d34371623502`
- **Purpose/role:** Extension-field repetition stress (many `#`/`5` blocks).
- **Key bytes/config:** Repeating extension IDs/length placeholders with mostly constant bytes.
- **Risks/study notes:** Extension-loop bounds and duplicate extension policy.

### `93e6ec52e0c57414bb90ed48a42a82d8cd3e0e3d`
- **Purpose/role:** Minimal handshake then alert repetition.
- **Key bytes/config:** `16 03 01` startup, many `15 03 03 00 02 00 03`.
- **Risks/study notes:** Alert storm resilience.

### `9432499389ee047ecd2a49ef31d35a68d8514819`
- **Purpose/role:** RSA cert flow with modified extension tags and handshake tail.
- **Key bytes/config:** Normal RSA cert body but altered `U` extension subfields.
- **Risks/study notes:** Extension parser branch coverage; malformed but near-valid chain.

### `9482192e5a194d4ce8ba42b6bbf57d8cdff937d2`
- **Purpose/role:** Corrupted certificate fields plus zero blocks inside RSA key section.
- **Key bytes/config:** Lots of zero padding where modulus/signature data expected.
- **Risks/study notes:** Big-int and ASN.1 integer parsing hardening.

### `9491170eb19023207430868054c0849675a5a6b5`
- **Purpose/role:** Large real-world-like Google/GeoTrust chain with mixed corruption.
- **Key bytes/config:** Multi-cert DER with URL extensions and repeated injected text fragments.
- **Risks/study notes:** Heavy cert-chain parser stress and extension URL decoding paths.

### `94d308e19a7df3c00a21051792a64422c7795ae4`
- **Purpose/role:** Zero-filled EC certificate handshake template.
- **Key bytes/config:** `16 03 00 4c` with many `'0'` bytes and synthetic DN fields.
- **Risks/study notes:** Checks parser assumptions on printable/zero-value fields.

### `94da7efb56164605aaeef64dec787ab683cb9a1b`
- **Purpose/role:** RSA cert + appended record-pattern flood.
- **Key bytes/config:** Cert parse segment followed by long repeated `16 03 03 00 01` series.
- **Risks/study notes:** Transition from heavy cert parse to tiny-record loop handling.

### `94ebffe2425a547db1f803412e47846b8ee52227`
- **Purpose/role:** Full cert chain plus additional encrypted/application-like tail chunk.
- **Key bytes/config:** Large `16 03 03 05 2c`, then final big non-cert payload.
- **Risks/study notes:** State confusion between handshake completion and later record types.

### `953fcd9fb85ad6915e674c615916dc53214c1de0`
- **Purpose/role:** Repetitive tiny-record transition corpus.
- **Key bytes/config:** Alternating `Q/03/15/08/...` 1-byte payload records.
- **Risks/study notes:** State transition idempotence and record dispatch table stability.

### `9557e659c7a7a0604d13aad7e29410a372a70632`
- **Purpose/role:** Mixed alert prelude + large corrupted cert chain + tail record flood.
- **Key bytes/config:** Starts with several `15 03 00` alerts, then long chain.
- **Risks/study notes:** Good for pre-error then parse path robustness.

### `95ec9e68a2135e9560a835933a2f679920bc76d9`
- **Purpose/role:** RSA cert variant with small field flips and short alert tail.
- **Key bytes/config:** Standard chain with altered hash/signature bytes and `15 03 03` tail.
- **Risks/study notes:** Signature validation failure path coverage.

### `96117345f1e5dd90ccabdcdd93a03b8cd9f8a1fa`
- **Purpose/role:** Minimal zeroed ClientHello-like skeleton.
- **Key bytes/config:** `16 03 00 30` and near-empty handshake body.
- **Risks/study notes:** Tiny input boundary checks.

### `96578aeb04011123b758f2b7007c4d219d50be0c`
- **Purpose/role:** RSA cert with malformed extension markers and abrupt tail.
- **Key bytes/config:** Subtle changes in extension bytes (`:0` fields) and short terminal records.
- **Risks/study notes:** Extension parser strictness under small perturbations.

### `96bc078ea9678fdd27952d5c07f84f85c37d56fc`
- **Purpose/role:** Corrupted Acme EC cert with validity anomalies.
- **Key bytes/config:** Modified dates and curve OID region.
- **Risks/study notes:** Date handling and OID parsing robustness.

### `96c552adcacf4108c319533ea61c33f4240ad0fd`
- **Purpose/role:** TLS 1.3-style long encrypted trace with multiple app-data records.
- **Key bytes/config:** `17 03 03` records, high-entropy payloads, multiple fragment sizes.
- **Risks/study notes:** AEAD record framing, large-buffer handling, and decrypt-failure fast-path safety.

### `9723e836b44e4c425f6f9c65323df29ad5856b45`
- **Purpose/role:** EC cert chain with inserted duplicate fragments and malformed follow-up.
- **Key bytes/config:** Standard cert then repeated partial blocks and tiny records.
- **Risks/study notes:** Fragment duplication and parser re-entry edge cases.

### `97a9f0b6d1383e9b0fbad2779ef55008436b4013`
- **Purpose/role:** Mostly extension/list corruption blob with sparse valid TLS framing.
- **Key bytes/config:** Repeated zero-length lists and many null-like entries.
- **Risks/study notes:** Extension iteration bounds and null/empty-item policy.

### `97ccef5b05112897d66e1649779a35f3f89d7b3f`
- **Purpose/role:** TLS 1.0/1.1 EC cert path with malformed signature block tail.
- **Key bytes/config:** `16 03 01`, ECDSA cert, follow-up malformed handshake record.
- **Risks/study notes:** Version-gated cert verification behavior and truncated signature handling.

### `985969c9cf0b9257916025154334418130ed0977`
- **Purpose/role:** RSA cert with duplicated/corrupted signature validation section.
- **Key bytes/config:** Repeated chunks around signature and extension fields.
- **Risks/study notes:** Detect inconsistent cert object reuse and duplicate parsing loops.

### `986045a1761c17084fd770644b0b5391d6481f3f`
- **Purpose/role:** Long tiny-record pattern corpus with repeated transition motifs.
- **Key bytes/config:** Repeating `16 03 03 00 01` sequences; occasional `Q/03/15` variants.
- **Risks/study notes:** State-machine hot-loop performance and deterministic error paths.

### `98b1673e7ea6db4c55348efd7285a75ebb730bcd`
- **Purpose/role:** Mixed valid cert flight plus massive junk/zero blocks appended.
- **Key bytes/config:** Standard TLS cert then huge repeated `0x02` runs and synthetic ASN.1-like data.
- **Risks/study notes:** Post-handshake garbage handling and parser stop conditions.

### `98f65866a3ff2162b3884532c7ec7fe5b841087c`
- **Purpose/role:** Extension-string mutation corpus entry.
- **Key bytes/config:** Many repeated malformed extension chunks (`mrnet Wi`, `1.3.36...`).
- **Risks/study notes:** String parsing and extension dedup logic under noisy repeats.

### `9af41272612bf46f56040e118f6d641725053909`
- **Purpose/role:** Truncated TLS header + very short continuation.
- **Key bytes/config:** Starts as normal `16 03 03 00 39` then cuts off quickly.
- **Risks/study notes:** EOF robustness.

### `9b19b9b71cb11f4fb01c8c185727057d1ae3dfc5`
- **Purpose/role:** Large corrupted cert payload with inserted repeating chars (`q`, punctuation).
- **Key bytes/config:** Long cert chain; mangled subject/time fields; tail with foreign TLS header fragments.
- **Risks/study notes:** Cross-record contamination detection and parser reset correctness.

### `9b6d539f6eb0ab75be6ac5451be7accd833dfc4d`
- **Purpose/role:** Tiny-record transition corpus (long repeat set).
- **Key bytes/config:** Stable repeated single-byte records and common control bytes.
- **Risks/study notes:** Dispatch loop and memory retention under repetitive traffic.

### `9b7738312ea660cf60d9febb8f1c5aacabc41bf8`
- **Purpose/role:** Corrupted Acme cert with large zero spans in key material.
- **Key bytes/config:** EC cert fields + many zero bytes replacing signature/key areas.
- **Risks/study notes:** Big-int parser and zero-length edge checks.

### `9b7b66c5ff9a47683bd0cd2ebb102107c9aec341`
- **Purpose/role:** Mostly valid Acme EC cert with small extension perturbations.
- **Key bytes/config:** Proper cert structure, minor OID/text edits.
- **Risks/study notes:** Useful near-valid regression seed.

### `9b9e8389769b7e81e71f7e47ae64d04eeec688bf`
- **Purpose/role:** RSA chain with inserted zeros and duplicated cert chunks.
- **Key bytes/config:** Start resembles standard RSA cert flow; later fields include large zero regions.
- **Risks/study notes:** Parser tolerance around sparse/zeroed DER segments.

### `9bfac538c232f09ab603fa84c6037129c89669c6`
- **Purpose/role:** EC cert variant with minor signature and OID corruption.
- **Key bytes/config:** Standard Acme chain, malformed tail around signature bytes.
- **Risks/study notes:** Signature decode/verify failure path.

### `9cb26a0112d228a8ddebc46ae26e6b7856db4354`
- **Purpose/role:** Extension-ID repetition matrix (`#` and `0x16` alternation).
- **Key bytes/config:** Many repeated small extension-like entries with fixed lengths.
- **Risks/study notes:** Extension table iteration and duplicate key handling.

### `9cb7cff3984368ee9ed9c3207139d71445a7246e`
- **Purpose/role:** Zero-padded minimal handshake with malformed length subfields.
- **Key bytes/config:** ASCII `0` run, short tail.
- **Risks/study notes:** Defensive length decoding.

### `9cdb4c7edfdf052fc88cd6520502640a9c7fc132`
- **Purpose/role:** Cleaner Acme EC chain variant with shorter cert lengths.
- **Key bytes/config:** `16 03 03`, EC cert and standard ext set, compact size.
- **Risks/study notes:** Good control sample for nearby corrupted entries.

### `9d7269361817a32751f59dcbdc3cac7f75376717`
- **Purpose/role:** Heavily corrupted RSA cert with numeric/field injections.
- **Key bytes/config:** Subject OID/attributes replaced with odd text and large zero spans.
- **Risks/study notes:** Stresses permissive parser code paths and fallback behavior.

### `9dbdc6e2160380448b43f36a4b91260a05894c9f`
- **Purpose/role:** Minimal TLS 1.2-ish packet with version/body inconsistency.
- **Key bytes/config:** `16 03 00 2a` + `03 04` + zeros.
- **Risks/study notes:** Version mismatch handling.

### `9f15d3003548797e77b5b78d9ef4ebd282310144`
- **Purpose/role:** Mixed TLS/alert sequence with textual token injection (`p{int_`).
- **Key bytes/config:** Multiple short records, odd ASCII insertion, repeated alert patterns.
- **Risks/study notes:** Lexer/decoder robustness when random text appears in structured fields.

### `9f1d05f04bd4190fb702a9971105969459ced897`
- **Purpose/role:** EC chain with many zero-substituted DN/extension fields.
- **Key bytes/config:** `000...` placeholders inside cert and extension sections.
- **Risks/study notes:** Semantic validation vs parser acceptance.

### `9f1e3847f1802cbeec14b1dcc845917a43cf983b`
- **Purpose/role:** Very short alert/handshake control pattern.
- **Key bytes/config:** `16 03 03 00 3f` then quick sequence of tiny `0x01`-style entries.
- **Risks/study notes:** Small-input state transitions.

### `9f25e4687be9699ca3d0cdc2dcbf96395d3a06e8`
- **Purpose/role:** Large cert chain + massive synthetic extension/repetition tail.
- **Key bytes/config:** Standard first half; second half full of patterned `= 04 01 ...` repeats.
- **Risks/study notes:** Parser overrun and extension-loop complexity stress.

### `9f4af224a65e613cd9a25df390b8395d89389be8`
- **Purpose/role:** Tiny malformed handshake/CCS mix.
- **Key bytes/config:** Starts with `16 03 03 00 3d` then unusual `06`/`15` control mix.
- **Risks/study notes:** Unexpected-content-type path safety.

### `a02e74023f273964643be2308aacc770e18c17b7`
- **Purpose/role:** Acme EC cert with altered validity period and field corruption.
- **Key bytes/config:** Date anomalies and malformed subject-like text.
- **Risks/study notes:** Time parsing + cert consistency checks.

### `a0b0139a6d748db514b7c7381ff3bf1957586161`
- **Purpose/role:** Long tiny-record repeated sequence corpus.
- **Key bytes/config:** Strong repetition of same single-byte TLS records.
- **Risks/study notes:** Loop throughput and deterministic failure stability.

### `a0f805058459e3f3193f36d75b270858a499a5d7`
- **Purpose/role:** Cert chain with enormous synthetic patterned payload appended.
- **Key bytes/config:** Valid-looking first cert, then repetitive `=04 01` style blocks and duplicated fragments.
- **Risks/study notes:** Tests parser hard limits and memory behavior on pathological repetitive structures.

### `a11fd67ce7958aee038eef44b316da246fd556e8`
- **Purpose/role:** BoringSSL-style `fuzz.boringssl` cert chain + huge application-data blobs.
- **Key bytes/config:** Contains cert CN `fuzz.boringssl`, followed by multiple large data records.
- **Risks/study notes:** High-value interop seed for chain parsing plus large-record processing path.

### `a16eb0db9e0ed1ed879e7080d1026bbfbf0c5346`
- **Purpose/role:** RSA cert variant with malformed extension lengths and trailing control.
- **Key bytes/config:** Similar to `9657...`, with odd tail OID/bytes.
- **Risks/study notes:** Extension parser and EOF handling.

### `a18751c36cbb007c1c9dd9b4e3afe281f11ecdd8`
- **Purpose/role:** Tiny-record pattern set using wider byte variety than simple `Q/l/P`.
- **Key bytes/config:** Many `16 03 03 00 01 xx` where `xx` spans unusual values (`0x7f`, `0x8`, etc.).
- **Risks/study notes:** Expands state transition coverage across many content bytes.

### `a2388f0b03dfefd3d6bc497b7caa947bccda10a2`
- **Purpose/role:** Pure alert-only micro-sequence.
- **Key bytes/config:** Repeated `15 03 02 00 02 01 31`.
- **Risks/study notes:** Alert parser minimal-path sanity.

### `a23b374bb8ca056733cf66fb5e75e3ce9629c2c1`
- **Purpose/role:** Corrupted large cert flow with duplicated portions and mixed version tails.
- **Key bytes/config:** Big `16 03 03 04 17` cert block then repeated fragments and `15/16` mixes.
- **Risks/study notes:** Tests parser restart/rollback when repeated cert segments appear.

### `a2473f695f3cdb4468cd932ca7a4e3267214d573`
- **Purpose/role:** Realistic Google/GeoTrust chain variant with duplicated subchains.
- **Key bytes/config:** Multiple certs and URLs, plus repeated partial sections.
- **Risks/study notes:** Certificate chain dedup and repeated-certificate handling.

### `a2a22ffa6d1624b4c81335c871effeac03df5bb8`
- **Purpose/role:** Massive zero-padded cert payload with malformed cert extensions.
- **Key bytes/config:** Long sequences of zero bytes inside expected RSA fields.
- **Risks/study notes:** Integer length/pathological sparse DER robustness.

### `a2b6691e26f8ac81dac1573c9f8230f20bb748cb`
- **Purpose/role:** Acme/Internet Widgits RSA chain followed by very large encrypted/random tail.
- **Key bytes/config:** Normal cert section then huge `16 03 03 01 f0`-class payload.
- **Risks/study notes:** Cross-phase handling from certificate parse to bulk payload processing.

### `a321d1528f3ba698f5612e3f88f1bd296983dd47`
- **Purpose/role:** Oversized cert chain with heavy corruption and embedded duplicate blocks.
- **Key bytes/config:** Corrupted country/state and giant random appendix.
- **Risks/study notes:** Memory/CPU stress and malformed cert fallback behavior.

### `a34f4ae45b32595aaeecc8dde0c765f057ec48f7`
- **Purpose/role:** RSA chain with OID and issuer mutations.
- **Key bytes/config:** `osa`/`1.2.840.113...` text splices inside cert fields.
- **Risks/study notes:** OID decoding and unknown-algorithm failure paths.

### `a4e705b04936da52a6e8e9c46b26d6dad74164de`
- **Purpose/role:** TLS 1.0 EC cert sequence with truncation/corruption near signature.
- **Key bytes/config:** `16 03 01`, EC cert block, malformed tail.
- **Risks/study notes:** Legacy-version path hardening.

### `a50ce809d4954175e6a6849b99c6bc596112ee8c`
- **Purpose/role:** Repetitive small-record corpus (short form).
- **Key bytes/config:** Same `16 03 03 00 01` motifs with small set of payload bytes.
- **Risks/study notes:** Fast transition coverage.

### `a53eca1a6d7950a189d27523b77c84e82833ced8`
- **Purpose/role:** Large cert chain with big injected zero/repeated areas and duplicate appendix.
- **Key bytes/config:** Duplicated cert-like segments and padded blocks.
- **Risks/study notes:** Parser state leakage and repeated-object reuse checks.

### `a5c4803fa8648b3b3f3dc7835740d99d797a5ed2`
- **Purpose/role:** BoringSSL cert chain + very large data payloads (duplicate-heavy variant).
- **Key bytes/config:** Same `fuzz.boringssl` style cert then bulk record data.
- **Risks/study notes:** High memory pressure and repeated decode loops.

### `a630e52bdb8247314fee773b685235458ddbe9cf`
- **Purpose/role:** TLS 1.3-like short trace with `DOWNGRD` marker and partial continuation.
- **Key bytes/config:** Includes `DOWNGRD` and compact key-share-like structure.
- **Risks/study notes:** Downgrade sentinel parsing and short-fragment handling.

### `a63e5f405c0cb225177b52cb75d6052eb0e84a69`
- **Purpose/role:** Corrupted Acme chain with embedded record-flood appendage.
- **Key bytes/config:** Cert section then long sequence of tiny repeated records.
- **Risks/study notes:** Parse-fail transition into repetitive traffic.

### `a64e8d85162f7fad2cdf250841615d5907181952`
- **Purpose/role:** Pattern-rich tiny-record matrix (similar to `a187...`) with wider distribution.
- **Key bytes/config:** Repeated `16 03 03 00 01 xx` over many byte values.
- **Risks/study notes:** Transition-table breadth coverage.

### `a6ae47f4f1410dde2bd48a6813fb879cd7c01027`
- **Purpose/role:** RSA chain with extension-field perturbation and appended small record.
- **Key bytes/config:** Changed `U` fields and unusual trailing bytes.
- **Risks/study notes:** Extension parse + post-error finalization behavior.

### `a700752f04200963c8212444075458894b2b79c0`
- **Purpose/role:** Alert flood prelude followed by full RSA cert flow and extra trailing handshake.
- **Key bytes/config:** Many `15 03 00 00 02` before normal cert content.
- **Risks/study notes:** Ensures prior-alert context does not poison later handshake parsing.

### `a71ecaebaf7d6a5bdb3f256a9bd7eec28cbe8b96`
- **Purpose/role:** Acme EC cert with deliberate text injection (`timeout_exitcode`) in algorithm region.
- **Key bytes/config:** OID/algorithm bytes contaminated by ASCII token.
- **Risks/study notes:** Tests resilience to token injection in parser-critical fields.

### `a731632d4535e0c533a1dea05cb94dd5c052bb66`
- **Purpose/role:** RSA cert with altered name/signature and large alert-tail sequence.
- **Key bytes/config:** cert body followed by repeated `15 03 03 00 03` patterns.
- **Risks/study notes:** cert-failure plus alert-loop path.

### `a767843cf75f95db1a48c928b14f162d6cd5384f`
- **Purpose/role:** Compact repeated single-byte record corpus.
- **Key bytes/config:** Recurring handful of one-byte payload variants.
- **Risks/study notes:** good for deterministic transition regressions.

### `a8c51c73d73943f940aa2da56236e0ded87daa20`
- **Purpose/role:** Corrupted cert + heavy tiny-record append sequence.
- **Key bytes/config:** Mixed cert bytes and long `16 03 03 00 01` runs.
- **Risks/study notes:** Stresses parser handoff from cert handling to record loop.

### `aa0b71049251330832eb9fa387c314021ce1b225`
- **Purpose/role:** ECDSA cert chain with altered first-level handshake values.
- **Key bytes/config:** Cert fields for `Internet Widgits`, odd early handshake random.
- **Risks/study notes:** Good for EC chain decode + signature verification failure behavior.

### `aa2832fe05063ed6ede2caae80447cd3578678b3`
- **Purpose/role:** Very large chain with date/field corruption and huge appended hybrid payload.
- **Key bytes/config:** Corrupted validity dates, then multiple additional mixed record blocks.
- **Risks/study notes:** long-input parser robustness and mixed-flow state integrity.

### `aa97f0b65273783e08ad6e2c8bf45874e1b8021a`
- **Purpose/role:** Short TLS1.3-like downgrade test fragment.
- **Key bytes/config:** `DOWNGRD` present, truncated after key-share-like bytes.
- **Risks/study notes:** downgrade sentinel parse with abrupt EOF.

### `aad2c250aba1e8f9972b3c8e2fe145bfbd6da3ec`
- **Purpose/role:** RSA cert with time/field corruption and residual alert bytes.
- **Key bytes/config:** malformed time strings (`I609...`) and tail `15 03 03`.
- **Risks/study notes:** cert-time parse failures and cleanup.

### `aafdf45499389f9da8767110a2056f59bf6edbff`
- **Purpose/role:** Large realistic Google/GeoTrust chain with extended duplicate content.
- **Key bytes/config:** multi-cert DER, CRL/OCSP URLs, long embedded copies.
- **Risks/study notes:** high-value chain parser fuzz seed for extension-heavy logic.

### `ab0f351352015c6d128d8b1787994433911eefd4`
- **Purpose/role:** EC cert plus short malformed record continuation.
- **Key bytes/config:** standard EC cert then small final malformed block.
- **Risks/study notes:** boundary between certificate and subsequent records.

### `ab70a2948bd688f83349837d23028c387b73b2af`
- **Purpose/role:** Acme cert with appended tiny-record flood.
- **Key bytes/config:** cert then long repeated 1-byte records.
- **Risks/study notes:** parser transition stability under repetitive follow-up traffic.

### `abb3ce6b012468c2a746578fcdbba32b88759c03`
- **Purpose/role:** Very short malformed handshake/extension snippet.
- **Key bytes/config:** minimal bytes with abrupt cut after extension markers.
- **Risks/study notes:** immediate underflow test.

### `abecb1c18cdd7cc60d8b904e3daaadb36fd7eb91`
- **Purpose/role:** TLS1.1-ish cert chain with nonstandard random and big encrypted-like tail.
- **Key bytes/config:** `16 03 02 02 c9`, random-heavy blocks, trailing long payload.
- **Risks/study notes:** algorithm negotiation and large record post-handshake handling.

### `ac276bab84c75e6aee384cad78015e83dffabf67`
- **Purpose/role:** RSA cert with large zeroed gaps in early handshake extension area.
- **Key bytes/config:** many zero bytes before cert list; malformed timestamp fields.
- **Risks/study notes:** checks parser behavior when declared structures are present but empty.

### `ac620fba5f6f3ce0b3dcb9360b0fc866e4445839`
- **Purpose/role:** Corrupted Acme cert with early injected text and alert-ish suffix.
- **Key bytes/config:** odd embedded bytes around certificate ext parsing.
- **Risks/study notes:** extension boundary checks and tail alert processing.

### `ac95698ff4c424c94f99de2685612f610b5d6003`
- **Purpose/role:** Acme/Internet chain with huge additional encrypted payload segments.
- **Key bytes/config:** cert first, then large `16 03 03 01 xx` style chunks.
- **Risks/study notes:** large-buffer handling after handshake-parse path.

### `ac99d37c80c5267b7a8ad48bd43de7172b03fcb3`
- **Purpose/role:** Oversized cert with DN corruption and repeated synthetic tails.
- **Key bytes/config:** `16 03 03 05 3c`, wrong dates/fields, long repeated garbage.
- **Risks/study notes:** DER resilience and parser stop-at-first-fatal correctness.

### `ad10722e49a51165fb43aeaf0e140aa400ac2f6a`
- **Purpose/role:** Fragmented record/alert mixed sequence with random field contamination.
- **Key bytes/config:** Odd content type/record version combinations and many `15 03 00 00 02`.
- **Risks/study notes:** content-type dispatch hardening.

### `adbe5e5b96a4f19ec8b1701efc92f0a036a60712`
- **Purpose/role:** TLS1.1 cert chain including intermediate/root CA style records.
- **Key bytes/config:** `B CA`, `Client Cert A`, `C Root CA` chain in one input.
- **Risks/study notes:** full chain parsing path, cert purpose checks, and multi-cert memory handling.

### `ae771e33af970309909d7f343ad63ac50bc22e7c`
- **Purpose/role:** Acme cert variant with modest corruption and short tail.
- **Key bytes/config:** mostly valid EC cert fields with altered signature bytes.
- **Risks/study notes:** near-valid negative test for signature verify path.

### `aefb63c75f8b6dff678fed85713b9d2c6b611dda`
- **Purpose/role:** Extremely truncated cert-flight start.
- **Key bytes/config:** Starts as TLS 1.2 handshake then cuts after a few bytes.
- **Risks/study notes:** underflow and abort path safety.

### `aeffeac04eeb2c4c6c16aa16696b4a8728149423`
- **Purpose/role:** Corrupted RSA cert chain followed by short alert frames.
- **Key bytes/config:** modified fields (`WidgiTs` etc), then `15 03 03` tail records.
- **Risks/study notes:** parser cleanup and alert handling after cert failure.

### `af192dc513447069569ae7876e98b9b1eca37ec5`
- **Purpose/role:** Similar to prior with corrupted subject (`Qty Ltd`) and appended flood.
- **Key bytes/config:** cert + long one-byte-record sequence.
- **Risks/study notes:** mixed cert corruption and transition-loop stress.

### `af2942e97cc28b868704328b11e2a023640f2258`
- **Purpose/role:** Very large cert + duplicate/overwritten sections + alert trail.
- **Key bytes/config:** corrupted dates and repeated chain fragments.
- **Risks/study notes:** parser re-synchronization and duplicate-object handling.

### `af48d0e498509822ec49e25ac4470b1dc77924cd`
- **Purpose/role:** Tiny malformed alert/control sequence.
- **Key bytes/config:** starts `16 03 20 00 33`, quickly devolves into short `15` records.
- **Risks/study notes:** unsupported version/content handling.

### `af5f925933be5150e165b9b3ec4eeaaf1ef3c4a6`
- **Purpose/role:** Short handshake with repeated alerts.
- **Key bytes/config:** minimal hello + many `15 03 03 00 02` chunks.
- **Risks/study notes:** alert storm robustness.

### `afda73dde0f609445d821fef6e6431f961fe5d49`
- **Purpose/role:** TLS1.0 EC cert flow with alert series appended.
- **Key bytes/config:** `16 03 01` + EC cert + many `15 03 03 00 03` entries.
- **Risks/study notes:** legacy-version parsing and alert-loop handling.

### `aff90dfc9d3bcde57c409cae928e17eddd7299dd`
- **Purpose/role:** TLS1.1 cert with corrupted timestamp/field and big tail block.
- **Key bytes/config:** cert body then long `16 03 03` payload fragment.
- **Risks/study notes:** bad-time parsing and post-cert record safety.

### `b06a26736029b55f436f584ecfbf284fd96dac2f`
- **Purpose/role:** Fully zero-filled cert template.
- **Key bytes/config:** ASCII `0` in DN/random/validity/key fields.
- **Risks/study notes:** tests assumptions about nonzero/randomized fields.

### `b08d64b8eb8901d2dc525c0eba27032d39dfac48`
- **Purpose/role:** Corrupted large chain with interleaved web-PKI fragments and truncation.
- **Key bytes/config:** big cert flight; includes partial Google chain text later.
- **Risks/study notes:** mixed-source parser contamination resilience.

### `b0c91ccda31036383a13d3d82f7f2214435c0426`
- **Purpose/role:** Short TLS1.3 downgrade marker testcase.
- **Key bytes/config:** contains `DOWNGRD` and abrupt termination.
- **Risks/study notes:** downgrade sentinel path.

### `b0ddb6fd7f102fbcfed35dc14addbbd41927e1fe`
- **Purpose/role:** RSA cert + alert/tiny-record suffix.
- **Key bytes/config:** cert body then repeated small `15` frames.
- **Risks/study notes:** cert-fail to alert transition robustness.

### `b166991e981957a3fb1fad6b3fbaa71fbc322221`
- **Purpose/role:** Acme cert with embedded alert sequence mid-stream.
- **Key bytes/config:** cert parse interrupted by `15 03 03` series.
- **Risks/study notes:** mid-handshake alert handling.

### `b18885446562ef2ffc5145ec31296ab717af53ad`
- **Purpose/role:** RSA cert with OID/extension text injection plus appended record pattern.
- **Key bytes/config:** inserted `2.5.29.19` text, then tiny record series.
- **Risks/study notes:** extension string parse hardening.

### `b1b0b0d94c2c28f5ce3075e23752963af86639c1`
- **Purpose/role:** Large cert + huge synthetic duplicated tail and mixed PKI snippets.
- **Key bytes/config:** chain blocks repeated and partially overwritten.
- **Risks/study notes:** parser robustness against concatenated/overlapping cert blobs.

### `b1b5b9ee95155732d1ea32fead7644b2fd053fca`
- **Purpose/role:** Minimal alert-only odd framing.
- **Key bytes/config:** starts with `15 03 02 40 02...`.
- **Risks/study notes:** malformed alert-length handling.

### `b21399c7465cc2762d47ade6d49ee281b8767c46`
- **Purpose/role:** Very short malformed handshake with tiny extension stubs.
- **Key bytes/config:** `16 03 03 00 5c` then mostly zeros.
- **Risks/study notes:** immediate truncation path.

### `b2bc0c5a90c94bd8d9431a603599fc9fe668ec14`
- **Purpose/role:** Truncated header with minimal extension bytes.
- **Key bytes/config:** `16 03 03 00 39` start then short malformed continuation.
- **Risks/study notes:** EOF safety.

### `b2d5f32911249e68395f649780335a7e18af0da4`
- **Purpose/role:** Repetitive tiny-record corpus with small motif variations.
- **Key bytes/config:** 1-byte payload records and occasional `00 03 00 01` anomalies.
- **Risks/study notes:** transition-table and fast-loop stability.

### `b2f5cc84cc7cdd8c888bebdd6ffad84bca534e9c`
- **Purpose/role:** RSA chain with explicit `rsa_ca`/`rsa_chain` text; near-valid CA hierarchy test.
- **Key bytes/config:** Multi-cert ASN.1 with identifiable issuer CNs.
- **Risks/study notes:** chain-building logic and basic constraints interpretation under slight corruption.

### `b418a899bdbd56321eabf0d7a45db0eadd9470f3`
- **Purpose/role:** Tiny TLS1.3-like downgrade fragment (`NODW?GRD` mutated marker).
- **Key bytes/config:** short payload with altered downgrade token.
- **Risks/study notes:** robustness to sentinel near-miss values.

### `b44888189a440fe8531183687b98e8b093a14686`
- **Purpose/role:** TLS1.0 cert chain with full client/intermediate/root CA sequence.
- **Key bytes/config:** `B CA`, `Client Cert A`, `C Root CA` names visible; complete chain object.
- **Risks/study notes:** full chain parse/validation path in legacy TLS version.

### `b4b5aae90e06da8b614a8758dd43979cce6e888e`
- **Purpose/role:** Very small ClientHello-like with `DOWNGRD` marker.
- **Key bytes/config:** `16 03 01 00 2e`, token includes `DOWNGRD`.
- **Risks/study notes:** downgrade-detection on compact hellos.

### `b4d11620cbd84d8f68d387969c7e1b6db5b437f9`
- **Purpose/role:** Single-byte/truncated artifact.
- **Key bytes/config:** Essentially `0x16 0x36`.
- **Risks/study notes:** absolute minimum input bound checks.

### `b5501ab1d09f33f115741611116e0c9e2d42aa29`
- **Purpose/role:** Extension repetition corpus with malformed list lengths and repeated textual inserts.
- **Key bytes/config:** Many `mrnet Wi`/`ern8` substrings with repeated extension shells.
- **Risks/study notes:** parser resilience against repeated malformed extension metadata.

### `b59790a96da3c77846cc66278aea97fdc8a8b79c`
- **Purpose/role:** Large cert + appended random/encrypted-like multi-record tail.
- **Key bytes/config:** cert chain first; later multiple big payload records (`16/17 03 03` style).
- **Risks/study notes:** handshake-to-data phase robustness under corrupted stream.

### `b5b780cf80d46fac1c824bdc97acf7f8a0d4a665`
- **Purpose/role:** Very short malformed server hello fragment.
- **Key bytes/config:** tiny `16 03 03 00 34` with little valid body.
- **Risks/study notes:** truncated-handshake path.

### `b601dcb412a63b13ef14d9ae6c041acf7a7716a1`
- **Purpose/role:** Minimal alert record.
- **Key bytes/config:** `15 03 03 00 02 02 28`.
- **Risks/study notes:** isolated alert decode sanity.

### `b62c8db59c32a91cd8527d67318e79cf5575b9cb`
- **Purpose/role:** RSA chain with multiple corruption points and injected text.
- **Key bytes/config:** malformed issuer fields and short appended sequence.
- **Risks/study notes:** chain parse error-path reliability.

### `b75e3eda9f5f8ecb5696286878c5e2796206679f`
- **Purpose/role:** Large cert plus synthetic extension-pattern payload tail.
- **Key bytes/config:** standard chain then repeated `=04 01`-like sequences.
- **Risks/study notes:** extension loop hardening and parser limits.

### `b776f2b9bf9a3676f578bbc9d4ee65693dca62b8`
- **Purpose/role:** Mini handshake then alert repetitions.
- **Key bytes/config:** short hello and many `15 03 03` 2-byte alerts.
- **Risks/study notes:** alert repeat safety.

### `b7890e01bd2449161a171ad1e7682441434802c9`
- **Purpose/role:** RSA cert with timestamp and field anomalies.
- **Key bytes/config:** date corruption (`I609...`) and malformed signature-adjacent bytes.
- **Risks/study notes:** malformed cert fail-path consistency.

### `b8063d5750942bcc471e6ee7f4563b232ecea4c8`
- **Purpose/role:** RSA cert with altered random/session content and partial alert tail.
- **Key bytes/config:** modified early handshake bytes, cert body mostly intact.
- **Risks/study notes:** handshake-state assumptions under atypical random fields.

### `b85ae18d9de0e3efa5df5427801b6894f8250950`
- **Purpose/role:** Tiny alert/control pair.
- **Key bytes/config:** `15 03 00 00 02 01 30` + short continuation.
- **Risks/study notes:** micro-path decoding.

### `b8645ddad89d3b292fdcbf1baf9a41788e62dbe1`
- **Purpose/role:** RSA cert plus small-record appendage.
- **Key bytes/config:** altered certificate attribute bytes and short record sequence.
- **Risks/study notes:** parser behavior across malformed-but-decodable cert fields.

### `b8a24263f9300e61c21a6c1df0da85f2c7ca2039`
- **Purpose/role:** Corrupted handshake header with mostly garbage payload.
- **Key bytes/config:** odd random/length bytes and clipped body.
- **Risks/study notes:** header-consistency checks.

### `b8ba213f7c12784d2070ba472eb0bf326c6ef472`
- **Purpose/role:** Very short malformed mixed-content record.
- **Key bytes/config:** starts `16 03 20 00 33`, rapidly truncates.
- **Risks/study notes:** unsupported version and early EOF path.

### `b94f1ad7106b5e60e9f2c13bda6ce56230b5b840`
- **Purpose/role:** Large chain with mixed injected blocks and appended legacy handshake fragments.
- **Key bytes/config:** huge cert section followed by stray `16 03 03`/`16 03 01` subsequences.
- **Risks/study notes:** cross-protocol/state contamination resilience.

### `b9d077fa48613f88966d13bc8100f49488d755a8`
- **Purpose/role:** Acme cert with massive appended alert loop.
- **Key bytes/config:** cert parse then many `15 03 03 00 03` with varying payload bytes.
- **Risks/study notes:** repeated-alert handling after cert path.

### `ba0a3fc6af7ec581f0e6c0118f0202aa61583874`
- **Purpose/role:** Extension table stress with many fixed-size repeated entries.
- **Key bytes/config:** dense matrix of `#`, `0x16`, and `0x05` placeholders.
- **Risks/study notes:** extension dedup/iteration bounds.

### `ba17cd063f3629bf211ea6f99fd113aaeab3cbea`
- **Purpose/role:** Repeated malformed extension/text injection variant.
- **Key bytes/config:** repeated `mr~et Wi`, `ern8`, `+` blocks.
- **Risks/study notes:** malformed extension parser stability across repeated near-identical inputs.

### `ba3ea837af272299e0937fe7a25c3b57683a9844`
- **Purpose/role:** Tiny-record permutation corpus with broad byte coverage and some embedded cert remnants.
- **Key bytes/config:** long run of 1-byte payload records using many values; fragments of cert text appear late.
- **Risks/study notes:** strong state-machine coverage seed; useful for minimizing transition-related crashes into reproducible small traces.



