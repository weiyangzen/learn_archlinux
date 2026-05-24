# Research: sources/multimedia/alsa-utils/bat/tests/analog_audio_playback_and_capture.sh

Source group: `group-023229-4c747f188150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/bat/tests/Makefile.am`
- **Purpose:** Declares what test assets are distributed with `bat/tests`.
- **Important symbols/configuration:** `SUBDIRS=asound_state`; `alsabat_script_files` list; `EXTRA_DIST=$(alsabat_script_files)`.
- **Dependencies:** Automake packaging flow.
- **Integration role:** Ensures shell scripts, mapping file, README, and `asound_state` references ship in source tarballs.
- **Risks:** `alsabat_main.sh` is described in README but not included in `alsabat_script_files` here (possible packaging omission, depending on upstream layout).
- **Study notes:** Verify whether `alsabat_main.sh` is added elsewhere (or should be in `EXTRA_DIST`).

### `sources/multimedia/alsa-utils/bat/tests/README`
- **Purpose:** Human usage guide for BAT (Basic Audio Test) scripts built around `alsabat`.
- **Important symbols/configuration:** Documents entrypoint (`alsabat_main.sh`), analog/HDMI/DP test scripts, `map_test_case`, and `asound_state/`.
- **Dependencies:** `alsa-utils`, `alsa-lib`, physical loopback wiring for analog/HDMI/DP scenarios.
- **Integration role:** Defines expected manual test setup and script responsibilities.
- **Risks:** Workflow is interactive/manual, so not CI-friendly by default.
- **Study notes:** Good high-level map; script behavior must still be validated against current ALSA device naming.

### `sources/multimedia/alsa-utils/bat/tests/alsabat_main.sh`
- **Purpose:** Orchestrates platform detection, ALSA state restore, test dispatch, and summary logging.
- **Important symbols/configuration:** `ABAT_TEST_PATH`, `ABAT_TEST_LOG_FILE`, `get_platform_info`, `run_test`, `test_suites`, `map_test_case` sourcing.
- **Dependencies:** `bash`, `aplay`, `alsactl`, `alsabat`, `/proc/asound`, `map_test_case`, `asound_state/asound.state.$Platform_ID`.
- **Integration role:** Central entrypoint that calls per-suite scripts via mapped variables (`verify_*`).
- **Risks:**  
  - Writes log file before ensuring `log/` exists.  
  - `ABAT_TEST_PATH=$(pwd)` requires running from correct directory.  
  - `get_platform_info` loop can fail early if first file in `/proc/asound/cardX` is not `codec*`.  
  - Card parsing (`cut -b 6`) is fragile for multi-digit indices or format changes.  
  - `case_number` is used but never initialized meaningfully.  
  - Interactive `read` blocks automation.
- **Study notes:** Key coupling is log format strings (`Passed`/`Failed`, `Test target frequency:`) used for summary counts.

### `sources/multimedia/alsa-utils/bat/tests/analog_audio_playback_and_capture.sh`
- **Purpose:** Runs analog playback+capture tone checks across fixed frequencies.
- **Important symbols/configuration:** `freq_table`, `test_channel=2`, `device=hw:<card>,<dev>`, `record_device=hw:<card>,<dev>`.
- **Dependencies:** `aplay`, `arecord`, `alsabat`, loopback cable from analog out to analog in, inherited `ABAT_TEST_LOG_FILE`.
- **Integration role:** Implements `verify_Analog_audio_playback_and_capture` target from `map_test_case`.
- **Risks:**  
  - Device/card parsing is brittle (`grep "Analog"`, `cut -b 6`, `cut -f 8`).  
  - Assumes one specific naming convention and topology.  
  - Interactive pause blocks unattended runs.
- **Study notes:** Exit code (`test_flag`) summarizes any frequency failure and is consumed by main harness.

