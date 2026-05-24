# Research: sources/multimedia/v4l-utils/utils/cec-ctl/cec-ctl.1.in

Source group: `group-026296-90c14ada7b49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/cec-ctl/cec-ctl.1.in`

- **Purpose**: Man page template (`@MAN_PACKAGE_VERSION@`) for `cec-ctl`, documenting usage patterns, device-role configuration, message send/monitor flows, and built-in reliability/stress tests.
- **Important symbols/configuration**:
  - Core target selection: `-d/--device`, `-D/--driver`, `-a/--adapter`.
  - Role/config flags: `--tv`, `--playback`, `--record`, `--tuner`, `--audio`, etc.
  - Monitoring/test surface: `--monitor*`, `--store-pin`, `--analyze-pin`, `--test-*`, `--stress-test-*`.
  - Feature signaling: `--feat-*`, `--rc-*`, `--cec-version-1.4`, `--allow-unreg-fallback`.
- **Dependencies**: Mirrors capabilities of Linux CEC framework and `cec-ctl` implementation; assumes `/dev/cecX` devices and corresponding ioctls/capabilities exist.
- **Integration role**: User-facing contract for CLI behavior; must stay aligned with parser/options in `cec-ctl.cpp`.
- **Risks**:
  - Drift risk: option semantics/defaults can diverge from implementation.
  - Some behavior is capability/driver-dependent but may look universal to readers.
- **Study notes**:
  - The examples define intended workflows quickly (`--playback -S`, `--tv -S`, standby/wakeup, active-source switching).
  - Backward-compat option aliases are documented in code, but users rely on this page for discoverability.

## `sources/multimedia/v4l-utils/utils/cec-ctl/cec-ctl.cpp`

- **Purpose**: Main CLI application for configuring CEC adapters, transmitting/receiving CEC messages, monitoring bus/pin events, and running reliability/power-cycle stress tests.
- **Important symbols/configuration**:
  - `Option` enum + `long_options[]`: canonical CLI option map.
  - `node` struct: runtime adapter state (`fd`, caps, logical/physical addresses).
  - `doioctl`/`cec_named_ioctl`: normalized ioctl wrapper with optional trace.
  - Time/logging helpers: `ts2s`, `current_ts`, `show_msg`, `log_event`.
  - Topology/introspection: `showTopology`, `showTopologyDevice`, `phys_addrs`.
  - Pin log pipeline: `monitor(..., store_pin)`, `analyze(...)`, `generate_eob_event(...)`.
  - Test engines: `test_reliability`, `test_standby_wakeup_cycle`, `stress_test_*`.
  - EDID support: `cec_get_edid_spa_location`, `parse_phys_addr_from_edid`, `thread_edid_poll`.
- **Dependencies**:
  - Linux CEC UAPI (`linux/cec-funcs.h`, ioctls like `CEC_TRANSMIT`, `CEC_DQEVENT`, `CEC_ADAP_*`).
  - Local helpers: `cec-log.h`, `cec-parse.h`, `cec-htng-funcs.h`, `cec-ctl.h`.
  - POSIX APIs (`getopt_long`, `pthread`, `select`, `fcntl`, `ioctl`, filesystem/dirent).
- **Integration role**:
  - Central executable logic tying together parsing, adapter configuration, and runtime CEC operations.
  - Calls into `cec-pin.cpp` for low-level pin transition decoding (`log_event_pin`, `eob_ts` globals).
- **Risks**:
  - Heavy global mutable state (`options[]`, ignore masks, timestamps, pin globals) increases coupling and makes behavior context-sensitive.
  - Long `main` and large switch-based parser are hard to evolve safely.
  - `thread_edid_poll` runs forever and exits process on open failure; no graceful shutdown/join path.
  - Timing-sensitive tests/monitoring depend on hardware quirks and driver behavior; false negatives/driver-specific edge cases are possible.
  - Parser/manual mismatch risk due to very broad option surface including compatibility aliases.
