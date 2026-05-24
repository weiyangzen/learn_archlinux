# Research: sources/multimedia/ffmpeg/tests/ref/fate/sub-mcc-remux-eia608-recode

Source group: `group-023671-6f3988e70658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mcc-remux`
- **Purpose:** Golden output for MCC subtitle remux preserving ANC packet timing/content.
- **Key config/symbols:** `MacCaption_MCC V2.0`, `Time Code Rate=30DF`, ANC shorthand (`T/Q/R/S/Z`), repeated same-timecode side packets (`.0,10` / `.1,10`).
- **Dependencies/integration:** MCC muxer/demuxer + caption packet handling in FATE subtitle remux path.
- **Risks/study notes:** Mixed line forms (plain `HH:MM:SS:FF` and fractional suffixes) are parser-sensitive; checksum-like tail bytes must remain exact.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mcc-remux-eia608`
- **Purpose:** Reference for MCC remux with EIA-608-focused packet content.
- **Key config/symbols:** Same MCC header; linear frame progression from `00:00:58:29` to `00:01:00:02`; no `.0,.1` ancillary duplicates.
- **Dependencies/integration:** EIA-608 carriage through MCC remux path.
- **Risks/study notes:** Frame-by-frame increment/checksum drift is easy to break with off-by-one timestamp logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mcc-remux-eia608-bsf`
- **Purpose:** Validates EIA-608 remux when bitstream filtering changes packet representation.
- **Key config/symbols:** Timecode entries include `.0,11`; ANC payload pattern differs (`...497F43...`) from non-BSF refs.
- **Dependencies/integration:** MCC muxing + subtitle BSF path.
- **Risks/study notes:** Small payload/checksum changes distinguish BSF vs non-BSF outputs; fragile to filter ordering.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mcc-remux-eia608-recode`
- **Purpose:** Checks recode path output equivalence to expected EIA-608 MCC text.
- **Key config/symbols:** Same visible structure as `sub-mcc-remux-eia608`.
- **Dependencies/integration:** Decode/re-encode subtitle pipeline, not just container copy.
- **Risks/study notes:** Useful for regression checks where decode+encode should still match remux expectation.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-microdvd`
- **Purpose:** ASS-normalized reference from MicroDVD source parsing.
- **Key config/symbols:** ASS style (`Comic Sans MS`, color tags, `\u/\s/\i/\b`, `\pos`), long terminal cue to `9:59:59.99`.
- **Dependencies/integration:** MicroDVD demux/parser + ASS subtitle conversion layer.
- **Risks/study notes:** Tag translation fidelity (style reset/order) and newline handling are key regression points.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-microdvd-remux`
- **Purpose:** Expected MicroDVD remux text form.
- **Key config/symbols:** Native MicroDVD frames (`{start}{end}`), style directives (`{Y:ib}{y:us}`, `{o:x,y}`), default header line.
- **Dependencies/integration:** MicroDVD muxer output formatting.
- **Risks/study notes:** Frame-number math and style tag canonicalization are easy to destabilize.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-movtext`
- **Purpose:** Reference decode of MOV_TEXT to ASS events.
- **Key config/symbols:** Serif style, short timed cues, list-style lines with `\N`.
- **Dependencies/integration:** MOV text demux/decoder and ASS printer.
- **Risks/study notes:** MOV_TEXT timing precision and line-break conversion must remain stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mpl2`
- **Purpose:** MPL2 subtitle parsing reference into ASS.
- **Key config/symbols:** Basic styling plus inline italics/bold/underline tags and resets.
- **Dependencies/integration:** MPL2 parser.
- **Risks/study notes:** Legacy tag parsing and reset behavior (`{\r}`) often regress in edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mpsub`
- **Purpose:** MPSub timing/text conversion baseline with long lyric-like content.
- **Key config/symbols:** Dense multiline events, continuous timing sequence.
- **Dependencies/integration:** MPSub parser and timestamp conversion.
- **Risks/study notes:** Long-form files stress cumulative timing drift and multiline preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-mpsub-frames`
- **Purpose:** MPSub frame-step timing edge-case reference.
- **Key config/symbols:** Two cues with close boundary (`2.50` vs `2.54`) emphasizing frame granularity.
- **Dependencies/integration:** Frame-to-time conversion logic.
- **Risks/study notes:** Rounding strategy can move cues by one frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-pgs-remux`
- **Purpose:** Binary subtitle remux reference for HDMV PGS (`.sup`) including packet hashes.
- **Key config/symbols:** `#codec_id hdmv_pgs_subtitle`, `#tb 1/90000`, per-packet size + CRC-like hash.
- **Dependencies/integration:** PGS demux/remux + packet hashing in FATE.
- **Risks/study notes:** Timestamp and segmentation packet ordering must stay exact.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-pjs`
- **Purpose:** PJS subtitle parser reference into ASS.
- **Key config/symbols:** Few dialogue lines at minute-scale timestamps.
- **Dependencies/integration:** PJS demux/parser.
- **Risks/study notes:** Precision and punctuation/line-break fidelity are main checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-realtext`
- **Purpose:** RealText format parsing reference.
- **Key config/symbols:** Overlapping progressive lyric lines; initial zero-duration cue.
- **Dependencies/integration:** RealText parser + overlap handling.
- **Risks/study notes:** Zero-duration event treatment and overlap ordering can differ by implementation.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-sami`
- **Purpose:** SAMI parsing baseline.
- **Key config/symbols:** Repeated speaker line with italics + long final cue to `9:59:59.99`.
- **Dependencies/integration:** SAMI HTML-like parser.
- **Risks/study notes:** Styling extraction and end-of-stream hold behavior are sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-sami2`
- **Purpose:** Stress-case SAMI parsing with multilingual text and heavy inline formatting.
- **Key config/symbols:** Korean/English mixed cues, many ASS tags (`\c`, `\fs`, `\b/\i/\u/\s`), many zero-duration lead cues.
- **Dependencies/integration:** Robust text/tag parser + UTF-8 handling.
- **Risks/study notes:** Tag-state leakage, malformed toggles, and Unicode normalization are key risk areas.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-scc`
- **Purpose:** SCC decode reference rendered to ASS (readable caption text + positioning).
- **Key config/symbols:** `{\an7}{\pos(...)}` placement, caption control effects visible in timing.
- **Dependencies/integration:** SCC/EIA-608 decoder to ASS.
- **Risks/study notes:** Negative/odd early timestamps and positioning continuity can regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-scc-remux`
- **Purpose:** SCC remux reference in native `Scenarist_SCC V1.0` hex word form.
- **Key config/symbols:** CEA-608 control/data word pairs (`9420`, `942c`, etc.) with timecodes.
- **Dependencies/integration:** SCC muxer + control code serialization.
- **Risks/study notes:** Control-word duplication/order is critical; tiny changes alter caption semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-srt`
- **Purpose:** Comprehensive SubRip capability/edge-case decode reference (shown as ASS).
- **Key config/symbols:** Extensive formatting, overlaps, invalid-tag behavior checks, positioning tags, hard spaces (`\h`), multilingual text.
- **Dependencies/integration:** SRT parser + FFmpeg’s text styling bridge.
- **Risks/study notes:** This is a high-value regression corpus for markup sanitization and overlap policy.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-srt-badsyntax`
- **Purpose:** SRT bad-syntax resilience reference.
- **Key config/symbols:** Broken angle-bracket constructs and malformed pseudo-tags preserved as text.
- **Dependencies/integration:** Fault-tolerant SubRip parsing.
- **Risks/study notes:** Ensures parser doesn’t over-strip content or crash on malformed markup.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-srt-empty-events`
- **Purpose:** Raw SRT reference with sparse/empty-event scenarios.
- **Key config/symbols:** Numeric blocks with Chinese text and large timestamp gaps.
- **Dependencies/integration:** SRT parser handling of event continuity.
- **Risks/study notes:** Empty/missing payload handling and UTF-8 stability matter.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-srt-madness-timeshift`
- **Purpose:** Torture-case SRT timing/parser behavior after timeshift operations.
- **Key config/symbols:** Out-of-order numbering, nonstandard extra lines, embedded numeric text, negative-like markers in payload.
- **Dependencies/integration:** SRT parser robustness + timeshift filter logic.
- **Risks/study notes:** Protects against strict-index assumptions and accidental text loss.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-srt-rrn-remux`
- **Purpose:** Long-form real-world SRT remux reference.
- **Key config/symbols:** 400+ cues with dense dialogue, italics, bracketed effects.
- **Dependencies/integration:** SRT remux path and large-file stability.
- **Risks/study notes:** Good for memory/throughput regressions and cumulative timestamp integrity.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-ssa-to-ass-remux`
- **Purpose:** SSA→ASS remux/normalization reference.
- **Key config/symbols:** Legacy `[V4 Styles]`, `Dialogue: Marked=...`, karaoke tags (`\k`, `\kf`), many styles and multilingual content.
- **Dependencies/integration:** SSA parser + ASS writer compatibility layer.
- **Risks/study notes:** Style-field mapping and karaoke timing conversion are brittle.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-stl`
- **Purpose:** STL subtitle decode reference into ASS.
- **Key config/symbols:** Multiline cues and sentence-fragment continuity across events.
- **Dependencies/integration:** EBU STL parser.
- **Risks/study notes:** Line-break + spacing artifacts around `\N` are common regression points.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-subripenc`
- **Purpose:** Expected output of SubRip encoder with font tags.
- **Key config/symbols:** `<font face="Serif" size="18">` wrapping and multiline preservation.
- **Dependencies/integration:** SRT encoder formatting.
- **Risks/study notes:** Confirms chosen HTML subset emitted by encoder remains stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-subviewer`
- **Purpose:** SubViewer format decode reference.
- **Key config/symbols:** Long-duration cues and leading newline behavior.
- **Dependencies/integration:** SubViewer parser.
- **Risks/study notes:** Mixed newline conventions (`\N` vs plain breaks) can mis-map.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-subviewer1`
- **Purpose:** Another SubViewer corpus with non-ASCII text and long final cue.
- **Key config/symbols:** Hungarian diacritics and terminal `9:59:59.99` subtitle.
- **Dependencies/integration:** SubViewer parser + charset handling.
- **Risks/study notes:** Encoding fidelity and extreme-duration sentinel behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-textenc`
- **Purpose:** Plain-text subtitle encoding reference derived from styled input.
- **Key config/symbols:** Tags stripped/flattened to visible text, preserved line ordering and overlaps.
- **Dependencies/integration:** Text subtitle encoder path.
- **Risks/study notes:** Important for verifying safe tag removal without losing semantic text.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-ttmlenc`
- **Purpose:** TTML encoder reference output.
- **Key config/symbols:** TTML namespaces, `ttp:cellResolution`, region `"Default"`, `<p begin/end><span>...<br/>`.
- **Dependencies/integration:** TTML mux/encoder.
- **Risks/study notes:** XML escaping (`&lt;`, `&gt;`) and timing precision must stay exact.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-vplayer`
- **Purpose:** VPlayer subtitle parser reference.
- **Key config/symbols:** Three long cues, final cue to end-of-presentation style timestamp.
- **Dependencies/integration:** VPlayer demux/parser.
- **Risks/study notes:** Long-held cue handling and newline conversion checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-webvtt`
- **Purpose:** WebVTT decode/normalization reference into ASS events.
- **Key config/symbols:** Overlapping cues, inline style tags, escaped brace text, CRLF note.
- **Dependencies/integration:** WebVTT parser + ASS conversion.
- **Risks/study notes:** Overlap policy, tag translation, and escaping are frequent breakpoints.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-webvtt2`
- **Purpose:** Additional WebVTT multilingual/overlap/Unicode-directionality test reference.
- **Key config/symbols:** CJK + combining text, bidi text sample, hard-space markers, long distant cue.
- **Dependencies/integration:** WebVTT parser + UTF-8/bidi-safe handling.
- **Risks/study notes:** Complex Unicode and overlapping dialogue challenge renderer assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-webvttenc`
- **Purpose:** WebVTT encoder expected output from styled subtitle source.
- **Key config/symbols:** `WEBVTT` header, `mm:ss.mmm` timing, HTML-like `<b>/<i>/<u>` output.
- **Dependencies/integration:** WebVTT encoder.
- **Risks/study notes:** Tag whitelisting and timestamp formatting/rounding are key.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub2video`
- **Purpose:** Golden frame/packet trace for subtitle-to-video rendering with subtitle stream present.
- **Key config/symbols:** Two streams (`rawvideo` + `dvd_subtitle`), many fixed-size video frames, sparse subtitle packets with durations.
- **Dependencies/integration:** `sub2video` path in mux/decode pipeline.
- **Risks/study notes:** Inter-stream timing synchronization is primary regression surface.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub2video_basic`
- **Purpose:** Basic `sub2video` rendered video packet hash reference.
- **Key config/symbols:** Single rawvideo stream, repeated blank/nonblank frame hashes, microsecond TB.
- **Dependencies/integration:** Subtitle compositor → rawvideo output.
- **Risks/study notes:** Off-by-1 timestamp boundaries (`...999`/`...000`) are explicitly covered.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub2video_time_limited`
- **Purpose:** Time-limited `sub2video` run reference.
- **Key config/symbols:** 1920x1080 rawvideo, only 3 packets, first blank + rendered state.
- **Dependencies/integration:** Subtitle renderer with time clipping.
- **Risks/study notes:** Ensures truncation window doesn’t drop first visible subtitle frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-1bit-raw`
- **Purpose:** Sun Raster 1-bit raw decode checksum baseline.
- **Key config/symbols:** 512x512, single frame, fixed hash.
- **Dependencies/integration:** Sun Raster decoder (raw path).
- **Risks/study notes:** Bit unpacking and monochrome polarity issues are typical failure modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-1bit-rle`
- **Purpose:** Same content via Sun Raster RLE path.
- **Key config/symbols:** Hash matches raw variant.
- **Dependencies/integration:** Sun Raster RLE decoder.
- **Risks/study notes:** Confirms raw/RLE decode equivalence.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-24bit-raw`
- **Purpose:** 24-bit Sun Raster raw decode reference.
- **Key config/symbols:** 512x512, RGB-sized frame payload.
- **Dependencies/integration:** 24-bit pixel decode path.
- **Risks/study notes:** Channel order and stride correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-24bit-rle`
- **Purpose:** 24-bit RLE decode equivalence reference.
- **Key config/symbols:** Same hash as 24-bit raw.
- **Dependencies/integration:** RLE + 24-bit path integration.
- **Risks/study notes:** Compression path should not alter final pixels.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-8bit-raw`
- **Purpose:** 8-bit palette Sun Raster raw decode baseline.
- **Key config/symbols:** 512x512; larger decoded rawvideo output.
- **Dependencies/integration:** 8-bit palette decode.
- **Risks/study notes:** Palette application and expansion consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-8bit-rle`
- **Purpose:** 8-bit RLE decode equivalence.
- **Key config/symbols:** Same hash as raw variant.
- **Dependencies/integration:** 8-bit RLE decode.
- **Risks/study notes:** Palette + RLE interactions are checked.

### `sources/multimedia/ffmpeg/tests/ref/fate/sunraster-8bit_gray-raw`
- **Purpose:** 8-bit grayscale Sun Raster decode baseline.
- **Key config/symbols:** 1024x768, single-frame hash.
- **Dependencies/integration:** Gray decode path.
- **Risks/study notes:** Luma expansion and endian-neutral read path.

### `sources/multimedia/ffmpeg/tests/ref/fate/svq1`
- **Purpose:** SVQ1 decoder regression reference across many frames.
- **Key config/symbols:** 160x120, TB `1/15`, per-frame hashes for 150 frames.
- **Dependencies/integration:** SVQ1 bitstream decode.
- **Risks/study notes:** Long sequence catches drift from motion/vector or IDCT changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/svq1-headerswap`
- **Purpose:** SVQ1 stream variant handling (header-swapped).
- **Key config/symbols:** Unusual dimension `293x178`, 4-frame hash sequence.
- **Dependencies/integration:** Demux/decoder robustness to atypical header layout.
- **Risks/study notes:** Header parsing edge case; validates dimension extraction.

