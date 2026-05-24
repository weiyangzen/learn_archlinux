# Research: sources/multimedia/sof/src/audio/aria/CMakeLists.txt

Source group: `group-025730-bf29364bfa3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/aria/CMakeLists.txt`
- **Purpose:** Build wiring for ARIA component, switching between built-in compilation and IPC4 loadable-extension (`llext`) flow.
- **Important config/symbols:** `CONFIG_COMP_ARIA`, `CONFIG_LLEXT`, `add_subdirectory(llext ...)`, `add_local_sources(...)`.
- **Dependencies/integration:** Modular path adds `aria` module target dependency to `app`; non-modular path compiles `aria.c`, `aria_hifi5.c`, `aria_hifi3.c`, `aria_generic.c` directly into firmware.
- **Risks:** Build behavior depends on exact Kconfig value `"m"`; mis-set modular flags can silently switch integration model.
- **Study notes:** This file is the build-time pivot that decides runtime deployment style (static vs dynamically loadable).

## `sources/multimedia/sof/src/audio/aria/Kconfig`
- **Purpose:** Declares ARIA component feature flags and DSP optimization selection.
- **Important config/symbols:** `COMP_ARIA` (tristate), `depends on IPC_MAJOR_4`, choice among `ARIA_HIFI_MAX`, `ARIA_HIFI_4`, `ARIA_HIFI_3`, `ARIA_HIFI_NONE`.
- **Dependencies/integration:** ARIA is IPC4-only from this config perspective; HIFI choice controls which algorithm implementation is compiled/selected via `SOF_USE_HIFI(...)`.
- **Risks:** Feature not available for IPC major versions other than 4; wrong HIFI selection can reduce performance or disable ISA-specific code paths.
- **Study notes:** Help text captures algorithm contract: target gain levels (0/6/12/18 dB), clipping protection, ~1 ms latency.

## `sources/multimedia/sof/src/audio/aria/README.md`
- **Purpose:** High-level architecture and integration documentation for ARIA.
- **Important config/symbols:** Documents `Kconfig`, `CMakeLists.txt`, `aria.toml`, topology `aria.conf`, and MATLAB tuning blob generation under `tune/`.
- **Dependencies/integration:** Connects source code to topology generation and runtime control payload flow (extctl bytes, UUID, module configs).
- **Risks:** README references external topology/tuning assets; drift is possible if code and docs evolve independently.
- **Study notes:** Useful map for tracing end-to-end path: module registration -> topology widget -> control blob provisioning.

## `sources/multimedia/sof/src/audio/aria/aria.c`
- **Purpose:** Core module lifecycle and pipeline integration (`init/prepare/process/reset/free/set_configuration`) plus common buffering/state logic.
- **Important symbols/configuration:**  
  - `SOF_DEFINE_REG_UUID(aria)` and module interface registration (static adapter or `llext` manifest).  
  - `sof_aria_index_tab[]`: gain-state index remap table (comment says Windows driver alignment).  
  - `ARIA_SET_ATTENUATION` param ID handling in `aria_set_config`.  
  - `get_required_emory(...)` computes 1 ms internal buffer size (name typo only).
- **Dependencies/integration:** Uses SOF module adapter APIs, IPC4 base/init config, circular buffer helpers, and delegates DSP-specific work to `aria_algo_calc_gain()` / `aria_algo_get_data_func()` from HIFI/generic files.
- **Risks:**  
  - Only supports `SOF_IPC_FRAME_S24_4LE`; format mismatch fails prepare.  
  - `set_configuration` accepts only whole `uint32_t` fragment and ignores fragmentation metadata parameters.  
  - Attenuation clamping prevents overflow but can hide caller misconfiguration.
- **Study notes:** Processing model is “1 ms delayed lookahead-ish gain smoothing”: compute gain from current input, output from delayed circular buffer, then push current input into buffer.

