# Research: sources/multimedia/ffmpeg/tools/target_dec_fate.list

Source group: `group-023684-4f9b95bfb188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tools/target_dec_fate.list`
- **Purpose:** Manifest of decoder fuzz regression cases: `sample-path -> target_dec_*_fuzzer` pairs.
- **Important symbols/config:** Left field encodes issue bucket + testcase name (`clusterfuzz-testcase...`), right field is exact tool binary name. `#`-prefixed lines are disabled/ignored by the runner.
- **Dependencies:** Consumed by `target_dec_fate.sh`; entries must match built tool names under `tools/`.
- **Integration role:** Acts as a curated replay set for known OSS-Fuzz findings and minimized reproducers across many codecs.
- **Risks:** Drift risk (tool renamed/removed), stale or non-public testcase IDs, duplicate testcase mapped to multiple fuzzers (intentional but easy to misread).
- **Study notes:** Large concentration on `aac_fixed`, `dirac`, `hevc`, `h264`, `wavpack` indicates historically high crash/churn areas.

## `sources/multimedia/ffmpeg/tools/target_dec_fate.sh`
- **Purpose:** End-to-end helper to download testcase corpus, build required decoder fuzzers, and replay all listed cases.
- **Important symbols/config:** `LIST=target_dec_fate.list`; environment guard `grep 'CONFIG_OSSFUZZ 0' ../config.h` rejects non-ossfuzz-style builds; `wget` download by extracted testcase ID.
- **Dependencies:** POSIX shell, `sed`, `grep`, `wget`, `make`; FFmpeg tree layout (`tools/` + parent build dir).
- **Integration role:** Operational bridge between static manifest and executable validation run.
- **Risks:** Uses simplistic parsing and unquoted expansions in some spots; no dedup of `TOOLS` can overbuild; download URL dependency can fail or change.
- **Study notes:** Disabled tests are detected by `ISSUE_NUM` containing `#`; existing downloaded files are reused to support incremental reruns.

## `sources/multimedia/ffmpeg/tools/target_dec_fuzzer.c`
- **Purpose:** Generic targeted decoder libFuzzer harness parameterized at compile time per codec.
- **Important symbols/config:** `FFMPEG_DECODER`/`FFMPEG_CODEC` select codec; `FUZZ_TAG` splits pseudo-container packets; `maxiteration=8096`; extensive per-codec `maxpixels/maxsamples` throttling; optional parser path via fuzzed flags.
- **Dependencies:** `libavcodec`, `libavformat`, `libavutil` internals (`FFCodec`, codec list, parser APIs, dict opts, buffer allocation hooks).
- **Integration role:** Core decode fuzzing engine used to generate many `target_dec_*_fuzzer` binaries and exercised by FATE-style testcase replay.
- **Risks:** Complex state space and many codec-specific branches can hide dead paths; internal API coupling (`FFCodec`, `codec_internal.h`) is brittle across refactors; resource-limit tuning can mask some deep bugs.
- **Study notes:** Tail 1024-byte control block mutates codec context/options/extradata; custom `get_buffer2` path stresses DR1 alloc behavior and FFV1 special allocation.

## `sources/multimedia/ffmpeg/tools/target_dem_fuzzer.c`
- **Purpose:** Demuxer-focused libFuzzer harness using custom AVIO read/seek over fuzzed bytes.
- **Important symbols/config:** `IOContext`, `io_read`, `io_seek`, `interrupt_cb`; `maxiteration=8096`, `maxblocks=50000`; optional compile-time fixed demuxer via `FFMPEG_DEMUXER`.
- **Dependencies:** `libavformat` demux/open/read APIs, `libavcodec` packet type, bytestream helpers.
- **Integration role:** Isolates container parsing/stream probing/read loop behavior independent of decoder execution.
- **Risks:** `IO_FLAT` compile-time behavior changes seek semantics substantially; fuzzed filename extension trick can alter format selection unpredictably; interrupt logic is crucial for loop-heavy demuxers (e.g., HLS).
- **Study notes:** Last 2048 bytes carry control metadata (filename, seekability, buffer size, pseudo-filesize, interrupt counter), enabling structured format exploration.