### `sources/multimedia/ffmpeg/tests/ref/fate/svq3-1`
- **Purpose:** Primary SVQ3 decode reference set.
- **Key config/symbols:** 320x240 @ 30fps-equivalent TB, long hash sequence.
- **Dependencies/integration:** SVQ3 decoder.
- **Risks/study notes:** Includes repeated frame hashes and broad scene changes; good regression sentinel.

### `sources/multimedia/ffmpeg/tests/ref/fate/svq3-2`
- **Purpose:** Secondary SVQ3 corpus with different cadence/dimensions.
- **Key config/symbols:** 480x257, TB `1/24`.
- **Dependencies/integration:** SVQ3 parser/decoder across alternate stream parameters.
- **Risks/study notes:** Non-mod16 height can expose stride/crop bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/svq3-watermark`
- **Purpose:** SVQ3 sample with watermark artifact characteristics.
- **Key config/symbols:** 284x240, sparse frame indices with duplicate timestamp/hash entry.
- **Dependencies/integration:** SVQ3 decode and timestamp handling.
- **Risks/study notes:** Duplicate PTS/frame lines can reveal mux/demux assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/swr-async-firstpts`
- **Purpose:** Audio resampler async/first-PTS behavior reference.
- **Key config/symbols:** Mono PCM @ 1000 Hz TB, variable sample counts per packet.
- **Dependencies/integration:** `libswresample` async timestamp compensation.
- **Risks/study notes:** Packet-size jitter around start/end is expected; regressions show as count/PTS drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-floatimg-cmp`
- **Purpose:** Numeric quality benchmark for float image conversions via swscale.
- **Key config/symbols:** `avg/min/max diff` per conversion chain (`gbrpf32le` to many targets and back).
- **Dependencies/integration:** `libswscale` colorspace/depth conversion accuracy.
- **Risks/study notes:** Threshold-sensitive; small algorithm changes may legitimately shift diffs.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-ops-list`
- **Purpose:** Hash sentinel of swscale operation list.
- **Key config/symbols:** Single MD5-like line.
- **Dependencies/integration:** Internal op selection/ordering in swscale.
- **Risks/study notes:** Any ops-table change flips hash; indicates behavioral or metadata changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-pixdesc-query`
- **Purpose:** Reference classification dump of pixel-format property queries.
- **Key config/symbols:** Buckets like `is16BPS`, `isYUV`, `Packed`, `ALPHA`, etc.
- **Dependencies/integration:** Pixel descriptor tables and query helpers in swscale/avutil.
- **Risks/study notes:** High churn risk when adding formats; useful to detect accidental reclassification.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-unscaled`
- **Purpose:** Placeholder/empty reference for unscaled sws test case.
- **Key config/symbols:** Empty file.
- **Dependencies/integration:** Test harness behavior for no-output case.
- **Risks/study notes:** Ensures harness accepts intentional empty stdout/stderr content.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-yuv-colorspace`
- **Purpose:** Baseline frame hash for YUV colorspace conversion behavior.
- **Key config/symbols:** 352x288 rawvideo, single hash.
- **Dependencies/integration:** swscale colorspace coefficients.
- **Risks/study notes:** Sensitive to coefficient/default matrix changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/sws-yuv-range`
- **Purpose:** Baseline for YUV range conversion (limited/full range handling).
- **Key config/symbols:** Same geometry as colorspace test, distinct hash.
- **Dependencies/integration:** swscale range scaling logic.
- **Risks/study notes:** Easy to regress when touching luma/chroma scaling or rounding.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-CBW8`
- **Purpose:** Targa conformance decode for compressed B/W 8-bit variant.
- **Key config/symbols:** 128x128, rawvideo hash.
- **Dependencies/integration:** TGA decoder variant handling.
- **Risks/study notes:** Pairwise comparison with `UBW8` confirms compressed/uncompressed parity.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-CCM8`
- **Purpose:** Targa conformance for compressed color-mapped 8-bit.
- **Key config/symbols:** 128x128 hash.
- **Dependencies/integration:** Palette-indexed TGA decode.
- **Risks/study notes:** Palette lookup correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-CTC16`
- **Purpose:** Targa conformance compressed truecolor 16-bit.
- **Key config/symbols:** 128x128 hash.
- **Dependencies/integration:** 16-bit TGA unpack path.
- **Risks/study notes:** Bitfield extraction/endian handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-CTC24`
- **Purpose:** Targa conformance compressed truecolor 24-bit.
- **Key config/symbols:** 128x128 hash.
- **Dependencies/integration:** 24-bit TGA decode.
- **Risks/study notes:** BGR/RGB channel ordering.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-CTC32`
- **Purpose:** Targa conformance compressed truecolor 32-bit.
- **Key config/symbols:** 128x128 hash.
- **Dependencies/integration:** 32-bit TGA decode including alpha channel handling.
- **Risks/study notes:** Alpha preservation rules can change hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-UBW8`
- **Purpose:** Uncompressed counterpart to `CBW8`.
- **Key config/symbols:** Matches `CBW8` hash.
- **Dependencies/integration:** Uncompressed B/W decoder path.
- **Risks/study notes:** Confirms compression-path equivalence.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-UCM8`
- **Purpose:** Uncompressed counterpart to `CCM8`.
- **Key config/symbols:** Same hash as compressed pair.
- **Dependencies/integration:** Uncompressed palette decode.
- **Risks/study notes:** Ensures cmap decode parity independent of RLE.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-UTC16`
- **Purpose:** Uncompressed counterpart to `CTC16`.
- **Key config/symbols:** Matching hash with compressed pair.
- **Dependencies/integration:** 16-bit uncompressed decoder.
- **Risks/study notes:** Validates decompressor-neutral pixel output.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-UTC24`
- **Purpose:** Uncompressed counterpart to `CTC24`.
- **Key config/symbols:** Matching hash.
- **Dependencies/integration:** 24-bit uncompressed decode path.
- **Risks/study notes:** Channel swap issues show here quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-conformance-UTC32`
- **Purpose:** Uncompressed counterpart to `CTC32`.
- **Key config/symbols:** Matching hash.
- **Dependencies/integration:** 32-bit uncompressed decode.
- **Risks/study notes:** Alpha + origin metadata interaction can affect output.

