# Research: sources/multimedia/ffmpeg/libavformat/tests/fifo_muxer.c

Source group: `group-023580-ef1d113a4118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/tests/.gitignore`
- **Purpose:** Ignores locally built test executables in this directory (`id3v2`, `fifo_muxer`, `imf`, `movenc`, `noproxy`, `rtmpdh`, `seek`, `srtp`, `url`, `seek_utils`).
- **Important config:** Leading `/` anchors ignore patterns to this directory only.
- **Dependencies/Integration:** Tied to FFmpeg test binary names produced by build system.
- **Risks:** If test binary names change, stale artifacts may appear as untracked files.

## `sources/multimedia/ffmpeg/libavformat/tests/fifo_muxer.c`
- **Purpose:** Self-contained test harness for FFmpeg’s FIFO pseudo-muxer behavior (recovery, queue overflow, drop policy, flush/trailer handling).
- **Important symbols/config:**
  - `FIFO_TEST` + direct include of `libavformat/fifo.c` to override normal linkage.
  - `FailingMuxerPacketData` encodes per-packet simulated failures/sleeps.
  - `ff_fifo_test_muxer` (`FFOutputFormat`) is an internal test muxer.
  - Test cases in `tests[]` drive options like `attempt_recovery`, `queue_size`, `drop_pkts_on_overflow`.
- **Dependencies:** `libavformat` muxing API, internal fifo implementation, interrupt checks, time utilities.
- **Integration role:** Verifies FIFO muxer semantics without external media files; checks producer blocking vs dropping and recovery retries.
- **Risks:** Relies on internal include/link assumptions; timing-based overflow test can be flaky on slow/loaded systems.

## `sources/multimedia/ffmpeg/libavformat/tests/id3v2.c`
- **Purpose:** Reads ID3v2 tags from an MP3 and prints raw tag keys/values (without normal metadata key remapping).
- **Important symbols/config:**
  - `s->debug |= AV_FDEBUG_ID3V2` enables ID3 debug behavior.
  - Calls internal `ff_id3v2_read(...)` and `ff_id3v2_free_extra_meta(...)`.
  - Custom log callback `log_to_stdout`.
- **Dependencies:** `avformat` I/O context, dictionary iteration, internal ID3v2 parser.
- **Integration role:** Debug/validation tool for ID3 parser behavior and raw metadata extraction.
- **Risks:** Uses internal `ff_` API (not stable public API); expects valid input file path and MP3-compatible ID3 layout.

## `sources/multimedia/ffmpeg/libavformat/tests/imf.c`
- **Purpose:** Tests IMF CPL and AssetMap parsing plus IMF URI/path classification helpers.
- **Important symbols/config:**
  - Directly includes `imf_cpl.c` and `imfdec.c` internals.
  - Embedded XML fixtures: `cpl_doc`, malformed CPL docs, `asset_map_doc`.
  - Assertions via `test_cpl_parsing`, `test_asset_map_parsing`, `test_path_type_functions`, and `test_cpl_from_doc`.
  - Expected locator table `ASSET_MAP_EXPECTED_LOCATORS`.
- **Dependencies:** libxml2 DOM parsing (`xmlReadMemory`), IMF internal parsing structs (`FFIMFCPL`, `IMFAssetLocatorMap`), UUID/timecode helpers.
- **Integration role:** Regression coverage for IMF playlist/asset parsing correctness and cleanup behavior on parse failures.
- **Risks:** Very fixture-coupled; direct internal includes increase fragility when internals change.

## `sources/multimedia/ffmpeg/libavformat/tests/movenc.c`
- **Purpose:** Extensive regression test generator for MOV/MP4/ISMV muxer edge cases, especially fragmented outputs.
- **Important symbols/config:**
  - Core state: `ctx`, `opts`, synthetic packet timing (`video_dts`, `audio_dts`, `duration`, `bframes`).
  - Output validation via MD5 (`io_write`, `close_out`) and `check(...)` fault counter.
  - Mux options exercised heavily: `movflags` variants (`frag_keyframe`, `empty_moov`, `delay_moov`, `dash`, `frag_discont`, `cmaf`, `negative_cts_offsets`), `use_editlist`, `avoid_negative_ts`, `fragment_index`, `frag_duration`.
  - Tests warning paths via temporary log callback.
- **Dependencies:** `libavformat` muxing APIs, custom `AVIOContext`, MD5 utility, packet/stream setup.
- **Integration role:** High-value behavioral regression suite for fragment sequencing, edit-list behavior, discontinuous fragments, VFR, manual flushes, timed ID3.
- **Risks:** Complex global mutable state; timing/math assumptions are subtle; failures can be hard to localize without per-case isolation.

