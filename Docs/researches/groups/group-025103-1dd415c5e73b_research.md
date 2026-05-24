### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/0.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/0.obu)
- Purpose: AV1 bootstrap sample (contains stream setup plus first frame data) for FLV mux/demux fixture set.
- Important bytes: 33 bytes total; parses as `OBU_TEMPORAL_DELIMITER (0-byte payload) + OBU_SEQUENCE_HEADER (11-byte payload) + OBU_FRAME (16-byte payload)`. Starts `12 00 0a 0b...`.
- Config linkage: sequence-header payload `00 00 00 03 b4 fd 9e 0f ff cc 02` matches the AV1 codec configuration used by `AV1_CAPS` in `flvmux.c`.
- Integration role: first file in `multifilesrc location=".../av1/%d.obu"` consumed as `mux.video_2` in `test_multiple_video_tracks`.
- Risks/study notes: if this file changes without synchronized `AV1_CAPS codec_data`, caps/bitstream mismatch can break the test path.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/1.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/1.obu)
- Purpose: early AV1 frame fixture after initialization sample.
- Important bytes: 39 bytes; parses as `TD + FRAME(35-byte payload)`; starts `12 00 32 23 38 40 44 04...`; long zero run in middle.
- Config linkage: relies on external `AV1_CAPS` for stream metadata (profile/main, 160x90, 15 fps, OBU stream alignment=tu).
- Integration role: emitted by `multifilesrc` and passed through `eflvmux -> flvdemux`; test compares demuxed bytes with source bytes exactly.
- Risks/study notes: binary is opaque/minimal; semantic AV1 correctness is not asserted here, only transport round-trip equality.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/10.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/10.obu)
- Purpose: later-sequence AV1 frame sample in the same fixture timeline.
- Important bytes: 38 bytes; parses `TD + FRAME(34-byte payload)`; prefix `12 00 32 22 38 40 68 28...`; tail `...15 14 00 0c 00 d9 c3 20`.
- Config linkage: same shared AV1 caps; no local sequence-header OBU present.
- Integration role: one of the numbered frame files validating multi-video-track mux/demux handling.
- Risks/study notes: brittle fixture coupling to exact bytes; changing encoder/regeneration may require full set refresh.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/11.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/11.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; prefix `...6c 2c 40 00 81 22 82...`; shared trailer pattern `...15 14 00 0c 00 d9 c3 20`.
- Config linkage: consumed under identical `AV1_CAPS` as sibling files.
- Integration role: contributes frame diversity for the AV1 track (`video_2`) in multi-track FLV test.
- Risks/study notes: no per-file metadata guard; interpretation depends entirely on external caps/test harness.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/12.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/12.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; notable mid-bytes `...81 22 85 85 0c 1d 00 00 60...`.
- Config linkage: same AV1 OBU-stream caps; no embedded sequence header.
- Integration role: sequential input file in `multifilesrc %d.obu` stream for mux/demux pass-through verification.
- Risks/study notes: frame-level meaning not documented in-tree; only byte-preservation is validated.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/13.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/13.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; prefix drift `...74 35 00 00 81 22 85 8c...`.
- Config linkage: tied to AV1 caps declared in `flvmux.c`.
- Integration role: part of numbered AV1 frame sequence used in `test_multiple_video_tracks`.
- Risks/study notes: index/order sensitive; missing/renamed files would disrupt `%d` loading pattern.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/14.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/14.obu)
- Purpose: last provided AV1 fixture in this sequence.
- Important bytes: 38 bytes; `TD + FRAME(34)`; starts `...78 3a...`; includes unique segment `...1a 1d 80 00 a0 00 c0 00...`.
- Config linkage: external AV1 caps drive interpretation.
- Integration role: terminal sample in the AV1 multifile feed for FLV round-trip behavior checks.
- Risks/study notes: end-of-sequence behavior is implicit (no separate control file); test behavior depends on multifilesrc EOS handling.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/2.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/2.obu)
- Purpose: early AV1 frame fixture (paired era with `1.obu`).
- Important bytes: 39 bytes; `TD + FRAME(35)`; prefix `...48 08 10 00 10...`; trailing bytes `...d4 4a 99 80` (same trailer family as `1.obu`).
- Config linkage: interpreted via shared `AV1_CAPS`.
- Integration role: contributes non-identical frame payload to transport-integrity verification.
- Risks/study notes: very compact sample may under-represent edge bitstream conditions.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/3.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/3.obu)
- Purpose: first file in the 38-byte steady-state subset.
- Important bytes: 38 bytes; `TD + FRAME(34)`; starts `...4c 0c 20 00 10 40...`; trailer `...00 d9 c3 20`.
- Config linkage: same AV1 caps and track setup.
- Integration role: baseline of the repeated-size frame run (`3..14`) for mux/demux equality checks.
- Risks/study notes: fixture is stable but opaque; frame semantics require external AV1 parser for deeper study.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/4.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/4.obu)
- Purpose: continuation frame in steady-state subset.
- Important bytes: 38 bytes; `TD + FRAME(34)`; prefix shift to `...50 10 40 00 10 40 c0...`.
- Config linkage: no in-file parameterization beyond OBU headers; depends on source caps.
- Integration role: incremental variant frame content for AV1 track test coverage.
- Risks/study notes: exact-byte assertions make tests sensitive to fixture regeneration.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/5.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/5.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; notable bytes `...54 14 80 00 10 40 c2 00...`.
- Config linkage: shared AV1 caps (`obu-stream`, `alignment=tu`, main profile).
- Integration role: part of ordered `%d.obu` feed through `eflvmux/flvdemux`.
- Risks/study notes: because test checks byte identity, any container-side transformation would fail even if decodable.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/6.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/6.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; prefix `...58 19 00 00 10 40 c2 05...`.
- Config linkage: depends on AV1 track caps and multifilesrc sequencing.
- Integration role: contributes temporal progression-like byte variation in AV1 test stream.
- Risks/study notes: no explicit mapping between file index and timestamp in fixture docs; timing comes from test probes.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/7.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/7.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; prefix `...5c 1e...`; stable ending `...15 14 00 0c 00 d9 c3 20`.
- Config linkage: same AV1 caps used for all numbered AV1 fixture files.
- Integration role: one sample in middle of the AV1 track validation stream.
- Risks/study notes: fixture family appears handcrafted/minimized; may not reflect broader encoder outputs.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/8.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/8.obu)
- Purpose: continuation frame fixture.
- Important bytes: 38 bytes; `TD + FRAME(34)`; starts `...60 20 08 00 10 40 c2 05 0c 1d...`.
- Config linkage: interpreted with common AV1 caps; no local codec-data OBU.
- Integration role: strengthens multi-frame continuity in `video_2` mux/demux test path.
- Risks/study notes: binary diffs across adjacent files are nontrivial; useful to inspect with an AV1 OBU parser when debugging.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/9.obu](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/av1/9.obu)
- Purpose: continuation frame fixture leading into `10.obu`.
- Important bytes: 38 bytes; `TD + FRAME(34)`; notable prefix `...64 24 10 00 80 40 c2 05...`.
- Config linkage: depends on `AV1_CAPS` and contiguous `%d.obu` numbering.
- Integration role: included in AV1 stream that must round-trip byte-identically through `eflvmux` and `flvdemux`.
- Risks/study notes: this suite validates container handling, not decode/display correctness; keep that scope in mind during failures.
