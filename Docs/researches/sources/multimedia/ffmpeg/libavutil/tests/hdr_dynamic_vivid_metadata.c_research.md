# Research: sources/multimedia/ffmpeg/libavutil/tests/hdr_dynamic_vivid_metadata.c

Source group: `group-023600-e352116f0dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavutil/tests/.gitignore`
- **Purpose:** Ignores built test executables in `libavutil/tests/`.
- **Important symbols/configuration:** One entry per test binary (e.g., `/aes`, `/channel_layout`, `/sha`), rooted to this directory.
- **Dependencies & integration role:** Build-system hygiene; keeps generated test artifacts out of VCS diffs.
- **Risks & study notes:** If new tests are added without entries, repo status gets noisy; list is a quick index of expected test programs.

## `sources/multimedia/ffmpeg/libavutil/tests/adler32.c`
- **Purpose:** Verifies Adler-32 implementation and optionally benchmarks it.
- **Important symbols/configuration:** `LEN=7001`, deterministic data pattern, expected checksum `0x50e6e508`, `-t` enables timer loop.
- **Dependencies & integration role:** Uses `av_adler32_update`, `av_log`, `timer.h`; acts as correctness+microperf smoke test.
- **Risks & study notes:** Single vector only; timing mode is synthetic and platform-sensitive.

## `sources/multimedia/ffmpeg/libavutil/tests/aes.c`
- **Purpose:** Tests AES encrypt/decrypt correctness (known vectors) and stress/perf behavior.
- **Important symbols/configuration:** `rkey/rpt/rct` vectors, `av_aes_init`, `av_aes_crypt`, PRNG-driven loop under `-t`.
- **Dependencies & integration role:** Depends on `aes`, `lfg`, `mem`, `log`, `timer`; validates both API correctness and repeated round-trip safety.
- **Risks & study notes:** Error reporting in stress loop logs mismatches but continues; coverage is mainly 128-bit key path.

## `sources/multimedia/ffmpeg/libavutil/tests/aes_ctr.c`
- **Purpose:** Validates AES-CTR API with fixed and random key/IV flows.
- **Important symbols/configuration:** Static `plain/encrypted/fixed_iv/fixed_key`, chunked encrypt/decrypt with random chunk sizes, two modes (`i=0` random key, `i=1` fixed vector).
- **Dependencies & integration role:** Uses `av_aes_ctr_*`, `lfg`, random seed helpers; checks stream-cipher continuity across fragmented calls.
- **Risks & study notes:** Uses `av_get_random_seed()` for test key generation (explicitly non-production); only one fixed ciphertext reference.

## `sources/multimedia/ffmpeg/libavutil/tests/audio_fifo.c`
- **Purpose:** Exercises `AVAudioFifo` behavior across formats and operations.
- **Important symbols/configuration:** `TestStruct` matrix over U8/S16/FLT and planar variants, helper routines for write/read/peek/peek_at/drain, `MAX_CHANNELS=32`.
- **Dependencies & integration role:** Includes `audio_fifo.c` directly (white-box style), relies on sample-format utilities and endianness config.
- **Risks & study notes:** Tied to internal struct fields (`afifo->nb_samples`, etc.); useful for understanding planar/interleaved memory layout checks.

## `sources/multimedia/ffmpeg/libavutil/tests/avstring.c`
- **Purpose:** Functional tests for string/path helpers.
- **Important symbols/configuration:** Exercises `av_get_token`, `av_append_path_component`, `av_strnstr`, `av_strireplace` with many edge-case literals.
- **Dependencies & integration role:** Uses `avstring`, `common`, `mem`; validates parser/escaping semantics.
- **Risks & study notes:** Mostly print-based assertions; good corpus for tokenization corner cases.

## `sources/multimedia/ffmpeg/libavutil/tests/base64.c`
- **Purpose:** Tests Base64 encode/decode correctness, bounds, and error detection; optional timing.
- **Important symbols/configuration:** `test_encode_decode`, fixed reference pairs, decode-to-NULL syntax check, invalid char injection (`'%'`), `-t` benchmark loops.
- **Dependencies & integration role:** Uses `base64`, `common`, `timer`; canonical API regression test.
- **Risks & study notes:** Buffer-size behavior is explicitly tested for truncation/write-limit paths.