### `sources/multimedia/ffmpeg/tests/ref/fate/targa-top-to-bottom`
- **Purpose:** Tests TGA top-to-bottom origin flag handling.
- **Key config/symbols:** 256x256, single frame hash.
- **Dependencies/integration:** TGA orientation logic.
- **Risks/study notes:** Vertical flip mistakes are common and immediately detectable.

### `sources/multimedia/ffmpeg/tests/ref/fate/tdrdi`
- **Purpose:** API-level test output for `av_tdrdi_alloc()`.
- **Key config/symbols:** Allocation checks, multi-display fields (`width_exp`, `width_man`), OOM path.
- **Dependencies/integration:** AV utility struct allocator behavior.
- **Risks/study notes:** Contract test for memory allocation and struct initialization invariants.

### `sources/multimedia/ffmpeg/tests/ref/fate/tdsc`
- **Purpose:** TDSc video decode hash sequence reference.
- **Key config/symbols:** 1440x900 frames with repeated hashes over specific indices.
- **Dependencies/integration:** TDSc decoder + timestamp order handling.
- **Risks/study notes:** Repeated frame hashes indicate expected stills; reordering bugs are detectable.

### `sources/multimedia/ffmpeg/tests/ref/fate/tea`
- **Purpose:** Functional test status for TEA encryption/decryption helpers.
- **Key config/symbols:** Single success line.
- **Dependencies/integration:** Crypto utility implementation.
- **Risks/study notes:** Minimal smoke test; not a full vector corpus.

