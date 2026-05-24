# Research: sources/multimedia/sof/src/audio/tone/CMakeLists.txt

Source group: `group-025821-9a52744983bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/sof/src/audio/tone/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/CMakeLists.txt)
- **Purpose:** Build wiring for the Tone component, selecting modular `llext` vs built-in compilation path.
- **Important symbols/config:** `CONFIG_COMP_TONE`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`; `add_local_sources(sof tone.c tone-ipcX.c)`.
- **Dependencies:** Depends on project-level CMake macros (`add_local_sources`, module target naming) and Zephyr/module-extension flow when `llext` is enabled.
- **Integration role:** Chooses the IPC frontend (`tone-ipc3.c` or `tone-ipc4.c`) while always sharing DSP logic in `tone.c`.
- **Risks:** IPC3 branch can silently rot because Kconfig says tone is unavailable for IPC3; build logic still keeps IPC3 path.
- **Study notes:** Verify whether `add_dependencies(app tone)` is required only for `llext` builds and whether IPC3 path is still intentionally supported.

### FILE: [sources/multimedia/sof/src/audio/tone/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/Kconfig)
- **Purpose:** Feature gate for Tone component inclusion.
- **Important symbols/config:** `COMP_TONE` is `tristate`, defaults to `m` under `LIBRARY_DEFAULT_MODULAR`, else `y`; depends on `COMP_MODULE_ADAPTER` and `IPC_MAJOR_4`; selects `CORDIC_FIXED`.
- **Dependencies:** Hard-coupled to IPC4 and CORDIC fixed-point trig support.
- **Integration role:** Primary policy control that determines whether Tone is built and in what linkage mode.
- **Risks:** Declares IPC3 unsupported, which conflicts with presence of IPC3 source/build path.
- **Study notes:** Check if this Kconfig intentionally blocks IPC3 deployments or if it is stricter than current source reality.

### FILE: [sources/multimedia/sof/src/audio/tone/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/README.md)
- **Purpose:** High-level architecture summary for tone generator behavior and build/config files.
- **Important symbols/config:** Mentions `COMP_TONE`, `COMP_MODULE_ADAPTER`, `IPC_MAJOR_4`, `CORDIC_FIXED`, `tone.toml`, `UUIDREG_STR_TONE`.
- **Dependencies:** Documentation references Kconfig/CMake/toml; not executable code.
- **Integration role:** Onboarding map for how control-plane config and module descriptors tie to runtime tone synthesis.
- **Risks:** Can drift from code (especially IPC3 mention and modular behavior details).
- **Study notes:** Treat as orientation only; validate details against `Kconfig`, `CMakeLists.txt`, and IPC-specific C files.

### FILE: [sources/multimedia/sof/src/audio/tone/tone-ipc3.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/tone-ipc3.c)
- **Purpose:** IPC3-era component driver wrapper around shared tone DSP logic.
- **Important symbols/config:** `comp_tone` driver ops (`create/free/params/cmd/trigger/copy/prepare/reset`), `tone_new`, `tone_cmd_*`, `tone_copy`, `tone_prepare`, `SOF_MODULE_INIT`.
- **Dependencies:** SOF `comp_dev`/buffer APIs, IPC3 control structs (`sof_ipc_ctrl_data`), `user/tone.h` control indexes, shared logic from `tone.h`/`tone.c`.
- **Integration role:** Registers `SOF_COMP_TONE` and translates IPC3 controls into per-channel `tone_state` changes.
- **Risks:** Apparent type inconsistency in `tone_free` (`struct tone_data *` vs `struct comp_data` in header), no visible bounds check for `ch` in `tone_cmd_set_data`, strict S32_LE-only format.
- **Study notes:** Review control index handling (`SOF_TONE_IDX_*`) and validate expected source/sink buffer topology assumptions in IPC3 pipelines.

### FILE: [sources/multimedia/sof/src/audio/tone/tone-ipc4.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/tone-ipc4.c)
- **Purpose:** IPC4/module-adapter implementation for Tone as a processing module.
- **Important symbols/config:** `tone_interface` (`init/prepare/process/reset/free/bind/unbind`), `tone_init` mode selection via `nb_input_pins`, `tone_process`, `CONFIG_COMP_TONE_MODULE` branch for `llext` manifest.
- **Dependencies:** Module adapter framework (`processing_module`, `module_data`), IPC4 base audio format (`ipc4/base-config.h`), sink/source APIs, shared tone engine.
- **Integration role:** Bridges IPC4 module lifecycle to `tone_s32_default`, switching mode between tonegen/passthrough/silence based on graph binding.
- **Risks:** S32_LE-only; behavior depends on correct bind/unbind sequencing to set mode as intended.
- **Study notes:** Key design point is dual use: standalone generator (no source) vs echo-ref/passthrough path (with source).

### FILE: [sources/multimedia/sof/src/audio/tone/tone.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/tone.c)
- **Purpose:** Core DSP and runtime logic for sine generation, ramps, repeats/sweeps, silence, and passthrough copy.
- **Important symbols/config:** `tonegen`, `tonegen_control`, `tone_s32_default`, `tone_s32_passthrough`, `tonegen_init/reset/update_f`.
- **Dependencies:** Fixed-point trig/math (`sin_fixed_32b`, Q-format helpers), sink/source ring-buffer APIs, `tone_state` config from header.
- **Integration role:** Shared processing backend called by both IPC3 and IPC4 wrappers.
- **Risks:** Tight fixed-point assumptions (Q formats) make overflow/scaling bugs subtle; supported sample rates are whitelist-based; non-passthrough path only writes when `source == NULL`, so mode/source contract must hold.
- **Study notes:** Understand timebase: many control fields are in 125us blocks, not raw samples/frames.

### FILE: [sources/multimedia/sof/src/audio/tone/tone.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/tone.h)
- **Purpose:** Shared constants, data structures, and inline control helpers for tone component.
- **Important symbols/config:** `tone_state`, `comp_data`, mode constants (`TONE_MODE_*`), defaults (`TONE_AMPLITUDE_DEFAULT`, `TONE_FREQUENCY_DEFAULT`), sample-rate/`2*pi/Fs` lookup tables.
- **Dependencies:** SOF core headers, `user/tone.h` for external control semantics, platform channel cap (`PLATFORM_MAX_CHANNELS`).
- **Integration role:** Contract layer between IPC frontends and DSP engine implementation.
- **Risks:** API comments refer to “samples” while implementation uses 125us block counters; possible interpretation mismatch for callers.
- **Study notes:** Inline setters intentionally map zero/negative values to neutral defaults (e.g., multipliers to 1.0, lengths to `INT32_MAX`).

### FILE: [sources/multimedia/sof/src/audio/tone/tone.toml](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/tone/tone.toml)
- **Purpose:** Module manifest template entry for Tone in topology/module packaging flow.
- **Important symbols/config:** `[[module.entry]]` with `name="TONE"`, `uuid=UUIDREG_STR_TONE`, `instance_count="40"`, `module_type="9"`, pin and `mod_cfg` arrays, `LOAD_TYPE` macro defaulting to `"0"`.
- **Dependencies:** Manifest/preprocessor tooling that expands `UUIDREG_STR_TONE`, `__COUNTER__`, and `LOAD_TYPE`.
- **Integration role:** Declares runtime-instantiable module metadata and resource/capability hints used by firmware/topology loaders.
- **Risks:** Magic numeric fields (`pin`, `mod_cfg`, `sched_caps`) are opaque and error-prone without schema cross-check.
- **Study notes:** Correlate these values with IPC4 module descriptor expectations and any platform-specific manifest validation scripts.

