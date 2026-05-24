# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f6ebfbdac9aada7cab908f3511c64eccdec6ae93

Source group: `group-026550-a2c9e9fb2fcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ba42dbd2ef20dfde2d954f314da45534c3c8d33c`
- **Purpose:** Large TLS corpus seed mixing full handshake, cert chain, and many appended malformed fragments; likely a high-value “deep parser” input.
- **Important symbols/config:** `0x16 0x03 0x03` records, long X.509 ASN.1 blocks (`2.5.29.*`, RSA OIDs), repeated extension-like tails.
- **Dependencies/integration role:** Exercises GnuTLS client-handshake state machine, record reassembly, and cert parser paths.
- **Risks/study notes:** Very mutation-dense; can hide multiple independent crash triggers in one file. Split by record boundaries for triage.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bb39f0e715f6b94a7edbdd2809de870162dc6b77`
- **Purpose:** Minimal handshake + repeated tiny alert/change-cipher style records.
- **Important symbols/config:** Multiple `15 03 03 00 02 00 03`-like short records.
- **Dependencies/integration role:** Targets short-record handling and post-failure loop behavior.
- **Risks/study notes:** Good for infinite-loop or repeated-error-path bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bb3f9b2d21e48194f121f19d6f9fd2e1e0c6850c`
- **Purpose:** Normal-looking TLS+certificate seed with light cert corruption and trailing fragmented records.
- **Important symbols/config:** TLS1.2 headers, RSA cert body, malformed trailer (`15/17` records).
- **Dependencies/integration role:** Hits handshake, cert verify, then error unwind.
- **Risks/study notes:** Check for double-free/state desync after cert parse errors.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bbfaa60d41e267b90e72cc4aedef31ac563e43a5`
- **Purpose:** Small ClientHello/ServerHello-style packet with reduced extension set.
- **Important symbols/config:** Cipher list includes `0xC02B`; short follow-up records.
- **Dependencies/integration role:** Early negotiation and extension parser coverage.
- **Risks/study notes:** Good seed for extension length fuzzing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bc1a0935164add06e019663ff03a7fdcef85bc76`
- **Purpose:** Tiny alert-only sequence.
- **Important symbols/config:** Repeated `15 03 01 00 02` records.
- **Dependencies/integration role:** Directly exercises alert decoding path.
- **Risks/study notes:** Useful for checking alert flood handling and cleanup stability.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bdc20dce457766a2676e6ddc95efb231fb8a2466`
- **Purpose:** EC certificate handshake seed with crafted cert/signature sections plus extra handshake tail.
- **Important symbols/config:** ECDSA/EC OIDs, cert extensions, follow-up key-share-like data.
- **Dependencies/integration role:** Covers ECC cert parse + signature verify + state transitions.
- **Risks/study notes:** Prioritize for ASN.1 length edge cases.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bdc5a15a046746e4e2ba78899c529dfd1c61a454`
- **Purpose:** Standard RSA cert handshake with explicit zeroed key-material segments.
- **Important symbols/config:** Large ASN.1 cert; zeros injected into public key body.
- **Dependencies/integration role:** Stress cert validator assumptions.
- **Risks/study notes:** Good for “accept invalid modulus” or parser over-trust bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bdee71a3809f45f91a29946e62cd7b893fd5496e`
- **Purpose:** Real-world Google/GeoTrust chain seed plus major corruption and record splicing.
- **Important symbols/config:** `www.google.com`, GIAG2/GeoTrust OIDs/URLs, duplicated chain fragments.
- **Dependencies/integration role:** Full PKIX path validation logic coverage.
- **Risks/study notes:** High complexity; isolate by cert boundary for root-cause analysis.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/be1215d942b540257262568d05e4e6e619e52112`
- **Purpose:** Compact EC self-signed “Acme Co” cert handshake.
- **Important symbols/config:** EC key OIDs, long validity interval anomaly.
- **Dependencies/integration role:** Cert date checks + EC signature parse.
- **Risks/study notes:** Good for time-validation edge behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bedd67fec9dec25cbaaf9ffe2ccf28a326b44b9a`
- **Purpose:** Single tiny TLS record.
- **Important symbols/config:** Bare handshake-like frame.
- **Dependencies/integration role:** Header parser fast-path.
- **Risks/study notes:** Check short-input OOB reads.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bf30723ef71f42785da9ff0c54c138581911d27a`
- **Purpose:** Synthetic all-`0` hello payload.
- **Important symbols/config:** TLS version/record set with zeroed random/body.
- **Dependencies/integration role:** Negotiation parser robustness.
- **Risks/study notes:** Detect uninitialized-field assumptions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bfb7db52eb8f31274c6c9457bd8c31b9c6cfa281`
- **Purpose:** EC cert handshake with subject corruption and odd OID text injection.
- **Important symbols/config:** `Acme` cert, malformed DN and extension OIDs.
- **Dependencies/integration role:** DN/OID parser + extension decoding.
- **Risks/study notes:** Track parser fallback paths that bypass validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bfb7ea611a871a9b9cc87c29d643799133c1b921`
- **Purpose:** Very large certificate handshake + key share + app-data; many corrupted cert fields.
- **Important symbols/config:** Long RSA cert, malformed dates/strings, subsequent handshake flight.
- **Dependencies/integration role:** End-to-end state-machine stress.
- **Risks/study notes:** Prime candidate for state confusion after partial cert parse success.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/bfc7d93e01c645ff62cbc12af4c08cd97f344902`
- **Purpose:** Multi-cert chain (B CA / C Root) with corrupted ASN.1 and mixed version records.
- **Important symbols/config:** `2.5.29.17` and CA basic constraints, interleaved chain fragments.
- **Dependencies/integration role:** CA chain building and extension enforcement.
- **Risks/study notes:** Inspect path-building loops and trust anchor selection.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c054100db11b35df754b019066cafef38c36706d`
- **Purpose:** EC cert seed followed by many tiny malformed records.
- **Important symbols/config:** `Acmd Co` typo, repeated one-byte TLS records.
- **Dependencies/integration role:** Cert parse then record dispatch resilience.
- **Risks/study notes:** Good for post-handshake parser desynchronization.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c05bd3ac6ba0585bb4b2cbebec77ee71001b7996`
- **Purpose:** RSA cert handshake with extra large opaque blob after certs.
- **Important symbols/config:** Standard “Some-State/Internet Widgits” cert + appended high-entropy tail.
- **Dependencies/integration role:** Parser boundary validation between handshake messages.
- **Risks/study notes:** Check for cross-message length trust issues.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c0886ff1156b2b5d2bf50da96d62255b53e4bd84`
- **Purpose:** EC cert with heavy zeroization in key/signature areas.
- **Important symbols/config:** Nullified EC point/signature bytes.
- **Dependencies/integration role:** Signature verifier failure paths.
- **Risks/study notes:** Useful for null/zero corner cases.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c0fb4c6057fcd6192471246c9673b3d10b2558eb`
- **Purpose:** Concatenated two handshake sessions in one file.
- **Important symbols/config:** First EC cert flow, then second fresh ClientHello-like start.
- **Dependencies/integration role:** Session reset/renegotiation handling.
- **Risks/study notes:** Watch for stale state reuse across concatenated flows.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c24470d6719206a825d1df95728db6f4c520f6dd`
- **Purpose:** Tiny one-record input.
- **Important symbols/config:** Minimal record header/body.
- **Dependencies/integration role:** Early parser termination.
- **Risks/study notes:** Good baseline for short-read safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c299d86970a23608a5dbb03a931852e97bfed81c`
- **Purpose:** Normal RSA cert handshake then large malformed extension/keyshare storm.
- **Important symbols/config:** Repetitive `}}}}` and crafted key-share blobs.
- **Dependencies/integration role:** TLS1.3 extension parser stress.
- **Risks/study notes:** High chance for length arithmetic bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c2a4a1ba9f1001c7bb3b3f46a30fd9d0342f6def`
- **Purpose:** EC cert with malformed cert-version/date fields.
- **Important symbols/config:** Broken ASN.1 tags and invalid years.
- **Dependencies/integration role:** ASN.1 strictness checks.
- **Risks/study notes:** Validate reject path does not leak parser allocations.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c2ae7801ce091a080951e480c7df1e46815bdfae`
- **Purpose:** Large cert handshake + key exchange tail; mostly structurally valid then fuzzed.
- **Important symbols/config:** RSA cert chain, key-share extension payload.
- **Dependencies/integration role:** Late-handshake transitions after cert processing.
- **Risks/study notes:** Check transcript-hash/state sync under malformed continuation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c2d43537bcc76c9f27bc6b4dc2b67edf1e3b07fb`
- **Purpose:** RSA cert handshake with long repeated tiny records.
- **Important symbols/config:** Many `16 03 03 00 01`-style fragments.
- **Dependencies/integration role:** Fragment reassembly and loop controls.
- **Risks/study notes:** Potential CPU exhaustion seed.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c34f652459228ba60bdcc5e2b40c29c0d0644b7c`
- **Purpose:** TLS1.1/1.0-era EC seed (`+ep` OID) with signed params.
- **Important symbols/config:** `03 02` version, Ed/EC-like cert material.
- **Dependencies/integration role:** Legacy protocol compatibility paths.
- **Risks/study notes:** Legacy code often less tested; prioritize.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c350f2cb3e598ff339df6a51843f5580cd1bce78`
- **Purpose:** EC cert handshake with date corruption and short finished block.
- **Important symbols/config:** Invalid validity notAfter string, small follow-up record.
- **Dependencies/integration role:** Cert-date parser + Finished handling.
- **Risks/study notes:** Check parsing of malformed generalizedTime/UTCTime.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c35260935713a8f4dbeef5c24677b845afd80c8b`
- **Purpose:** Google/GeoTrust chain variant with duplicated chain chunks and corruption.
- **Important symbols/config:** PKIX URLs/OCSP/CRL entries, modified names.
- **Dependencies/integration role:** CRL DP/OCSP extension parsing.
- **Risks/study notes:** Good for URL/string parsing robustness in cert extensions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c37a78fbf60fae00ef6e766b5e20659a6b7c9ac1`
- **Purpose:** Negotiation frame followed by huge repetition of small extension IDs.
- **Important symbols/config:** Repeated `#`/`0x05`-sized extension patterns.
- **Dependencies/integration role:** Extension list iteration logic.
- **Risks/study notes:** Detect quadratic parsing/perf issues.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c3e96c8ceecf74b78df54f76133da521ea59367d`
- **Purpose:** EC cert + key exchange with malformed signature output.
- **Important symbols/config:** Broken signature tail and short final alert.
- **Dependencies/integration role:** Auth verify and failure propagation.
- **Risks/study notes:** Inspect error-code mapping and cleanup order.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c4357de6fbc744d3cfde54516cc26e2bceb05f15`
- **Purpose:** TLS1.0-style ClientHello containing `DOWNGRD` marker.
- **Important symbols/config:** SCSV-like downgrade signal and legacy cipher list.
- **Dependencies/integration role:** Downgrade-protection logic.
- **Risks/study notes:** Important for anti-downgrade checks and false positives.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c480b455d0a03c863554670590aea402926b9cbb`
- **Purpose:** Large Google/GeoTrust chain + additional handshake records and chain duplication.
- **Important symbols/config:** Real cert metadata with altered fields and appended key exchange.
- **Dependencies/integration role:** Full cert+handshake continuity checks.
- **Risks/study notes:** High-value regression seed for PKIX parser hardening.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c4f7113417fc927fe0a9b64afc1765eadb52d2d2`
- **Purpose:** Hybrid file: RSA cert block, then EC/acme block, then long tiny-record storm.
- **Important symbols/config:** Mixed CA types and many repeated record fragments.
- **Dependencies/integration role:** Cross-algorithm state transitions.
- **Risks/study notes:** Great candidate for parser state bleed-over bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c52cc5a45d2b1ae3a42d5631565a8db6628aa3aa`
- **Purpose:** Minimal SSLv3/TLS record stub.
- **Important symbols/config:** `16 03 16` atypical version bytes.
- **Dependencies/integration role:** Version gate and reject logic.
- **Risks/study notes:** Check unsupported-version handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c535db5e2fe45c7318e37245ee9303937cc6108d`
- **Purpose:** Downgrade-marker hello mixed with abrupt injected cert bytes.
- **Important symbols/config:** `DOWNGRM` string and partial cert header.
- **Dependencies/integration role:** Negotiation parser under stream corruption.
- **Risks/study notes:** Good for parser resync failures.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c59125ce1615dd1c9c59d3ff86c8d9260494e9b0`
- **Purpose:** Very large cert+keyshare sequence with duplicated long tails.
- **Important symbols/config:** Repeated cert segments and app-data/finished fragments.
- **Dependencies/integration role:** Transcript accumulation and handshake continuation.
- **Risks/study notes:** Monitor for oversized transcript or integer overflows.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c6db9f7d30b431925ba4b7c0474632be1634446b`
- **Purpose:** EC cert seed with partially zeroed EC point.
- **Important symbols/config:** Corrupted issuer/subject strings and key material zeros.
- **Dependencies/integration role:** EC public key parsing.
- **Risks/study notes:** Check point-validation failure path.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c80fe19e143b47b4222397badf0950ebf1412b9b`
- **Purpose:** Alert flood with invalid protocol version byte `0x7C`.
- **Important symbols/config:** Repeated `15 03 7c`.
- **Dependencies/integration role:** Version rejection + alert loop handling.
- **Risks/study notes:** CPU/time amplification possibility.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c812e5f6367a67596d445531162ded9b3dc939fe`
- **Purpose:** Extremely long series of tiny TLS records (mostly 1-byte payloads).
- **Important symbols/config:** Repeating `16 03 03 00 01 xx`.
- **Dependencies/integration role:** Fragment/state machine stability.
- **Risks/study notes:** Performance hotspot seed; check loop bounds.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c81b1d5060a5302674ba77fcfc4de22299fbd667`
- **Purpose:** RSA cert handshake with heavy corruption and partial duplicated sections.
- **Important symbols/config:** Zero-filled extension blocks and repeated starts.
- **Dependencies/integration role:** Cert parser resilience under truncated/merged streams.
- **Risks/study notes:** Useful for “recover then continue” unsafe behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c83dbb1ae34d9a818fb2f12e5c980fdc99a47214`
- **Purpose:** EC cert + very long tiny-record repetition (similar stress corpus member).
- **Important symbols/config:** Many one-byte record emissions following cert.
- **Dependencies/integration role:** Post-cert parser and message dispatch loops.
- **Risks/study notes:** Check for unchecked recursion/iteration.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c8664ec4a19b06e1d468cb8ba5d87447f1e4aa89`
- **Purpose:** EC cert with malformed trailing signed-key-exchange style record.
- **Important symbols/config:** `0x73` length tail and ECDSA signature-like bytes.
- **Dependencies/integration role:** Handshake auth parser.
- **Risks/study notes:** Candidate for signature length parsing bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c873a4aa616cb352760334ff36d04f03b4c9f170`
- **Purpose:** Massive corrupted cert payload with duplicated chunks and random state jumps.
- **Important symbols/config:** Extensive zero/rubbish insertion into cert body and extensions.
- **Dependencies/integration role:** Hard-fail robustness across deep cert parsing.
- **Risks/study notes:** High entropy; keep as “chaos seed” for sanitizer runs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c8d4b93cc3cc8d0ea7a60159c94a24112cc05bbc`
- **Purpose:** Similar to c873/cc538 class: large cert with malformed DN/OID and appended records.
- **Important symbols/config:** Corrupted issuer fields, multiple handshake restarts.
- **Dependencies/integration role:** Cert DN parser + state reset behavior.
- **Risks/study notes:** Great for parser confusion and cross-record contamination.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/c971523674bc7b305a33f234e39a50ab025f3756`
- **Purpose:** RSA cert with oversized extension block and long padded tail.
- **Important symbols/config:** Large `A` record and long zero padding.
- **Dependencies/integration role:** Extension length processing and bounds checks.
- **Risks/study notes:** Potential integer/size_t overflow surface.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ca4f941b1417af039e1b0e93b99a4583172c30f1`
- **Purpose:** RSA cert flow with inserted `2.5.29.19` markers and tiny-record storm.
- **Important symbols/config:** BasicConstraints OID text injection.
- **Dependencies/integration role:** Extension parser strictness.
- **Risks/study notes:** Test OID decoding from corrupted DER/text mixtures.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cb283f6ee32e55e1cee4c66c2d96db0daecc63bc`
- **Purpose:** RSA cert with repetitive byte pattern corruption (`0x1d`) and duplicated subchains.
- **Important symbols/config:** Distorted ASN.1 fields across cert body.
- **Dependencies/integration role:** DER parser error recovery.
- **Risks/study notes:** Likely to expose inconsistent “accept malformed DER” behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cb5b7139867e5659093545c5b76f29d66d0b6873`
- **Purpose:** RSA cert + truncated closure records.
- **Important symbols/config:** Valid-looking cert then short fatal/close sequence.
- **Dependencies/integration role:** End-of-handshake and closure path.
- **Risks/study notes:** Inspect close-notify/alert handling after parse anomalies.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cb6bc88a0d7af7fd4b25473d31c556fb290d1e2e`
- **Purpose:** TLS1.1 legacy EC seed (`+ep`) with minor extension corruption.
- **Important symbols/config:** `03 02` records; toggled cert extension bits.
- **Dependencies/integration role:** Legacy EC handshake compatibility.
- **Risks/study notes:** Older protocol code paths often under-fuzzed.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cb7d5b65e69199050869a8fdd13bdc1c3f98f263`
- **Purpose:** RSA cert with altered signature and weird follow-up record sizes.
- **Important symbols/config:** `0x40 0x03`-style odd trailer.
- **Dependencies/integration role:** Signature verify + record parser interaction.
- **Risks/study notes:** Check if invalid signatures still advance handshake state.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cba89b499e48b65defe4874458f7f474d600402f`
- **Purpose:** EC cert with malformed DN and OID chain.
- **Important symbols/config:** corrupted `Acme` string and custom OID fragments.
- **Dependencies/integration role:** DN parser and extension enumeration.
- **Risks/study notes:** Good for malformed UTF/ASN.1 string handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cc53835f42fc2b81f03c70d450b7c524a85fd761`
- **Purpose:** Giant cert payload with long repeated `S` runs and huge app-data block.
- **Important symbols/config:** synthetic repeated bytes in cert/signature zones.
- **Dependencies/integration role:** Memory handling under large repetitive fields.
- **Risks/study notes:** Detect compression-like pathological loops / memcopy overuse.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cc6ca7f5eeb4553359e5c16a56252ecbd5de9c5a`
- **Purpose:** ECC cert with algorithm/OID substitutions and extensive zero fields.
- **Important symbols/config:** nonstandard OIDs (`1.2.643...`) mixed with zeros.
- **Dependencies/integration role:** Algorithm dispatch and unsupported-OID handling.
- **Risks/study notes:** Verify unsupported algorithms fail safely.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ccd8edc368b7bfee977140dd614b1c033ae53575`
- **Purpose:** Compact malformed handshake with many empty-length subfields.
- **Important symbols/config:** repeated zero-length vectors and tiny extensions.
- **Dependencies/integration role:** Vector-length parser.
- **Risks/study notes:** Ideal for zero-length edge-case checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cd22327d412e7dd50ad181de6dad3a2303474861`
- **Purpose:** RSA cert seed with long one-byte record train and stream truncation.
- **Important symbols/config:** repeated `16/15` tiny records; abrupt EOF.
- **Dependencies/integration role:** Fragment continuation/error unwind.
- **Risks/study notes:** Test EOF handling mid-handshake.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ce05dcf053d12f5170a85f0f0a9f7cb8b3cecfc1`
- **Purpose:** RSA cert with malformed signature trailer and short alert.
- **Important symbols/config:** altered signature bytes near end.
- **Dependencies/integration role:** signature verify failure path.
- **Risks/study notes:** Look for use-after-failure in auth context.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ce536efa5b5b9a61f8d6dc19d4bee42f7ae836ec`
- **Purpose:** Minimal hello + repeated tiny alert records (variant of bb39f0/ed5a forms).
- **Important symbols/config:** many `15 03 03 00 02` repeats.
- **Dependencies/integration role:** repeated alert handling loop.
- **Risks/study notes:** good for throttling/loop termination checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ce6baa4ec7c053ab5d62a160525f6cb618bbc927`
- **Purpose:** Massive cert corruption + tiny-record flood.
- **Important symbols/config:** invalid dates, altered DN, repeated one-byte records.
- **Dependencies/integration role:** cert parser then tiny record processing.
- **Risks/study notes:** high chance of state machine divergence.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cefe9c96838a2e188f41d090df0cdd925e3ccd7b`
- **Purpose:** EC cert with nullized key/signature and short extension trailer.
- **Important symbols/config:** many zeros + minimal key exchange.
- **Dependencies/integration role:** malformed cert acceptance/rejection path.
- **Risks/study notes:** verify parser never treats zero point as valid key.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/cffe1518134b80e4b5fd1be18a38d1ed9538ff4b`
- **Purpose:** Tiny sequence of alert records with mixed/invalid version bytes.
- **Important symbols/config:** `15 03 0f`, `15 03 30` patterns.
- **Dependencies/integration role:** version parser and alert decode.
- **Risks/study notes:** check for undefined-version array indexing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d02bb27d13636ab2d2fd805d1c953db57eddd790`
- **Purpose:** Long tiny-record storm with one legacy-version record inserted.
- **Important symbols/config:** mostly TLS1.2 one-byte records, one `03 02`.
- **Dependencies/integration role:** mixed-version state handling.
- **Risks/study notes:** can reveal version-state persistence bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d06a6be2544ac7aaad79239fe6147ca00fa2c6b3`
- **Purpose:** RSA cert with duplicated OID blocks and tiny-record append.
- **Important symbols/config:** repeated `2.5.29.19` fragments + extra records.
- **Dependencies/integration role:** extension parser + record dispatch.
- **Risks/study notes:** good for duplicate-extension semantics bugs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d1aea8caf1de5d45af798ea45f074a0793922e88`
- **Purpose:** Huge RSA cert flow with long repeated extension pattern tail.
- **Important symbols/config:** repeated `= 04 01...` extension-like runs, duplicated cert chunks.
- **Dependencies/integration role:** parser resilience to extreme repetition.
- **Risks/study notes:** watch for exponential behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d1fbfcfb01a621fa7ea6b831d50f3be71a2f2bcc`
- **Purpose:** Heavy cert corruption variant with long noisy trailer.
- **Important symbols/config:** malformed issuer/subject and random appended binary.
- **Dependencies/integration role:** cert parser + record boundary checks.
- **Risks/study notes:** keep for sanitizer/ASAN runs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d2682c82e349cf3feb39fb09db6bd00461e8f2c5`
- **Purpose:** EC cert followed by embedded second hello and mixed-version transition.
- **Important symbols/config:** splice from cert to new ClientHello mid-stream.
- **Dependencies/integration role:** reset logic between sessions.
- **Risks/study notes:** state carry-over vulnerability candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d2f1bc1577de5f19a1057ae9c8ba7c0c6bc43913`
- **Purpose:** EC cert with null key fields, short extension record.
- **Important symbols/config:** zeros in key material + small tail record.
- **Dependencies/integration role:** invalid-key rejection.
- **Risks/study notes:** verify no null-deref in signature verification.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d30bbfafd1b950e772df00aa29eb86f51921a7f2`
- **Purpose:** Negotiation header with massive repeated vector of tiny extension-like entries.
- **Important symbols/config:** repeated `#`/`0x16` length pattern.
- **Dependencies/integration role:** extension iteration and memory growth handling.
- **Risks/study notes:** potential parser quadratic blowup.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d399dabdf9555d8434d4ae24d30d5cb5743af954`
- **Purpose:** Long one-byte record stream (another stress pattern).
- **Important symbols/config:** repeated small TLS records.
- **Dependencies/integration role:** dispatch loop and per-record state transitions.
- **Risks/study notes:** perf + endless-loop regression target.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d3a6e8adfa7e02c06648e213e799f8d6745ded27`
- **Purpose:** RSA cert with malformed field names/timestamps and abrupt close.
- **Important symbols/config:** corrupted ASN.1 labels and short close-notify.
- **Dependencies/integration role:** cert parse fail + closure handling.
- **Risks/study notes:** check cleanup on partially initialized cert objects.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d4e07516e7dc00352b5a3f403795dd967e4bbcb2`
- **Purpose:** Giant mostly-zero cert body plus valid-ish tail.
- **Important symbols/config:** huge zero runs inside key/signature regions.
- **Dependencies/integration role:** DER parser handling of large zero data.
- **Risks/study notes:** memory/time amplification risk.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d57314744eb986118f0dc0ed0bfa2db01fa0fb0d`
- **Purpose:** Extreme corruption seed with duplicated cert/body blocks and cross-stream echoes.
- **Important symbols/config:** repeated grafted cert and handshake fragments.
- **Dependencies/integration role:** robustness against concatenated malformed flights.
- **Risks/study notes:** good for detecting parser reentry/state corruption.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d7076e6e1213e627a99e12754deafb37a461f225`
- **Purpose:** EC cert + very long tiny-record sequence.
- **Important symbols/config:** repeated `00 01` record payload patterns.
- **Dependencies/integration role:** post-cert record loop behavior.
- **Risks/study notes:** check CPU watchdog/timeouts in fuzz harness.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d7632626771eaa2428ca9626b6abf76d260038fb`
- **Purpose:** Minimal malformed SSLv3/TLS header.
- **Important symbols/config:** tiny `16 03 00` record.
- **Dependencies/integration role:** version/header validation.
- **Risks/study notes:** short-input OOB guard check.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d7acab9c2cac2b77aeff0535a41e69df1d1fe285`
- **Purpose:** RSA cert with duplicated time fields and skewed subject bytes.
- **Important symbols/config:** repeated validity fragments, odd cert offsets.
- **Dependencies/integration role:** cert time parsing + signature path.
- **Risks/study notes:** verify parser doesn’t accept partially duplicated DER.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d7b49428ad8ba32ff3ed0de60bb2454517ad4318`
- **Purpose:** EC cert with large custom extension-like block.
- **Important symbols/config:** long handshake extension payload after cert.
- **Dependencies/integration role:** extension decoding after auth.
- **Risks/study notes:** integer bounds around extension lengths.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d8723186f5d81e084a60e15b2a8d88dcef31c64b`
- **Purpose:** Downgrade-marker ClientHello variant.
- **Important symbols/config:** `DOWNGRD`, legacy ciphers, random tail.
- **Dependencies/integration role:** downgrade detection and legacy parser.
- **Risks/study notes:** verify downgrade signal handling is strict.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d8a31e43ee5976196150e891657c7296a07fa6fb`
- **Purpose:** Corrupted giant cert + repetitive padding (`q` runs) + extra records.
- **Important symbols/config:** repeated bytes in subject/extension fields.
- **Dependencies/integration role:** parser resilience to pathological repeated chars.
- **Risks/study notes:** string-handling edge cases (length vs terminator).

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d8aba5665aeb04e365d2c79a1fd7d4016a36621b`
- **Purpose:** Synthetic zero-filled TLS+cert structures duplicated in one file.
- **Important symbols/config:** all-zero DNs/keys, copied chain blocks.
- **Dependencies/integration role:** baseline parser behavior for degenerate DER.
- **Risks/study notes:** catches assumptions that fields are non-empty/non-zero.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d8e375f8f05582a209d5ed8c7620b0912554004b`
- **Purpose:** Tiny synthetic hello with zero/corrupt extension fields.
- **Important symbols/config:** short record, malformed extension list.
- **Dependencies/integration role:** early handshake parser.
- **Risks/study notes:** minimal reproducer potential.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d8f9b6d1f49a03e116bcc1b0e13b4e3992d42e56`
- **Purpose:** Very large mixed seed: valid cert flows + huge repetitive fuzz tails + synthetic zero certs.
- **Important symbols/config:** repeated cert chain copies, large `0x02` runs, concatenated sessions.
- **Dependencies/integration role:** broad coverage seed for whole client parser stack.
- **Risks/study notes:** triage by splitting at each `16 03` record start.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d90b741bc221f93a4603d08be192a3c60c3d78cc`
- **Purpose:** EC cert with abrupt mid-cert splice into second session.
- **Important symbols/config:** cert block interrupted by new ClientHello.
- **Dependencies/integration role:** stream resync and parser rollback.
- **Risks/study notes:** likely to expose stale pointers/state.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d950702aa3d1be3fc62626d9b915cba016a70b66`
- **Purpose:** Tiny zero-filled ClientHello scaffold.
- **Important symbols/config:** TLS record + minimal cipher/ext vector.
- **Dependencies/integration role:** handshake header parser.
- **Risks/study notes:** check strict length validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d99eee84fabc42f71c6ea1e58848820bd5f64f36`
- **Purpose:** EC cert then injected second ClientHello and malformed alerts.
- **Important symbols/config:** dual-session splice.
- **Dependencies/integration role:** reset path under malformed continuation.
- **Risks/study notes:** same risk class as c0fb4/d90b.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/d9df741800c68b22af65e408e8dc9f0f7b78060f`
- **Purpose:** Huge cert flow with altered subject and large trailing app-data records.
- **Important symbols/config:** malformed subject strings (`+` inserted), long binary tail.
- **Dependencies/integration role:** cert parse + app-data transition.
- **Risks/study notes:** state integrity after cert warnings/errors.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/da3dc8bb7818e8a712d04903821a952473a1cc29`
- **Purpose:** TLS1.0-style RSA cert seed with many textual/OID corruptions.
- **Important symbols/config:** version `03 01`, malformed DN, odd extension fields.
- **Dependencies/integration role:** older protocol cert-path behavior.
- **Risks/study notes:** legacy code-path correctness.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/daba7fc16644a480dbe66672fd2941d79fe302fb`
- **Purpose:** EC cert with unrealistic validity years and trailing OID noise.
- **Important symbols/config:** year fields (`6112..7212..`) anomalies.
- **Dependencies/integration role:** cert-time and extension parser.
- **Risks/study notes:** ensure invalid dates rejected deterministically.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/db6ce9254fdca7f8155c1ec538f787cc3bc06a8b`
- **Purpose:** RSA cert with slightly changed notAfter and closure record.
- **Important symbols/config:** timestamp mutation + final short records.
- **Dependencies/integration role:** cert validity and shutdown path.
- **Risks/study notes:** boundary-time and close behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dba603fe7efdc64601d375233fc561d9c623b679`
- **Purpose:** RSA cert + tiny-record storm suffix.
- **Important symbols/config:** extra one-byte records appended after cert.
- **Dependencies/integration role:** parser continuation after cert termination.
- **Risks/study notes:** check for unexpected record processing after fatal parse errors.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dbc860c695c385229f2d7b885feef4ba037319d3`
- **Purpose:** EC cert + long repeated one-byte records with occasional anomalies.
- **Important symbols/config:** many repeated short records and duplicated blocks.
- **Dependencies/integration role:** record loop and state advancement.
- **Risks/study notes:** potential for timeout/DoS-style loops.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dbcb3f2a3771004cb8ec87392c2949c3f2523b8b`
- **Purpose:** Tiny zero hello frame.
- **Important symbols/config:** very short record with mostly zero payload.
- **Dependencies/integration role:** minimum parser sanity.
- **Risks/study notes:** useful minimization anchor.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dc436b847acdef2311740cc8098690c6dac79b72`
- **Purpose:** Very long one-byte record stream (same stress family).
- **Important symbols/config:** repetitive `16 03 03 00 01`.
- **Dependencies/integration role:** record dispatch tight-loop coverage.
- **Risks/study notes:** monitor for excessive CPU.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dc6166cb9bb95d8267be0fe508b17249c0d806e1`
- **Purpose:** EC cert with corrupted mid-fields and date.
- **Important symbols/config:** malformed validity and extension OIDs.
- **Dependencies/integration role:** ASN.1 robustness.
- **Risks/study notes:** parser must reject without inconsistent error state.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dc833f32957ed4b12673626730bfb84acd49c302`
- **Purpose:** Google/GeoTrust chain variant with many textual URL/name corruptions and duplication.
- **Important symbols/config:** modified CRL/OCSP URLs, issuer typos.
- **Dependencies/integration role:** extension string parser and chain building.
- **Risks/study notes:** URL parser hardening; avoid permissive fallback.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/dfe4cc06c05e43dbedb195bd5b3e5d2cc889ab1e`
- **Purpose:** Truncated record header only.
- **Important symbols/config:** incomplete handshake record.
- **Dependencies/integration role:** EOF/incomplete-frame handling.
- **Risks/study notes:** key for short-buffer safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e014ed7436a4ca6239290ec4fda4f477ebac948c`
- **Purpose:** One-byte record repetition with varying small payload tags.
- **Important symbols/config:** alternating `Q/l/P/...` payload bytes.
- **Dependencies/integration role:** message-type dispatch.
- **Risks/study notes:** explore unsupported-handshake-type handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e13386561332d930dfe8d7a230a259b2dcbba8cb`
- **Purpose:** RSA cert with later injected EC cert fragment and many alert records.
- **Important symbols/config:** mixed-algorithm data in single stream.
- **Dependencies/integration role:** parser reaction to algorithm context switches.
- **Risks/study notes:** state confusion between RSA/EC paths.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e1faf14d9efc41cdbd60ecf2237dbc5bdead6201`
- **Purpose:** RSA cert handshake with slight subject-case mutations and small trailer.
- **Important symbols/config:** `WidgiTs` casing corruption, short alert continuation.
- **Dependencies/integration role:** cert parser + post-cert failure path.
- **Risks/study notes:** string normalization assumptions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e1fc2e3105fc3a2a7be7d48d8edce0632572a88b`
- **Purpose:** Duplicated Google chain beginnings with mismatch in field lengths.
- **Important symbols/config:** two partial `ServerHello+cert` starts in same file.
- **Dependencies/integration role:** parser resync after partial parse.
- **Risks/study notes:** good for partial-record rollback validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e285794bc26a6791530a35dbb0973df7db5c63cd`
- **Purpose:** Very large Google/GeoTrust/Equifax chain corpus with many internal corruptions.
- **Important symbols/config:** full PKIX chain elements, modified URLs/OIDs, duplicate chain chunks.
- **Dependencies/integration role:** exhaustive cert chain/extension parser coverage.
- **Risks/study notes:** prime seed for PKIX parser fuzz campaigns.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e2d355965623baa530ed5c0c1d16f144707674a1`
- **Purpose:** RSA cert with OID corruption and duplicated padding islands.
- **Important symbols/config:** malformed `1.2.840...` strings and repeated filler bytes.
- **Dependencies/integration role:** OID decoder robustness.
- **Risks/study notes:** can trigger parser ambiguity in OID/text conversion helpers.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e32959be0f90847f60f033888bc252f54e9a15b3`
- **Purpose:** Minimal SSL/TLS short frame.
- **Important symbols/config:** tiny `16 03 01 00 08` style message.
- **Dependencies/integration role:** boundary parser.
- **Risks/study notes:** low-complexity crash reproducer candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e3a85f4aabeb242724c0e4a092ff90b34054bd6f`
- **Purpose:** Multi-session concatenation with cert duplication and corrupted separators.
- **Important symbols/config:** repeated `Some-State` cert chunks and overlapping record starts.
- **Dependencies/integration role:** stream boundary and reset logic.
- **Risks/study notes:** split and triage per session start for reproducibility.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e3b0e606dbcdc1d0ab00041dfd0c58921d3438f5`
- **Purpose:** Tiny malformed protocol-version frame.
- **Important symbols/config:** `16 03 16` plus short tail.
- **Dependencies/integration role:** version rejection logic.
- **Risks/study notes:** unsupported-version path coverage.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e401cf5a66ba83036ee3e75bf02d07ebf36ddac3`
- **Purpose:** Giant cert + app-data with embedded secondary malformed session.
- **Important symbols/config:** `teletexString` text insertion and repeated alert bursts.
- **Dependencies/integration role:** cert parser + string type handling.
- **Risks/study notes:** string-type parser (teletex/UTF8) is a key risk spot.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e449213c4c069ff64b0b9be8efa55d4a61e39004`
- **Purpose:** Corrupted large cert seed with mixed textual/binary anomalies.
- **Important symbols/config:** mutated issuer fields, random noisy tail.
- **Dependencies/integration role:** resilience under heavily malformed cert chain.
- **Risks/study notes:** good “chaos” input for UBSan/ASan.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e49af97794315cdd5168125aa61040e3872f9bf6`
- **Purpose:** Short hello with many empty vectors and odd sizing.
- **Important symbols/config:** repeated zero-length lists and partial trailer.
- **Dependencies/integration role:** vector parser.
- **Risks/study notes:** malformed vector lengths can reveal OOB reads.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e4ae40332bf05478150f5f5054afe8e3ba1ba326`
- **Purpose:** EC cert with extension corruption and null/zero fields.
- **Important symbols/config:** altered OID bytes near key algorithm.
- **Dependencies/integration role:** cert extension decode.
- **Risks/study notes:** check extension parser strict DER enforcement.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e507710943a0f6dc7af25f7e5eae923caee85a47`
- **Purpose:** EC cert with invalid date and malformed extension tags.
- **Important symbols/config:** broken notAfter + altered `U` extension tags.
- **Dependencies/integration role:** date and extension validation.
- **Risks/study notes:** ensure invalid dates fail before deeper processing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e5cfbd847998d3e6302421f85129476e4caf925b`
- **Purpose:** Very large cert seed with inserted text marker (`handle_segv`) and huge padding.
- **Important symbols/config:** massive null/rubbish runs and duplicate blocks.
- **Dependencies/integration role:** robustness to oversized malformed inputs.
- **Risks/study notes:** useful for stress + memory-pressure fuzzing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e6534b8e95cb69f50e1259250317e08fe2da169c`
- **Purpose:** RSA cert with injected textual OID run (`1.2.0.0...`) and trailing alerts.
- **Important symbols/config:** malformed OID text inside signature area.
- **Dependencies/integration role:** parser sanity against mixed binary/text contamination.
- **Risks/study notes:** potential parser confusion between DER and text representations.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e7d7e4ead9f92909847346e76a9160d64454473e`
- **Purpose:** RSA cert + added application/heartbeat-like payload and padded tail.
- **Important symbols/config:** post-cert `0x14`/small records and spaces.
- **Dependencies/integration role:** transition to post-handshake/app-data states.
- **Risks/study notes:** check record-type gating after handshake failure.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e7f1ff02c1f05744f41b4537c52eb028747cf72a`
- **Purpose:** Very short malformed handshake fragment.
- **Important symbols/config:** truncated record with partial random.
- **Dependencies/integration role:** short-input parser.
- **Risks/study notes:** minimal reproducer candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e803ae43c41cfe90752099903ba30ad0bf562ded`
- **Purpose:** RSA cert with header corruption and altered key bits.
- **Important symbols/config:** malformed subject OID and random high-bit flips.
- **Dependencies/integration role:** ASN.1 decode error paths.
- **Risks/study notes:** watch for signed/unsigned length mishandling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e816b9ddc8e07278fd889c78528e993d575f38de`
- **Purpose:** RSA cert with small field corruption and tiny trailing frame.
- **Important symbols/config:** subtle signature-area changes.
- **Dependencies/integration role:** cert verify reject logic.
- **Risks/study notes:** useful for near-valid cert rejection tests.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e8a4dbfe9f51fe9046a934934886329e409431bd`
- **Purpose:** Short renegotiation-like pair of tiny handshakes.
- **Important symbols/config:** two compact client hello frames.
- **Dependencies/integration role:** sequential hello parse/reset logic.
- **Risks/study notes:** check duplicate-hello handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e9088c772db66aaa08a496a52c8e759332df25dd`
- **Purpose:** Large cert with appended random zeros and repeated alert stream.
- **Important symbols/config:** big padding islands and trailing tiny records.
- **Dependencies/integration role:** long-input robustness.
- **Risks/study notes:** monitor memory growth and parser timeout.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e967bf1cc8c3ebd0adf9837e8b72359a48c611c2`
- **Purpose:** RSA cert + long one-byte record flood.
- **Important symbols/config:** repeated tiny records after full cert.
- **Dependencies/integration role:** post-cert loop handling.
- **Risks/study notes:** another strong perf-fuzz candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e9a16859b6fce584131f4c50f77e99f6186798a7`
- **Purpose:** Synthetic all-zero hello with malformed extension tuple.
- **Important symbols/config:** `03 00` records + zero ext blocks.
- **Dependencies/integration role:** legacy version parser.
- **Risks/study notes:** version + ext bounds sanity.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e9b333213381e6d2ffca27cba3a7640fbc69cbda`
- **Purpose:** RSA cert with altered country/state fields and encrypted-app tail.
- **Important symbols/config:** modified DN labels and binary tail records.
- **Dependencies/integration role:** DN parser + encrypted record parser.
- **Risks/study notes:** inspect mixed plaintext/encrypted-state transitions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e9c545e6d6e59e27601f62f65ada929cd7abcfbe`
- **Purpose:** tiny invalid-version fragment.
- **Important symbols/config:** very short malformed record.
- **Dependencies/integration role:** input precheck.
- **Risks/study notes:** short parse safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/e9d601bec0c8cfe9d5ca32bad26440bff1cb18e8`
- **Purpose:** short random handshake with minimal extensions.
- **Important symbols/config:** unusual random bytes and short vectors.
- **Dependencies/integration role:** early handshake parser.
- **Risks/study notes:** edge conditions for random/length field assumptions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ea217a9eb97eaa5d3ca850f0185841b0ad0bce20`
- **Purpose:** short hello with odd vector layouts and empty lists.
- **Important symbols/config:** sparse extension map.
- **Dependencies/integration role:** extension scanning logic.
- **Risks/study notes:** zero-length vector corner cases.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/eac3471325184b407218efb4fbf9ed18502b90ad`
- **Purpose:** TLS1.1 RSA cert handshake (older version) mostly valid structure.
- **Important symbols/config:** `03 02` records and full cert.
- **Dependencies/integration role:** legacy protocol/cert parser.
- **Risks/study notes:** ensure same strictness as TLS1.2 path.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/eadbb193c74bbff61b61d6de5fa418c18409f8ac`
- **Purpose:** EC cert flow with additional tiny-record storm and malformed trailer.
- **Important symbols/config:** spliced second hello-ish sequence and short records.
- **Dependencies/integration role:** state reset after cert parse.
- **Risks/study notes:** monitor unexpected continuation after fatal errors.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/eb1441ab87aee7ec53cadfc6ad30194c1064852f`
- **Purpose:** RSA cert + tiny records with partial null islands.
- **Important symbols/config:** duplicated close/fatal patterns.
- **Dependencies/integration role:** alert/close processing.
- **Risks/study notes:** check idempotent shutdown behavior.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ec4184ecaf94491dd7d3b0cdc97856eacb848979`
- **Purpose:** minimal short record.
- **Important symbols/config:** tiny SSL/TLS header only.
- **Dependencies/integration role:** pre-parser guard.
- **Risks/study notes:** fast OOB sanity test.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ec9cc5dbbae2ee9eab613aa88831f7fa412d7563`
- **Purpose:** RSA cert with appended one-byte-record flood and spaces.
- **Important symbols/config:** long repetitive tiny records after cert.
- **Dependencies/integration role:** tiny-record loop robustness.
- **Risks/study notes:** CPU-loop and parser progress checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ecabbc59408c4afe426de33062782a9a18431372`
- **Purpose:** short nonstandard version/hello blob.
- **Important symbols/config:** atypical `16 03 20` with compact body.
- **Dependencies/integration role:** version negotiation parser.
- **Risks/study notes:** unsupported-version handling strictness.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ed5a436d424673093824a351ad7859a72d01a06c`
- **Purpose:** very short malformed handshake/alert mix.
- **Important symbols/config:** inconsistent lengths vs body.
- **Dependencies/integration role:** length precheck.
- **Risks/study notes:** potential length-underflow guard.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ed604be006301db06efe0eadf6ca86e0e7bc13d0`
- **Purpose:** truncated cert start after hello.
- **Important symbols/config:** abrupt jump into ASN.1 then EOF.
- **Dependencies/integration role:** partial-cert parser handling.
- **Risks/study notes:** ensure clean abort on incomplete cert.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ee8b7e441ef1fc2a1e9316a939d88ba8040a792e`
- **Purpose:** Extremely long multi-copy handshake/cert stream with repeated duplicated blocks.
- **Important symbols/config:** repeated full cert flows and repeated trailers.
- **Dependencies/integration role:** stress for parser reentrancy and memory lifecycle.
- **Risks/study notes:** high for double-free/use-after-free if state reused.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/eec5b9c746726dda8a72ddbb044aeda5aa7b9a87`
- **Purpose:** Google/GeoTrust chain variant with many URL/name corruptions and duplicated cert trees.
- **Important symbols/config:** altered hostname/URL chars, duplicated chain pieces.
- **Dependencies/integration role:** PKIX extension parsing and path building.
- **Risks/study notes:** extension text parsing robustness.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/eef8185fb225c54cddae33075991be002f65ea4c`
- **Purpose:** TLS1.1 RSA cert with massive `O` padding in signature area.
- **Important symbols/config:** long repeated `O` run.
- **Dependencies/integration role:** signature parser with oversized repetitive payload.
- **Risks/study notes:** stress for linear-time expectations.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ef168a7399bd68f0bc15b73a25ce28bef24f3cb1`
- **Purpose:** Giant cert+app-data corpus with duplicated chunks and alert bursts.
- **Important symbols/config:** large appended binary blocks and repeated tiny alerts.
- **Dependencies/integration role:** handshake->app transition and parser recovery.
- **Risks/study notes:** investigate transitions after partial cert corruption.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ef2ef63b63794989a2d6cc50ed73ee2f4c28a785`
- **Purpose:** synthetic zero-filled short hello.
- **Important symbols/config:** minimal fields, odd colon in random bytes.
- **Dependencies/integration role:** parser sanity.
- **Risks/study notes:** useful for minimization.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ef713ae84eb35841da5add070668957ca1eab184`
- **Purpose:** tiny malformed record.
- **Important symbols/config:** minimal bytes only.
- **Dependencies/integration role:** early reject.
- **Risks/study notes:** short-frame guard.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f07fda688824cb0332fcf8d2d8c96de45dc8c3a0`
- **Purpose:** one tiny handshake frame.
- **Important symbols/config:** `16 03 03 00 06`.
- **Dependencies/integration role:** basic record parser.
- **Risks/study notes:** truncation safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f0a88154fc975593cbb6ff45c24d016545da8420`
- **Purpose:** tiny malformed version frame.
- **Important symbols/config:** `16 03 16`.
- **Dependencies/integration role:** unsupported-version check.
- **Risks/study notes:** fast-path reject consistency.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f0b651a301ce0e0f1459d11cb6ca14c22411a538`
- **Purpose:** single short alert.
- **Important symbols/config:** `15 03 30 00 02 01 00`.
- **Dependencies/integration role:** alert decode path.
- **Risks/study notes:** invalid-version alert handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f0fb5c801c1f50173b6856be965d11d2c28a281e`
- **Purpose:** RSA cert with huge repeated character run inside cert body.
- **Important symbols/config:** long repeated high-byte sequence.
- **Dependencies/integration role:** DER parser resilience to huge strings.
- **Risks/study notes:** possible memory blow-up on string copy.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f129aa24b846a28e239d745ee64292989f4e9a1a`
- **Purpose:** EC cert with malformed point and extension area.
- **Important symbols/config:** altered EC point bytes and weird tail record.
- **Dependencies/integration role:** EC point decode and extension parsing.
- **Risks/study notes:** check curve-point validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f13e163f4eb5710d4e4e18640cd7d0c3a3903ffd`
- **Purpose:** extension/record table repetition with random inserted metadata-like bytes.
- **Important symbols/config:** repeated size fields and mixed tiny vectors.
- **Dependencies/integration role:** extension-length scanner.
- **Risks/study notes:** potential parser desync when encountering repeated length tables.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f18ee9a8082b8eb6b7b5f7e2cdb48d3c13bfe0e9`
- **Purpose:** TLS1.2 EC cert using `+ep` with brief alert tail.
- **Important symbols/config:** curve/ephemeral-key OID and short close.
- **Dependencies/integration role:** EC cert and auth path.
- **Risks/study notes:** useful baseline EC path seed.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f1b57b7d0b380eadc605607bcf14789ea168891b`
- **Purpose:** Google/GeoTrust chain variant with subtle date/name changes.
- **Important symbols/config:** modified issue date and issuer typo.
- **Dependencies/integration role:** cert date/name validation strictness.
- **Risks/study notes:** catches lax certificate field validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f21ff7736827c58ae765164a01b9ec25c66a2d47`
- **Purpose:** RSA cert handshake with injected encrypted fragment near end.
- **Important symbols/config:** app-data-like blob after cert.
- **Dependencies/integration role:** transition to encrypted content.
- **Risks/study notes:** verify encrypted parser is not entered before key schedule complete.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f23d2b3b6f439472eef97cfffed962abfda34472`
- **Purpose:** tiny zeroed handshake with partial tail.
- **Important symbols/config:** short `03 00` record and minimal payload.
- **Dependencies/integration role:** minimal parser path.
- **Risks/study notes:** truncation guard.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f279591cee3d393edab74b64f5bff2783f7896e1`
- **Purpose:** RSA cert + sizable encrypted/app-data sequence and multiple following records.
- **Important symbols/config:** long post-cert binary blocks.
- **Dependencies/integration role:** post-handshake content parsing.
- **Risks/study notes:** state-check before parsing app data is critical.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f2805d9f6b06a3bc42b2595a8954ded463e99e97`
- **Purpose:** short malformed handshake/alert hybrid.
- **Important symbols/config:** tiny frame with inconsistent lengths.
- **Dependencies/integration role:** length consistency checks.
- **Risks/study notes:** quick crash minimizer candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f2ef8145cfb5b8f740a05ed4329e2037961175e9`
- **Purpose:** RSA cert with severe field/tag corruption and malformed closure.
- **Important symbols/config:** broken tag bytes around subject/time.
- **Dependencies/integration role:** DER strictness + closure handling.
- **Risks/study notes:** check parser doesn’t continue after structural DER errors.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f317875735a4aa639e6ed8801378c0a3ec6e8436`
- **Purpose:** extension table repetition with corrupted text fragments.
- **Important symbols/config:** repeated extension IDs and partial strings.
- **Dependencies/integration role:** extension parser iteration.
- **Risks/study notes:** watch for duplicate-extension handling flaws.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f37c71d27717be5a2b3042f69e3edb2753bc5a0e`
- **Purpose:** TLS1.1 RSA cert with full signature and repeated partial copy.
- **Important symbols/config:** duplicated cert blocks and tail replay.
- **Dependencies/integration role:** parser reentry across concatenated duplicates.
- **Risks/study notes:** detect state reset gaps.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f3a083dfc6ee6cf62e32ad146d5b1df3c4aec17d`
- **Purpose:** Large valid-ish cert path with added key-share extension payload.
- **Important symbols/config:** key-share group bytes and long extension data.
- **Dependencies/integration role:** TLS1.3 key-share handling after cert.
- **Risks/study notes:** check key-share length and curve-group validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f3c0491be1e88bc6d4b7eb9e98ea49dffc6925d9`
- **Purpose:** Massive cert with duplicated tails and secondary session splice.
- **Important symbols/config:** repeated cert chunks + extra ClientHello mid-stream.
- **Dependencies/integration role:** robust state transitions across malformed multi-flight input.
- **Risks/study notes:** high priority for state-machine correctness testing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f3f8705f8710da74c17cccb3ffef2431e2cb7789`
- **Purpose:** Multi-copy long cert stream with repeated blocks (near-duplicate of ee8b/fa234 families).
- **Important symbols/config:** repeated cert/signature chunks and record duplicates.
- **Dependencies/integration role:** allocator/state stress.
- **Risks/study notes:** useful for nondeterministic heap bug detection.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f45c5268333bc7bb0b7cca415d591d825e42ceb0`
- **Purpose:** EC cert with signed-key-exchange-like follow-up (`0x73` record).
- **Important symbols/config:** compact ECDSA signature blob after cert.
- **Dependencies/integration role:** handshake auth continuation.
- **Risks/study notes:** verify signature parser bounds.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f466a7d9f620a57d16919eb1b0ac5dfd22c8c6c8`
- **Purpose:** extension-repetition stress seed with partial textual corruption.
- **Important symbols/config:** repeated extension IDs and malformed strings.
- **Dependencies/integration role:** extension scanner robustness.
- **Risks/study notes:** look for parser progress stalls.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f46c909f402c6c9388a03588a3259caa870ab286`
- **Purpose:** EC cert + large custom extension payload.
- **Important symbols/config:** long binary extension after cert.
- **Dependencies/integration role:** extension decode and size checks.
- **Risks/study notes:** integer overflow in extension length computations.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f478ce14ba0f0286f51430c1e4bdc10c76ff94cd`
- **Purpose:** Downgrade-marker hello with duplicated marker and malformed keyshare snippet.
- **Important symbols/config:** repeated `DOWNGRD` and duplicate extension blocks.
- **Dependencies/integration role:** downgrade and extension parsers.
- **Risks/study notes:** ensure duplicate downgrade markers don’t confuse logic.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f49cba29c59dfae2cfa2285c0a230a81c043c8ff`
- **Purpose:** very short synthetic records with repeated `Q` bytes.
- **Important symbols/config:** malformed `03 00` records and non-random random.
- **Dependencies/integration role:** header and random-field parser.
- **Risks/study notes:** sanity checks on random length/content assumptions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f4e30e1a4ca2aa16a151abe5303733fc08d7a5dc`
- **Purpose:** Giant cert with OID text contamination and long keyshare tail.
- **Important symbols/config:** inserted OID string text in DN/extensions.
- **Dependencies/integration role:** cert parser and key exchange continuation.
- **Risks/study notes:** text-vs-binary contamination is key fuzz angle.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f5017e9f85f126e48048fd8d6ae466235e30ee16`
- **Purpose:** short zero-filled hello fragment.
- **Important symbols/config:** minimal random/cipher vectors.
- **Dependencies/integration role:** entry-level parser path.
- **Risks/study notes:** boundary checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f515b348da3ed082f8c4fad37517a781561c2486`
- **Purpose:** very large cert with altered timestamp + huge repeated block tails.
- **Important symbols/config:** `teletexString` insertion and oversized binary tail.
- **Dependencies/integration role:** cert string-type handling and memory stress.
- **Risks/study notes:** potential parser blow-up on long repeated blobs.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f55e82b4d50d793e1e1d45fc70cf5b855d28c401`
- **Purpose:** tiny malformed alert/handshake interleave.
- **Important symbols/config:** repeated short `03 03 13 05` patterns.
- **Dependencies/integration role:** short-record parser.
- **Risks/study notes:** length mismatch checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f56de480524c14251edf1a8419d70e89a5ba73d3`
- **Purpose:** giant cert corruption + repetitive tiny-record suffix.
- **Important symbols/config:** invalid dates and long one-byte record runs.
- **Dependencies/integration role:** cert parse, then flood handling.
- **Risks/study notes:** high-value for loop-bound/perf regressions.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f69ccac14a565708a2b8a4e656447838e0b41e88`
- **Purpose:** extension-table repetition with mixed malformed metadata.
- **Important symbols/config:** many repeated tiny vectors and invalid lengths.
- **Dependencies/integration role:** extension parser stress.
- **Risks/study notes:** potential parser desynchronization.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f6b8ab7b2790ea44216417ce36ba824c19dd9e43`
- **Purpose:** Long downgrade ClientHello + enormous random extension/app-data payload.
- **Important symbols/config:** `DOWNGRD`, many large appended binary segments.
- **Dependencies/integration role:** downgrade path + long payload handling.
- **Risks/study notes:** excellent for memory/perf and parser resilience.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f6d90342015bdfd4292023f22cc276eae35da86a`
- **Purpose:** RSA cert + one-byte record flood with inserted non-ASCII markers.
- **Important symbols/config:** tiny record repeats and spacing blocks.
- **Dependencies/integration role:** loop robustness.
- **Risks/study notes:** detect endless parse loops.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f6ebfbdac9aada7cab908f3511c64eccdec6ae93`
- **Purpose:** Very heavy cert corruption with large appended binary and partial record echoes.
- **Important symbols/config:** invalid subject fields + duplicated record snippets.
- **Dependencies/integration role:** deep cert parser fail-safe behavior.
- **Risks/study notes:** good crash-hunting seed for memory safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f7003a9172c7120d02cef55142850b6e3c7d170f`
- **Purpose:** TLS1.1 EC (`+ep`) seed with subtle date/start corruption.
- **Important symbols/config:** `03 02` + legacy EC cert.
- **Dependencies/integration role:** legacy EC path.
- **Risks/study notes:** verify same hardening level as TLS1.2 parser.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f75a7901a6f3a2b906143700b01566751d56a794`
- **Purpose:** RSA cert with key/signature corruption and short encrypted tail.
- **Important symbols/config:** altered cert bytes and trailing binary.
- **Dependencies/integration role:** cert verify then content parser.
- **Risks/study notes:** state-transition validation after cert failure.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f77df3aecc01c6cc9feda0a17effbe26ac527c04`
- **Purpose:** EC cert + extremely long tiny-record stream.
- **Important symbols/config:** repetitive one-byte TLS records.
- **Dependencies/integration role:** post-cert loop processing.
- **Risks/study notes:** DoS/perf regression seed.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f782c251acab784580e9e44d61c5cfec41dfff5a`
- **Purpose:** EC cert with broken cert version tag and malformed reconstructed cert body.
- **Important symbols/config:** altered ASN.1 version byte and mixed fragments.
- **Dependencies/integration role:** strict DER parser path.
- **Risks/study notes:** check reject path consistency.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f80f22681f7b704600825c22916c6950d6d4b7d8`
- **Purpose:** giant cert payload with multiple appended sessions and repeated alert runs.
- **Important symbols/config:** cert corruption plus extra hello/alert blocks.
- **Dependencies/integration role:** whole-client state machine stress.
- **Risks/study notes:** strong seed for state confusion and parser stalls.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f8241a6aa4ff80b50b7e6a9dfe28c0f242a96e48`
- **Purpose:** RSA cert + intentionally malformed huge app-data style record (`@` flood).
- **Important symbols/config:** large repeated `@` payload.
- **Dependencies/integration role:** encrypted-content parser size checks.
- **Risks/study notes:** memory allocation and length arithmetic risk.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f869f9a8a68b278b10f3a6b3cd69c7e606e501b9`
- **Purpose:** heavily corrupted giant cert with duplicated binary tail and partial record echoes.
- **Important symbols/config:** malformed issuer/subject fields, repeated chunks.
- **Dependencies/integration role:** cert parser hard-fail path.
- **Risks/study notes:** fuzz triage should segment by record starts.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f884e3c5ddcd1f88c2aee8eae783021616dd7b34`
- **Purpose:** short server-hello/cert start with repeated empty extensions.
- **Important symbols/config:** repeated empty `0x17`/`0x00` vectors.
- **Dependencies/integration role:** extension list parser.
- **Risks/study notes:** zero-length extension loops.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f90cc5570b0b9c288a466e61e103d015fdb99996`
- **Purpose:** RSA cert with corrupted field bytes and multiple encrypted fragments.
- **Important symbols/config:** altered DN OIDs and binary tail records.
- **Dependencies/integration role:** cert validation + encrypted record state.
- **Risks/study notes:** check key-schedule/state gating.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f9115aa51e9e2b88e987f19361d78529a43cc0b6`
- **Purpose:** compact extension repetition with mutated random and duplicated header.
- **Important symbols/config:** repeated `#` entries and short vectors.
- **Dependencies/integration role:** extension scanning.
- **Risks/study notes:** parser progress guarantees.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f9c4a2c4b28570c4600d19781d69799963a96442`
- **Purpose:** massive cert + duplicated blocks + synthetic zero-filled certificate sections.
- **Important symbols/config:** repeated `0x02` runs and chained duplicated certs.
- **Dependencies/integration role:** cert parser + allocator stress.
- **Risks/study notes:** high-value for memory corruption detection.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/f9d6bf9ef599bbbe83044b4a53cae5fc56272929`
- **Purpose:** RSA cert with huge null areas and malformed close sequence.
- **Important symbols/config:** long zero runs in key region.
- **Dependencies/integration role:** parser handling of sparse/empty fields.
- **Risks/study notes:** verify no acceptance of empty critical fields.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fa2340368784418ae975ed7a2c9b9ed9500f6170`
- **Purpose:** multi-copy long cert stream (duplicate of repeated-chaos family).
- **Important symbols/config:** repeated cert/signature blocks and duplicated sessions.
- **Dependencies/integration role:** state/heap stress under repeated data.
- **Risks/study notes:** good for nondeterministic bug reproduction.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fa3a1b5f04942ab0eccd31075514dc93e542e090`
- **Purpose:** single truncated header byte sequence.
- **Important symbols/config:** incomplete `16 03 03 00 3f`.
- **Dependencies/integration role:** short-input guard.
- **Risks/study notes:** deterministic EOF handling.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fafb47d7ce79abd4c78f9a72a71349ec6bc9303f`
- **Purpose:** EC cert with zeroized key/signature and short extension trailer.
- **Important symbols/config:** many zero fields + OID text insertion.
- **Dependencies/integration role:** invalid cert rejection path.
- **Risks/study notes:** check for parser shortcuts that skip validation.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fb0b7e5ccde6782d747196a9ca8283428111d8c0`
- **Purpose:** RSA cert with malformed start bytes and odd closure.
- **Important symbols/config:** leading zero/random corruption.
- **Dependencies/integration role:** parser resilience to early corruption.
- **Risks/study notes:** identify earliest crash offset.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fb99ad4d6f7a231d56480050b364e0e37e91f80b`
- **Purpose:** standard RSA cert handshake seed with minor opening random changes.
- **Important symbols/config:** mostly canonical “Some-State/Internet Widgits” cert.
- **Dependencies/integration role:** baseline cert parser coverage.
- **Risks/study notes:** good control sample for differential minimization.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fbd2484e6b15f743171f7e389cee8686f7bb4a86`
- **Purpose:** RSA cert with malformed nested record injection near end.
- **Important symbols/config:** embedded short hello in tail.
- **Dependencies/integration role:** nested/concatenated record handling.
- **Risks/study notes:** state reset correctness.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fc159d23fc74b0bbbf9536f5858c7bb636fff1e4`
- **Purpose:** RSA cert with key corruption and tiny encrypted trailer.
- **Important symbols/config:** altered cert body + `0x13 04` style tail.
- **Dependencies/integration role:** cert parse + encrypted state transition.
- **Risks/study notes:** reject-before-encrypted parsing invariants.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fc3a8fcd8b4ee536c0a7022bcbb3720f2a761c7c`
- **Purpose:** RSA cert with OID/field corruption and close-alert suffix.
- **Important symbols/config:** subject tag mutation (`U`).
- **Dependencies/integration role:** ASN.1 tag handling.
- **Risks/study notes:** tag-type confusion testing.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fd127d15467450a5380d5e0817ffffe58338feba`
- **Purpose:** tiny malformed SSL record.
- **Important symbols/config:** very short `16 03 16 ...`.
- **Dependencies/integration role:** version gate.
- **Risks/study notes:** short-path safety.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fd21a70839f075d293d42fc4bdd5cdca05456513`
- **Purpose:** Google/GeoTrust chain with date tweaks and massive duplication.
- **Important symbols/config:** cert dates/URLs edited; repeated chain bodies.
- **Dependencies/integration role:** PKIX parser and trust chain handling.
- **Risks/study notes:** good regression seed for certificate policy checks.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fd96936fac6700345832b0cf97ef70103c91a0bf`
- **Purpose:** giant cert with long zero tails and repeated tiny alerts.
- **Important symbols/config:** huge padded app-data and alert loop.
- **Dependencies/integration role:** memory/loop behavior after handshake.
- **Risks/study notes:** resource exhaustion candidate.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/fda1761173677e646c515ef24b6625b48384fa54`
- **Purpose:** Downgrade-marker hello variant with malformed marker text.
- **Important symbols/config:** `DOW?GR=`-like marker corruption.
- **Dependencies/integration role:** downgrade marker parser robustness.
- **Risks/study notes:** verify strict marker matching.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ffd1d00c45076fb96b308b4205c1b6a72adae69a`
- **Purpose:** giant mostly-zero cert body with valid-ish tail and big binary append.
- **Important symbols/config:** long zero runs plus normal cert footer.
- **Dependencies/integration role:** parser behavior on sparse malformed certs.
- **Risks/study notes:** potential big-allocation and skipped-validation edge.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/ffd643597971347ea91ec972f271dc45013ae554`
- **Purpose:** giant cert corruption corpus with massive duplication and binary tail.
- **Important symbols/config:** modified dates/strings, repeated cert chunks, big random blocks.
- **Dependencies/integration role:** full-stack stress (record, handshake, cert, extensions).
- **Risks/study notes:** keep as high-priority fuzz seed; split for deterministic triage.

---

### Cross-item study notes (group-level)
- These files are **input corpus artifacts**, not source code modules; there are no callable symbols here. “Important symbols” are protocol bytes/OIDs/markers.
- Dominant dependency is the **GnuTLS client fuzzer harness + TLS record parser + X.509/ASN.1 parser**.
- Recurrent risk classes: **length/offset arithmetic, parser state desync, duplicate-record loops, resource exhaustion, malformed DER tolerance, and downgrade-marker logic**.
- For efficient research, cluster by pattern:
  1. **Tiny alert/record stubs**
  2. **Canonical cert handshake with minor bitflips**
  3. **Huge duplicated cert streams**
  4. **Downgrade-marker ClientHello variants**
  5. **One-byte record flood/perf stress seeds**