### `sources/multimedia/ffmpeg/tests/ref/fate/theora-coeff-level64`
- **Purpose:** Theora decode reference stressing coefficient level handling.
- **Key config/symbols:** Very wide frame (`2960x1040`), 8-frame hash sequence.
- **Dependencies/integration:** Theora decoder coefficient processing.
- **Risks/study notes:** Large frame sizes can expose buffer/stride regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/theora-offset`
- **Purpose:** Theora offset/cropping behavior reference.
- **Key config/symbols:** 512x512, first frame unique then repeated steady hash.
- **Dependencies/integration:** Frame offset application in decoder.
- **Risks/study notes:** Detects incorrect offset persistence across frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/thp`
- **Purpose:** THP (Nintendo) video decode regression set.
- **Key config/symbols:** Nonstandard TB `524288/15712911`, 608x320, long frame hash run.
- **Dependencies/integration:** THP demux/decoder.
- **Risks/study notes:** Timing rational and long sequence stress both parser and decode stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiertex-seq`
- **Purpose:** Tiertex `.seq` container decode reference with interleaved video+audio.
- **Key config/symbols:** Stream 0 video 256x128; stream 1 mono PCM 22050; many alternating packets.
- **Dependencies/integration:** Tiertex demux, audio/video sync.
- **Risks/study notes:** End section with zeroed audio hashes tests silence/padding behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-fax-g3`
- **Purpose:** TIFF Fax G3 decode baseline.
- **Key config/symbols:** 2464x3248 monochrome-like raw output hash.
- **Dependencies/integration:** TIFF decoder + CCITT G3 decompression.
- **Risks/study notes:** Bit-order/run-length edge cases in fax codecs are frequent regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-fax-g3s`
- **Purpose:** TIFF Fax G3 (stripped/variant) decode equivalence.
- **Key config/symbols:** Same hash as `tiff-fax-g3`.
- **Dependencies/integration:** Alternate G3 decode path.
- **Risks/study notes:** Validates variant handling consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-lzw-rgbaf32le`
- **Purpose:** TIFF LZW decode baseline for float RGBA.
- **Key config/symbols:** 8x8, `rgbaf32le`, hash.
- **Dependencies/integration:** TIFF LZW + float pixel decode.
- **Risks/study notes:** Float exactness and predictor interactions matter.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-lzw-rgbf32le`
- **Purpose:** TIFF LZW decode baseline for float RGB.
- **Key config/symbols:** 8x8, `rgbf32le`.
- **Dependencies/integration:** TIFF LZW RGB float path.
- **Risks/study notes:** Channel count/packing differences vs RGBA path.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-uncompressed-rgbaf32le`
- **Purpose:** TIFF uncompressed float RGBA equivalence reference.
- **Key config/symbols:** Same hash as LZW RGBA variant.
- **Dependencies/integration:** Uncompressed TIFF float path.
- **Risks/study notes:** Confirms compression-independence of decoded pixels.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-uncompressed-rgbf32le`
- **Purpose:** TIFF uncompressed float RGB equivalence reference.
- **Key config/symbols:** Same hash as LZW RGB variant.
- **Dependencies/integration:** Uncompressed float RGB decode.
- **Risks/study notes:** Baseline for comparing compressed variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-zip-rgbaf32le`
- **Purpose:** TIFF ZIP decode baseline for float RGBA.
- **Key config/symbols:** Hash matches other RGBA float variants.
- **Dependencies/integration:** Deflate/ZIP path in TIFF decoder.
- **Risks/study notes:** Compression backend differences should not alter float output.

