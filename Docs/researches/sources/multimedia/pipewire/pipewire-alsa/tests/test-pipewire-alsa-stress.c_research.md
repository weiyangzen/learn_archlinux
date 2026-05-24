# Research: sources/multimedia/pipewire/pipewire-alsa/tests/test-pipewire-alsa-stress.c

Source group: `group-025532-c087e725b8b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/pipewire-alsa/tests/meson.build`

- **Purpose**
  - Declares and builds the `pipewire-alsa` stress test binary and optionally installs it as an installed-test artifact.

- **Important symbols / configuration**
  - `test_apps`: list of test targets and per-target dependencies.
  - Current entry: `test-pipewire-alsa-stress` with `[alsa_dep, pthread_lib]`.
  - Executable naming convention: output binary is prefixed as `pw-` (e.g., `pw-test-pipewire-alsa-stress`).
  - `installed_tests_enabled` gates install behavior and `.test` metadata generation.
  - Installed-test metadata uses `installed_tests_template`, `installed_tests_execdir`, `installed_tests_metadir`.

- **Dependencies**
  - Build/runtime linkage to ALSA (`alsa_dep`) and pthread (`pthread_lib`).
  - Uses shared include path `includes_inc`.

- **Integration role**
  - Hooks test source into Meson’s test/build/install pipeline.
  - Enables distro/system-level installed-tests integration when that mode is turned on.

- **Risks**
  - If `installed_tests_*` variables/templates are inconsistent with actual install paths, generated `.test` launcher entries can point to wrong executables.
  - Prefixing binary names (`pw-`) must match any external test harness expectations.

- **Study notes**
  - This file is a thin build wrapper; behavior is mostly controlled by top-level Meson options/variables passed in from surrounding project files.

---

## FILE: `sources/multimedia/pipewire/pipewire-alsa/tests/test-pipewire-alsa-stress.c`

- **Purpose**
  - Multi-threaded stress test that repeatedly opens/configures/prepares/closes ALSA capture streams on PCM device `"pipewire"` to exercise concurrency and teardown/setup stability.

- **Important symbols / configuration**
  - `DEFAULT_PCM="pipewire"`, `DEFAULT_RATE=44100`, `DEFAULT_CHANNELS=2`, `N_THREADS=20`.
  - `thread_func`: per-thread ALSA lifecycle (`snd_pcm_open` → hw params setup → `snd_pcm_prepare` → `snd_pcm_close`).
  - `main`: infinite loop creating/joining `N_THREADS` repeatedly.
  - `setenv("PIPEWIRE_CONFIG_NAME", "client.conf", false)`: explicitly avoids rtkit in this test.
  - Nonblocking open flag: `SND_PCM_NONBLOCK`.
  - Format fixed to `SND_PCM_FORMAT_S32_LE`, interleaved access.

- **Dependencies**
  - ALSA API (`alsa/asoundlib.h`).
  - POSIX threads (`pthread.h`).
  - Standard C runtime (`stdio.h`, `stdbool.h`, environment/process functions).

- **Integration role**
  - Serves as a robustness test for the ALSA plugin path into PipeWire under concurrent client activity.
  - Intended to be built/invoked by Meson test target declared in sibling `meson.build`.

- **Risks**
  - Infinite loop (`while (true)`) means unbounded runtime; unsuitable for finite CI unless externally time-limited.
  - Any per-thread failure calls `exit(EXIT_FAILURE)` from worker context, terminating entire process immediately (hard fail, no cleanup/report aggregation).
  - Cast of integer index through `void *` (`(void *)n`) is common but non-portable style-wise across strict architectures/ABIs.
  - Very verbose stdout logging in tight loops can dominate runtime behavior and mask timing-sensitive issues.

- **Study notes**
  - Test validates control-path concurrency (open/param/prepare/close), not data-path I/O (`snd_pcm_read*` is never called).
  - Useful for reproducing race conditions around ALSA PCM setup/teardown in PipeWire’s ALSA integration layer.