## `sources/multimedia/sof/src/audio/aria/aria.h`
- **Purpose:** Public internal header defining ARIA constants, private state, and algorithm function interfaces.
- **Important symbols/configuration:** `ARIA_MAX_GAIN_STATES=10`, `ARIA_MAX_ATT=3`, `struct aria_data`, `aria_get_data_func`, `struct ipc4_aria_module_cfg`.
- **Dependencies/integration:** Couples module adapter (`processing_module`) to DSP-specific algorithm backends via function pointers and shared state.
- **Risks:** State struct has many tightly coupled fields (buffer pointers/offset/gain state); invariants are maintained by init/reset paths, so partial initialization would be fragile.
- **Study notes:** `ipc4_aria_module_cfg` packs base module config plus `attenuation`; this mirrors what `aria_init` expects from `init_data`.

## `sources/multimedia/sof/src/audio/aria/aria.toml`
- **Purpose:** IPC4 module manifest/topology metadata template for ARIA instances and performance/config presets.
- **Important symbols/configuration:** `name="ARIA"`, `uuid=UUIDREG_STR_ARIA`, `instance_count="8"`, pin descriptors, and `mod_cfg` table entries (CPS/IBS/OBS/etc.).
- **Dependencies/integration:** Consumed by topology/config tooling rather than C runtime directly; aligns with module UUID/type and scheduler capabilities.
- **Risks:** Hardcoded `mod_cfg` performance tuples can become stale versus actual algorithm cost on new DSP targets/toolchains.
- **Study notes:** `LOAD_TYPE` macro enables conditional packaging behavior (e.g., static vs loadable module workflows).

## `sources/multimedia/sof/src/audio/aria/aria_generic.c`
- **Purpose:** Non-HIFI fallback implementation of ARIA gain estimation and sample scaling.
- **Important symbols/configuration:** `SOF_USE_HIFI(NONE, ARIA)`, `aria_algo_calc_gain`, `aria_algo_get_data`, `aria_algo_get_data_func`.
- **Dependencies/integration:** Uses generic stream helpers (`audio_stream_*`, `cir_buf_*`) and shared state/index table from `aria.c`.
- **Risks:** Scalar implementation is likely slower than HIFI variants; still must preserve exact fixed-point behavior and wrap handling.
- **Study notes:** Gain path: detect peak absolute S24 sample -> compute safe gain if clipping risk -> interpolate gain across frame block for smooth transition.

## `sources/multimedia/sof/src/audio/aria/aria_hifi3.c`
- **Purpose:** HIFI3/HIFI4 optimized ARIA backend using Xtensa intrinsics.
- **Important symbols/configuration:** `SOF_USE_HIFI(3, ARIA) || SOF_USE_HIFI(4, ARIA)`, separate odd/even channel output functions, vectorized peak detection and multiply/round path.
- **Dependencies/integration:** Requires Xtensa HIFI headers and DSP ISA support; runtime function dispatch chooses odd/even channel routine.
- **Risks:** ISA-specific code is harder to validate/maintain; odd/even split increases test surface (channel parity-dependent behavior).
- **Study notes:** Shift math (`31 - att - 24`) and `AE_ROUND24X2F48SSYM` indicate fixed-point scaling tuned for S24-in-32 container semantics.

## `sources/multimedia/sof/src/audio/aria/aria_hifi5.c`
- **Purpose:** HIFI5 optimized ARIA backend with circular address register usage for input/output efficiency.
- **Important symbols/configuration:** `SOF_USE_HIFI(5, ARIA)`, `set_circular_buf0/1`, HIFI5 load/store intrinsics, odd/even channel specialized writers.
- **Dependencies/integration:** Requires HIFI5 ISA and circular buffer register support; integrates through same `aria_algo_*` interfaces.
- **Risks:**  
  - In `aria_algo_calc_gain`, loop `for (i = 0; i < n; i += 4)` plus separate `left = n & 3` tail handling appears inconsistent and may over-read when `n` is not multiple of 4.  
  - ISA-specific circular addressing is sensitive to pointer/buffer boundary correctness.
- **Study notes:** Compared with HIFI3 path, this version favors tighter looping and hardware circular buffers to reduce wrap-check overhead.

