### File: [0.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/0.aac)
- Purpose: First AAC fixture chunk for FLV mux/demux round-trip tests.
- Important symbols/config: Used through `AAC_FILE` and `AAC_CAPS` in [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1149) and [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1152).
- Dependencies: `multifilesrc` reads `%d.aac` sequence; downstream `eflvmux ! flvdemux` tests compare byte identity.
- Integration role: Acts as AU/index `0` input buffer in multi-track/default-track test pipelines ([flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1499), [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1550), [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1664), [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1703)).
- Risks: Highly synthetic payload (`0x2d` run + trailing `/`) could under-represent real AAC entropy.
- Study notes: 162 bytes; no ADTS syncword (`0xFFFx`), consistent with `stream-format=raw` caps usage.

### File: [1.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/1.aac)
- Purpose: Second AAC fixture chunk in the same sequence.
- Important symbols/config: Same `AAC_FILE`/`AAC_CAPS` binding as above.
- Dependencies: Consumed by `multifilesrc` as `%d=1`.
- Integration role: Provides next timestamped input buffer; compared byte-for-byte at demux output (`memcmp` check in [flvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/flvmux.c:1245)).
- Risks: If edited/re-encoded, tests may fail despite functional muxing due to strict binary equality.
- Study notes: 197 bytes; appears as dense compressed-like binary (less obvious filler pattern).

### File: [2.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/2.aac)
- Purpose: Third AAC fixture chunk.
- Important symbols/config: Validated under fixed caps (`mpegversion=4`, mono, 44.1k, raw/framed).
- Dependencies: `multifilesrc` sequential index `%d=2`.
- Integration role: One step in round-trip continuity and timestamp progression checks.
- Risks: Mixed structured/random bytes plus repeated tails may be less representative of real encoded AU variation.
- Study notes: 129 bytes; contains visible `www` and long `0xA5` tail region near end.

### File: [3.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/3.aac)
- Purpose: Fourth AAC fixture chunk.
- Important symbols/config: Same test caps/path macro; no per-file override.
- Dependencies: `multifilesrc` index `%d=3`.
- Integration role: Contributes to multi-buffer audio stream in `eflvmux` track-mode tests.
- Risks: Large repeated `0x69` tail may make this fixture more “pattern stress” than codec realism.
- Study notes: 163 bytes; tail dominated by ASCII `i` bytes, ending `...69 69 78`.

### File: [4.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/4.aac)
- Purpose: Fifth AAC fixture chunk.
- Important symbols/config: Same global AAC fixture configuration in test harness.
- Dependencies: `multifilesrc` index `%d=4`.
- Integration role: Additional AU payload for sustained mux/demux pass-through validation.
- Risks: Heavy `0x96` repetition may not exercise parser behavior seen with natural AAC frame variability.
- Study notes: 162 bytes; long repeated `0x96` block, ends `...97 07`.

### File: [5.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/5.aac)
- Purpose: Sixth AAC fixture chunk.
- Important symbols/config: Same `AAC_CAPS` contract and `%d.aac` location template.
- Dependencies: `multifilesrc` index `%d=5`.
- Integration role: Late-stream buffer for track-mode/default-track test cases.
- Risks: Large repeated `0xA5` suffix can mask defects that only appear with more irregular payloads.
- Study notes: 163 bytes; includes readable `Sece` midstream then extended filler tail.

### File: [6.aac](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/aac/6.aac)
- Purpose: Seventh/final AAC fixture chunk in this set.
- Important symbols/config: Terminal `%d=6` frame under shared AAC caps.
- Dependencies: `multifilesrc` index `%d=6`; sequence stop is effectively driven by file availability.
- Integration role: Final audio input buffer before EOS path in mux/demux verification flows.
- Risks: Distinct patterned tail (`0x30` run, recurring `cb 2c b2`) may be overfit to current parser behavior.
- Study notes: 224 bytes (largest in set); mixed random/patterned sections useful for buffer-boundary handling checks.

Global fixture note: [`.gitattributes`](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/.gitattributes:1) marks `*.aac` as binary, reducing accidental text normalization risk.