### `sources/multimedia/ffmpeg/tests/ref/fate/tiff-zip-rgbf32le`
- **Purpose:** TIFF ZIP decode baseline for float RGB.
- **Key config/symbols:** Hash matches RGB float counterparts.
- **Dependencies/integration:** TIFF ZIP RGB float decode.
- **Risks/study notes:** Good cross-check for codec-independent decode fidelity.

### `sources/multimedia/ffmpeg/tests/ref/fate/time_base`
- **Purpose:** Hash sentinel for time_base utility behavior.
- **Key config/symbols:** Single MD5-like digest.
- **Dependencies/integration:** AV time-base math/utilities.
- **Risks/study notes:** Indicates any behavioral output drift in associated test executable.

### `sources/multimedia/ffmpeg/tests/ref/fate/timecode`
- **Purpose:** Detailed functional reference for timecode helpers (validation, init, parse/format, SMPTE/MPEG/drop-frame).
- **Key config/symbols:** `check_frame_rate`, `from_components`, `make_string`, `adjust_ntsc`, `smpte_roundtrip`.
- **Dependencies/integration:** `libavutil/timecode` APIs.
- **Risks/study notes:** Drop-frame and field-bit paths are especially error-prone; this file is a key contract map.

### `sources/multimedia/ffmpeg/tests/ref/fate/timefilter`
- **Purpose:** Numeric output reference for timefilter convergence behavior.
- **Key config/symbols:** Bracketed triples/quads showing evolving estimates/errors.
- **Dependencies/integration:** timefilter algorithm in AV sync utilities.
- **Risks/study notes:** Float outputs can shift with algorithm tweaks; tolerance policy should be explicit.

