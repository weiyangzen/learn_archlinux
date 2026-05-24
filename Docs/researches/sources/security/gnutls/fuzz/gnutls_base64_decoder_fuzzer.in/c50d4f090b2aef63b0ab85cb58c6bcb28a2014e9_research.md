# Research: sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c50d4f090b2aef63b0ab85cb58c6bcb28a2014e9

Source group: `group-026543-3485e816a435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/06a5fed5b06d6fb4ec5c70bc251d1d2456b8edff`
- **Purpose/role:** Seed for malformed PEM-like framing with large blank regions, likely to test delimiter scanning and newline handling in the base64 decoder path.
- **Symbols/config/deps:** Contains `------BEGIN ---`, `-----END`, `--END -BEGIN`, vertical bar `|`, and control-like spacing; depends on `gnutls_base64_decoder_fuzzer` corpus ingestion (no internal code symbols).
- **Risks/study:** Mostly structural noise; may overexercise early-reject logic. Keep as “sparse framing” representative seed.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/09b0e740c51d26189e9e95059696d80f21056df6`
- **Purpose/role:** High-entropy oversized malformed input to stress parser robustness, boundary checks, and long-buffer scanning.
- **Symbols/config/deps:** Heavy NUL bytes, invalid UTF-8, many broken `-----BEGIN/END` variants (`BECIN`, `BBN`, mixed control chars); consumed by fuzz harness as raw bytes.
- **Risks/study:** Strong risk of corpus bloat and duplicate behavior with other giant blobs; useful for O(n) scans and truncation edge cases.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/13195d1815d942b639e38e230d7e7ee2b783af78`
- **Purpose/role:** Minimal malformed framing seed for short-input parser states.
- **Symbols/config/deps:** `--- ------'`, `-----BEGIN`, `-------E----ND`, `'-----END`; no payload.
- **Risks/study:** Good for fast coverage of prefix/suffix validation; low depth beyond lexical checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/1d8956b540765b22b90a72e79867ad51d7245ae0`
- **Purpose/role:** Large binary/noise variant around `BEGIN/END` tokens for robustness under mixed binary-text streams.
- **Symbols/config/deps:** Dense NUL blocks, corrupted marker fragments (`IN-----BEGIN`, `BN`, `-----END`), occasional nonprintable bytes.
- **Risks/study:** Similar to other jumbo seeds; retain if unique coverage exists for long mixed-content loops.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/2193b67fae56eab32229eadd5b72879e3e51eba4`
- **Purpose/role:** Sparse multiline malformed delimiter sequence testing line-oriented parsing.
- **Symbols/config/deps:** `------BEGIN -----`, standalone `-----`, `BEGIN -<binary>-------END`, trailing control-separated `-----END`.
- **Risks/study:** Valuable for transitions between blank-line skipping and marker detection.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/22c586638f9bb3485df8b5ae1b850f571eaa47df`
- **Purpose/role:** Short token-mutation seed for malformed chained headers.
- **Symbols/config/deps:** `------BEGI-----BEGIN -----BECIN ... ------------END -BEGIN ;` with vertical-tab-like bytes.
- **Risks/study:** Good lexical mutation seed; low complexity but high mutation friendliness.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/2eb0fbcd72b34101342ba7e89fe06035b7699ca7`
- **Purpose/role:** Whitespace/control-heavy delimiter corruption sample.
- **Symbols/config/deps:** Tabs, form-feed-like bytes, repeated `------BEGIN`, `--------END`, malformed `-BE-----\x0b-N`.
- **Risks/study:** Useful for parser behavior under mixed horizontal whitespace and control characters.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/300907961a955b62d2b561adad88785193150ece`
- **Purpose/role:** Ultra-short prefix-only seed.
- **Symbols/config/deps:** `-----BEGIN IN` only.
- **Risks/study:** Covers truncated-header path; good minimization anchor.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/319f4b080dbe99fe9ebbf970c6911344471fdf5a`
- **Purpose/role:** Token overflow-like mutation with long repeated character run.
- **Symbols/config/deps:** `-----BEGIN -----EGIHHHH...N -----B-----END TCIN IN`.
- **Risks/study:** Targets loop/state machine handling of long non-base64 runs.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/3344167dd7b3463f7329576de6bdcdf8419cb38e`
- **Purpose/role:** Massive mixed binary/text corpus entry to stress resilience and memory-safe scanning.
- **Symbols/config/deps:** Repeated NUL regions, corrupted `BEGIN/END` blocks, repeated large whitespace spans, embedded malformed segments.
- **Risks/study:** High redundancy likely with other large blobs; keep only if it hits distinct coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/34dc5cb8d69dcf7e0949c299c96dc6c7e098dff1`
- **Purpose/role:** Tiny control-byte fragment seed.
- **Symbols/config/deps:** Tab + invalid byte + `N`.
- **Risks/study:** Mostly exercises very-short arbitrary-byte input path.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/3501f140fb0eef625211cfbaf889383dafb0e585`
- **Purpose/role:** Large NUL-dominant malformed marker corpus element.
- **Symbols/config/deps:** NUL blocks with intermittent `BEGIN`, `-----END`, `-----BECIN`, malformed multi-marker chains.
- **Risks/study:** Good for null-embedded token parsing; may duplicate behavior of other giant NUL seeds.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/3a2556fd432243e5c4982bb94dac6e78faa3b3d6`
- **Purpose/role:** Compact malformed grammar seed.
- **Symbols/config/deps:** `-----BEGIN -----BE---------END -END CIN IN`.
- **Risks/study:** Useful as mutation parent for delimiter-order violations.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/45c67d8749df8f1d7afbe50a0559d7a2847a6357`
- **Purpose/role:** Sparse-layout framing mutation similar to 06a5… with altered tail bytes.
- **Symbols/config/deps:** `------BEGIN ---`, many blank lines, `|`, `-----END`, then binary/control tail.
- **Risks/study:** Likely near-duplicate cluster; keep one if coverage-equivalent.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/48c3a5fc14676b1f1b5b9734035722a316627293`
- **Purpose/role:** Sparse malformed framing with embedded small binary fragment.
- **Symbols/config/deps:** `-----` separators, `\x01\x00\x00` midstream, `-----END`, `--END -BEGIN`.
- **Risks/study:** Good for short binary injection between textual delimiters.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/50c9e8d5fc98727b4bbc93cf5d64a68db647f04f`
- **Purpose/role:** Single-byte seed for minimum-length input behavior.
- **Symbols/config/deps:** Literal `D`.
- **Risks/study:** Primarily baseline for mutation engine; no structural coverage alone.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/650f3760e38b69b499ac5d81086bf9e5949008e0`
- **Purpose/role:** Control/whitespace-heavy delimiter mutation seed (variant of 2eb0…).
- **Symbols/config/deps:** Tabs + long spaces + malformed `BEGIN/END` sequence chain.
- **Risks/study:** Deduplicate against similar control-char variants if coverage overlaps.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/69e85b72d4c822a22be86f5024c4d5722bfcdc77`
- **Purpose/role:** Long blank-segment input with one malformed BEGIN/END pair.
- **Symbols/config/deps:** Extensive newline padding; `BEGIN -<binary>-------END -BE...`.
- **Risks/study:** Exercises parser patience on sparse streams; likely low semantic diversity.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/6ae3402940927c4e7837b9f439a6380f3ead06c1`
- **Purpose/role:** Similar sparse framing seed with injected `*` in noisy middle.
- **Symbols/config/deps:** `------BEGIN -----`, blank lines, `BEGIN -...*...-------END`.
- **Risks/study:** Slightly different token body may affect rejection location; keep as small variant.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/6c0fa37721c7632e1ca476d20c526bf05dd25810`
- **Purpose/role:** Very short malformed quote-delimited frame.
- **Symbols/config/deps:** `------BEGIN -----'------END`.
- **Risks/study:** Targets quote/punctuation handling around markers.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/77a57c513f944af275d195c8ae9e63e545886bad`
- **Purpose/role:** Mutator-annotation-like seed with textual prefix and sparse framing.
- **Symbols/config/deps:** Starts with `prefer` and `_smallEG`, then `BEGIN/END` pattern and tail control bytes.
- **Risks/study:** Could reflect dictionary-guided mutation artifact; useful to test unexpected plain-text prefixes.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/77b0d57b3fc7448e27c7e756926ef98073681922`
- **Purpose/role:** Extremely large malformed binary/text blend for stress and robustness.
- **Symbols/config/deps:** Dense NUL data, broken markers, repeated partial headers, random scalar bytes.
- **Risks/study:** Expensive execution path; monitor timeout/perf impact and keep only if coverage-productive.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/7c140113dd16925a25ba13d591d5047ae6175808`
- **Purpose/role:** Seed with explicit text prefix (`cross_over`) and mixed truncation patterns.
- **Symbols/config/deps:** `-----BEGIN ---` + `-----END`, random zero blocks including `z`, malformed `-----EN*`.
- **Risks/study:** Good for fragmented trailer parsing and non-ASCII tail bytes.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/7d40cd8b28e1ae83ce39fdd27714c5ffdeaa627b`
- **Purpose/role:** Tiny token-order violation sample.
- **Symbols/config/deps:** `BEGI-----END -----END`.
- **Risks/study:** Useful quick hit for duplicate-end/state mismatch checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/98265e1285328beb83bbe52cb8ce961f11400089`
- **Purpose/role:** Truncated opening marker seed.
- **Symbols/config/deps:** `-----BEGIN` only.
- **Risks/study:** Canonical short truncation case; high mutation value.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/98752bb27ec07792dfbc7f6215247edc9c58db22`
- **Purpose/role:** Delimiter-chaining mutation with split lines.
- **Symbols/config/deps:** `------BEGIN --`, then `--BEGIN --;...-----END`.
- **Risks/study:** Tests multiple header starts before closure.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/9a8893897449bcdb0593374aa9720ed939d51ba7`
- **Purpose/role:** Short binary-prefixed malformed header/end seed.
- **Symbols/config/deps:** Leading control bytes then `---BEG... -----END`.
- **Risks/study:** Useful for offset-start parsing when marker not at position 0.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/a19a16991961935af21205d2a833bb8de89fc6dc`
- **Purpose/role:** Sparse framing with long whitespace and small embedded binary segment.
- **Symbols/config/deps:** `------BEGIN ---`, `\x01\x00\x00`, large spaces, `-----END`, `--END -BEGIN`.
- **Risks/study:** Similar to 48c3…; likely dedup candidate.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/aaf6b87f3f843e5a6a2abc0c3267b0944f9b053d`
- **Purpose/role:** Tiny corrupted-token seed.
- **Symbols/config/deps:** `!\x0b\x00-6-BE)IN`.
- **Risks/study:** Good for symbol-level mutation around `BEGIN` spelling.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/b3ab535e619d316ebb60044026a1511b3d659acd`
- **Purpose/role:** Sparse multiline malformed framing case.
- **Symbols/config/deps:** `------BEGIN ---`, many blank lines, `-----END`, then `--END -BEGIN`.
- **Risks/study:** Near-duplicate family with 06a5/45c6; keep minimal representative set.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/b5b508f2347df89b2d788310b50cee17af603185`
- **Purpose/role:** Compact malformed delimiter ordering seed.
- **Symbols/config/deps:** `------BEGIN --------END -BEGIN ;...------END`.
- **Risks/study:** Useful grammar edge case for end-before-begin transitions.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c2dac13eef21fee0889051e205021e009c03956d`
- **Purpose/role:** Short malformed frame with apostrophe payload stub.
- **Symbols/config/deps:** `------BEGIN -----'---END -BEGIN ;...------END`.
- **Risks/study:** Covers punctuation-interleaved marker parsing.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c50d4f090b2aef63b0ab85cb58c6bcb28a2014e9`
- **Purpose/role:** Control-whitespace stress seed with repeated malformed frame chain.
- **Symbols/config/deps:** Tabs/large spaces + `------BEGIN -----BEGIN --------END -BEGIN --------END ...`.
- **Risks/study:** Similar to 2eb0/650f; trim if no distinct coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c578771fe225a383634c94f6872a5e4b5f0c8d6f`
- **Purpose/role:** Compact typo-heavy marker sequence.
- **Symbols/config/deps:** `-----BEGIN -----EGIN -----B-----END TCIN IN`.
- **Risks/study:** Good for finite-state mismatch around near-valid tokens.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c834d85ccb334060996bdb34f7bfcbc9a5306bd5`
- **Purpose/role:** Very large mixed corpus sample combining many smaller mutation motifs.
- **Symbols/config/deps:** NUL floods, multiple malformed `BEGIN/END` chains, binary chunks, repeated trailers.
- **Risks/study:** Potential “super-seed” redundancy; expensive but may preserve rare transition coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/c9a7d680773db474a865c5fdbdca782214f9adca`
- **Purpose/role:** NUL-dominant jumbo seed with intermittent malformed frame markers.
- **Symbols/config/deps:** Long zero runs + `-----BECIN`, `BEGIN`, `-----END`, `----(B---EGIN`.
- **Risks/study:** Good for null-embedded scanning; compare coverage with 3501/eb6e before keeping all.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/cf5f988c98ebfa885f10b00f9028c9ddf7d7a52e`
- **Purpose/role:** Very short malformed header seed.
- **Symbols/config/deps:** Tab + `----BEGIN`.
- **Risks/study:** Minimal prefix-offset case.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/d20d393214c8ce0de6a2ec194862716750671faa`
- **Purpose/role:** Multi-fragment corrupted marker chain in medium-size binary-text mix.
- **Symbols/config/deps:** `-END -BE...`, repeated `------BEGIN -----BE ... -BOGIN`, truncated `--------END`.
- **Risks/study:** Useful for typo variants (`BOGIN`) and fragmented close markers.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/d534bf1999fd5a4476912c43762d57b6e8d0bb2f`
- **Purpose/role:** Minimal typo marker seed.
- **Symbols/config/deps:** `-----BEGIN -----BECIN IN`.
- **Risks/study:** Lightweight mutation parent for typo-correction/expansion.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/da6c5e58e5725f220ec7c66fa3b88a600646e256`
- **Purpose/role:** Composite malformed input combining sparse, giant, and control-tailed segments.
- **Symbols/config/deps:** Multiple broken `BEGIN/END` patterns, large NUL blocks, embedded valid-looking `-----END`, mixed textual separators.
- **Risks/study:** Broad state coverage but likely overlaps with other giant composites; check incremental coverage value.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/dd255871b11d5def36dbc2353a055a3f430fd39e`
- **Purpose/role:** Another very large mixed malformed stream emphasizing repeated close markers.
- **Symbols/config/deps:** `IN -----END`, `----(B---EGIN`, repeated huge NUL areas, multiple `-----END` termini.
- **Risks/study:** High runtime cost; candidate for corpus minimization unless uniquely covering repeated-end handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/e36cc9f82f6883cdd721ffb22be5c06a4192c88a`
- **Purpose/role:** Tiny punctuation-corrupted begin token.
- **Symbols/config/deps:** `=----BE)IN`.
- **Risks/study:** Good lexical mutation seed; near-zero standalone complexity.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/e87b17778873e625e1bad3437aa8cda3ab265312`
- **Purpose/role:** Mid-to-large malformed chain mixing repeated ends and typos.
- **Symbols/config/deps:** `BEGI-----END`, binary runs, `-BOGIN`, `-------BEEGIN`, malformed ending.
- **Risks/study:** Useful typo diversity across begin/end variants; partial overlap with d20d.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/eb6e0ceb5a2b210c044a2555f8860274597640af`
- **Purpose/role:** Jumbo NUL-heavy composite with repeated partial frames and inserted scalar bytes.
- **Symbols/config/deps:** `-----BECIN (IN`, repeated `BEGIN`/`-----END`, `----(B---EGIN`, control/binary inserts.
- **Risks/study:** Strong stress candidate; evaluate against c9a7/c834 for redundancy.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/f0ce6fce4bf0eed40b43d50a4c55303e0aa0ee5e`
- **Purpose/role:** Minimal malformed token.
- **Symbols/config/deps:** `BG-E`.
- **Risks/study:** Exercises shortest non-matching branch; high mutation utility.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/f443317796f6bcf0dbeb3eff39f46a18f3f5407b`
- **Purpose/role:** Composite malformed stream with both short and large noisy segments.
- **Symbols/config/deps:** Starts `E-----BEGIN...`, contains `---BEGIN -END`, and binary/NUL-heavy tail.
- **Risks/study:** Likely overlaps da6c/09b0; keep only if unique parser path discovered.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/f468c18bda9722e10e294669d37ecd44e2214c7d`
- **Purpose/role:** Short malformed delimiter with punctuation and binary insertion.
- **Symbols/config/deps:** `------B:GIN -----BEGIN ... <NUL>END -BE...-----END`.
- **Risks/study:** Useful for colon-in-token and malformed close-line handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in/f483199c73abad2884626b6e7498b9df8cdd8781`
- **Purpose/role:** Tiny control-byte/trailing token fragment.
- **Symbols/config/deps:** Tabs + invalid byte + `\x00\x00\x00-N`.
- **Risks/study:** Minimal arbitrary-byte case; primarily mutation seed, not deep semantic coverage.

