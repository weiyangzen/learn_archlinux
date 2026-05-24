# Research: sources/multimedia/ffmpeg/libavcodec/tests/bitstream_template.c

Source group: `group-023464-9bd4c6982eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/tests/.gitignore`
- **Purpose:** Ignores locally built test executables in this directory.
- **Important symbols/configuration:** One leading-slash entry per binary (`/apv`, `/avcodec`, `/snowenc`, etc.), scoped to this folder.
- **Dependencies:** Build system naming of test targets must match these entries.
- **Integration role:** Keeps generated test binaries out of VCS diffs during local/test builds.
- **Risks:** If new test binaries are added but not listed, repo can get noisy with untracked artifacts.
- **Study notes:** Good quick index of expected standalone test programs under `libavcodec/tests`.

### `sources/multimedia/ffmpeg/libavcodec/tests/apv.c`
- **Purpose:** Validates APV entropy coding/decoding logic against spec-like reference implementations and old/new decoder behavior.
- **Important symbols/configuration:** `apv_read_vlc_spec`, `apv_write_vlc_spec`, local old `apv_entropy_decode_block`, randomized block generation, exhaustive 20-bit VLC input sweep for `k=0..5`.
- **Dependencies:** `apv_decode.h`, `apv_dsp.h`, `put_bits.h`, `apv_entropy.c` (included directly to access internal symbols), `AVLFG` RNG.
- **Integration role:** Regression guard for APV entropy parser correctness, bit-consumption parity, and state evolution consistency.
- **Risks:** Heavy test space (`2^20 * 6` cases) can be slow; random test path depends on seed (seed is logged for repro); direct `.c` include couples test tightly to internals.
- **Study notes:** Focus on DC/AC state updates (`prev_dc`, `prev_k_dc`, `prev_k_level`) and bounds checks for coefficient/run validity.

### `sources/multimedia/ffmpeg/libavcodec/tests/av1_levels.c`
- **Purpose:** Checks AV1 level inference for size/framerate, bitrate+tier, and tile limits.
- **Important symbols/configuration:** Static vectors `test_sizes`, `test_bitrate`, `test_tiles`; `CHECK` macro asserting `level->level_idx`.
- **Dependencies:** `ff_av1_guess_level()` and `AV1LevelDescriptor` from `av1_levels.h`.
- **Integration role:** Prevents silent behavior drift in AV1 level selection heuristics/tables.
- **Risks:** Table-driven tests can miss edge cases between listed values; floating framerate comparisons rely on function internals.
- **Study notes:** Useful map of expected level index transitions for common UHD/8K and tiered bitrate scenarios.

### `sources/multimedia/ffmpeg/libavcodec/tests/avcodec.c`
- **Purpose:** Structural sanity test over all registered codecs and internal metadata consistency.
- **Important symbols/configuration:** `priv_data_size_wrong()`, `ARRAY_CHECK` macro for sentinel-terminated arrays, callback-type validation via `FFCodec.cb_type`, capability cross-checks.
- **Dependencies:** Public and internal codec APIs: `av_codec_iterate`, `ffcodec()`, `AVCodecDescriptor`, `AVOption`, many capability flags.
- **Integration role:** Catches invalid codec declarations (type/fields/callbacks/capabilities/descriptor mismatch) at startup-time test.
- **Risks:** Tight coupling to internal `FFCodec` layout/flags; failures can occur when introducing new internal callback types or flag semantics.
- **Study notes:** This is a policy test for codec metadata contracts, not encode/decode bitstream behavior.

### `sources/multimedia/ffmpeg/libavcodec/tests/avpacket.c`
- **Purpose:** Exercises `AVPacket` lifecycle and error paths for oversized operations.
- **Important symbols/configuration:** `setup_side_data_entry`, `initializations`, tests for `av_packet_clone`, `av_grow_packet`, `av_new_packet`, `av_packet_from_data`.
- **Dependencies:** `libavcodec/avcodec.h`, `libavutil/mem.h`, error helpers.
- **Integration role:** Guards packet API behavior and boundary checks around integer-limit sizes.
- **Risks:** Uses literal string as packet payload source; partial coverage (focused on a few functions and large-size failures).
- **Study notes:** Good quick reference for expected “too large” behavior: APIs should return error, not success.

### `sources/multimedia/ffmpeg/libavcodec/tests/bitstream_be.c`
- **Purpose:** Builds/runs cached bitstream reader test in big-endian bit order mode.
- **Important symbols/configuration:** Solely includes `bitstream_template.c` without `BITSTREAM_LE`.
- **Dependencies:** Template test implementation.
- **Integration role:** One half of dual-endianness coverage.
- **Risks:** Behavior entirely inherited from template; wrapper itself has no local assertions.
- **Study notes:** Compare with `bitstream_le.c` to see how compile-time mode selection is done.

