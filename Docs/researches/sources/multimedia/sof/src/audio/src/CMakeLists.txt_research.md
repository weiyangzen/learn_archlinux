# Research: sources/multimedia/sof/src/audio/src/CMakeLists.txt

Source group: `group-025802-8761d29be63f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/sof/src/audio/src/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/CMakeLists.txt)
- Purpose: Build wiring for SRC component sources across generic/HiFi backends, IPC3/IPC4 glue, optional SRC_LITE, and Zephyr vs non-Zephyr targets.
- Important symbols/config: `base_files`, `CONFIG_IPC_MAJOR_3/4`, `CONFIG_COMP_SRC_LITE`, `CONFIG_COMP_SRC=="m"`, `CONFIG_LLEXT`, `is_zephyr()`.
- Dependencies: Zephyr build system (`zephyr_library_sources`), SOF local source macros (`add_local_sources`), optional `llext` subdirectory.
- Integration role: Chooses whether SRC is linked statically, as local library code, or as modular LLEXT component.
- Risks: Build-time feature matrix can silently exclude needed files if Kconfig combos are inconsistent; module-vs-builtin path differences may hide integration bugs.
- Study notes: Confirm expected artifact path for each platform (`app` dependency in LLEXT path) when debugging “module not found” issues.

## [sources/multimedia/sof/src/audio/src/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/Kconfig)
- Purpose: Defines SRC feature enablement and coefficient set selection.
- Important symbols/config: `COMP_SRC`, `COMP_SRC_LITE`, choice of `COMP_SRC_STD/SMALL/TINY/IPC4_FULL_MATRIX`.
- Dependencies: Memory/perf budgets implied by coefficient tables; ties directly to compile-time header inclusion in `src.c`.
- Integration role: Primary control plane for conversion coverage, quality, and RAM/runtime footprint.
- Risks: Mis-selection can cause unsupported conversion pairs or higher-than-expected RAM use; `TINY` explicitly trades quality for size.
- Study notes: Keep Kconfig choice aligned with product audio quality targets and IPC version expectations.

## [sources/multimedia/sof/src/audio/src/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/README.md)
- Purpose: High-level architecture overview for synchronous polyphase SRC and related config/topology assets.
- Important symbols/config: Mentions `COMP_SRC_*` variants, `src.toml`, topology `src.conf`, UUIDs, tuning scripts.
- Dependencies: MATLAB coefficient generation pipeline and topology tooling.
- Integration role: Onboarding map tying build/runtime pieces together.
- Risks: Documentation can drift from code (especially platform limits and conversion matrices).
- Study notes: Treat as orientation; verify specifics in `Kconfig`, `src.toml`, and active coefficient headers.

## [sources/multimedia/sof/src/audio/src/src.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src.c)
- Purpose: Main SRC module binding layer; selects coefficient tables and exposes module interface/init paths.
- Important symbols/config: `src_prepare()`, compile-time include switch (`SRC_SHORT`, `COMP_SRC_*`), `src_interface`, `CONFIG_COMP_SRC_MODULE`.
- Dependencies: `src_common.*` core routines, generated coefficient headers, LLEXT manifest macros.
- Integration role: Bridges static coefficient matrices to runtime setup (`src_param_set`, stage allocation, generic prepare).
- Risks: Wrong compile-time coefficient config triggers build error; prepare path assumes exactly 1 source and 1 sink.
- Study notes: Compare with `src_lite.c`; they share logic but different coefficient includes and UUID/manifest entries.

## [sources/multimedia/sof/src/audio/src/src.toml](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src.toml)
- Purpose: Declares module entries and per-platform scheduling/resource profiles for SRC (and optional SRC_LITE).
- Important symbols/config: `module.entry`, `UUIDREG_STR_SRC4`, `mod_cfg` tuples, platform guards (`CONFIG_METEORLAKE`, `CONFIG_LUNARLAKE`, `CONFIG_SOC_ACE30/40`), `LOAD_TYPE`.
- Dependencies: Topology/module loader consuming this schema; platform Kconfig defines.
- Integration role: Runtime provisioning contract for IPC4-style module instantiation and expected CPS/IBS/OBS capacities.
- Risks: Large hardcoded tables are error-prone; one visible zero-CPS row in ACE block may be intentional or a trap for perf sizing.
- Study notes: Map `mod_cfg` index values to real conversion scenarios before tuning throughput/latency issues.

## [sources/multimedia/sof/src/audio/src/src_common.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_common.c)
- Purpose: Core runtime engine: buffer sizing, stage init, processing loop selection (copy/1-stage/2-stage), lifecycle handlers.
- Important symbols/config: `src_buffer_lengths`, `init_stages`, `src_polyphase_init`, `src_2s`, `src_1s`, `src_params_general`, `src_allocate_copy_stages`.
- Dependencies: Source/sink APIs, module allocator (`mod_alloc`, `mod_fast_get`), stage tables from coefficient headers.
- Integration role: Central execution path used by both IPC3/IPC4 frontends and SRC/SRC_LITE variants.
- Risks: Complex circular-buffer math and stage timing logic are sensitive to off-by-one/wrap errors; unsupported rate combos return fallback/error.
- Study notes: Debug flow is `prepare -> src_param_set -> allocate stages -> params_general -> prepare_general -> process`.

## [sources/multimedia/sof/src/audio/src/src_common.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_common.h)
- Purpose: Shared types, inline helpers, and public function contracts for SRC implementation variants.
- Important symbols/config: `struct src_stage`, `src_param`, `src_state`, `polyphase_src`, `comp_data`, wrap helpers, `SRC_UUID` mapping by IPC major.
- Dependencies: IPC structs (`ipc_config_src`/`ipc4_config_src`), module adapter and stream interfaces.
- Integration role: ABI boundary across generic/optimized kernels and IPC-specific files.
- Risks: `coefs` typed as `const void *` relies on consistent `SRC_SHORT` handling; mismatch risks incorrect arithmetic.
- Study notes: `src_find_fs`, delay length helpers, and function pointer fields in `comp_data` explain most runtime dispatch behavior.

## [sources/multimedia/sof/src/audio/src/src_config.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_config.h)
- Purpose: Compile-time selection of DSP-optimized backend and coefficient width mode.
- Important symbols/config: `SRC_HIFI5/4/3/HIFIEP/GENERIC`, `SRC_SHORT`.
- Dependencies: Xtensa capability macros (`SOF_USE_MIN_HIFI`, `SOF_USE_HIFI`) and `CONFIG_COMP_SRC_TINY`.
- Integration role: Determines which `src_hifi*.c` or generic implementation is compiled and whether 16-bit or 32-bit taps are expected.
- Risks: Build config mismatch can select suboptimal or incompatible backend.
- Study notes: `SRC_SHORT=1` is tightly coupled to tiny coefficient headers and arithmetic shifts.

## [sources/multimedia/sof/src/audio/src/src_generic.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_generic.c)
- Purpose: Portable C fallback implementation of polyphase SRC stage processing.
- Important symbols/config: `fir_filter_generic`, `src_polyphase_stage_cir`, `src_polyphase_stage_cir_s16`.
- Dependencies: `src_common.h` state/stage structures and format config macros.
- Integration role: Reference implementation used when no HiFi SIMD backend is selected.
- Risks: Performance is lower than HiFi variants; correctness depends on careful wrap/shift handling for multiple formats.
- Study notes: Good baseline for understanding algorithm before reading Xtensa intrinsic versions.

## [sources/multimedia/sof/src/audio/src/src_hifi2ep.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_hifi2ep.c)
- Purpose: Xtensa HiFi2 EP optimized SRC kernel.
- Important symbols/config: intrinsic-heavy `fir_filter`, `src_polyphase_stage_cir`, `src_polyphase_stage_cir_s16`, gated by `SRC_HIFIEP`.
- Dependencies: `xt_hifi2.h`, circular buffer registers/intrinsics, same stage metadata as generic path.
- Integration role: Drop-in accelerated implementation behind shared function signatures.
- Risks: Intrinsic code is architecture-specific and harder to audit; alignment/stride assumptions are strict.
- Study notes: Compare with generic path to validate math equivalence during platform-specific bug hunts.

## [sources/multimedia/sof/src/audio/src/src_hifi3.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_hifi3.c)
- Purpose: Xtensa HiFi3 optimized SRC kernel.
- Important symbols/config: same processing entrypoints as other backends; `SRC_HIFI3` gating.
- Dependencies: `xt_hifi3.h` intrinsics and circular buffer primitives.
- Integration role: Performance backend selected by `src_config.h` for HiFi3-capable targets.
- Risks: Multiple fixed-point formats and manual shifts increase regression risk when changing coefficient formats.
- Study notes: 16-bit and 32-bit coefficient codepaths are both implemented; verify both in test coverage.

## [sources/multimedia/sof/src/audio/src/src_hifi4.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_hifi4.c)
- Purpose: Xtensa HiFi4 optimized SRC kernel with dedicated 2-channel fast path.
- Important symbols/config: `fir_filter_2ch`, `fir_filter`, `SRC_COEF_SIZE`, `MIN` fallback for Zephyr.
- Dependencies: `xt_hifi4.h`, Zephyr util header when applicable.
- Integration role: Backend specialization improving common stereo path efficiency.
- Risks: Duplicate logic across HiFi4/HiFi5 can diverge; comments mention alignment TODOs for coefficients.
- Study notes: Stereo fast path branch (`nch == 2`) is likely the hot path to profile first.

## [sources/multimedia/sof/src/audio/src/src_hifi5.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_hifi5.c)
- Purpose: Xtensa HiFi5 optimized SRC kernel, structurally similar to HiFi4 with newer intrinsics.
- Important symbols/config: `fir_filter_2ch`, `fir_filter`, `AE_LA128_PP`/`AE_LA32X2X2_IP` usage for 32-bit taps.
- Dependencies: `xt_hifi5.h`, shared stage/state contracts.
- Integration role: Highest-tier DSP backend selected on HiFi5-capable platforms.
- Risks: SIMD alignment requirements and architecture-specific behavior can produce subtle data corruption if assumptions break.
- Study notes: Keep parity checks against generic path for new coefficient sets or format-depth changes.

## [sources/multimedia/sof/src/audio/src/src_ipc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_ipc.h)
- Purpose: Defines IPC4 SRC private config payload (`ipc4_config_src`).
- Important symbols/config: `struct ipc4_config_src { base; sink_rate; }`.
- Dependencies: `ipc4/base-config.h` and IPC config headers.
- Integration role: Shared config type consumed by IPC4 init/prepare logic.
- Risks: Struct size/layout must match firmware-module init blob exactly.
- Study notes: `sink_rate` is explicit extra field beyond `ipc4_base_module_cfg`.

## [sources/multimedia/sof/src/audio/src/src_ipc3.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_ipc3.c)
- Purpose: IPC3-specific SRC module init and format/rate validation.
- Important symbols/config: `src_rate_check`, `src_stream_pcm_*_rate_check`, `src_prepare_general`, `src_init`.
- Dependencies: IPC3 config struct (`ipc_config_src`), stream format enums, shared common core.
- Integration role: Supplies IPC3 policy decisions while delegating core processing to `src_common.c`.
- Risks: Strict source/sink format equality check can reject mixed-format pipelines.
- Study notes: `src_set_params()` is no-op for IPC3; host-provided params are treated as authoritative.

## [sources/multimedia/sof/src/audio/src/src_ipc4.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_ipc4.c)
- Purpose: IPC4-specific SRC init/param derivation, including sink parameter programming and DP period calculation.
- Important symbols/config: `src_set_params`, `src_get_source_sink_params`, `src_prepare_general`, IPC4 depth-based dispatch.
- Dependencies: IPC4 audio format conversion helpers, scheduler domain constants, sink API.
- Integration role: Adapts IPC4 module config into runtime stream/sink settings before shared SRC core executes.
- Risks: Period calculation path for DP domain depends on sink sizing assumptions; invalid depth handling is fail-fast.
- Study notes: IPC4 path sets `source_rate/sink_rate/channels/sample_container_bytes` during init earlier than IPC3.

## [sources/multimedia/sof/src/audio/src/src_lite.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/src/src_lite.c)
- Purpose: SRC_LITE module variant using reduced coefficient tables but same runtime pipeline.
- Important symbols/config: `src_lite_prepare`, `src_lite_interface`, `SOF_DEFINE_REG_UUID(src_lite)`.
- Dependencies: `coef/src_lite_int32_*` tables and shared `src_common` logic.
- Integration role: Optional low-cost SRC module exported separately (and in LLEXT manifest when enabled).
- Risks: Code duplication with `src_prepare()` can drift; comments acknowledge identical logic except coefficient headers.
- Study notes: Validate topology UUID selection (`SRC` vs `SRC_LITE`) when conversion matrix expectations differ.