## `sources/multimedia/ffmpeg/tools/target_enc_fuzzer.c`
- **Purpose:** Targeted video encoder fuzz harness (2024), modeled after decoder fuzzer patterns.
- **Important symbols/config:** Compile-time `FFMPEG_ENCODER`; `encode()` wraps send/receive loop; tail 1024-byte control block sets width/height/rates/GOP/pix_fmt/options.
- **Dependencies:** `libavcodec` encode APIs plus codec internals (`FFCodec`, `codec_list`).
- **Integration role:** Exercises encoder initialization and packetization paths for individual encoders, complementing decode fuzzing coverage.
- **Risks:** Video-only early return leaves non-video encoders uncovered by this harness; frame payload filling is simplistic and may underexplore format-specific semantics.
- **Study notes:** Per-codec option mutation currently explicit for FFV1 (`coder/context/slicecrc`), suggesting an extensibility point for more encoder-specific knobs.

## `sources/multimedia/ffmpeg/tools/target_swr_fuzzer.c`
- **Purpose:** Fuzzes `libswresample` conversion setup and execution.
- **Important symbols/config:** Fixed sample format/layout arrays; `SWR_CH_MAX=32`; tail 128-byte config mutates rates/formats/layout/output sample count/CPU flags.
- **Dependencies:** `libswresample`, `libavutil` channel layout and sample helpers.
- **Integration role:** Dedicated coverage of resampling/rematrixing logic outside codec/container stacks.
- **Risks:** Uses bounded but potentially large allocations from fuzzed sample counts; conversion result (`count`) is not validated, so semantic regressions may pass silently.
- **Study notes:** Guards against explosion with `in_sample_nb/out_sample_nb <= 1,000,000`; input/output buffers are packed via `av_samples_fill_arrays`.

## `sources/multimedia/ffmpeg/tools/target_sws_fuzzer.c`
- **Purpose:** Fuzzes `libswscale` context initialization and one-shot scaling.
- **Important symbols/config:** `alloc_plane/free_plane`, `mapres()` nonlinear size mapping, scaler flag mask validation (rejects multiple scaler kernels), tail 128-byte control block.
- **Dependencies:** `libswscale`, `libavutil` image/pixfmt/opt APIs.
- **Integration role:** Stress-tests pixel-format conversion and scaling parameter handling independently from decoder pipelines.
- **Risks:** Accepts fuzzed pixel formats by index; unusual combinations can fail fast and reduce deep execution; only full-frame `sws_scale` path is covered (TODO slices).
- **Study notes:** Resolution mapping biases toward practical bounds while still exploring extremes; explicit `alphablend=none` pins one mode.

## `sources/multimedia/ffmpeg/tools/trasher.c`
- **Purpose:** Corrupts bytes in-place in a file with pseudo-random bursts (or zeroing mode).
- **Important symbols/config:** LCG RNG (`ran()`), args: `<filename> <count> <maxburst> <seed>`; negative `maxburst` forces fixed-size zero overwrites.
- **Dependencies:** Standard C file I/O (`fopen/fseek/ftell/fwrite`).
- **Integration role:** Utility to generate damaged media inputs for robustness testing.
- **Risks:** No fsync/error checks on writes; assumes file size fits `int`; deterministic corruption can still miss edge structures without domain-aware mutation.
- **Study notes:** Seeded RNG makes corruption reproducible for bug replay.

## `sources/multimedia/ffmpeg/tools/uncoded_frame.c`
- **Purpose:** Builds a filtergraph and writes raw (uncoded) frames directly to output devices/muxers supporting uncoded-frame APIs.
- **Important symbols/config:** `Stream` struct (`mux/stream/sink`), `create_sink()`, `av_write_uncoded_frame_query`, `av_interleaved_write_uncoded_frame`.
- **Dependencies:** `libavfilter`, `libavdevice`, `libavformat`, `libavcodec` codec-id helpers.
- **Integration role:** Example/diagnostic tool connecting lavfi outputs to sink devices without encoding.
- **Risks:** Shares one mux across multiple streams when only one output device is given; device capability mismatch surfaces late; mutates CLI output spec string in-place (`strchr` split).
- **Study notes:** Supports either one device for all graph outputs or one device per output stream; validates graph connectivity before run loop.

