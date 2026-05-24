# Research: sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr3_tandberg_b

Source group: `group-023659-635d0a524694`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-hcmp1_hhi_a`
- **Purpose:** Golden FATE reference for one H.264 conformance stream (`hcmp1_hhi_a`), used to verify decoded frame output stability.
- **Key symbols/config:** `#tb 1/25`, `video/rawvideo`, `352x288`, `#sar 0/1`; 250 frames (`0..249`), each `152064` bytes.
- **Dependencies:** Consumed by FATE H.264 test rules plus FFmpeg checksum/framecrc-style comparison tooling.
- **Integration role:** Pass/fail oracle for regression checks in H.264 decode path (parser + bitstream decoding + output formatting).
- **Risks/study notes:** Large checksum list is brittle to any decode math change; likely YUV420 frame size (`352*288*1.5`) inferred from payload size.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ls_sva_d`
- **Purpose:** Long-sequence conformance reference for sustained decoder correctness over many frames.
- **Key symbols/config:** `176x144`, `1/25`, `#sar 0/1`; 1700 frames (`0..1699`), fixed `38016` bytes/frame.
- **Dependencies:** Same FATE H.264 reference pipeline; relies on deterministic checksum comparison.
- **Integration role:** Catches drift/leaks/state errors that may only appear in long GOP/long playback runs.
- **Risks/study notes:** Very long file increases maintenance burden; payload size implies YUV420 (`176*144*1.5`), and all checksums are intentionally exact.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-midr_mw_d`
- **Purpose:** Short/mid-length conformance checkpoint for `midr_mw_d`.
- **Key symbols/config:** `176x144`, `1/25`; 100 frames (`0..99`), `38016` bytes each.
- **Dependencies:** FATE rule invoking decode + checksum emission.
- **Integration role:** Fast sanity coverage for one MW-family bitstream variant.
- **Risks/study notes:** Limited duration makes it good for quick CI but less sensitive to late-stream state bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mps_mw_a`
- **Purpose:** Reference output for another MW-family conformance sample.
- **Key symbols/config:** `176x144`, `1/25`; 150 frames (`0..149`), `38016` bytes/frame.
- **Dependencies:** Same FATE H.264 conformance harness.
- **Integration role:** Complements `midr/mr*` MW tests with different expected checksum trajectory.
- **Risks/study notes:** Shares early-frame similarity with some sibling MW refs but diverges later; don’t deduplicate by prefix.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr1_bt_a`
- **Purpose:** BT-family conformance reference (`mr1` variant).
- **Key symbols/config:** `176x144`; 62 frames (`0..61`), `38016` bytes/frame.
- **Dependencies:** FATE decoder + checksum comparison.
- **Integration role:** Adds coverage for another encoder/bitstream flavor with short runtime.
- **Risks/study notes:** Small frame count speeds CI, but provides narrower temporal stress coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr1_mw_a`
- **Purpose:** MW-family `mr1` golden output.
- **Key symbols/config:** `176x144`; 150 frames (`0..149`), `38016` bytes/frame.
- **Dependencies:** Standard H.264 conformance FATE path.
- **Integration role:** Cross-checks MW decode behavior against known expected checksums.
- **Risks/study notes:** Similar naming to `mr2_mw_a` can cause accidental file mixups during updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr2_mw_a`
- **Purpose:** MW-family `mr2` reference (longer than `mr1_mw_a`).
- **Key symbols/config:** `176x144`; 300 frames (`0..299`), `38016` bytes/frame.
- **Dependencies:** FATE comparison engine and associated sample bitstream.
- **Integration role:** Extends MW coverage over longer sequence and different frame checksums.
- **Risks/study notes:** First frames overlap some MW siblings, but full-file checksums define the real oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr2_tandberg_e`
- **Purpose:** Tandberg-family conformance reference (`mr2`).
- **Key symbols/config:** `176x144`; 300 frames, fixed `38016` bytes.
- **Dependencies:** Same FATE H.264 machinery.
- **Integration role:** Vendor-family diversity coverage (Tandberg stream characteristics).
- **Risks/study notes:** Partially resembles other Tandberg refs early, then diverges; keep exact per-frame list intact.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr3_tandberg_b`
- **Purpose:** Tandberg `mr3` expected decode output.
- **Key symbols/config:** `176x144`; 300 frames, `38016` bytes/frame.
- **Dependencies:** FATE decode + checksum oracle.
- **Integration role:** Another Tandberg profile/bitstream variant for regression breadth.
- **Risks/study notes:** Starts with same first checksums as some Tandberg files, then branches quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr4_tandberg_c`
- **Purpose:** Tandberg `mr4` conformance reference.
- **Key symbols/config:** `176x144`; 300 frames, `38016` bytes/frame.
- **Dependencies:** Standard conformance ref loader/comparator.
- **Integration role:** Additional tandem coverage for closely related stream families.
- **Risks/study notes:** Appears byte-identical to `mr5_tandberg_c` in provided content; duplication may be intentional test aliasing.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr5_tandberg_c`
- **Purpose:** Tandberg `mr5` reference stream output.
- **Key symbols/config:** `176x144`; 300 frames, `38016` bytes/frame.
- **Dependencies:** Same FATE H.264 reference workflow.
- **Integration role:** Keeps explicit test entry even when expected output matches nearby variant(s).
- **Risks/study notes:** If identical to `mr4_tandberg_c`, editing one without the other can cause inconsistent intent.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr6_bt_b`
- **Purpose:** BT-family conformance ref at different raster (`192x128`).
- **Key symbols/config:** `192x128`; 60 frames (`0..59`), `36864` bytes/frame.
- **Dependencies:** FATE decode/checksum pass.
- **Integration role:** Covers non-CIF geometry and short repeating-pattern behavior.
- **Risks/study notes:** Contains obvious checksum recurrence around frame 52+; likely intentional stream structure, not accidental duplication.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr7_bt_b`
- **Purpose:** BT-family sibling reference to `mr6` with different expected checksums.
- **Key symbols/config:** `192x128`; 60 frames, `36864` bytes/frame.
- **Dependencies:** Same H.264 conformance test harness.
- **Integration role:** Differential coverage for near-family bitstreams where decoder corner behavior may differ.
- **Risks/study notes:** Also includes repeated checksum motifs; good candidate when validating reference-frame handling changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr8_bt_b`
- **Purpose:** BT-family conformance reference (`mr8`) with short duration.
- **Key symbols/config:** `192x128`; 58 frames (`0..57`), `36864` bytes/frame.
- **Dependencies:** FATE H.264 regression comparator.
- **Integration role:** Expands BT variant matrix with compact runtime cost.
- **Risks/study notes:** Has repeated checksum at frames 45/47 in provided data; do not “clean up” as noise.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mr9_bt_b`
- **Purpose:** BT-family `mr9` expected decode signatures.
- **Key symbols/config:** `192x128`; 58 frames, `36864` bytes/frame.
- **Dependencies:** Same reference-check mechanism.
- **Integration role:** Completes a sequence of BT conformance variants (`mr6`-`mr9`) for broader decode-path coverage.
- **Risks/study notes:** Short traces can miss late-stream regressions; use with longer refs for confidence.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-mv1_brcm_d`
- **Purpose:** High-resolution Broadcom-family conformance reference.
- **Key symbols/config:** `720x480`; 257 frames (`0..256`), `518400` bytes/frame.
- **Dependencies:** FATE H.264 rules + checksum/framecrc comparison.
- **Integration role:** Stresses decoder on SD-sized frames and larger per-frame memory/throughput paths.
- **Risks/study notes:** Largest file in this group; most sensitive to accidental truncation, whitespace damage, or checksum reflow.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nl1_sony_d`
- **Purpose:** Very short Sony-family conformance reference (`nl1`).
- **Key symbols/config:** `176x144`; 17 frames (`0..16`), `38016` bytes/frame.
- **Dependencies:** Standard FATE decode verification.
- **Integration role:** Cheap smoke-style coverage for another vendor/sample class.
- **Risks/study notes:** Minimal length is fast but low temporal depth; best treated as complementary, not sufficient alone.

