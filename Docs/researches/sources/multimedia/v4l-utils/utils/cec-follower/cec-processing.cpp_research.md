# Research: sources/multimedia/v4l-utils/utils/cec-follower/cec-processing.cpp

Source group: `group-026297-a74a33129c73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/cec-follower.1.in`

- **Purpose**: Man page for `cec-follower`, describing it as a CEC follower emulator used both for behavior emulation and spec-timing observation.
- **Key configuration/CLI surface**:
  - Device selection: `--device`, `--driver`, `--adapter`.
  - Runtime behavior: `--exclusive`, `--standby`, `--toggle-power-status`.
  - Observability: `--verbose`, `--wall-clock`, `--trace`, `--show-msgs`, `--show-state`, `--no-warnings`.
  - Test perturbation knobs: `--ignore`, `--ignore-standby`, `--ignore-view-on`.
  - Tuner/service behavior: `--service-by-dig-id`.
- **Dependencies/integration**:
  - Depends on prior CEC logical address configuration via `cec-ctl`.
  - Intended companion to `cec-compliance` during test runs.
- **Operational risks/notes**:
  - Device discovery polling is periodic (~15s per logical address), so hotplug/replace detection is intentionally delayed.
  - Explicit recommendation to restart between compliance runs to reset internal emulator state.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/cec-follower.cpp`

- **Purpose**: Program entrypoint, CLI parsing, device open/capability discovery, initial state setup, then handoff to main processing loop.
- **Important symbols**:
  - `enum Option`, `long_options`, `options[]`: unified short/long option handling.
  - Global flags: `show_info`, `show_msgs`, `show_state`, `show_warnings`, `warnings`.
  - `state_init(struct node&)`: initializes emulated device state defaults (power/audio/deck/record/tuner).
  - `cec_named_ioctl(...)`: ioctl wrapper with optional trace and per-LA timestamp bookkeeping (`la_info` updates).
  - Audio descriptor helpers: `sad_encode`, `audio_format_*2s`, `opcode2s`.
- **Dependencies**:
  - Linux CEC ioctls and libcec utility helpers (`cec_device_find`, `cec_driver_info`, opcode string helpers).
  - Shared structs/functions from `cec-follower.h`.
- **Integration role**:
  - Bridges user config and kernel CEC adapter state into `node` and launches `testProcessing(...)`.
  - Extracts logical-address feature bits into booleans (`has_aud_rate`, `has_deck_ctl`, etc.) used by message handlers.
- **Risks/study notes**:
  - `--ignore` parsing accepts broad forms; malformed forms like missing opcode after comma may degrade to parsed `0` behavior.
  - Feature-bit parsing reads only first logical-address feature chain (`laddrs.features[0]`), which is correct for primary LA flow but worth validating for multi-LA scenarios.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/cec-follower.h`

- **Purpose**: Shared model/state definitions, logging/warning macros, constants, and cross-module function declarations.
- **Important symbols/configuration**:
  - `struct state`: emulated runtime state (power transitions, RC tracking, ARC/SAC, deck/tuner/record/timer fields).
  - `struct node`: adapter context + remote device map + capability flags + ignore filters.
  - `struct Timer` and global `programmed_timers`: timer-programming model.
  - `struct la_info la_info[15]`: per-remote-LA timing/abort tracking.
  - Macros: `info`, `dev_info`, `warn`, `warn_once`, `doioctl`, `transmit`.
  - SAD constants and `short_audio_desc` for audio descriptor encoding.
- **Dependencies**:
  - `linux/cec-funcs.h`, `cec-htng-funcs.h`, `cec-info.h`, `cec-log.h`.
- **Integration role**:
  - Central contract for `cec-follower.cpp`, `cec-processing.cpp`, and `cec-tuner.cpp`.