### `sources/multimedia/ffmpeg/libavcodec/tests/bitstream_le.c`
- **Purpose:** Builds/runs cached bitstream reader test in little-endian bit order mode.
- **Important symbols/configuration:** Defines `BITSTREAM_LE` before including `bitstream_template.c`.
- **Dependencies:** Template test implementation and LE-specific compile paths in bitstream/put_bits code.
- **Integration role:** Complements BE variant to validate endian-conditional logic.
- **Risks:** Same template-coupling risks; failures may be mode-specific and easy to miss without both binaries.
- **Study notes:** Minimal wrapper pattern intentionally keeps logic centralized in template.

### `sources/multimedia/ffmpeg/libavcodec/tests/bitstream_template.c`
- **Purpose:** Fuzz-style randomized equivalence test for `BitstreamContext` read APIs by round-tripping into `PutBitContext`.
- **Important symbols/configuration:** `enum Op` operation mix, `SIZE=157`, optional CLI seed, asserts on peek/read equivalence, final byte-for-byte `buf` vs `dst`.
- **Dependencies:** `bitstream.h`, `put_bits.h`, `AVLFG`, assertions.
- **Integration role:** Broad semantic consistency check across many read variants (`read`, `read_nz`, signed, align, apply_sign, 63/64-bit reads).
- **Risks:** Random op scheduling can make triage noisy without captured seed; extensive stderr logging may be verbose.
- **Study notes:** Strongly validates cursor movement and sign-handling semantics, not just decoded values.

### `sources/multimedia/ffmpeg/libavcodec/tests/cabac.c`
- **Purpose:** End-to-end CABAC encode/decode self-test using local encoder helpers and FFmpeg decoder functions.
- **Important symbols/configuration:** `CABACTestContext`, `put_cabac`, `put_cabac_bypass`, `put_cabac_terminate`, `SIZE=10240`, state array.
- **Dependencies:** `cabac_functions.h`, direct include of `cabac.c`, `put_bits`, `AVLFG`.
- **Integration role:** Regression coverage for bypass, context-coded, and terminate symbol handling.
- **Risks:** Comment notes `flush_put_bits` path is “wrong” in encoder terminate helper; direct internal include increases fragility.
- **Study notes:** Useful to understand CABAC renormalization flow via `low/range` updates and outstanding bit handling.

### `sources/multimedia/ffmpeg/libavcodec/tests/celp_math.c`
- **Purpose:** Validates core CELP math helpers (scalar/dot products and fixed-point log2 helper).
- **Important symbols/configuration:** `IsAlmostEqual`, checks `ff_scalarproduct_float_c`, `ff_dot_product`, `ff_log2_q15` for powers of two.
- **Dependencies:** `celp_math.h`, float DSP/math utilities, assertions.
- **Integration role:** Low-level arithmetic correctness guard for speech/audio codec math primitives.
- **Risks:** Narrow test vectors; tolerances and expected constants are handpicked and not exhaustive.
- **Study notes:** `ff_log2_q15` expectation includes `(1<<2)` bias term, important when reading its fixed-point convention.

### `sources/multimedia/ffmpeg/libavcodec/tests/codec_desc.c`
- **Purpose:** Verifies codec descriptor table ordering and lookup consistency.
- **Important symbols/configuration:** Iteration via `avcodec_descriptor_next`; checks for sorted `id`, `get(id)` and `get_by_name(name)` identity.
- **Dependencies:** `codec_desc.h` descriptor APIs.
- **Integration role:** Protects descriptor registry integrity and lookup invariants.
- **Risks:** Only validates descriptor layer; does not validate codec implementation linkage beyond descriptor identity.
- **Study notes:** Simple but high-value guard against table maintenance errors.

### `sources/multimedia/ffmpeg/libavcodec/tests/dct.c`
- **Purpose:** Comprehensive DCT/IDCT correctness and optional speed benchmark across reference, generic, and arch-specific implementations.
- **Important symbols/configuration:** `fdct_tab`/`idct_tab`, architecture includes, `NB_ITS`/`NB_ITS_SPEED`, permutation handling, `dct_error`, `idct248_error`, CLI flags (`-i`, `-4`, `-t`).
- **Dependencies:** Many codec DSP components (`dct`, `idctdsp`, `fdctdsp`, faan/xvid/prores paths), CPU feature detection, timing utilities.
- **Integration role:** Cross-implementation regression and performance sanity for transform kernels used by many codecs.
- **Risks:** Complex thresholds and mode-dependent tolerances; config-dependent code paths can hide issues when components are disabled.
- **Study notes:** Distinguishes spec-quality vs accepted-nonspec implementations via `nonspec` flag and per-test error criteria.

