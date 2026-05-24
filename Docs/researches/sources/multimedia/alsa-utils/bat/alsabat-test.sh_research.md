# Research: sources/multimedia/alsa-utils/bat/alsabat-test.sh

Source group: `group-023228-24fb16979d80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/alsa-utils/bat/Makefile.am](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/Makefile.am)
- **Purpose:** Automake build recipe for `alsabat`, man page, and test script packaging.
- **Important symbols/config:** `bin_PROGRAMS=alsabat`, conditional `HAVE_LIBFFTW3` adds `analyze.c`, conditional `HAVE_LIBTINYALSA` switches backend source (`tinyalsa.c` vs `alsa.c`), `alsabat_LDADD=@FFTW_LIB@`.
- **Dependencies:** Autotools, ALSA or tinyalsa backend, optional FFTW.
- **Integration role:** Compile-time feature gating for runtime capabilities (analysis and backend implementation).
- **Risks/study notes:** Macro naming differs elsewhere (`HAVE_LIBFFTW3` here vs `HAVE_LIBFFTW3F` in `bat.c`), worth verifying configure headers to avoid analysis feature mismatch.

### [sources/multimedia/alsa-utils/bat/alsa.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/alsa.c)
- **Purpose:** ALSA backend: open/configure PCM, playback/capture loops, WAV I/O, roundtrip-latency flow.
- **Important symbols/config:** `struct pcm_container`, `set_snd_pcm_params`, `write_to_pcm`, `read_from_pcm`, `playback_alsa`, `record_alsa`; uses `DIV_BUFFERSIZE`, `MAX_BUFFERTIME`, `RATE_RANGE`.
- **Dependencies:** `alsa/asoundlib.h`, pthreads, shared BAT helpers (`generate_input_data`, `update_wav_header`, latency handlers).
- **Integration role:** Selected when tinyalsa backend is not compiled; provides `bat->playback.fct` / `bat->capture.fct` targets.
- **Risks/study notes:** Uses global `retval_play/retval_record`; several error prints reference `err` after calls that may not set it; thread cancellation and manual cleanup paths are complex and worth stress-testing for leaks/races.

### [sources/multimedia/alsa-utils/bat/alsa.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/alsa.h)
- **Purpose:** Public interface for ALSA backend thread entrypoints.
- **Important symbols/config:** `extern int retval_play`, `extern int retval_record`, `playback_alsa`, `record_alsa`.
- **Dependencies:** `struct bat` from shared headers.
- **Integration role:** Consumed by `bat.c` (non-tinyalsa builds) and shared globals from `common.c`.
- **Risks/study notes:** Global return variables are cross-thread shared state; ensure no future concurrent multi-instance use without isolation.

### [sources/multimedia/alsa-utils/bat/alsabat-test.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/alsabat-test.sh)
- **Purpose:** Functional smoke/regression script covering generation, playback/capture modes, formats, rates, SNR, local/standalone, and S3 power test.
- **Important symbols/config:** `feature_test`, `feature_test_power`, `feature_list_test`; defaults `dev_playback/default`, `dev_capture/default`, freq range `17..16547`.
- **Dependencies:** `alsabat` binary, shell tools (`ps`, `grep`, `awk`, `rtcwake`, `nohup`), writable log dir.
- **Integration role:** Developer/manual CI-style test harness for BAT feature matrix.
- **Risks/study notes:** PID detection via `ps|grep alsabat|head -1` is fragile; test assumes `/tmp/bat.wav.*` naming and S3 permissions; can produce false pass/fail in noisy environments.

### [sources/multimedia/alsa-utils/bat/alsabat.1](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/alsabat.1)
- **Purpose:** User-facing command manual for ALSABAT behavior, options, and examples.
- **Important symbols/config:** documents `-f`, `-n`, `-F`, `--local`, `--standalone`, `--roundtriplatency`, `--snr-db`, `--snr-pc`, return semantics (`-1001/-1002/-1003`).
- **Dependencies:** Aligns with compiled feature set (FFTW/tinyalsa).
- **Integration role:** Contract for CLI behavior and expected outputs.
- **Risks/study notes:** Mentions client/server wording and tinyalsa configure flag; verify docs against current implementation paths/options to catch drift.

### [sources/multimedia/alsa-utils/bat/analyze.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/analyze.c)
- **Purpose:** Post-capture signal analysis: FFT peak detection and optional SNR/noise evaluation.
- **Important symbols/config:** `analyze_capture`, `check_peak`, `check`, `find_and_check_harmonics`, `calculate_noise`; thresholds use `sigma_k`, `DELTA_RATE`, `DELTA_HZ`, `DC_THRESHOLD`.
- **Dependencies:** FFTW3f (`fftw3.h`), math lib, WAV read helpers, sample conversion callbacks.
- **Integration role:** Called after capture (unless standalone) and returns diagnostic errno-style failures (`-ENOPEAK`, `-EONLYDC`, `-EBADPEAK`, noise-count negative).
- **Risks/study notes:** Frame truncation to power-of-two (`truncate_frames`) trades accuracy/time; dual-channel reordering rewrites `bat->buf`; error code semantics mix standard and custom negatives.

### [sources/multimedia/alsa-utils/bat/analyze.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/analyze.h)
- **Purpose:** Minimal analysis API exposure.
- **Important symbols/config:** `int analyze_capture(struct bat *);`
- **Dependencies:** `struct bat`.
- **Integration role:** Included by `bat.c` when analysis feature is compiled.
- **Risks/study notes:** Single-entry API keeps coupling low; behavior relies heavily on mutable `bat` fields.

### [sources/multimedia/alsa-utils/bat/bat-signal.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/bat-signal.h)
- **Purpose:** Declares sine-generator and signal-generation routines.
- **Important symbols/config:** `sin_generator_init/next_sample/vfill`, `generate_sine_wave`, `generate_sine_wave_raw_mono`.
- **Dependencies:** `struct sin_generator`, `struct bat`.
- **Integration role:** Used by playback generation and noise analysis reference tone creation.
- **Risks/study notes:** Header comment highlights numerical drift concerns and why generator state uses `double`.

### [sources/multimedia/alsa-utils/bat/bat.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/bat.c)
- **Purpose:** Main program orchestration: defaults, CLI parse, validation, mode selection, thread lifecycle, analysis invocation.
- **Important symbols/config:** `set_defaults`, `parse_arguments`, `bat_init`, `validate_options`, `test_loopback/test_playback/test_capture`, `main`.
- **Dependencies:** pthreads, backend headers (`alsa.h` or `tinyalsa.h`), conversion, optional analysis, latency module, gettext.
- **Integration role:** Central controller wiring together generation/playback/capture/analyze pipelines via `struct bat`.
- **Risks/study notes:** Compile guards differ (`HAVE_LIBFFTW3F`) from Makefile condition naming; mode logic is stateful and option-order sensitive; resource ownership of `bat.capture.file` differs between local/non-local paths.

### [sources/multimedia/alsa-utils/bat/common.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/common.c)
- **Purpose:** Shared utilities for WAV header parsing/writing and playback data sourcing (file or generated sine).
- **Important symbols/config:** `read_wav_header`, `update_wav_header`, `prepare_wav_info`, `generate_input_data`, globals `retval_play/retval_record`.
- **Dependencies:** stdio/file APIs, `common.h` structures/constants, signal generator.
- **Integration role:** Common glue used by both ALSA and tinyalsa backends and analysis preparation.
- **Risks/study notes:** `generate_input_data` uses static `load` state (not reentrant/thread-safe across multiple concurrent sessions); WAV parser skips unknown chunks but assumes RIFF PCM structure.

### [sources/multimedia/alsa-utils/bat/common.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/common.h)
- **Purpose:** Core shared definitions: constants, enums, structs, and utility prototypes for BAT.
- **Important symbols/config:** `struct bat`, mode enums, PCM format enums, latency/noise structs, WAV structs, thresholds (`RATE_FACTOR`, `SNR_DB_*`, `DELTA_*`), custom error codes.
- **Dependencies:** C std types and compiler attributes.
- **Integration role:** Contract header for almost all BAT compilation units.
- **Risks/study notes:** Large mutable `struct bat` is effectively global app state; many magic constants encode test heuristics and should be reviewed before portability/tuning work.

### [sources/multimedia/alsa-utils/bat/convert.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/convert.c)
- **Purpose:** PCM sample conversion helpers between integer formats and float intermediates.
- **Important symbols/config:** `convert_*_to_float` and `convert_float_to_*` for U8/S16/S24_3LE/S32.
- **Dependencies:** fixed-width integer types.
- **Integration role:** Used by generation and analysis paths through function pointers in `struct bat`.
- **Risks/study notes:** U8 conversion is raw cast (no centering), intentional with later offset handling but easy to misuse; no explicit clipping/saturation on float-to-int casts.

### [sources/multimedia/alsa-utils/bat/convert.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/convert.h)
- **Purpose:** Conversion function declarations.
- **Important symbols/config:** eight conversion prototypes.
- **Dependencies:** none beyond C ABI.
- **Integration role:** Included by orchestrator and signal/analysis code for format-dependent callback setup.
- **Risks/study notes:** API assumes caller provides valid buffer sizing and sample counts.

### [sources/multimedia/alsa-utils/bat/latencytest.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/latencytest.c)
- **Purpose:** Round-trip latency state machine and measurement algorithm.
- **Important symbols/config:** `roundtrip_latency_init`, `handleinput`, `handleoutput`, states `LATENCY_STATE_*`, threshold derived as ambient +16 dB.
- **Dependencies:** signal generation, math funcs, shared latency state in `struct bat`.
- **Integration role:** Called from backend playback/capture loops when `--roundtriplatency` is enabled.
- **Risks/study notes:** Noise-sensitive heuristic can fail in real environments; pointer arithmetic in `play_and_listen` (`*input += bat->channels`) looks suspicious and may be a logic bug when scanning channel samples.

### [sources/multimedia/alsa-utils/bat/latencytest.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/latencytest.h)
- **Purpose:** Latency test API declarations.
- **Important symbols/config:** init/input/output handlers.
- **Dependencies:** `struct bat`.
- **Integration role:** Backend-independent interface for latency mode.
- **Risks/study notes:** Small surface area; correctness depends on caller’s frame/byte consistency.

### [sources/multimedia/alsa-utils/bat/signal.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/signal.c)
- **Purpose:** Stable sine synthesis, channel interleave reordering, amplitude/offset shaping, raw mono generation.
- **Important symbols/config:** `sin_generator_*`, `generate_sine_wave`, `generate_sine_wave_raw_mono`, `adjust_waveform` using `RANGE_FACTOR`.
- **Dependencies:** math library, format enums and conversion callbacks.
- **Integration role:** Primary waveform source for playback and analysis reference generation.
- **Risks/study notes:** Uses static per-channel generator state in `generate_sine_wave` (stateful across calls); include name `signal.h` should match project header layout (verify against `bat-signal.h` usage).

### [sources/multimedia/alsa-utils/bat/tinyalsa.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/tinyalsa.c)
- **Purpose:** Alternative backend using tinyalsa APIs for playback/capture and latency mode.
- **Important symbols/config:** `init_config`, `check_playback_params`, `get_tiny_device`, `playback_tinyalsa`, `record_tinyalsa`; default `period_size=TINYALSA_PERIODSIZE`.
- **Dependencies:** `tinyalsa/asoundlib.h`, pthreads, shared BAT helpers.
- **Integration role:** Selected at build time with `HAVE_LIBTINYALSA`; replaces ALSA-lib backend implementation.
- **Risks/study notes:** Format map supports only S16_LE/S32_LE (no U8/S24_3LE); device parsing expects `hw:X,Y`-like syntax and mutates temporary string segments.

### [sources/multimedia/alsa-utils/bat/tinyalsa.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-utils/bat/tinyalsa.h)
- **Purpose:** tinyalsa backend interface header.
- **Important symbols/config:** `extern int retval_play`, `extern int retval_record`, `playback_tinyalsa`, `record_tinyalsa`.
- **Dependencies:** `struct bat`, shared globals from `common.c`.
- **Integration role:** Included by `bat.c` when tinyalsa backend is enabled.
- **Risks/study notes:** Same shared-global/thread-return coupling considerations as `alsa.h`.

