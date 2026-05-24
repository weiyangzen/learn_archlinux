# Research: sources/multimedia/alsa-utils/speaker-test/speaker-test.c

Source group: `group-023244-fac1c60c05da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/speaker-test/Makefile.am`
- **Purpose:** Automake build definition for `speaker-test` and its man page/assets.
- **Important symbols/config:** `AM_CPPFLAGS=-I$(top_srcdir)/include`, `SUBDIRS=samples`, `LDADD=$(LIBINTL) -lm`, `bin_PROGRAMS=speaker-test`, sources are `speaker-test.c pink.c st2095.c`.
- **Dependencies:** gettext/libintl and math library; headers from top-level include tree.
- **Integration role:** Declares installable binary and `speaker-test.1`; packages headers/readme in `EXTRA_DIST`.
- **Risks/study notes:** `SUBDIRS=samples` implies extra sample assets/build logic outside this file; verify sample dir behavior when tracing full packaging.

### `sources/multimedia/alsa-utils/speaker-test/pink.c`
- **Purpose:** Pink-noise generator implementation (Gardner method with trailing-zero row update optimization).
- **Important symbols/config:** `generate_random_number()`, `initialize_pink_noise()`, `generate_pink_noise_sample()`, uses `PINK_RANDOM_BITS/SHIFT`.
- **Dependencies:** `pink.h`, `math.h`, `aconfig.h`; self-contained PRNG and stateful `pink_noise_t`.
- **Integration role:** Called from `speaker-test.c` when `-t pink` mode is selected.
- **Risks/study notes:** Fixed seed (`22222`) makes deterministic sequence; `num_rows` must stay within `PINK_MAX_RANDOM_ROWS` (caller currently uses 16).

### `sources/multimedia/alsa-utils/speaker-test/pink.h`
- **Purpose:** Public interface/state for classic pink-noise generator.
- **Important symbols/config:** `PINK_MAX_RANDOM_ROWS=30`, `PINK_RANDOM_BITS=24`, `pink_noise_t` fields (`pink_rows`, `pink_running_sum`, index/mask/scalar), init/sample function declarations.
- **Dependencies:** None beyond C types.
- **Integration role:** Shared contract between `pink.c` and `speaker-test.c`.
- **Risks/study notes:** Compile-time constants control output dynamic range and row capacity; row count validation is caller responsibility.

### `sources/multimedia/alsa-utils/speaker-test/readme.txt`
- **Purpose:** Minimal quick-start usage notes.
- **Important symbols/config:** Example invocations for stereo (`-c2`), 4.0 (`-c4`), 5.1 (`-c6`) with `plug:` devices.
- **Dependencies:** Assumes ALSA PCM names like `front`, `surround40`, `surround51`.
- **Integration role:** Lightweight user-facing guidance distributed with tool.
- **Risks/study notes:** Very sparse and partially duplicated by man page; device names are system-dependent.

### `sources/multimedia/alsa-utils/speaker-test/speaker-test.1`
- **Purpose:** Full CLI/manual documentation for `speaker-test`.
- **Important symbols/config:** Documents major options (`-D/-c/-r/-f/-t/-l/-s/-w/-W/-m/-X`, buffer/period controls) and test types (`pink`, `st2095`, `sine`, `wav`).
- **Dependencies:** References `aplay -L` discovery flow and default WAV dir `/usr/share/sounds/alsa`.
- **Integration role:** Canonical runtime behavior reference installed as man page.
- **Risks/study notes:** Includes spec intent for ST-2095 and sample-rate caveat; verify docs match current parser edge cases in `speaker-test.c`.

### `sources/multimedia/alsa-utils/speaker-test/speaker-test.c`
- **Purpose:** Main executable: parses CLI, configures ALSA PCM, generates/plays channel-by-channel test signals (pink/sine/ST-2095/WAV/pattern).
- **Important symbols/config:**  
  - Globals for runtime config: `device`, `format`, `rate`, `channels`, `freq`, `test_type`, `buffer_time`, `period_time`, `nperiods`, `generator_scale`.  
  - Core paths: `set_hwparams()`, `set_swparams()`, `do_generate()`, `write_loop()`, `xrun_recovery()`.  
  - Generators: `generate_sine`, `generate_pink_noise`, `generate_st2095_noise`.  
  - Channel routing: fallback arrays (`channels4/6/8`) and optional ALSA chmap logic under `CONFIG_SUPPORT_CHMAP`.
- **Dependencies:** ALSA (`asoundlib`), gettext/NLS, local modules (`pink.h`, `st2095.h`), system signal/time/file APIs.
- **Integration role:** Orchestrates all module interactions; sole binary entrypoint; binds docs/options to actual playback behavior.
- **Risks/study notes:**  
  - `channels` is clamped up to 1024, but several arrays are sized `MAX_CHANNELS=16` (`channel_name`, `wav_file`, routing assumptions); this is an out-of-bounds risk.  
  - Option string uses `d:` although `--debug` is flag-like; short `-d` may consume an unintended argument.  
  - WAV path only accepts strict mono 16-bit PCM at exact selected sample rate; common WAV variants will fail validation by design.

### `sources/multimedia/alsa-utils/speaker-test/st2095.c`
- **Purpose:** SMPTE ST 2095:1-2015 band-limited pink-noise generator with level measurement helpers.
- **Important symbols/config:** `initialize_st2095_noise()`, `generate_st2095_noise_sample()`, `reset_st2095_noise_measurement()`, `compute_st2095_noise_measurement()`.
- **Dependencies:** `st2095.h`, `math.h`, `aconfig.h`.
- **Integration role:** Selected by `-t st2095`; produces calibrated noise and per-batch RMS reporting in main loop.
- **Risks/study notes:**  
  - Initialization warms filter state by iterating one full period (`524288` or `1048576` samples), which can add startup cost.  
  - Coefficients/logic are spec-derived and hard-coded; any spec revision requires careful numeric audit.

### `sources/multimedia/alsa-utils/speaker-test/st2095.h`
- **Purpose:** Defines constants, state struct, and API for ST-2095 generator.
- **Important symbols/config:** `ST2095_MAX_PEAK=-9.5 dB`, `ST2095_HPFC=10 Hz`, `ST2095_LPFC=22400 Hz`; `st2095_noise_t` stores PRNG, filter coefficients/states, and RMS accumulator.
- **Dependencies:** None beyond C types/math usage in implementation.
- **Integration role:** Interface used by `speaker-test.c` and implemented in `st2095.c`.
- **Risks/study notes:** Struct is large and stateful; initialization is mandatory before sampling or measurements will be invalid.