### `sources/multimedia/ffmpeg/libavcodec/tests/golomb.c`
- **Purpose:** Round-trip test for unsigned/signed Exp-Golomb encode/decode variants.
- **Important symbols/configuration:** `COUNT=8191`, `SIZE=COUNT*4`, macros `EXTEND`/`EXTEND_L`, checks `get_ue_golomb`, `get_ue_golomb_long`, `get_se_golomb`.
- **Dependencies:** `get_bits`, `put_bits`, `golomb`, `put_golomb`, allocated temp buffer.
- **Integration role:** Ensures bit-level coding helpers remain decode-compatible and correct for extended values.
- **Risks:** Fixed-size buffer sizing assumes coded data fits; coverage emphasizes sequential values.
- **Study notes:** Uses `show_bits`/`show_bits_long` only for debug context in failure messages.

### `sources/multimedia/ffmpeg/libavcodec/tests/h264_levels.c`
- **Purpose:** Validates H.264 level inference across geometry, framerate, DPB frames, bitrate/profile, and combined real-world profiles.
- **Important symbols/configuration:** Large case tables (`test_sizes`, `test_framerate`, `test_dpb`, `test_bitrate`, `test_all`), `CHECK` macro with nullable-level handling.
- **Dependencies:** `ff_h264_guess_level()` and `H264LevelDescriptor`.
- **Integration role:** Regression lock on level decision logic tied to Annex A constraints and profile-dependent bitrate caps.
- **Risks:** Table-driven: edge conditions outside listed points may still regress; expected values encode policy decisions.
- **Study notes:** `level_idc` value `0` is treated as “no valid level found”.

### `sources/multimedia/ffmpeg/libavcodec/tests/h265_levels.c`
- **Purpose:** Validates HEVC level guessing with profile/tier effects, frame size, DPB, bitrate, slices, and tiles.
- **Important symbols/configuration:** PTL fixtures (`profile_main`, `profile_main_12`, etc.), `test_*` vectors including large 64-bit bitrate overflow guards, `CHECK` macro.
- **Dependencies:** `h265_profile_level.h`, `ff_h265_guess_level`, `ff_h265_get_profile`.
- **Integration role:** Protects complex HEVC level logic where profile constraints and tier significantly affect outcome.
- **Risks:** Correctness depends on PTL fixture fidelity; subtle constraint flags can change effective CPB factors.
- **Study notes:** Includes explicit tests for high-tier vs main-tier level shifts and >32-bit arithmetic safety.

### `sources/multimedia/ffmpeg/libavcodec/tests/hashtable.c`
- **Purpose:** Unit test for generic hashtable API behavior with tiny fixed-capacity table.
- **Important symbols/configuration:** `ff_hashtable_alloc/set/get/delete/freep`, key `uint8_t`, value `uint64_t`, capacity `3`.
- **Dependencies:** `libavcodec/hashtable.h`, assertions.
- **Integration role:** Verifies basic API contracts: failure modes, overwrite semantics, full-table handling, delete behavior.
- **Risks:** Does not test collision-heavy distributions or variable-size key/value edge cases.
- **Study notes:** Confirms “update existing key” still succeeds when table is otherwise full.

### `sources/multimedia/ffmpeg/libavcodec/tests/htmlsubtitles.c`
- **Purpose:** Exercises HTML-to-ASS subtitle markup conversion on malformed/ambiguous tag inputs.
- **Important symbols/configuration:** `test_cases[]` with guillemets, broken nesting, atypical `<br>` forms; uses `ff_htmlmarkup_to_ass`.
- **Dependencies:** Direct include of `htmlsubtitles.c`, `AVBPrint`.
- **Integration role:** Parser robustness smoke test for subtitle text sanitization/conversion.
- **Risks:** No expected-output assertions; mainly detects crashes/errors, not semantic regressions in exact rendered output.
- **Study notes:** Useful corpus for fuzz seed expansion around tag boundary/tokenization logic.