## `sources/multimedia/ffmpeg/libavutil/tests/blowfish.c`
- **Purpose:** Verifies Blowfish ECB/CBC/in-place behavior and standard variable-key vectors.
- **Important symbols/configuration:** Large NIST-style vector tables (`plaintext_l/r`, `ciphertext_l/r`, `variable_key`), helper `test_blowfish`.
- **Dependencies & integration role:** Uses `av_blowfish_init/crypt/crypt_ecb`; cryptographic correctness gate.
- **Risks & study notes:** Exits on first mismatch; broad vector coverage but no perf testing.

## `sources/multimedia/ffmpeg/libavutil/tests/bprint.c`
- **Purpose:** Tests `AVBPrint` growth modes and formatting helpers.
- **Important symbols/configuration:** `bprint_pascal()` generates deterministic output volume; tests unlimited/limited/automatic/count-only and `av_bprint_strftime`.
- **Dependencies & integration role:** Includes `bprint.c` internally plus `avassert`; validates length accounting and truncation semantics.
- **Risks & study notes:** Some output length expectations are architecture-dependent (automatic buffer mode).

## `sources/multimedia/ffmpeg/libavutil/tests/buffer.c`
- **Purpose:** Broad API test for refcounted buffers and buffer pools.
- **Important symbols/configuration:** Custom free callbacks, pool alloc/free callbacks, `av_buffer_make_writable`, `av_buffer_realloc`, OOM via `av_max_alloc(1)`.
- **Dependencies & integration role:** Uses `buffer.h`, `mem.h`; integration test for memory ownership/refcount transitions.
- **Risks & study notes:** OOM tests rely on global allocator cap side effects; good reference for expected writable/refcount lifecycle.

## `sources/multimedia/ffmpeg/libavutil/tests/camellia.c`
- **Purpose:** Camellia correctness test for 128/192/256-bit keys plus CBC round-trip.
- **Important symbols/configuration:** Fixed `Key/rct/rpt` vectors, `kbits[]`, static IV string `"HALLO123HALLO123"`.
- **Dependencies & integration role:** Uses `av_camellia_alloc/init/crypt`; regression guard for block and CBC modes.
- **Risks & study notes:** Single-block vectors dominate; CBC check is round-trip not external vector comparison.

## `sources/multimedia/ffmpeg/libavutil/tests/cast5.c`
- **Purpose:** Validates CAST5 known vectors, million-iteration stress vector, and CBC-like API path.
- **Important symbols/configuration:** `Key` lengths 128/80/40 bits, `rct/rct2`, long loop (`1,000,000` iterations), `av_cast5_crypt2` with IV.
- **Dependencies & integration role:** Uses `cast5`, `log`, `mem`; strong deterministic regression for key schedule + repeated transforms.
- **Risks & study notes:** Runtime can be heavier due to million-iteration section; failure reporting is byte-level.

## `sources/multimedia/ffmpeg/libavutil/tests/channel_layout.c`
- **Purpose:** Comprehensive channel-layout API consistency and parsing test suite.
- **Important symbols/configuration:** Macro `CMP_BPRINT_AND_NONBPRINT` checks `_bprint` and non-`bprint` equivalence; tests native/custom/ambisonic layouts, retyping, index/channel/string conversions.
- **Dependencies & integration role:** Depends on `channel_layout`, `bprint`, `error`, `mem`; serves as authoritative behavior matrix for layout parsing/description logic.
- **Risks & study notes:** Macro-heavy and large; useful as a spec-like executable documentation for layout edge cases.

## `sources/multimedia/ffmpeg/libavutil/tests/color_utils.c`
- **Purpose:** Tests transfer functions and EOTF/inverse EOTF behavior across TRCs.
- **Important symbols/configuration:** `fuzzy_equal`, `TEST_EOTF` macro, SMPTE428 reference vectors, monotonicity and round-trip checks over luminance ranges.
- **Dependencies & integration role:** Uses `csp`, `pixdesc/pixfmt`, math helpers; validates color science primitives used by video pipelines.
- **Risks & study notes:** Floating tolerance based; strict monotonic checks can expose subtle numeric regressions.

