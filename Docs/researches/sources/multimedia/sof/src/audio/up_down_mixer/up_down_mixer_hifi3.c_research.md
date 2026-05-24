# Research: sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer_hifi3.c

Source group: `group-025823-28b2df7f38ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/up_down_mixer/CMakeLists.txt`
- Purpose: Registers Up/Down mixer sources into the SOF build.
- Important symbols/configuration: `add_local_sources(sof up_down_mixer.c)`, `add_local_sources(sof up_down_mixer_hifi3.c)`.
- Dependencies: SOF build macros and target `sof`.
- Integration role: Ensures control-plane/module glue (`up_down_mixer.c`) and DSP kernels (`up_down_mixer_hifi3.c`) are both compiled.
- Risks: No conditional compile guard here; portability behavior relies on guards inside `up_down_mixer_hifi3.c`.
- Study notes: Source split cleanly separates module lifecycle/routing from optimized math kernels.

## `sources/multimedia/sof/src/audio/up_down_mixer/Kconfig`
- Purpose: Feature gate for this component.
- Important symbols/configuration: `config COMP_UP_DOWN_MIXER`, `depends on IPC_MAJOR_4`; help text documents supported conversions (to mono/stereo/5.1/7.1).
- Dependencies: IPC4 pipeline/module framework.
- Integration role: Controls whether coefficients and module code are compiled/available for IPC4 topologies.
- Risks: Capability list in help text must stay aligned with actual runtime function selection tables.
- Study notes: This is an IPC4-only component by design.

## `sources/multimedia/sof/src/audio/up_down_mixer/README.md`
- Purpose: High-level architecture and configuration entry points.
- Important symbols/configuration: Mentions `COMP_UP_DOWN_MIXER`, `up_down_mixer.c`, `up_down_mixer_hifi3.c`, `up_down_mixer.toml`, `UUIDREG_STR_UP_DOWN_MIXER`.
- Dependencies: Platform-specific module config in TOML; IPC4 UUID registration.
- Integration role: Documentation bridge between build/Kconfig and topology deployment.
- Risks: README claims can drift from code (supported transforms and platform tuning).
- Study notes: Useful map of where policy (Kconfig/TOML) vs implementation (C files) lives.

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer.c`
- Purpose: Module lifecycle + runtime routing: init, format validation, mix-routine selection, buffer process loop.
- Important symbols/configuration: `set_downmix_coefficients`, `select_mix_out_stereo/mono/5_1`, `init_mix`, `up_down_mixer_init/process/free`, `DECLARE_MODULE_ADAPTER`.
- Dependencies: SOF module adapter API, IPC4 audio format/channel enums, coefficient tables from `up_down_mixer_coef.h`, kernels declared in `up_down_mixer.h`.
- Integration role: Central dispatcher from IPC4 config (`ipc4_up_down_mixer_module_cfg`) to concrete DSP routine and output format metadata.
- Risks:  
  - `set_downmix_coefficients()` checks `cd->downmix_coefficients` instead of input `downmix_coefficients`, so custom coefficients may never be applied at init.  
  - `custom_coeffs` is global, shared across instances; multi-instance overwrite/race risk.  
  - `up_down_mixer_process()` uses `size_t ret` for APIs that return negative `int` errors, risking error-code corruption.  
  - Process path commits output based on sink free frames, not explicit min(input/output)-derived produced frames.
- Study notes: Conversion support is enforced by function-pointer selection plus strict channel/depth checks; output is normalized to 24-valid-in-32-bit container.

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer.h`
- Purpose: Public internal interface for mixer kernels, helpers, and private runtime state struct.
- Important symbols/configuration: `up_down_mixer_routine`, `create_channel_map`, `get_channel_location`, `get_channel_index`, `struct up_down_mixer_data`, extensive kernel prototypes.
- Dependencies: IPC4 channel enums/maps, SOF component/module headers.
- Integration role: Contract between control code (`up_down_mixer.c`) and architecture-specific implementations (`up_down_mixer_hifi3.c`).
- Risks:  
  - `create_channel_map()` returns `0xFFFFFFFF` for unsupported config; callers must guard against invalid map usage.  
  - `struct up_down_mixer_data` embeds coefficient arrays with same names as global tables; likely unused/confusing memory overhead.