## `sources/multimedia/ffmpeg/tools/unwrap-diff`
- **Purpose:** Reflows wrapped diff text into line-oriented diff-like form.
- **Important symbols/config:** `tr '\n' '\001'` sentinel trick, two `sed` passes to insert separators/spaces, then restore newlines.
- **Dependencies:** POSIX `tr` + `sed`.
- **Integration role:** Small text-processing helper for patch readability workflows.
- **Risks:** Uses control char sentinel and regex heuristics; can mis-handle unusual binary/control content.
- **Study notes:** Designed for convenience, not a structured parser.

## `sources/multimedia/ffmpeg/tools/venc_data_dump.c`
- **Purpose:** Decodes a stream and prints `AV_FRAME_DATA_VIDEO_ENC_PARAMS` side-data (QP/block-level metadata).
- **Important symbols/config:** `process_frame()` callback, `DecodeContext` from `decode_simple.h`, decoder opts include `export_side_data=venc_params`.
- **Dependencies:** Local decode helper (`decode_simple.h` + `ds_open/ds_run/ds_free`), `libavcodec`, `libavformat`, `libavutil/video_enc_params`.
- **Integration role:** Inspection/debug utility for encoder-parameter side-data produced/propagated through decode.
- **Risks:** Assumes side-data layout validity from decoder path; minimal argument validation (`argc<=3` only).
- **Study notes:** Prints frame index, global QP, delta QP matrix entries, and per-block geometry/delta_qp when available.

## `sources/multimedia/ffmpeg/tools/yuvcmp.c`
- **Purpose:** Compares two raw YUV420 frame streams and reports per-pixel and macroblock differences.
- **Important symbols/config:** Modes via argv token contains `pixelcmp`/`blockdump`; optional frame skip; tracks MB damage mask for Y/U/V.
- **Dependencies:** Unix file APIs (`open/read/lseek/fcntl`), assumes planar 4:2:0 layout.
- **Integration role:** Regression/debug tool for visual output comparisons at raw frame level.
- **Risks:** Format is hardcoded to YUV420 (no stride/header handling); uses platform-specific `F_NOCACHE`; loop exits on first damaged frame (`die=1`) so later frames are not analyzed.
- **Study notes:** `blockdump` prints side-by-side 16x16 luma block hex values with inline mismatch markers.

## `sources/multimedia/ffmpeg/tools/zmqsend.c`
- **Purpose:** Sends one command payload to a ZMQ endpoint (REQ socket) and prints reply; companion for FFmpeg `zmq/azmq` filters.
- **Important symbols/config:** CLI options `-b` bind/connect address, `-i` input file or stdin; message buffered with `AVBPrint`.
- **Dependencies:** `libzmq`, FFmpeg `libavutil` logging/memory/bprint, getopt.
- **Integration role:** Non-interactive command injector for runtime filter control in FFmpeg pipelines.
- **Risks:** Reads entire input into memory (no streaming); strict REQ/REP flow can block if peer protocol differs.
- **Study notes:** Default endpoint `tcp://localhost:5555`; prints raw responder text.

## `sources/multimedia/ffmpeg/tools/zmqshell.py`
- **Purpose:** Interactive shell for repeatedly sending lavfi commands over ZMQ.
- **Important symbols/config:** `LavfiCmd` subclass of `cmd.Cmd`; `--bind-address/-b`; REQ socket with `send_string/recv_string`.
- **Dependencies:** Python 3 stdlib (`argparse`, `cmd`, `logging`, `sys`) + `pyzmq`.
- **Integration role:** Developer ergonomics layer over `zmqsend` for iterative live filter tuning/testing.
- **Risks:** No timeout/retry handling on recv; abrupt `sys.exit` on `EOF`; assumes remote REP server availability.
- **Study notes:** Good for manual command experimentation against running `zmq/azmq` filter graphs.