## `sources/multimedia/ffmpeg/libavutil/tests/cpu.c`
- **Purpose:** Reports and validates CPU flag detection/parsing behavior.
- **Important symbols/configuration:** Arch-specific `cpu_flag_tab`, options `-c` (force caps) and `-t` (thread string), prints raw vs effective flags.
- **Dependencies & integration role:** Uses `cpu.h`, `avstring`, and arch-specific helpers (AArch64/RISCV); integration surface for runtime dispatch capability handling.
- **Risks & study notes:** Output varies by platform and build flags; mainly diagnostic, not strict pass/fail except parse sanity.

## `sources/multimedia/ffmpeg/libavutil/tests/cpu_init.c`
- **Purpose:** Detects data races in one-time CPU flag initialization.
- **Important symbols/configuration:** Two pthreads call `av_get_cpu_flags()` concurrently; compares results.
- **Dependencies & integration role:** Uses `cpu.h` + `thread.h`; targeted concurrency regression check.
- **Risks & study notes:** Minimal stress (two threads once); still effective for obvious init race bugs.

## `sources/multimedia/ffmpeg/libavutil/tests/crc.c`
- **Purpose:** Verifies multiple CRC polynomial/table variants on deterministic input.
- **Important symbols/configuration:** `p[7][3]` table holds type, polynomial label, expected output label; buffer fill `i + i*i`.
- **Dependencies & integration role:** Uses `av_crc_get_table` and `av_crc`; quick integrity test for CRC backend tables.
- **Risks & study notes:** Program prints results but does not enforce expected values with return code.

## `sources/multimedia/ffmpeg/libavutil/tests/des.c`
- **Purpose:** Exercises DES internals and public API, including Monte-Carlo-like checks.
- **Important symbols/configuration:** Includes `des.c` directly; tests `gen_roundkeys`, `des_encdec`, `av_des_*`, CBC/ECB bulk path via `run_test`.
- **Dependencies & integration role:** Depends on internal DES implementation, timer/time utilities; strong regression coverage across modes and random round-trips.
- **Risks & study notes:** Uses `rand()` seeded with current time; some test portions are stochastic.

## `sources/multimedia/ffmpeg/libavutil/tests/detection_bbox.c`
- **Purpose:** Validates detection bounding-box metadata allocation/access/side-data APIs.
- **Important symbols/configuration:** `av_detection_bbox_alloc`, `av_get_detection_bbox`, classification fields, source field, frame side-data creation.
- **Dependencies & integration role:** Uses `detection_bbox`, `frame`, `mem`; checks metadata layout assumptions and frame attachment behavior.
- **Risks & study notes:** Mostly smoke tests; pointer-consistency check guards struct offset regressions.

## `sources/multimedia/ffmpeg/libavutil/tests/dict.c`
- **Purpose:** Tests dictionary parsing/serialization, iteration, and flag semantics.
- **Important symbols/configuration:** Includes `dict.c` directly, custom `dict_iterate()` cross-checks against `av_dict_get(...IGNORE_SUFFIX)`, separator/escape permutations.
- **Dependencies & integration role:** Uses dictionary internals and memory helpers; behavioral regression suite for option-like key/value parsing.
- **Risks & study notes:** Strong focus on escaping and ownership flags (`DONT_STRDUP_*`, `APPEND`, `DONT_OVERWRITE`).

## `sources/multimedia/ffmpeg/libavutil/tests/display.c`
- **Purpose:** Checks display matrix rotation/flip utilities.
- **Important symbols/configuration:** Includes `display.c`; tests set/get rotation at `90` and `-45`, horizontal/vertical flips.
- **Dependencies & integration role:** Validates matrix helper correctness used by metadata-driven display transforms.
- **Risks & study notes:** No numeric tolerance checks beyond printed values; mostly demonstrative regression.

## `sources/multimedia/ffmpeg/libavutil/tests/encryption_info.c`
- **Purpose:** Tests allocation, clone, side-data serialization/deserialization for encryption metadata.
- **Important symbols/configuration:** Helpers compare deep equality for `AVEncryptionInfo` and linked `AVEncryptionInitInfo`; asserts on sizes/fields/order.
- **Dependencies & integration role:** Uses `encryption_info`, `avassert`, `mem`; ensures DRM/crypto side-data round-trip fidelity.
- **Risks & study notes:** Assertion-driven; failures abort immediately, making it strict and deterministic.