### `sources/multimedia/ffmpeg/tests/ref/fate/timestamp`
- **Purpose:** API behavior reference for timestamp string/time conversions.
- **Key config/symbols:** `av_ts_make_string`, `av_ts2str`, `av_ts_make_time_string`, `NOPTS`, boundary int64 values.
- **Dependencies/integration:** AV timestamp formatting helpers.
- **Risks/study notes:** Critical for logging/debug tooling correctness and overflow-safe formatting.

### `sources/multimedia/ffmpeg/tests/ref/fate/tmv`
- **Purpose:** TMV demux/decode reference with multiplexed video/audio.
- **Key config/symbols:** Video TB `184/11029`, audio TB `1/22058`, interleaved packet hashes.
- **Dependencies/integration:** TMV container parser + rawvideo/PCM decode.
- **Risks/study notes:** Non-integer cadence and stream interleave make sync regressions visible.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion1-15`
- **Purpose:** TrueMotion1 decode regression corpus (variant 15).
- **Key config/symbols:** 320x168, long frame hash sequence with repeated tail patterns.
- **Dependencies/integration:** TrueMotion1 decoder.
- **Risks/study notes:** Tail repeats check stable freeze-frame behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion1-24`
- **Purpose:** TrueMotion1 secondary sample (variant 24).
- **Key config/symbols:** 144x160, SAR `2/1`, 16 frames.
- **Dependencies/integration:** Decoder handling of sample aspect ratio metadata.
- **Risks/study notes:** SAR propagation and small-frame edge behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion2`
- **Purpose:** TrueMotion2 decode reference sequence.
- **Key config/symbols:** 320x240, 30-frame hashes.
- **Dependencies/integration:** TrueMotion2 decoder.
- **Risks/study notes:** Good medium-length regression set for motion/predictor changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion2rt-high`
- **Purpose:** TrueMotion2RT high-quality variant decode baseline.
- **Key config/symbols:** 208x232, single-frame hash.
- **Dependencies/integration:** TrueMotion2RT decoder profile handling.
- **Risks/study notes:** Single-frame tests are sensitive but narrow; combine with low/mid refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion2rt-low`
- **Purpose:** TrueMotion2RT low-quality variant baseline.
- **Key config/symbols:** Same geometry as high, different hash.
- **Dependencies/integration:** Decoder quality-mode paths.
- **Risks/study notes:** Confirms mode-dependent decode differences are preserved.

### `sources/multimedia/ffmpeg/tests/ref/fate/truemotion2rt-mid`
- **Purpose:** TrueMotion2RT mid-quality variant baseline.
- **Key config/symbols:** 208x196, single hash.
- **Dependencies/integration:** Mid-profile decode path.
- **Risks/study notes:** Dimension and profile variance coverage complement high/low files.

### `sources/multimedia/ffmpeg/tests/ref/fate/ts-demux`
- **Purpose:** Rich `ffprobe`-style MPEG-TS demux reference (packets + stream/format metadata).
- **Key config/symbols:** Reordered video PTS/DTS (B-frames), multiple AC3 streams with language tags, `MPEGTS Stream ID` side data, CPB properties.
- **Dependencies/integration:** MPEG-TS demuxer, parser, side-data export, ffprobe printers.
- **Risks/study notes:** High-signal integration test for timestamp ordering, missing `pos=N/A`, stream metadata correctness, and multi-program/audio handling.

