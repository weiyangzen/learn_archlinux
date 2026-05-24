# Research: sources/multimedia/sof/src/audio/mic_privacy_manager/mic_privacy_manager_intel.c

Source group: `group-025768-388c4e3217b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/mic_privacy_manager/CMakeLists.txt`

- **Purpose**: Registers Mic Privacy Manager source into SOF build.
- **Important symbols/config**: `add_local_sources(sof mic_privacy_manager_intel.c)` ties this directory to target `sof`; only Intel implementation is compiled.
- **Dependencies**: SOF build macro `add_local_sources`; assumes `mic_privacy_manager_intel.c` provides required manager entry points.
- **Integration role**: Build-time wiring only; no abstraction layer selected here (no generic wrapper file in this directory).
- **Risks**: Single implementation path can make portability harder; non-Intel or alternate policy backends cannot be swapped from this CMake unit alone.
- **Study notes**: To understand feature enablement, follow parent CMake + Kconfig/Devicetree conditions that decide whether this directory is included.

## `sources/multimedia/sof/src/audio/mic_privacy_manager/README.md`

- **Purpose**: High-level architecture note: DSP-side microphone muting for privacy independent of host OS behavior.
- **Important symbols/config**: Documents that `CMakeLists.txt` builds `mic_privacy_manager_intel.c` directly; no local generic module wrapper.
- **Dependencies**: Conceptually depends on DSP path control and platform privacy hardware/firmware policy support.
- **Integration role**: Orientation doc explaining security intent and current scope of implementation.
- **Risks**: README is brief; does not describe state machine, notifier consumers, or initialization ordering, so implementers must inspect C source and headers.
- **Study notes**: Pair this with `sof/audio/mic_privacy_manager.h` and Zephyr mic privacy driver API for actual contract details.

## `sources/multimedia/sof/src/audio/mic_privacy_manager/mic_privacy_manager_intel.c`

- **Purpose**: Intel-specific runtime manager for mic privacy policy, IRQ handling, state propagation, and audio muting/fade behavior.
- **Important symbols/config**:
  - Globals: `mic_priv_dev`, `mic_privacy_api`, `mic_privacy_policy`.
  - Init/policy: `mic_privacy_manager_init()`, `mic_privacy_manager_get_policy()`, `mic_privacy_get_policy_register()`.
  - IRQ paths: `handle_dmic_irq()`, `handle_fw_managed_irq()`, `mic_privacy_enable_dmic_irq()`, `enable_fw_managed_irq()`.
  - State propagation: `mic_privacy_fill_settings()`, `mic_privacy_propagate_settings()` via `notifier_event(... NOTIFIER_ID_MIC_PRIVACY_STATE_CHANGE ...)`.
  - Stream processing: `mic_privacy_process()` handles `MIC_PRIV_UNMUTED/MUTED/FADE_IN/FADE_OUT` with `buffer_zero()` and `copier_gain_input(...)`.
  - Policy-specific status access: `mic_privacy_get_mic_disable_status()`, `mic_privacy_set_gtw_mic_state()`, `mic_privacy_update_gtw_mic_state()`.
- **Dependencies**:
  - Zephyr device/driver/logging: `DEVICE_DT_GET(DT_NODELABEL(mic_privacy))`, Intel mic privacy driver API function table.
  - SOF audio pipeline helpers: `audio_stream_*`, `buffer_zero`, copier gain routine, notifier framework.
  - Header-defined enums/structs (`mic_privacy_settings`, `mic_privacy_data`, policy/state enums).
- **Integration role**:
  - Bridges low-level privacy hardware/firmware state to SOF pipeline behavior.
  - Emits cross-core notifier events so other components can react to privacy changes.
  - Applies hard mute or ramped transition directly on audio buffers during copy/processing.
- **Risks**:
  - Several functions dereference `mic_privacy_api` without local null checks; correctness relies on successful early init.
  - Global mutable state (`mic_privacy_policy`, API pointer) may be sensitive to init/order and concurrency assumptions.
  - `mic_privacy_manager_get_policy()` lacks `mic_priv_dev` guard unlike some other accessors.
  - Behavior split by `HW_MANAGED` vs `FW_MANAGED` can drift if driver callbacks/policy semantics change.
  - `buffer_zero(buffer)` in muted state fully silences buffer; integration must ensure this is only on intended paths.
- **Study notes**:
  - Verify who subscribes to `NOTIFIER_ID_MIC_PRIVACY_STATE_CHANGE` and how `privacy_mask_bits` is consumed.
  - Check policy register and ramp timing source definitions in the driver/header for unit/bitfield correctness.
  - Confirm thread/IRQ context expectations for callbacks and shared state updates.