- **Risks/study notes**:
  - `Timer::operator<`/`operator==` compare only `start_time`, `duration`, `src.type`, `recording_seq`; source-details (e.g., digital IDs) are not part of ordering/equality, so distinct source payloads can collide as duplicates.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/cec-processing.cpp`

- **Purpose**: Core follower event loop and CEC opcode handling, including state transitions, replies, timing checks, polling, and timer lifecycle updates.
- **Important symbols/configuration**:
  - Timing constants: `FOLLOWER_SAFETY_TIMEOUT`, `MIN/MAX_INITIATOR_REP_TIME`, `POLL_PERIOD`, audio/deck timing limits.
  - `testProcessing(...)`: sets CEC mode, handles `CEC_RECEIVE` + `CEC_DQEVENT`, periodic maintenance tasks.
  - `processMsg(...)`: large opcode dispatcher implementing behavior for power/menu/routing/RC/deck/ARC/SAC/audio-rate/CDC, plus delegation to tuner/record/timer handlers.
  - Power helpers: `enter_standby`, `exit_standby`, `current_power_state`.
  - Topology helpers: `pa_common_mask`, `pa_are_adjacent`, `pa_is_upstream_from`.
  - `update_programmed_timers(...)`: start/finish/repeat timer recordings and media-space accounting.
- **Dependencies**:
  - Uses `node/state` contract from header and tuner/record/timer processors from `cec-tuner.cpp`.
  - Heavy use of CEC message encode/decode helpers and Linux CEC events/ioctls.
- **Integration role**:
  - Runtime brain of the emulator; converts incoming bus traffic into spec-like follower behavior and logs/warnings.
- **Risks/study notes**:
  - Spec-checking paths are nuanced; abort/timing tracking mixes count-based and timestamp-based logic, so verify intended semantics against CEC conformance expectations.
  - CDC `HEC_DISCOVER` handling reinitializes message before composing reply path; worth reviewing for operand-source correctness.
  - Remote polling and LA bookkeeping are heartbeat-based; transient bus issues can mark devices lost until next discovery.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/cec-tuner.cpp`

- **Purpose**: Implements tuner control, recording control, and timer-programming opcode handling for follower emulation.
- **Important symbols/configuration**:
  - Static service datasets:
    - Digital tables: `digital_arib_data`, `digital_atsc_data`, `digital_dvb_data`.
    - Analog frequencies: `analog_freqs_khz`.
  - Tuner state funcs: `tuner_dev_info_init`, `digital/analog_*_tuner_dev_info`, step increment/decrement logic.
  - Record handlers: `process_record_msgs` (validates source operands, emits record status, handles one-touch record interactions).
  - Timer handlers: `process_timer_msgs`, `get_timer_from_message`, overlap/date validation, year-wrap handling for set/clear.
- **Dependencies**:
  - Relies on shared `node/state/Timer` model and global `programmed_timers`.
  - Uses CEC op decode/encode helpers extensively.
- **Integration role**:
  - Side-module called from `cec-processing.cpp` for tuner/record/timer opcodes; mutates shared state and emits replies.
- **Risks/study notes**:
  - Service/frequency tables are intentionally small fixtures (good for conformance behavior, not real channel completeness).
  - Timer logic uses local time/year inference (message lacks year), with explicit previous/current/next-year matching to mitigate year-boundary ambiguity.
  - Analog service selection snaps to nearest known frequency, which is practical but can mask unsupported exact-frequency requests.

## FILE: `sources/multimedia/v4l-utils/utils/cec-follower/meson.build`

- **Purpose**: Build definition for the `cec-follower` executable and manpage install registration.
- **Important symbols/configuration**:
  - Source set: `cec-follower.cpp`, `cec-follower.h`, `cec-processing.cpp`, `cec-tuner.cpp`.
  - Dependencies: `dep_libcecutil`, `dep_librt`.
  - Target: `executable('cec-follower', ..., install: true)`.
  - Man page hook: `man_pages += [[ meson.current_source_dir(), 'cec-follower', 1 ]]`.
- **Dependencies/integration**:
  - Integrates with v4l-utils build graph via shared include dir `v4l2_utils_incdir`.
- **Risks/study notes**:
  - `librt` dependency indicates reliance on time APIs on platforms/toolchains where they are not in libc by default; portability should be checked when toolchain behavior changes.

