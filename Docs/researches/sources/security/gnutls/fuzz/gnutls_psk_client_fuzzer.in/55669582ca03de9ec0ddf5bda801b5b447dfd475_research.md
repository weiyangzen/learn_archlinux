# Research: sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/55669582ca03de9ec0ddf5bda801b5b447dfd475

Source group: `group-026571-b7bdad919592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `4e173c2ee22f8864517ca5dd43a89b41b194629b`
- **Purpose:** Massive, highly repetitive TLS record stream seed; likely a stress corpus for parser/state loops, reassembly, and repeated alert/handshake handling.
- **Important symbols/config:** Dominated by `16 03 03` (Handshake/TLS1.2), many tiny records (`00 02`, `00 04`, `00 06`), frequent `15 03 03` alert-like fragments, and repeated near-identical blocks.
- **Dependencies / integration / risks / study notes:** Depends on raw-record ingestion in `gnutls_psk_client_fuzzer`; integration role is long-run mutation anchor. Main risk is pathological CPU/time behavior and parser desync handling gaps; useful for studying record-boundary robustness and state reset correctness.

### `4f9ee81d257a9be1d173a58ac87ccd6f69f4e514`
- **Purpose:** Mostly valid-looking PSK/TLS handshake skeleton with mutated later records.
- **Important symbols/config:** Starts with `16 03 03 00 5f` + `02` (ServerHello-like), includes ext-like fields (`00 17`, `00 23`, `00 0b`), then large opaque payload blocks and closing short records.
- **Dependencies / integration / risks / study notes:** Exercises handshake parse followed by malformed crypto payload processing. Risk: subtle length/offset bugs after initial successful parse. Good seed for “valid prefix + corrupted tail” behavior.

### `50df469a4fd7278ec2c2feb6d5024b1492e5db4f`
- **Purpose:** Long mutated transcript with large body data to stress deep handshake/message decoding.
- **Important symbols/config:** `16 03 03` handshake prefix, big record (`03 03 02..`), long opaque bytes likely cert/keyexchange fragments.
- **Dependencies / integration / risks / study notes:** Targets memory handling and bounds checks in deep parse paths. Risk: large allocation/length arithmetic issues. Good for coverage in post-hello message handlers.

### `52d2fdb26c5256f264ed8a975e3327153d71a8f7`
- **Purpose:** Near-baseline handshake + injected malformed intermediate records.
- **Important symbols/config:** Starts like canonical PSK sample (`00 5f`/`00 4b`), then inserts short record `16 03 03 00 04` and long tail payload.
- **Dependencies / integration / risks / study notes:** Useful for transition-edge bugs between structured and random data. Risk: parser state corruption after unexpected record-type/length transitions.

### `52df17b0f2d5b4a14391e30f4ccd80829b15f1cd`
- **Purpose:** Very short malformed handshake header seed.
- **Important symbols/config:** Tiny `16 03 03 00 30` record with odd random/cipher fields and abrupt EOF.
- **Dependencies / integration / risks / study notes:** Early-stage parser/bounds guard check. Risk: assumptions about minimum ServerHello/ClientHello field presence.

### `5479101bfe77caecb743cb4ce0cb49c7167bf8ce`
- **Purpose:** Truncated/mixed-version handshake seed.
- **Important symbols/config:** Mixes `03 01` and `03 03`, malformed extension/cipher list lengths, includes ASCII-like fragment `ECU`.
- **Dependencies / integration / risks / study notes:** Exercises version negotiation and extension parsing error paths. Risk: mismatched version/length handling.

### `549dea2d27216727b838b7bea7d9e826af447781`
- **Purpose:** Short handshake with duplicated/randomized random and minimal extension region.
- **Important symbols/config:** `16 03 03 00 59` + `02`; small extension set and abrupt ending.
- **Dependencies / integration / risks / study notes:** Useful for short-path parse validation. Risk: duplicate/random field assumptions and minimal ext list handling.

### `5563923ebe7b6c7c72b5e48a70407ec11fc005cf`
- **Purpose:** Baseline-like PSK handshake with payload mutations in crypto material.
- **Important symbols/config:** Normal opening (`00 5f`, `00 4b`) followed by long opaque block; close with short TLS records.
- **Dependencies / integration / risks / study notes:** Good for semi-valid parse then failure deeper in key-exchange/cert parsing. Risk: unchecked decoding assumptions after partial success.

### `55669582ca03de9ec0ddf5bda801b5b447dfd475`
- **Purpose:** Alert-heavy seed focusing on repeated short alert records.
- **Important symbols/config:** Frequent `15 03 03 00 02` with alternating payload bytes (`1d`, `00`, etc.) after short hello.
- **Dependencies / integration / risks / study notes:** Drives alert-state handling loops and teardown logic. Risk: infinite/inefficient alert processing and state not reset between alerts.

### `55f731bcfb631138719acd8c03c9b9791a59ac15`
- **Purpose:** Extreme tiny-record repetition corpus.
- **Important symbols/config:** Hundreds of `16 03 03 00 01 XX`-style records with rotating single-byte payloads and odd versions (`03 ff`/`03 00`-like mutations).
- **Dependencies / integration / risks / study notes:** Targets record-framing loop correctness and small-buffer hot paths. Risk: O(n²) behavior, misclassification across content types.

### `56484a0119be181852259b1a4a01d3299f830152`
- **Purpose:** Minimal malformed handshake seed.
- **Important symbols/config:** Invalid version/content-type combination (`16 03 21`), tiny lengths, heavy zero padding.
- **Dependencies / integration / risks / study notes:** Early reject path coverage. Risk: parser reading beyond available bytes on malformed headers.

### `56d7e2b701abb349eee0ec0ef5eb48320ba55190`
- **Purpose:** Large complex mixed transcript, likely targeting TLS1.3-style markers plus corrupted bodies.
- **Important symbols/config:** Contains `DOWNGRD` marker bytes, multiple record types (`16/14/17`), very large encrypted-like records.
- **Dependencies / integration / risks / study notes:** Broad integration coverage across negotiation + encrypted record handling. Risk: cross-version downgrade marker handling and huge record parsing.

### `56f951162730e19706775b404c67a5a0a29cd4e4`
- **Purpose:** Early-handshake mutation with repeated extension entries.
- **Important symbols/config:** Repeated `00 0b 00 02 01 00`-style ext blocks, then abrupt truncate.
- **Dependencies / integration / risks / study notes:** Tests extension dedup/parse consistency. Risk: repeated extension handling causing inconsistent state.

### `58addd5fca1e609d6b8ffbfa773a5395aa95e1d0`
- **Purpose:** Handshake + finished-like tail with mutated payload.
- **Important symbols/config:** Structured hello, then short `00 04` record and long `01 b0`-scale body.
- **Dependencies / integration / risks / study notes:** Good for post-hello path fuzzing. Risk: malformed auth/verify data lengths.

### `5a0a1a0c531beff9a90bdad1a8f107db4be3d8c9`
- **Purpose:** Short mutated hello with suspicious extension/ALPN-ish area.
- **Important symbols/config:** Early fields close to baseline but includes odd bytes around extension section and abrupt termination.
- **Dependencies / integration / risks / study notes:** Exercises “almost valid” hello parser branches. Risk: bad extension-length propagation.

### `5a2f263dedb768d558d27276852264b0c1443886`
- **Purpose:** Highly malformed cross-structure seed with huge zeroed sections.
- **Important symbols/config:** Invalid record version (`03 60`), odd handshake lengths, embedded ASCII hash-like string (`81d5a...`), repeated padded blocks.
- **Dependencies / integration / risks / study notes:** Stresses defensive parsing and non-TLS garbage tolerance. Risk: integer overflow / excessive allocation on bogus lengths.

### `5a3c77ceff3d2de35120b6ea2ff24d1cc3d3a971`
- **Purpose:** Short malformed handshake + alert combo.
- **Important symbols/config:** `16 03 03 00 30` with odd cipher/version fields, followed by several short alerts.
- **Dependencies / integration / risks / study notes:** Covers fail-fast + alert follow-up behavior. Risk: transitioning to alert handling after incomplete handshake.

### `5ad83bade3ef011db7ad5d5a8dc342fe591b62d5`
- **Purpose:** Concatenated multi-seed mega-input (multiple transcripts pasted together).
- **Important symbols/config:** Repeats entire hello/keyexchange blocks, includes long opaque data and duplicated opening sequences.
- **Dependencies / integration / risks / study notes:** Integration role is path explosion across restart-like boundaries. Risk: state leakage between sequential malformed sessions in one input buffer.

### `5ca5dcc33326edcb33318ff076349a2adeb50078`
- **Purpose:** Targeted PSK identity/ciphersuite mutation seed.
- **Important symbols/config:** Contains readable `DHE-PSO`/`PS*`-like ASCII corruption in random/identity region; short follow-up records.
- **Dependencies / integration / risks / study notes:** Focuses PSK string/identity parsing and cipher negotiation branches. Risk: parser assumptions on ASCII/format of identities.

### `5dbc527f7ce79c3907f665ee3351794a5b0a134c`
- **Purpose:** Extremely short malformed hello with mixed header semantics.
- **Important symbols/config:** `16 03 03 00 30` then mostly zero/random and abrupt end.
- **Dependencies / integration / risks / study notes:** Pure boundary-check seed. Risk: incomplete structures causing out-of-bounds reads.

### `5deeb7f67eab41cb89163344531236071df7d196`
- **Purpose:** Baseline-like handshake with subtle internal mutation (`A4 17 00..` segment).
- **Important symbols/config:** Normal opening/ext structure, long keyexchange-like blob, clean-ish closing record.
- **Dependencies / integration / risks / study notes:** Good for catching parser differences on one-byte field corruption. Risk: branch-specific decoder assertions.

### `5f55307032623c30c271830e2415d873edec3b9e`
- **Purpose:** Mixed content-type malformed stream with invalid leading `0x06` records.
- **Important symbols/config:** Starts `16 03 03 00 3b 06...`, then malformed `16 03 ff`/`16 03 43` style segments.
- **Dependencies / integration / risks / study notes:** Tests robustness against non-standard content types and version confusion. Risk: dispatch tables assuming only {20,21,22,23}.

### `601385b3a216078baad9f9772943ff38628c9dc2`
- **Purpose:** Version-confusion seed (`03 0b`, `03 40`, mixed headers).
- **Important symbols/config:** Multiple handshake-like starts with contradictory lengths/versions.
- **Dependencies / integration / risks / study notes:** Exercises protocol-version gates. Risk: inconsistent version validation across code paths.

### `60ac57376152e433d7241f3844cc5c01a024fbfb`
- **Purpose:** Alert-storm seed with repeated identical short alerts.
- **Important symbols/config:** Many `15 03 03 00 03 ...` records plus partially valid hello preface.
- **Dependencies / integration / risks / study notes:** Focuses alert loop/teardown logic under high repetition. Risk: repeated-alert DOS patterns.

### `61d037c00b2981de2717b091b5c976f394034dfb`
- **Purpose:** Large tiny-record repetition variant.
- **Important symbols/config:** Hundreds of 1-byte `16 03 03` records with recurring byte cycle.
- **Dependencies / integration / risks / study notes:** Similar to `55f...`; checks scalability and record-loop correctness. Risk: parser performance cliffs.

### `626f8a98cbe46257342747a91d207b55a0c0ae9d`
- **Purpose:** PSK-string mutation seed plus appended tiny-record sequence.
- **Important symbols/config:** Includes `DHE-PSO`-like ASCII and then repeated 1-byte handshake records.
- **Dependencies / integration / risks / study notes:** Bridges identity parsing with long-run small-record stress. Risk: state carryover from malformed identity into later records.

### `63cfdce3ea85000872cf418949aacb3c8c282a9e`
- **Purpose:** Short malformed hello using TLS1.1/1.2 mixed fields.
- **Important symbols/config:** `16 03 03 00 30` + odd ext/cipher values; trailing alert fragment.
- **Dependencies / integration / risks / study notes:** Hits early parse and error recovery. Risk: extension length mismatch.

### `63f07d7afb53ca6a22331aa2f3c29c275cd2b331`
- **Purpose:** Cross-type malformed stream with content-type `0x06` and mixed records.
- **Important symbols/config:** Invalid record sequencing and abrupt truncated payload.
- **Dependencies / integration / risks / study notes:** Tests dispatcher and frame slicing under unknown types. Risk: undefined-type fallthrough bugs.

### `63f1cbd3218a9ab60526b825b46ac31b2ab31484`
- **Purpose:** Repeated alert fragments with embedded malformed hello/cipher text.
- **Important symbols/config:** Many `15 03 3b 00 03`-like alerts; includes ASCII `RIPMED160` typo.
- **Dependencies / integration / risks / study notes:** Useful for alert parser hardening and weird payload token handling. Risk: parser assuming known hash/cipher token validity.

### `64db11ab07e2f5940a54e60815309538eeeb97bf`
- **Purpose:** Downgrade-marker handshake mutation.
- **Important symbols/config:** ClientRandom contains `DOWNGRD` bytes; includes ext blocks (`0033`, `0045`, `0017`) and encrypted-like tail.
- **Dependencies / integration / risks / study notes:** Targets downgrade-detection and transcript consistency checks. Risk: incorrect downgrade marker handling or false positives.

### `64e1061924c94e238ce9e957a3877496babff208`
- **Purpose:** Tiny malformed hello seed with many zero/flag fields.
- **Important symbols/config:** `16 03 03 00 3b` then sparse fields and odd terminal bytes.
- **Dependencies / integration / risks / study notes:** Boundary and default-value path coverage. Risk: unchecked optional-field assumptions.

### `650fb1efc0a9c296fb4b47783fcddcc43aab07f2`
- **Purpose:** Another long tiny-record repetition corpus.
- **Important symbols/config:** Dense sequence of `16 03 03 00 01 xx` records; slight mid-stream corruption.
- **Dependencies / integration / risks / study notes:** Exercises repeated state transitions and tiny-buffer path. Risk: high CPU from linear-per-record overhead.

### `65446655979915ddfc1762f08b71e96f581f6363`
- **Purpose:** Alert-loop variant with explicit PSK text marker.
- **Important symbols/config:** Repeated `15 03 03 00 03` alerts and trailing ASCII `+DHE-PSK`.
- **Dependencies / integration / risks / study notes:** Focused on alert handling plus malformed identity/cipher tokens. Risk: parser accepting partial token strings unexpectedly.

### `665cf6527e0f50e91fde11ea076245b8a53a42df`
- **Purpose:** Short tiny-record patterned seed.
- **Important symbols/config:** Similar 1-byte record cycle but shorter and truncated.
- **Dependencies / integration / risks / study notes:** Quick smoke seed for minimal-loop behavior. Risk: truncation at record boundary.

### `697026ccb48fc6f41f0a4c69379eaf846cad49c6`
- **Purpose:** Compact malformed hello with partial extension/cipher list.
- **Important symbols/config:** Small `00 33`-length hello, odd bytes in extension section.
- **Dependencies / integration / risks / study notes:** Early parser fuzz for short-but-structured inputs. Risk: ext-length mismatch and short reads.

### `69ae0b43c3a3408e3b945eb18e3f99d2ec9da5cd`
- **Purpose:** Mixed invalid content-type + hello seed.
- **Important symbols/config:** Starts with `16 03 03 00 60 06...`, then malformed body and short footer.
- **Dependencies / integration / risks / study notes:** Exercises resilience to illegal content types preceding plausible handshake. Risk: stale parser state contamination.

### `69deb07ea147de3ffd21e13b962a2ea0c0206df4`
- **Purpose:** PSK-tagged short handshake with repeated alerts.
- **Important symbols/config:** Contains ASCII `PSK` in random area; multiple `15 03 03` short alerts.
- **Dependencies / integration / risks / study notes:** Targets PSK identity/random parsing and alert sequences. Risk: trusting semantic meaning of random bytes.

### `6a174eeb0e93df9562f36b7070f016336a0b366c`
- **Purpose:** Out-of-order record type seed (starts with alert then hello payload fragments).
- **Important symbols/config:** Begins `15 03 03`, then `16 03 03` data with long opaque block.
- **Dependencies / integration / risks / study notes:** Validates state machine rejection of invalid sequencing. Risk: accepting post-alert handshake unexpectedly.

### `6a274af11da2dd118f4d7cb1bdf33208b88971b8`
- **Purpose:** Minimal two-record malformed input.
- **Important symbols/config:** `16 03 00 00 06` then tiny `16 03 03 00 01 28`.
- **Dependencies / integration / risks / study notes:** Boundary seed for ultra-short frames. Risk: version/path confusion due to SSLv3/TLS mix.

### `6a9ea5d8744126c3b028dae55d7b300e535fcdad`
- **Purpose:** Nearly empty corpus entry.
- **Important symbols/config:** Only `16 03 16` bytes (incomplete header).
- **Dependencies / integration / risks / study notes:** Pure truncation test. Risk: header parser out-of-bounds access.

### `6c0952f1baa9e71cb6f65dd3a2f6b045b120521d`
- **Purpose:** Multi-transcript concatenation with duplicated long handshake blocks.
- **Important symbols/config:** Repeats structured hello + huge payload + closing records twice with minor mutations.
- **Dependencies / integration / risks / study notes:** Integration role: test parser reset between concatenated malformed sessions. Risk: memory/state leakage across transcript boundaries.

### `6d1407fd431d37667b1b99cdd6ec52c0bec79692`
- **Purpose:** Baseline-like long handshake with extension-type mutation (`00 15` path).
- **Important symbols/config:** Standard start plus large keyexchange-like block; one extension id differs from common `00 17`.
- **Dependencies / integration / risks / study notes:** Good for extension-specific branch coverage. Risk: unsupported extension paths lacking full validation.

### `6dfab0ca2585d0ac9e8f9e430197ecc8e57d2423`
- **Purpose:** Very short malformed content-type `0x06` handshake-like stub.
- **Important symbols/config:** `16 03 03 00 2a 06...` with sparse fields and abrupt end.
- **Dependencies / integration / risks / study notes:** Early reject path with unknown record semantics. Risk: parser dispatch confusion.

### `6ff0f0cdb45c4efdfd9143085e00c09f9ec8e6d9`
- **Purpose:** Long tiny-record repetition (variant with occasional corruption).
- **Important symbols/config:** Repeated 1-byte record pattern; one odd inserted byte/sequence (`...01�:`) indicates mutation.
- **Dependencies / integration / risks / study notes:** Same integration role as other repetition seeds, plus corruption-at-boundary case. Risk: record-loop robustness on partially malformed sequence.

### `723ebfd69fc8afaa20c15c43134265c6a2c2d4c7`
- **Purpose:** Compact malformed hello with explicit cipher text fragment.
- **Important symbols/config:** Includes ASCII `ECDHE-ECD` fragment; mixed short follow-up records.
- **Dependencies / integration / risks / study notes:** Exercises token/ciphersuite parsing from corrupted fields. Risk: parser misinterpreting random bytes as valid ciphersuite metadata.

### `7373e11ad82ce388bc5569e6192e9fb04700ca6b`
- **Purpose:** Short hello + alert transition with malformed lengths.
- **Important symbols/config:** Structured start then repeated `15 03 03`/`15 03 3b` style tails.
- **Dependencies / integration / risks / study notes:** Tests transitions from handshake to alert in malformed flows. Risk: inconsistent close_notify handling.

### `73781c1021caf4a13535de6279f01a8ac5ae3094`
- **Purpose:** Very large mixed seed combining multiple full/partial transcripts.
- **Important symbols/config:** Starts with baseline hello, includes huge opaque blocks, later re-inserts another `16 03 03 00 5f` handshake mid-stream.
- **Dependencies / integration / risks / study notes:** High-value integration seed for parser resynchronization and nested-session handling. Risk: state-machine reentry bugs and excessive resource use.

### `758ef90ab421d622788b5dc08393b6c1ae55ce83`
- **Purpose:** Tiny malformed records, mostly non-handshake.
- **Important symbols/config:** `16 03 03 00 20 06...` then short malformed continuation.
- **Dependencies / integration / risks / study notes:** Quick invalid-type and short-frame path coverage. Risk: short length parsing errors.

### `759fbed724b60082941f4f4a4c2d6d94326dae53`
- **Purpose:** Minimal duplicated-length record edge case.
- **Important symbols/config:** Repeats short header fields (`00 2c`) and ends abruptly.
- **Dependencies / integration / risks / study notes:** Targets length-field consistency checks. Risk: conflicting internal lengths.

### `77262eb93ec754a94018b95ad058f1a152032787`
- **Purpose:** Tiny malformed header with minimal body.
- **Important symbols/config:** `16 03 03 00 1b 06...` with short trailing bytes.
- **Dependencies / integration / risks / study notes:** Pure boundary/invalid-type coverage. Risk: EOF handling on partially declared structures.

### `780529fc9d134becd1a66aede0b01e302a3023a5`
- **Purpose:** Baseline-like long handshake variant (length tweak in mid-record).
- **Important symbols/config:** Usual `00 5f`/`00 4b` structure, with `00 57` segment mutation and long opaque body.
- **Dependencies / integration / risks / study notes:** Good for field-length edge cases within otherwise-valid flow. Risk: subtle overread/underread around altered sub-length.

### `78a84cc48170715d84b45b8ca6ea1c19805f4a67`
- **Purpose:** Handshake duplication/injection seed with corrupted midstream restart.
- **Important symbols/config:** Opens normally, then inserts malformed/partial copy of hello and record headers.
- **Dependencies / integration / risks / study notes:** Tests resync after corruption and duplicate handshake artifacts. Risk: accepting duplicated handshake data in one state epoch.

### `791d63a36330e22d3903e5ed7be20da7df814185`
- **Purpose:** Long tiny-record repetition variant including atypical content bytes (`p` vs `P`, `00` inserts).
- **Important symbols/config:** Repeated `16 03 03 00 01 xx`; mixed payload cycle and truncation.
- **Dependencies / integration / risks / study notes:** Exercises byte-wise state transitions under long sequences. Risk: payload-value-dependent branch instability.

### `7a1c4725834cf71af6bff9c6370272fa4cf3b07e`
- **Purpose:** Pure repeated alert records corpus.
- **Important symbols/config:** Repeating `15 03 3b 00 03 ...` pattern with minimal variation.
- **Dependencies / integration / risks / study notes:** Dedicated alert-path stress seed. Risk: alert loop handling, repeated fatal/non-fatal classification consistency.