## `sources/multimedia/ffmpeg/libavutil/tests/error.c`
- **Purpose:** Verifies mapping from error codes to string tags/descriptions.
- **Important symbols/configuration:** Includes `error.c`; `tag_list` built from macro tables, iterates known entries and generic `-0..-255`.
- **Dependencies & integration role:** Internal coverage for `av_err2str` and error table completeness.
- **Risks & study notes:** Depends on internal arrays; platform strerror behavior may affect some tags.

## `sources/multimedia/ffmpeg/libavutil/tests/eval.c`
- **Purpose:** Stress-tests expression parser/evaluator with valid/invalid syntax and many functions.
- **Important symbols/configuration:** Large `exprs[]` corpus (math, control flow, NaN/INF, unit suffixes), constants `PI/E`, optional `-t` timing.
- **Dependencies & integration role:** Uses `eval.h`, `libm`, timers; executable corpus for expression language behavior.
- **Risks & study notes:** Prints failures but continues for many cases; helpful as language semantics reference.

## `sources/multimedia/ffmpeg/libavutil/tests/fifo.c`
- **Purpose:** Exercises generic FIFO read/write/peek/grow plus callback-based APIs.
- **Important symbols/configuration:** `CBState`, `read_cb/write_cb`, randomized operation sizes with `AV_FIFO_FLAG_AUTO_GROW`.
- **Dependencies & integration role:** Uses `fifo`, `lfg`, random seed; validates both direct and callback transfer correctness.
- **Risks & study notes:** Randomized section logs seed on failure, aiding reproducibility.

## `sources/multimedia/ffmpeg/libavutil/tests/file.c`
- **Purpose:** Tests file mapping and logging-level offset behavior for errors.
- **Important symbols/configuration:** Includes `file.c`; custom log callback tracks `last_log_level`; checks `av_file_map` success/failure paths.
- **Dependencies & integration role:** Validates low-level file utility and its error reporting contract.
- **Risks & study notes:** Default path is `"file.c"`; execution context must contain target file or pass explicit path.

## `sources/multimedia/ffmpeg/libavutil/tests/film_grain_params.c`
- **Purpose:** Validates film grain side-data creation and selection logic against frame properties.
- **Important symbols/configuration:** Helpers `create_frame`/`add_grain`; tests type, subsampling, size, bit depth, color metadata, and multi-entry best selection.
- **Dependencies & integration role:** Uses `film_grain_params`, `AVFrame`; protects matching logic used before grain synthesis/application.
- **Risks & study notes:** Relies on many conditional expectations; good map of acceptance/rejection rules.

## `sources/multimedia/ffmpeg/libavutil/tests/hash.c`
- **Purpose:** Enumerates all registered hash backends and checks output methods.
- **Important symbols/configuration:** Iterates `av_hash_names()`, emits hex/bin/base64 using zeroed `SRC_BUF_SIZE=64`.
- **Dependencies & integration role:** Uses generic hash API abstraction; ensures each algorithm backend integrates with common finalization interfaces.
- **Risks & study notes:** No known-answer verification here; mainly API smoke and format output check.

## `sources/multimedia/ffmpeg/libavutil/tests/hdr_dynamic_vivid_metadata.c`
- **Purpose:** Tests dynamic HDR Vivid metadata allocation and frame side-data attachment.
- **Important symbols/configuration:** `av_dynamic_hdr_vivid_alloc/create_side_data`, default field checks, OOM via `av_max_alloc`.
- **Dependencies & integration role:** Uses `hdr_dynamic_vivid_metadata`, `frame`, `mem`; safeguards metadata plumbing for HDR workflows.
- **Risks & study notes:** OOM tests depend on global allocation cap reset discipline.

## `sources/multimedia/ffmpeg/libavutil/tests/hmac.c`
- **Purpose:** Validates HMAC outputs across MD5/SHA families using standard RFC vectors.
- **Important symbols/configuration:** Includes `hmac.c`; `test()` trims trailing NUL for string vectors; loops over `AVHMACType`.
- **Dependencies & integration role:** Ensures keyed-hash API correctness for authentication/integrity features.
- **Risks & study notes:** Print-only output; external comparison (or CI golden output) is needed to fail on mismatch.