- Study notes: Channel-map helpers are fundamental: most kernels derive per-channel byte offsets dynamically from map nibbles.

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer.toml`
- Purpose: IPC4 module manifest/topology tuning for `UPDWMIX`.
- Important symbols/configuration: `name="UPDWMIX"`, `uuid=UUIDREG_STR_UP_DOWN_MIXER`, `instance_count=15`, pin formats, platform-specific `mod_cfg` tables under `CONFIG_METEORLAKE` / `CONFIG_LUNARLAKE` / `CONFIG_SOC_ACE30||ACE40`.
- Dependencies: Preprocessor-configured platform macros, IPC4 topology generator/parser.
- Integration role: Encodes scheduling/cycle/buffer sizing presets per scenario and SoC family.
- Risks: Large static tables are brittle; mismatch with actual algorithm cost or channel cases can cause underruns/overprovisioning.
- Study notes: `mod_cfg` rows appear scenario-indexed performance envelopes (IBS/OBS/CPS/CPC coupling).

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer_coef.h`
- Purpose: Defines default downmix coefficient tables for 16-bit and 32-bit paths.
- Important symbols/configuration: `COMPUTE_COEFF_32BIT`, `COMPUTE_COEFF_16BIT`, arrays like `k_lo_ro_downmix32bit`, `k_scaled_*`, `k_half_scaled_*`, `k_quatro_mono_*`.
- Dependencies: `UP_DOWN_MIX_COEFFS_LENGTH` from IPC4 header; `CONFIG_COMP_UP_DOWN_MIXER`.
- Integration role: Source of default gain presets selected by input/output channel config in init.
- Risks: Coefficients are declared in a header as non-`static`; safe only if included by a single translation unit.
- Study notes: Tables reflect classic Lo/Ro-style weighting (e.g., ~0.707 center/surround contribution) with scaled variants for headroom.

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer_hifi3.c`
- Purpose: HiFi3-optimized implementations for all declared upmix/downmix/shift-copy routines; fallback stubs for non-HiFi3.
- Important symbols/configuration: guarded by `#if defined(__XCC__) && XCHAL_HAVE_HIFI3`; heavy use of Xtensa intrinsics (`AE_*`) and channel-map-derived addressing.
- Dependencies: Xtensa HiFi3 DSP ISA intrinsics, `up_down_mixer_data` state (maps, coefficients, config).
- Integration role: Execution engine invoked by `mix_routine` pointer set during init.
- Risks:  
  - Non-HiFi3 branch mostly `sof_panic(0)`; portability depends on never selecting this component on unsupported targets.  
  - `downmix16bit_stereo()` fallback is empty (no panic), creating silent no-op behavior if ever used in non-HiFi3 build.  
  - Several routines assume required channels exist; invalid/custom maps can drive bad offsets.  
  - `upmix32bit_quatro_to_5_1()` fallback-to-side lookup uses `cd->in_channel_map` for output slots, likely inconsistent.
- Study notes: Implementation pattern is “read mapped channels, apply packed coefficient pairs, accumulate L/R (or mono), write interleaved 32-bit output”; specialized variants reduce branching for common layouts (2.1, 3.1, 5.1, 7.1, etc.).

## `sources/multimedia/sof/src/audio/up_down_mixer/up_down_mixer_ipc4.h`
- Purpose: IPC4-facing config types/constants for this module instance.
- Important symbols/configuration: `channel_map`, `enum up_down_mix_coeff_select`, `UP_DOWN_MIX_COEFFS_LENGTH=8`, `struct ipc4_up_down_mixer_module_cfg`.
- Dependencies: IPC4 base config and channel-config enums.
- Integration role: Binary contract between host/topology and DSP module init logic.
- Risks: Comment for coefficient ordering appears outdated/incomplete vs 8-entry arrays and side-channel handling.
- Study notes: `coefficients_select` + optional `channel_map` are key knobs controlling default/custom gains and channel decoding behavior at init.

