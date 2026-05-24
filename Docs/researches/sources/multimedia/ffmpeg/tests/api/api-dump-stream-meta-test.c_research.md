# Research: sources/multimedia/ffmpeg/tests/api/api-dump-stream-meta-test.c

Source group: `group-023629-3284cafde367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/api/.gitignore`
- **Purpose:** Ignores generated API test executables matching `/*-test` in this directory.
- **Important config:** Single pattern anchors at this folder root; avoids accidentally committing built test binaries.
- **Integration role:** Works with `tests/api/Makefile` targets that emit `*-test$(EXESUF)`.
- **Risks:** Pattern is broad for any file ending in `-test`; intentional for this test directory.
- **Study notes:** Confirms these API tests are built artifacts, not source-controlled outputs.

### `sources/multimedia/ffmpeg/tests/api/Makefile`
- **Purpose:** Declares and builds FFmpeg API test programs conditionally by codec/features.
- **Important symbols/config:** `APITESTPROGS-*`, `ENCDEC/DEMDEC/ALLYES` feature gates, `HAVE_THREADS`, `CPPFLAGS += -DTEST`, `CFLAGS += -Umain`, `testclean` cleanup rule.
- **Dependencies:** Links each `%-test.o` against `$(FF_DEP_LIBS)` and extra FFmpeg libs.
- **Integration role:** Hooks these tests into FFmpeg’s build/test system; only builds tests supported by current configuration.
- **Risks:** Feature-gated tests silently skip when deps/codecs are off; can hide coverage gaps.
- **Study notes:** `-Umain` suggests reuse of code that may define `main` via shared test scaffolding patterns.

### `sources/multimedia/ffmpeg/tests/api/api-band-test.c`
- **Purpose:** Validates `AV_CODEC_CAP_DRAW_HORIZ_BAND` behavior by comparing full-frame decode bytes with bytes reconstructed via `draw_horiz_band`.
- **Important symbols/config:** Globals `slice_byte_buffer`, `draw_horiz_band_called`; callback `draw_horiz_band`; checksum compare via `av_adler32_update`.
- **Dependencies:** `libavformat` demuxing, `libavcodec` decode API (`send_packet`/`receive_frame`), `libavutil/imgutils`, pixel format descriptors.
- **Integration role:** API regression test for slice callback correctness and data equivalence.
- **Risks:** Multiple early returns skip centralized cleanup (resource leaks in failing paths); global state makes test non-reentrant/thread-unsafe.
- **Study notes:** Forces `ctx->thread_count = 1` to keep callback behavior deterministic.

### `sources/multimedia/ffmpeg/tests/api/api-dump-stream-meta-test.c`
- **Purpose:** Exercises stream/frame metadata exposure and metadata-update event signaling during decode.
- **Important symbols/config:** `dump_stream_meta()`, `av_dict_get_string`, `AVSTREAM_EVENT_FLAG_METADATA_UPDATED`, timestamp prints via `av_ts2str`.
- **Dependencies:** `libavformat` stream metadata, `libavcodec` decode pipeline, `libavutil/timestamp`.
- **Integration role:** Confirms metadata surfaces at stream and frame levels and can change mid-stream.
- **Risks:** Requires exactly one stream (`nb_streams > 1` is treated as error); strict `main` check expects function to end with `AVERROR_EOF`.
- **Study notes:** Good reference for handling `event_flags` and clearing metadata-updated flag after processing.

### `sources/multimedia/ffmpeg/tests/api/api-enc-parser-test.c`
- **Purpose:** End-to-end encoder+parser test: encode two frames, then verify parser frame boundary detection in bulk and split-input modes.
- **Important symbols/config:** `encode_frames`, `parse_once`, `parse_stream`; garbage preamble test (`no PSC`); compares `bulk_data` vs `split_data`.
- **Dependencies:** `libavcodec` encoder APIs, parser APIs (`av_parser_init/parse2`), pixel format discovery/config.
- **Integration role:** Validates parser robustness to chunked input and deterministic parser output equivalence.
- **Risks:** Assumes parser exists for chosen encoder codec ID; uses byte-comparison invariants that may be sensitive to codec/bitstream changes.
- **Study notes:** Useful minimal example for parser flushing (`parse2(..., NULL, 0, ...)`) and safe handling when parser consumes zero bytes.