### `sources/multimedia/alsa-utils/bat/tests/dp_audio_playback.sh`
- **Purpose:** Runs DP playback verification (captured via analog input) across test tones.
- **Important symbols/configuration:** calls `dp_audio_subdevice_number.sh`, reads device number from `$?`, uses `DP_device="hw:$DP_card_number,$DP_device_num"`.
- **Dependencies:** DP monitor/ELD presence, `aplay`, `arecord`, `alsabat`, analog capture path, inherited environment vars.
- **Integration role:** Implements `verify_DP_audio_playback`.
- **Risks:**  
  - Uses exit status as data channel (works but opaque).  
  - `echo $device` references undefined variable (likely typo; should print `$DP_device`).  
  - Hardcoded `grep "HDMI 0"` for DP card selection may mismatch systems.  
  - Interactive pause blocks automation.
- **Study notes:** Failure code `77` is treated as “no valid DP subdevice/connection type mismatch”.

### `sources/multimedia/alsa-utils/bat/tests/dp_audio_subdevice_number.sh`
- **Purpose:** Detects DP-connected ELD entry and maps it to ALSA subdevice number.
- **Important symbols/configuration:** scans `/proc/asound/card$card_number/eld*`; checks `connection_type` contains `DisplayPort`; returns `3/7/8` via exit code.
- **Dependencies:** `aplay`, `/proc/asound/.../eld*` metadata format.
- **Integration role:** Helper script for DP playback script’s device selection.
- **Risks:**  
  - `grep "HDMI 1"` assumption is platform-specific.  
  - Mapping `eld index -> subdevice {3,7,8}` is hardcoded and narrow.  
  - Exit code `254` for missing card is not explicitly handled upstream (only `77` is).
- **Study notes:** Strong hardware-generation assumptions (legacy Intel HDA layouts).

### `sources/multimedia/alsa-utils/bat/tests/hdmi_audio_playback.sh`
- **Purpose:** Runs HDMI playback verification (captured via analog input) across test tones.
- **Important symbols/configuration:** calls `hdmi_audio_subdevice_number.sh`; device built as `hw:$HDMI_card_number,$HDMI_device_num`.
- **Dependencies:** HDMI monitor/ELD presence, `aplay`, `arecord`, `alsabat`, analog capture loopback.
- **Integration role:** Implements `verify_HDMI_audio_playback`.
- **Risks:**  
  - Same brittle parsing and naming assumptions as other scripts.  
  - `echo $device` uses undefined variable (likely typo; should be `$HDMI_device`).  
  - Interactive pause blocks unattended use.
- **Study notes:** Log lines include `Passed/Failed` tokens, feeding main summary counters.

### `sources/multimedia/alsa-utils/bat/tests/hdmi_audio_subdevice_number.sh`
- **Purpose:** Detects HDMI-connected ELD entry and returns mapped subdevice number.
- **Important symbols/configuration:** card from `grep "HDMI 0"`; scans `eld*`; checks `connection_type` contains `HDMI`; returns `3/7/8` or `77`.
- **Dependencies:** `aplay`, `/proc/asound` ELD files.
- **Integration role:** Helper for HDMI playback script.
- **Risks:**  
  - Hardcoded mapping and card assumptions may fail on modern/non-Intel layouts.  
  - Uses exit status for data transport, limiting representable values and debuggability.
- **Study notes:** DP/HDMI helper scripts are near-duplicates; good refactor target for shared logic.

### `sources/multimedia/alsa-utils/bat/tests/map_test_case`
- **Purpose:** Maps symbolic test case names to executable script paths.
- **Important symbols/configuration:** `verify_Analog_audio_playback_and_capture`, `verify_HDMI_audio_playback`, `verify_DP_audio_playback`.
- **Dependencies:** `ABAT_TEST_PATH` exported by main script.
- **Integration role:** Decouples test-suite naming from concrete script filenames for `eval` dispatch in `alsabat_main.sh`.
- **Risks:** Uses shell variable indirection + `eval`, which is fragile if names/values are malformed.
- **Study notes:** This file is the control point for enabling/disabling suites without editing main orchestration logic.