### `sources/multimedia/ffmpeg/libavcodec/tests/jpeg2000dwt.c`
- **Purpose:** Tests JPEG2000 DWT encode/decode round-trips for 5/3 integer, 9/7 integer, and 9/7 float transforms.
- **Important symbols/configuration:** `MAX_W=256`, random borders/decomposition levels, `test_dwt`/`test_dwtf`, per-type error thresholds, `FF_DWT_MAX_DECLVLS`.
- **Dependencies:** Direct include `jpeg2000dwt.c`, `ff_jpeg2000_dwt_init`, `ff_dwt_encode/decode`, `AVLFG`.
- **Integration role:** Validates transform invertibility/accuracy under varied window sizes and decomposition settings.
- **Risks:** Randomized borders can skip invalid regions silently (`continue`); threshold-based acceptance allows bounded loss for 9/7 variants.
- **Study notes:** Integer 9/7 path applies pre-scaling (`I_PRESHIFT`) to emulate dequantized fixed-point conditions.

### `sources/multimedia/ffmpeg/libavcodec/tests/mathops.c`
- **Purpose:** Verifies integer square root helper behavior over full `u in [0,65535]`.
- **Important symbols/configuration:** Checks `ff_sqrt(u*u)==u` and `ff_sqrt(u*u-1)==u-1` for `u>0`.
- **Dependencies:** `libavcodec/mathops.h`.
- **Integration role:** Basic arithmetic primitive regression check used by codec internals.
- **Risks:** Focused solely on sqrt identity around perfect squares; broader mathops API not covered.
- **Study notes:** Good edge coverage near boundary transitions between consecutive integer roots.

### `sources/multimedia/ffmpeg/libavcodec/tests/mjpegenc_huffman.c`
- **Purpose:** Tests optimal JPEG Huffman code-length generation, including skewed and saturated distributions.
- **Important symbols/configuration:** Direct include of `mjpegenc_huffman.c`, `check_lengths()`, expected `len_counts` fixtures, validates prefix-tree feasibility and weighted length optimality.
- **Dependencies:** internal `mjpegenc_huffman_compute_bits`, assertions/macros.
- **Integration role:** Protects entropy coding table generation correctness for MJPEG encoder.
- **Risks:** Relies on fixed expected totals; implementation changes that preserve optimality but alter tie-break ordering may require fixture updates.
- **Study notes:** Stronger than smoke tests: checks ordering, completeness, validity, and exact coding cost.

### `sources/multimedia/ffmpeg/libavcodec/tests/mpeg12framerate.c`
- **Purpose:** Verifies MPEG-1/2 frame-rate matching and extension numerator/denominator selection.
- **Important symbols/configuration:** `TEST_MATCH` and `TEST_EXACT` macros, base table checks, perturbation checks, clamping at representable min/max.
- **Dependencies:** `ff_mpeg12_find_best_frame_rate`, `ff_mpeg12_frame_rate_tab`, rational math helpers.
- **Integration role:** Ensures frame-rate signaling logic remains standards-compatible and stable.
- **Risks:** Integer stepping tests may miss some pathological rationals.
- **Study notes:** Explicitly documents representable range assumptions (max `240`, min `24000/32032`).

### `sources/multimedia/ffmpeg/libavcodec/tests/rangecoder.c`
- **Purpose:** End-to-end range coder encode/decode test for two termination schemes (`version 0/1`).
- **Important symbols/configuration:** `rac_check_termination`, `SIZE=1240`, repeated passes (`p<1024`), state init via `ff_build_rac_states`.
- **Dependencies:** `rangecoder.h`, `AVLFG`, logging/error codes.
- **Integration role:** Regression guard for symbol coding correctness, termination detection, and bytestream length accounting.
- **Risks:** Randomized corpus may obscure deterministic minimal reproducer unless pass/version logged (it is).
- **Study notes:** Versioned termination semantics are explicitly tested for decoder-size-aware vs self-terminating mode.

### `sources/multimedia/ffmpeg/libavcodec/tests/snowenc.c`
- **Purpose:** Tests Snow codec spatial DWT/IDWT paths (5/3 and 9/7), reconstruction error, and derived visual-weight behavior.
- **Important symbols/configuration:** Includes `snowenc.c` internals, fixed `width/height=256`, `spatial_decomposition_count/type`, thresholds (`exact` for 5/3, `<=20` for 9/7).
- **Dependencies:** Snow internal transforms (`ff_spatial_dwt`, `ff_spatial_idwt`), RNG, math/memory utils.
- **Integration role:** Internal algorithm validation for Snow wavelet transform correctness and characteristics.
- **Risks:** Direct inclusion of encoder internals; mixed diagnostic output and tests; tolerance-based acceptance for lossy transform.
- **Study notes:** Second half computes impulse-response-like error metrics and prints candidate `visual_weight` table data for analysis.