## `sources/multimedia/ffmpeg/libavutil/tests/hwdevice.c`
- **Purpose:** Exercises hardware device creation and cross-device derivation graph.
- **Important symbols/configuration:** Iterates all `AVHWDeviceType`, tests default and candidate device strings, verifies derivation back to original device.
- **Dependencies & integration role:** Uses `hwcontext`; integration test for HW backend discovery/configuration and derivation contracts.
- **Risks & study notes:** Environment-dependent (drivers/dev nodes); supports pass/fail/skip accounting.

## `sources/multimedia/ffmpeg/libavutil/tests/imgutils.c`
- **Purpose:** Tests image size validation and buffer layout helpers across all pixel formats.
- **Important symbols/configuration:** Includes `imgutils.c`; checks linesizes/plane sizes/pointer offsets, `av_image_fill_black` CRC per color range.
- **Dependencies & integration role:** Depends on `crc`, pixel descriptors, memory allocators; central regression for frame buffer math.
- **Risks & study notes:** Excludes hwaccel formats for black-fill tests; output is extensive across formats.

## `sources/multimedia/ffmpeg/libavutil/tests/integer.c`
- **Purpose:** Property-style assertions for `AVInteger` operations versus native integer math.
- **Important symbols/configuration:** Sampled loops over large ranges of `a/b`; checks add/sub/mul/shift/div/log2 conversions.
- **Dependencies & integration role:** Uses `integer.h`, `intmath.h`, `avassert`; validates big-int helper correctness.
- **Risks & study notes:** Assertion-based; failures terminate immediately.

## `sources/multimedia/ffmpeg/libavutil/tests/lfg.c`
- **Purpose:** Tests lagged Fibonacci RNG and demonstrates Box-Muller Gaussian generation quality metrics.
- **Important symbols/configuration:** `Z_TABLE`, `inv_cdf`, repeated `av_lfg_get`, `av_bmg_get`, sample mean/stddev/z-score/QH outputs.
- **Dependencies & integration role:** Uses `lfg`, `timer`, `mem`, `log`; mixed regression + statistical sanity harness.
- **Risks & study notes:** Statistical checks are heuristic (not strict hypothesis test); verbose output.

## `sources/multimedia/ffmpeg/libavutil/tests/lls.c`
- **Purpose:** Exercises least-least-squares model update/solve/evaluate pipeline.
- **Important symbols/configuration:** `LLSModel m`, `avpriv_init_lls`, `m.update_lls`, `avpriv_solve_lls`, per-order prediction/variance reporting.
- **Dependencies & integration role:** Uses internal LLS APIs and LFG randomness; checks numerical solver plumbing.
- **Risks & study notes:** Internal API (`avpriv_*`) focus; behavior may shift with solver implementation details.

## `sources/multimedia/ffmpeg/libavutil/tests/log.c`
- **Purpose:** Tests logging formatting internals and buffer truncation contract.
- **Important symbols/configuration:** Includes `log.c`; toggles `use_color`; validates `av_log_format_line2` return length and written prefix/truncation.
- **Dependencies & integration role:** Internal logging regression test across levels and formatted output behavior.
- **Risks & study notes:** Direct reliance on internal globals (`use_color`) makes it white-box and implementation-coupled.

## `sources/multimedia/ffmpeg/libavutil/tests/lzo.c`
- **Purpose:** Compares LZO compression/decompression compatibility and correctness.
- **Important symbols/configuration:** Reads input file from `argv[1]`, supports multiple compression levels, repeated decode loop (`300`), optional liblzo benchmark switches.
- **Dependencies & integration role:** External dependency `lzo/lzo1x.h` plus FFmpeg `av_lzo1x_decode`; interoperability/perf harness.
- **Risks & study notes:** Requires valid input path and liblzo availability; no argument checks before `fopen(argv[1])`.