## `sources/multimedia/ffmpeg/libavformat/tests/noproxy.c`
- **Purpose:** Exercises host matching logic for `no_proxy` patterns.
- **Important symbols/config:** Calls `ff_http_match_no_proxy(pattern, host)` across null, comma/space lists, wildcard, suffix forms.
- **Dependencies:** `libavformat/network.h` internal matcher.
- **Integration role:** Quick behavioral sanity test for proxy bypass rules.
- **Risks:** Output-only test (no strict assertions); interpretation depends on manual/expected output comparison.

## `sources/multimedia/ffmpeg/libavformat/tests/rtmpdh.c`
- **Purpose:** Validates Diffie-Hellman operations used by RTMP handshake code.
- **Important symbols/config:**
  - Includes internal `rtmpdh.c`.
  - `test_random_shared_secret()` checks two generated peers derive identical secrets.
  - `test_ref_data()` checks deterministic private/public/shared key vectors.
- **Dependencies:** FFmpeg DH helpers (`ff_dh_*`), big-number helper `bn_hex2bn`, network init.
- **Integration role:** Crypto correctness regression for RTMP DH key generation and shared-secret derivation.
- **Risks:** Direct internal crypto API coupling; any primitive/backend change may require vector updates.

## `sources/multimedia/ffmpeg/libavformat/tests/seek.c`
- **Purpose:** CLI test tool to stress demuxer seek behavior by repeatedly seeking and reading packets.
- **Important symbols/config:**
  - Args: `-seekforw`, `-seekback`, `-frames`, `-duration`, `-fastseek`, plus passthrough format options.
  - Uses `avformat_seek_file` with varying stream targets and timestamps.
  - Pretty-printers `ret_str` and `ts_str` normalize output.
- **Dependencies:** `avformat_open_input`, stream info discovery, read/seek APIs, timebase rescaling.
- **Integration role:** Diagnostic harness for seek correctness across files/streams and seek flags.
- **Risks:** Mostly observational output (not strict pass/fail checks); behavior varies with demuxer/index quality.

## `sources/multimedia/ffmpeg/libavformat/tests/seek_utils.c`
- **Purpose:** Unit-style checks for `ff_rescale_interval` edge behavior.
- **Important symbols/config:** Three fixed test cases rescaling `[ts_min, ts, ts_max]` between rationals; returns nonzero on mismatch.
- **Dependencies:** Internal `libavformat/demux.h` (`ff_rescale_interval`), rational helpers.
- **Integration role:** Guards interval-rescale math used by seeking internals.
- **Risks:** Narrow case coverage; internal API dependency.

## `sources/multimedia/ffmpeg/libavformat/tests/srtp.c`
- **Purpose:** Validates SRTP encrypt/decrypt for multiple cipher/auth suites and RTP/RTCP samples.
- **Important symbols/config:**
  - Test vectors for `AES_CM_128_HMAC_SHA1_80`, `_32`, and alias `SRTP_AES128_CM_HMAC_SHA1_32`.
  - `test_decrypt` verifies known packet vectors; `test_encrypt` round-trips arbitrary decrypted payload.
  - Uses `SRTPContext` lifecycle: `ff_srtp_set_crypto`, `ff_srtp_encrypt/decrypt`, `ff_srtp_free`.
- **Dependencies:** SRTP and RTP internals (`srtp.h`, `rtpdec.h`), static packet fixtures.
- **Integration role:** Regression coverage for SRTP suite handling, auth tag lengths, RTP vs RTCP packet processing.
- **Risks:** Fixture-based; limited to covered suites/packet shapes.

## `sources/multimedia/ffmpeg/libavformat/tests/url.c`
- **Purpose:** Exercises URL decomposition, absolute URL resolution, and URL splitting utilities (including DOS/native path differences).
- **Important symbols/config:**
  - `test_decompose` calls `ff_url_decompose` and prints component spans.
  - `test` calls `ff_make_absolute_url2` with DOS/non-DOS modes and `ff_make_absolute_url`; includes in-place buffer test.
  - RFC 3986 reference cases included for resolution behavior.
  - `test2` checks `av_url_split`.
- **Dependencies:** `libavformat/url.h`, `avformat` error helpers, `config.h` (`HAVE_DOS_PATHS`).
- **Integration role:** Broad regression matrix for parser/resolver behavior across HTTP/file/UNC/drive paths and tricky dot segments.
- **Risks:** Mostly print-based validation except explicit mismatch exits; platform path semantics can differ.

