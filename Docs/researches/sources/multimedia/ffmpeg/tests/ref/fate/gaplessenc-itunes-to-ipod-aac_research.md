# Research: sources/multimedia/ffmpeg/tests/ref/fate/gaplessenc-itunes-to-ipod-aac

Source group: `group-023655-ce9267f5641d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/gapless-mp3-side-data`
- **Purpose:** Golden reference for MP3 gapless handling with explicit `Skip Samples` side data.
- **Key signals:** First packet carries `skip_samples=1105`; tail packets carry `discard_padding=303` and `discard_padding=1152`; stream reports `mp3`, `44100 Hz`, stereo, `time_base=1/14112000`, `nb_read_packets=595`.
- **Integration role:** Validates demux/decode timestamping plus propagation of encoder delay/padding metadata into packet side data.
- **Risks:** Very sensitive to timestamp rounding, packetization shifts, or side-data policy changes.
- **Study note:** Trace MP3 gapless fields through demuxer/decoder path and compare how start/end trimming are split across final packets.

### `sources/multimedia/ffmpeg/tests/ref/fate/gaplessenc-itunes-to-ipod-aac`
- **Purpose:** Reference for AAC gapless behavior when remuxing/encoding iTunes-style input for iPod-compatible AAC.
- **Key signals:** Initial packet has negative PTS/DTS (`-1024`, `KD_`), most packet durations are `1024`, last packet duration is `960`; `nb_read_packets=102`, `nb_read_frames=101`.
- **Integration role:** Confirms priming/trailing sample accounting survives container/encoder pipeline.
- **Risks:** Breakage from AAC priming rules, edit-list handling, or muxer timestamp normalization.
- **Study note:** Compare packet timeline vs decoded frame timeline to see where encoder delay is absorbed.

### `sources/multimedia/ffmpeg/tests/ref/fate/gaplessenc-pcm-to-mov-aac`
- **Purpose:** Reference for PCM→MOV/AAC gapless encode path.
- **Key signals:** Initial negative packet (`pts=-1024`), final packet duration `816`; stream `duration_ts=529200` (`12.0s`), `nb_read_packets=518`, `nb_read_frames=517`.
- **Integration role:** Regression check for MOV AAC priming/padding metadata and trimmed decode duration.
- **Risks:** AAC frame-boundary rounding and MOV metadata changes can alter end packet duration.
- **Study note:** Focus on how final short packet corresponds to total desired sample count.

### `sources/multimedia/ffmpeg/tests/ref/fate/gaplessinfo-itunes1`
- **Purpose:** Verifies iTunes gapless metadata interpretation on a longer sample.
- **Key signals:** Stream starts at `start_pts=2112`; first decoded frame has `nb_samples=960` at `pts=2112`, then mostly `1024`; `nb_read_packets=1264`, `nb_read_frames=1262`.
- **Integration role:** Checks decoder-level trimming from iTunes priming/padding info.
- **Risks:** Off-by-one frame/sample regressions in edit-list or gapless info parsing.
- **Study note:** The `2112` offset is the core invariant to preserve.