## `sources/multimedia/ffmpeg/libavutil/tests/mathematics.c`
- **Purpose:** Broad regression for math helpers (`gcd`, `rescale*`, timestamp compare, delta, stable add).
- **Important symbols/configuration:** Extensive test vectors including rounding modes, `AV_ROUND_PASS_MINMAX`, large-value paths, repeated-stability loop.
- **Dependencies & integration role:** Uses `mathematics.h`, `rational.h`; validates timing/rate arithmetic core used widely in mux/demux/sync.
- **Risks & study notes:** Output-oriented checks plus some explicit OK/FAIL markers; great reference for expected rounding semantics.

## `sources/multimedia/ffmpeg/libavutil/tests/md5.c`
- **Purpose:** Produces MD5 digests for deterministic byte patterns and sizes.
- **Important symbols/configuration:** `print_md5`, input generation (`i*i` and `i%127`), sizes `1000/63/64/65/999`.
- **Dependencies & integration role:** Uses `av_md5_sum`; regression output for digest implementation.
- **Risks & study notes:** No embedded expected digests; comparison depends on external golden output.

## `sources/multimedia/ffmpeg/libavutil/tests/murmur3.c`
- **Purpose:** Verifies Murmur3 behavior over seeded incremental cases and aggregate check.
- **Important symbols/configuration:** Hashes prefixes with varying seeds, folds results into final hash, expects lower 32 bits `0x6384ba69`.
- **Dependencies & integration role:** Uses `murmur3`, memory helpers, endian reads; compact deterministic self-check.
- **Risks & study notes:** Compile-time `#if 1` keeps the lightweight vector path; alternative heavy path is disabled.

## `sources/multimedia/ffmpeg/libavutil/tests/opt.c`
- **Purpose:** Comprehensive test bed for AVOptions defaulting, parsing, serialization, arrays, and discovery.
- **Important symbols/configuration:** Large `TestContext`/`ChildContext`, rich `AVOption` table (types, flags, arrays, dicts), many option strings and edge cases.
- **Dependencies & integration role:** Uses `opt`, `dict`, `channel_layout`, `pixdesc`, `rational`, logging/error APIs; key integration test for option system behavior.
- **Risks & study notes:** Very broad and stateful; excellent for understanding option ownership, escaping, and child-option search semantics.

## `sources/multimedia/ffmpeg/libavutil/tests/parseutils.c`
- **Purpose:** Tests parsing utilities for rates, colors, times, dates, known colors, and URL tags.
- **Important symbols/configuration:** `#define TEST` includes `parseutils.c` internals; deterministic RNG override for reproducibility.
- **Dependencies & integration role:** Uses parseutils internals plus logging/rational/time helpers; regression corpus for user-facing string parsers.
- **Risks & study notes:** Time parsing depends on timezone setting (`TZ=CET-1`) and documented “now” assumption text.

## `sources/multimedia/ffmpeg/libavutil/tests/pca.c`
- **Purpose:** Exercises PCA internal implementation on large synthetic dataset.
- **Important symbols/configuration:** Includes `pca.c`; `LEN=8`, ~9,000,000 samples, prints covariance and eigenvector/eigenvalue consistency error.
- **Dependencies & integration role:** Uses internal PCA + LFG; numerical stability/performance probe for PCA routines.
- **Risks & study notes:** Very compute-heavy; outputs are diagnostic rather than strict pass/fail.

## `sources/multimedia/ffmpeg/libavutil/tests/pixdesc.c`
- **Purpose:** Iterates pixel format descriptors and reports properties.
- **Important symbols/configuration:** Includes `pixdesc.c`; prints format name, padded bpp, and `get_color_type` result, tracking skipped IDs.
- **Dependencies & integration role:** Internal descriptor visibility check; useful to detect missing/unexpected descriptor table entries.
- **Risks & study notes:** No hard assertions besides return code; mainly inventory/reporting.

## `sources/multimedia/ffmpeg/libavutil/tests/pixelutils.c`
- **Purpose:** Validates SAD function dispatch correctness and pixel-format descriptor invariants.
- **Important symbols/configuration:** Includes `pixelutils.c`; `check_pixfmt_descriptors()` with assertions, SAD tests across alignments/sizes and exact-size overread guards.
- **Dependencies & integration role:** Uses `pixelutils`, `pixdesc`, internal SAD C refs; correctness gate for optimized pixel compare paths.
- **Risks & study notes:** Assertion-heavy; alignment cases specifically target architecture-specific optimization bugs.