### `sources/multimedia/ffmpeg/tests/api/api-flac-test.c`
- **Purpose:** Round-trip FLAC test: synthesize PCM frames, encode to FLAC, decode immediately, and compare reconstructed raw audio.
- **Important symbols/config:** `NUMBER_OF_AUDIO_FRAMES=200`; `generate_raw_frame`; `init_encoder/init_decoder`; tests multiple channel layouts and sample rates.
- **Dependencies:** `libavcodec` FLAC encoder/decoder, `libavutil/channel_layout`, sample format utilities.
- **Integration role:** Regression coverage for FLAC encode/decode API compatibility across layout/rate combinations.
- **Risks:** Many early-return paths before unified cleanup; decode/encode timing assumptions may fail for unusual codec buffering behavior.
- **Study notes:** Demonstrates direct encoder→decoder packet piping without container muxing.

### `sources/multimedia/ffmpeg/tests/api/api-h264-slice-test.c`
- **Purpose:** Tests H.264 slice-thread decoding by feeding grouped NAL units and emitting MD5 per decoded frame.
- **Important symbols/config:** `MAX_SLICES`, `FF_THREAD_SLICE`, `AV_CODEC_FLAG2_CHUNKS`, `decode()` checksum formatter/header output.
- **Dependencies:** `libavcodec` H.264 decoder, `libavutil/hash` (MD5), endian helper `av_be2ne16`, pthread-enabled FFmpeg build for thread checks.
- **Integration role:** Validates slice-thread activation and deterministic frame checksum output for known input stream fragments.
- **Risks:** Hardcoded frame metadata in printed header (`352x288`, SAR/timebase) may mismatch arbitrary inputs; input format is custom length-prefixed NAL stream.
- **Study notes:** Good example of chunked packet decode and post-decode raw-plane hashing.

### `sources/multimedia/ffmpeg/tests/api/api-h264-test.c`
- **Purpose:** Basic H.264 decode API test producing per-frame timing and Adler-32 checksum output.
- **Important symbols/config:** `video_decode_example`; packet->frame decode loop; fallback PTS assignment when missing.
- **Dependencies:** `libavformat` demux + stream selection, `libavcodec` decoder API, `libavutil/imgutils` and `timestamp`.
- **Integration role:** Serves as a canonical decode smoke test and output-stability probe (checksum + timestamps).
- **Risks:** Early error returns can bypass cleanup; artificial PTS injection (`i`) may diverge from true timing semantics.
- **Study notes:** Shows EOF drain pattern: send `NULL` packet once demuxing ends.

### `sources/multimedia/ffmpeg/tests/api/api-seek-test.c`
- **Purpose:** Verifies seek correctness by comparing frame CRCs from seeked decode windows against baseline full-pass CRC/PTS map.
- **Important symbols/config:** Globals `pts_array/crc_array`; `add_crc_to_array`, `compare_crc_in_array`; iterative seek ranges from CLI `[start,end)` in steps of `100`.
- **Dependencies:** `libavformat` seeking (`av_seek_frame`), `libavcodec` decode + flush, `libavutil/adler32` and image buffer copy.
- **Integration role:** Regression coverage for demux/decode seek reproducibility.
- **Risks:** Seek units are raw timestamps with no timebase normalization; heavy nested loops can be slow; global mutable state is not thread-safe.
- **Study notes:** Explicitly video-only (`TODO` for audio); requires packets with valid PTS.

### `sources/multimedia/ffmpeg/tests/api/api-threadmessage-test.c`
- **Purpose:** Stress-tests `AVThreadMessageQueue` with multiple sender/receiver threads, random flushes, and frame payload cleanup semantics.
- **Important symbols/config:** `struct message { AVFrame *frame; int magic; }`, `MAGIC` guard, queue free callback `free_frame`, macros `SPAWN_THREADS`/`WAIT_THREADS`.
- **Dependencies:** `libavutil/threadmessage`, frame/memory/dict APIs, pthreads (`pthread_create/join`), internal thread header include.
- **Integration role:** Concurrency/API behavior test for queue send/recv/flush/error propagation under contention.
- **Risks:** Nondeterministic execution due to `rand()` usage; uses non-public header `libavutil/thread.h`; flushes intentionally drop in-flight messages.
- **Study notes:** Demonstrates queue-level termination signaling via `av_thread_message_queue_set_err_send/recv` with `AVERROR_EOF`.