- **Study notes**:
  - Read flow in order: option table → parse switch in `main` → adapter setup (`CEC_ADAP_S_*`) → message/test/monitor execution branches.
  - Stress-test helpers encode domain knowledge about flaky standby/wakeup behavior and HPD transitions; these are key for troubleshooting consumer HDMI devices.

## `sources/multimedia/v4l-utils/utils/cec-ctl/cec-ctl.h`

- **Purpose**: Shared header for cross-translation-unit symbols between `cec-ctl.cpp` and `cec-pin.cpp`.
- **Important symbols/configuration**:
  - `extern bool verbose;`
  - `ts2s(__u64)` and `ts2s(double)` timestamp formatting helpers.
  - Pin analyzer bridge: `extern __u64 eob_ts`, `extern __u64 eob_ts_max`, `log_event_pin(...)`.
- **Dependencies**: Includes `<cec-info.h>` for CEC types/constants.
- **Integration role**: Minimal contract enabling monitor/event code in `cec-ctl.cpp` to delegate pin-level interpretation to `cec-pin.cpp`.
- **Risks**:
  - Shared globals (`verbose`, `eob_ts*`) create hidden runtime coupling.
- **Study notes**:
  - Small but critical boundary: most pin-monitor behavior correctness depends on this interface being stable.

## `sources/multimedia/v4l-utils/utils/cec-ctl/cec-pin.cpp`

- **Purpose**: Low-level CEC pin transition analyzer/state machine; decodes 0/1 edges into CEC framing, bytes, ACK/NACK, EOM, warnings, and reconstructed messages.
- **Important symbols/configuration**:
  - Timing constants (`CEC_TIM_*`) define protocol windows/margins and analyzer tolerance.
  - State machine: `CEC_ST_IDLE`, `CEC_ST_RECEIVE_START_BIT`, `CEC_ST_RECEIVING_DATA`.
  - Global decode state (`state`, `rx_bit`, `byte_cnt`, `msg`, retry/free-time tracking).
  - Exported analyzer entrypoint: `log_event_pin(bool is_high, __u64 ev_ts, bool show)`.
  - `eob_ts` / `eob_ts_max`: “end-of-bit” synthesis support consumed by monitor loop.
- **Dependencies**:
  - Linux CEC defs (`<linux/cec.h>`), local logging/name helpers (`cec-log.h`, `cec-htng.h`, `cec-ctl.h`).
- **Integration role**:
  - Invoked per pin event from `cec-ctl.cpp` monitor/analyze paths.
  - Produces human-readable timing diagnostics and reconstructed high-level CEC message logs.
- **Risks**:
  - Timing thresholds are heuristic/tolerance-based; noisy hardware may trigger ambiguous warnings.
  - Extensive static global state is not thread-safe and assumes single event stream.
  - Behavior depends on monotonic event ordering; malformed traces degrade output quality.
- **Study notes**:
  - Focus on `cec_pin_debug` dispatch and the `*_was_low/high` handlers to understand decode transitions.
  - Verbose vs non-verbose paths meaningfully change what operators can diagnose.

## `sources/multimedia/v4l-utils/utils/cec-ctl/meson.build`

- **Purpose**: Build definition for `cec-ctl` binary and man-page installation.
- **Important symbols/configuration**:
  - Sources: `cec-ctl.cpp`, `cec-ctl.h`, `cec-pin.cpp`.
  - Dependencies: `dep_libcecutil`, `dep_librt`.
  - Install target: `executable('cec-ctl', ..., install: true)`.
  - Manpage registration: `man_pages += [[ meson.current_source_dir(), 'cec-ctl', 1 ]]`.
- **Dependencies**: Meson project-level vars (`dep_libcecutil`, `dep_librt`, `v4l2_utils_incdir`, `man_pages`).
- **Integration role**: Connects this utility into the broader `v4l-utils` build/install pipeline.
- **Risks**:
  - Missing/changed dep variables upstream will break target integration.
  - Man page inclusion assumes matching generated/man source handling elsewhere.
- **Study notes**:
  - Build wiring is straightforward; most behavioral complexity is in C++ sources, not Meson logic.