## `sources/multimedia/ffmpeg/libavutil/tests/pixfmt_best.c`
- **Purpose:** Tests pixel-format matching heuristics from `av_find_best_pix_fmt_of_2`.
- **Important symbols/configuration:** Predefined candidate lists (base/semiplanar/packed/subsampled/depth), wrappers selecting best by iteration.
- **Dependencies & integration role:** Includes `pixdesc.c`; behavior regression for format selection decisions used in conversion pipelines.
- **Risks & study notes:** Heuristic expectations are encoded explicitly; changes in scoring logic will surface as failures.

## `sources/multimedia/ffmpeg/libavutil/tests/random_seed.c`
- **Purpose:** Checks random seed generators for collision resistance in small sample windows.
- **Important symbols/configuration:** Includes `random_seed.c` with `TEST`; tests `av_get_random_seed` and `get_generic_seed` for `N=256` uniqueness with retries.
- **Dependencies & integration role:** Internal seed-source regression for entropy fallback behavior.
- **Risks & study notes:** Statistical nature means potential flakiness is mitigated by retry loop (`3` attempts).

## `sources/multimedia/ffmpeg/libavutil/tests/rational.c`
- **Purpose:** Deep correctness tests for rational arithmetic, comparisons, rescaling, and stable accumulation.
- **Important symbols/configuration:** Includes `rational.c`; exhaustive small-rational loops + large integer edge lists (`INT64_MIN/MAX`, `UINT32_MAX` boundaries), float conversion checks.
- **Dependencies & integration role:** Uses integer helpers and int-float conversions; foundational numeric regression for timestamp/rate math.
- **Risks & study notes:** Mixed exhaustive and sampled tests; includes documented special-case tolerance for `INT64_MIN` off-by-one path.

## `sources/multimedia/ffmpeg/libavutil/tests/rc4.c`
- **Purpose:** Verifies RC4 keystream vectors, round-trip encryption, in-place behavior, and invalid key-size handling.
- **Important symbols/configuration:** RFC 6229 vectors, `av_rc4_init/crypt`, explicit non-byte-multiple keybits negative test (`7` bits).
- **Dependencies & integration role:** Uses `rc4`, memory and attribute helpers; correctness guard for legacy stream cipher API.
- **Risks & study notes:** RC4 is legacy/insecure cryptographically; here it is strictly implementation-regression testing.

## `sources/multimedia/ffmpeg/libavutil/tests/ripemd.c`
- **Purpose:** Generates RIPEMD digests (128/160/256/320) for standard messages and compares via printed reference blocks.
- **Important symbols/configuration:** Loops over digest lengths and three classic test messages, prints computed and expected vectors.
- **Dependencies & integration role:** Uses `ripemd` API and memory alloc; cryptographic hash regression.
- **Risks & study notes:** No programmatic vector assertion, so CI relies on output diffing unless wrapped externally.

## `sources/multimedia/ffmpeg/libavutil/tests/samplefmt.c`
- **Purpose:** Exercises sample-format metadata, conversions, buffer sizing/allocation/copy/silence, and OOM handling.
- **Important symbols/configuration:** Tests name round-trips, planar/packed conversion APIs, `av_samples_*` functions, silence semantics (`S16=0`, `U8=0x80`), `av_max_alloc` OOM paths.
- **Dependencies & integration role:** Uses `samplefmt`, `mem`, `error`; core audio-buffer utility regression.
- **Risks & study notes:** OOM path checks require proper global cap restore; many checks are print-based.

## `sources/multimedia/ffmpeg/libavutil/tests/sha.c`
- **Purpose:** Computes SHA-1/SHA-224/SHA-256 vectors for canonical test inputs.
- **Important symbols/configuration:** `lengths[] = {160,224,256}`, three standard messages per length, prints expected reference vectors.
- **Dependencies & integration role:** Uses `sha` API and memory allocator; hash implementation regression harness.
- **Risks & study notes:** Like RIPEMD, expected values are printed not asserted, so external output comparison is important.