### `sources/multimedia/ffmpeg/tests/ref/fate/gaplessinfo-itunes2`
- **Purpose:** Short-duration companion to `gaplessinfo-itunes1`.
- **Key signals:** Same `start_pts=2112`, same first-frame `nb_samples=960`, shorter timeline (`duration_ts=105472`, `2.391655s`), `nb_read_packets=103`, `nb_read_frames=101`.
- **Integration role:** Ensures gapless logic is stable for short assets (where edge effects are common).
- **Risks:** Short clips expose boundary bugs in priming/padding math.
- **Study note:** Compare against itunes1 to isolate duration-dependent behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-color`
- **Purpose:** Decoded-frame hash baseline for color GIF path.
- **Key signals:** `rawvideo`, `217x217`, `tb=1/10`, constant decoded frame byte size (`188356`) with per-frame CRC evolution.
- **Integration role:** Protects GIF decode + color conversion determinism.
- **Risks:** Palette/dither/composition algorithm changes will shift CRCs broadly.
- **Study note:** Good canary for “visually minor but bitwise significant” decode changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-deal`
- **Purpose:** GIF decode/composition timing reference for the `deal` sample.
- **Key signals:** `rawvideo`, `430x181`, `tb=12/109`; later frames repeat identical CRC (`0x8fd40670`) across many timestamps.
- **Integration role:** Verifies handling of repeated/held frames and disposal timing.
- **Risks:** Misinterpreting frame delay/disposal can change repeated-frame run length.
- **Study note:** Repeated hashes indicate intentional visual hold, not missing decode work.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-demux`
- **Purpose:** Packet-level GIF demux reference (not decoded rawvideo frames).
- **Key signals:** `codec_id=gif`, `480x360`, `tb=1/100`; variable packet durations (`2/4/5`) and sizes; explicit packet hash per entry.
- **Integration role:** Guards timestamp/duration extraction from GIF frame delays in demux.
- **Risks:** Delay rounding or demux flag behavior changes can invalidate many lines.
- **Study note:** Distinguish this from decode tests; here packet timing is the primary contract.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-disposal-background`
- **Purpose:** Regression for GIF disposal method “background”.
- **Key signals:** `rawvideo`, `72x36`, `tb=1/2`, 5 decoded frame CRCs.
- **Integration role:** Ensures compositor clears regions correctly between frames.
- **Risks:** Disposal bugs often only affect a subset of frames; hashes catch that.
- **Study note:** Small dimensions make it a targeted logic test, not a stress/perf case.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-disposal-restore`
- **Purpose:** Regression for GIF disposal method “restore to previous”.
- **Key signals:** `rawvideo`, `468x60`, `tb=1/1`; 3 frames, with second frame duration `2`.
- **Integration role:** Verifies buffer snapshot/restore behavior in compositor.
- **Risks:** Stateful frame-buffer bugs are easy to introduce in refactors.
- **Study note:** Check frame 3 hash if investigating restore-semantics regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/gif-gray`
- **Purpose:** Grayscale decode baseline for GIF sample.
- **Key signals:** `rawvideo`, `480x360`, `tb=1/100`, constant frame size (`691200`) with per-frame hashes.
- **Integration role:** Confirms gray output path and GIF timing/composition remain stable.
- **Risks:** Pixel-format conversion tweaks can silently break this without obvious visual failures.
- **Study note:** Some hashes repeat at different timestamps, reflecting expected scene/state recurrence.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-bgr4_byte`
- **Purpose:** GIF encoder packet baseline from `bgr4_byte` input.
- **Key signals:** `codec_id=gif`, `217x217`, `tb=1/10`; first packet large, later packets variable size/hash, with `F=0x0` on subsequent packets.
- **Integration role:** Checks deterministic encoder output for low-bit BGR input format.
- **Risks:** Palette generation/compression heuristics can shift sizes+CRCs.
- **Study note:** Compare with `gifenc-rgb4_byte` to isolate channel-order effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-bgr8`
- **Purpose:** GIF encoder baseline from `bgr8` input.
- **Key signals:** Similar packetized pattern to other gifenc refs, with fixed expected packet sizes/hashes per frame index.
- **Integration role:** Guards bgr8 conversion + palette + LZW output determinism.
- **Risks:** Any color quantization or local/global palette policy change will fan out.
- **Study note:** This file matches `gifenc-pal8`, which is an important equivalence check.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-gray`
- **Purpose:** GIF encoder baseline for grayscale input.
- **Key signals:** Generally smaller packet sizes than color variants; fixed per-frame size/hash map.
- **Integration role:** Validates grayscale encode path and compression behavior.
- **Risks:** Grayscale palette handling changes can alter almost every packet hash.
- **Study note:** Useful when debugging quantizer behavior independent of RGB channel mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-pal8`
- **Purpose:** GIF encoder baseline for paletted (`pal8`) input.
- **Key signals:** Content is effectively identical to `gifenc-bgr8` reference.
- **Integration role:** Confirms paletted input path produces same encoded stream as equivalent bgr8 pipeline.
- **Risks:** Palette passthrough vs rebuild logic regressions will break this parity.
- **Study note:** Treat bgr8/pal8 match as a deliberate invariant.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-rgb4_byte`
- **Purpose:** GIF encoder baseline from `rgb4_byte` input.
- **Key signals:** Packet timeline mirrors `bgr4_byte` structurally but hashes differ.
- **Integration role:** Ensures channel-order-sensitive conversion path is correct.
- **Risks:** RGB/BGR swizzle bugs often only surface in these paired tests.
- **Study note:** Diff against `gifenc-bgr4_byte` is a focused diagnostic for byte-order issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/gifenc-rgb8`
- **Purpose:** GIF encoder baseline from `rgb8` input.
- **Key signals:** Per-frame packet size/hash expectations across full sequence.
- **Integration role:** Validates rgb8 input handling through encoder and palette workflow.
- **Risks:** Same as bgr8, plus channel-order mapping risks.
- **Study note:** Compare against `gifenc-bgr8` for color-order regression triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/gsm-ms`
- **Purpose:** Decode reference for Microsoft GSM variant to PCM.
- **Key signals:** Output `pcm_s16le`, mono, `8000 Hz`, `tb=1/8000`; frames mostly `320` samples (`640` bytes PCM each).
- **Integration role:** Guards GSM-MS decoder correctness and framing.
- **Risks:** Decoder state/packet parsing bugs manifest as cascading CRC mismatches.
- **Study note:** Fixed frame duration makes timestamp drift easy to detect.

### `sources/multimedia/ffmpeg/tests/ref/fate/gsm-toast`
- **Purpose:** Decode reference for GSM “toast” format to PCM.
- **Key signals:** `pcm_s16le` mono `8kHz`; starts with short `64`-sample frame, then mostly `160`, ends with `96`.
- **Integration role:** Verifies parser handles non-uniform edge framing and tail truncation.
- **Risks:** Edge-frame handling regressions at stream start/end are common.
- **Study note:** First/last frame durations are the critical invariants here.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-3386`
- **Purpose:** H.264 decode regression sample (likely tied to issue/bug 3386).
- **Key signals:** `rawvideo` output, `1440x1080`, `sar=4/3`, `tb=1/25`, constant frame byte size `2332800`, 47 hashed frames.
- **Integration role:** Protects decode correctness and ordering for this specific bitstream class.
- **Risks:** H.264 parser/DPB changes can alter output even when playback seems acceptable.
- **Study note:** Good high-resolution canary for subtle decode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-afd`
- **Purpose:** Verifies extraction of H.264 Active Format Description (AFD) side data.
- **Key signals:** Each frame has `side_data_type=Active format description` with `active_format=14`; coded `1440x1088` with `crop_bottom=8`; stream reports display `1440x1080`.
- **Integration role:** Ensures side-data propagation and crop metadata consistency across frames.
- **Risks:** Side-data plumbing or crop metadata refactors can silently drop AFD.
- **Study note:** Repetition across many frames indicates AFD persistence is expected, not per-frame variability.

