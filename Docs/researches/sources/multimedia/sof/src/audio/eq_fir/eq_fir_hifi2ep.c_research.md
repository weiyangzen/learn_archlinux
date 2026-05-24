# Research: sources/multimedia/sof/src/audio/eq_fir/eq_fir_hifi2ep.c

Source group: `group-025752-49117d917a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/CMakeLists.txt`
- **Purpose**: Build wiring for FIR EQ component, including static build vs loadable extension (`llext`) mode.
- **Important symbols/configuration**:
  - `CONFIG_COMP_FIR == "m"` + `CONFIG_LLEXT`: builds `llext` subdir and adds dependency `app -> eq_fir`.
  - Otherwise compiles core sources plus ISA-specific and IPC-specific files.
  - IPC split: `CONFIG_IPC_MAJOR_3` adds `eq_fir_ipc3.c`, `CONFIG_IPC_MAJOR_4` adds `eq_fir_ipc4.c`.
- **Dependencies**: CMake helpers (`add_local_sources`, `add_subdirectory`), global config symbols.
- **Integration role**: Selects which implementation units are present in firmware image.
- **Risks**: Misconfigured IPC major or module mode can exclude required source files and break linkage/runtime behavior.
- **Study notes**: This file is the first gate for architecture/IPC specialization; verify it when FIR symbols are missing.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/Kconfig`
- **Purpose**: Declares FIR EQ feature toggle.
- **Important symbols/configuration**:
  - `config COMP_FIR` is `tristate`.
  - `select MATH_FIR`, `select COMP_BLOB`, `depends on COMP_MODULE_ADAPTER`.
  - Defaults: modular (`m`) under `LIBRARY_DEFAULT_MODULAR`, else built-in (`y`).
- **Dependencies**: Kconfig graph (`MATH_FIR`, blob handling, module adapter framework).
- **Integration role**: Enables FIR component and required math/blob infrastructure.
- **Risks**: Performance depends heavily on MAC-capable ISA/compiler combination (noted explicitly in help).
- **Study notes**: The help text documents expected performance variability and tap-count constraints on non-MAC builds.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/README.md`
- **Purpose**: High-level architecture and configuration map for FIR EQ module.
- **Important symbols/configuration**:
  - Describes FIR dataflow (`Input -> FIR -> Output`) and links to Kconfig/CMake/TOML/topology/tuning workflow.
  - Notes EQFIR UUID presence in topology config.
- **Dependencies**: References topology includes and MATLAB tuning scripts, but does not define code behavior directly.
- **Integration role**: Orientation document connecting build, topology, and coefficient-generation toolchain.
- **Risks**: Possible drift vs implementation; this is descriptive and not enforced.
- **Study notes**: Good entry point before reading `eq_fir.c`, especially for config blob provenance.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir.c`
- **Purpose**: Main FIR EQ module lifecycle/config/process implementation.
- **Important symbols/configuration**:
  - Core private state in `struct comp_data` (via header).
  - Config parsing/validation: `eq_fir_init_coef()`, `eq_fir_validator()`.
  - Runtime setup: `eq_fir_setup()` allocates shared delay memory and binds per-channel FIR.
  - Processing path: `eq_fir_process()` hot-swaps config when new blob arrives; sets passthrough if all channels bypass.
  - Frame constraint: masks to even frame count (`frame_count &= ~0x1`) for optimized kernels.
  - Module interface: `eq_fir_interface` with init/free/config/process/prepare/reset hooks.
  - Dual registration path: `CONFIG_COMP_FIR_MODULE` (LLEXT manifest) vs built-in adapter declaration.
- **Dependencies**: Module adapter APIs, data blob handler, FIR math APIs, audio stream/buffer APIs, IPC control structures, platform channel limits.
- **Integration role**: Owns end-to-end FIR EQ behavior from control-plane blob updates to data-plane filtering.
- **Risks**:
  - Odd frame remainder is not processed in this call path (intentional for alignment safety); can affect tail handling assumptions.
  - Config blob integrity is critical; malformed response/channel maps return `-EINVAL`.
  - Build-specific FIR length cap (`FIR_MAX_LENGTH_BUILD_SPECIFIC`) may reject large filters.
- **Study notes**: `eq_fir_init_coef()` has dual mode (validate-only when `fir == NULL`), central to safe live reconfiguration.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir.h`
- **Purpose**: FIR EQ private declarations, function prototypes, and format/ISA dispatch helpers.
- **Important symbols/configuration**:
  - `struct comp_data`: FIR state array, blob handler, config pointer, delay buffer, selected processing function.
  - Format-specific prototypes: `eq_fir_s16/s24/s32` and `eq_fir_2x_*`.
  - Dispatch helpers `set_s16_fir/set_s24_fir/set_s32_fir` choose optimized 2x variants on HiFi2+, generic otherwise.
  - Declares `set_fir_func()` and `eq_fir_params()` (IPC-specific implementations).
- **Dependencies**: FIR math headers gated by `SOF_USE_HIFI*`, format config macros, module adapter types.
- **Integration role**: Contract layer between core logic (`eq_fir.c`) and ISA/IPC-specialized translation units.
- **Risks**: Conditional compilation matrix is broad; disabled format macros can make some runtime formats invalid.
- **Study notes**: Dispatch indirection is compile-time + runtime combined (ISA at compile, sample format at runtime).

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir.toml`
- **Purpose**: Module manifest/topology metadata for EQFIR in IPC4-style module tables.
- **Important symbols/configuration**:
  - `module.entry`: `name="EQFIR"`, `uuid=UUIDREG_STR_EQ_FIR`, `instance_count="40"`, `module_type="9"`.
  - Scheduling caps and pin descriptors (input/output capabilities).
  - `mod_cfg` includes `IS_BYTES=4096`, `CPS=1000000`, buffer sizes (`IBS/OBS=128`).
- **Dependencies**: Macro expansion environment (`LOAD_TYPE`, `UUIDREG_STR_EQ_FIR`, `__COUNTER__`), topology tooling.
- **Integration role**: Defines how firmware/module loader/topology infrastructure instantiates EQFIR.
- **Risks**: Static limits (instance count, buffer sizes) may constrain deployments if platform needs differ.
- **Study notes**: Treat as deployment contract rather than DSP algorithm code.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir_generic.c`
- **Purpose**: Generic (non-HiFi optimized) FIR processing kernels for S16/S24/S32.
- **Important symbols/configuration**:
  - Compiled only under `SOF_USE_HIFI(NONE, FILTER)`.
  - Per-format loops call `fir_32x16()` and convert/scalar-saturate outputs (`sat_int16`, `sat_int24`, direct s32).
  - Wrap-safe processing via `audio_stream_bytes_without_wrap()` / `audio_stream_wrap()`.
- **Dependencies**: Generic FIR math API, audio stream pointer/wrap utilities.
- **Integration role**: Baseline fallback implementation when ISA-specific kernels are unavailable.
- **Risks**: Lower performance than HiFi2/HiFi3 paths; per-sample scalar loops can be cycle-heavy.
- **Study notes**: Good reference for algorithmic correctness due to straightforward structure.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir_hifi2ep.c`
- **Purpose**: HiFi2 EP optimized FIR kernels processing two sequential samples per call.
- **Important symbols/configuration**:
  - Enabled under `SOF_USE_HIFI(2, FILTER)`.
  - Implements `eq_fir_2x_s16/s24/s32`.
  - Uses `fir_hifiep_setup_circular()` and `fir_32x16_2x()` with per-channel shift control from `fir_get_lrshifts()`.
- **Dependencies**: Xtensa HiFi2 intrinsics/headers and HiFi2 FIR math implementation.
- **Integration role**: Performance path selected by header dispatch helpers when build targets HiFi2.
- **Risks**: Assumes even-frame processing contract; misuse with odd-frame logic can break delay-line alignment.
- **Study notes**: S16/S24 explicitly upshift to Q1.31-compatible domain before filtering.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir_hifi3.c`
- **Purpose**: HiFi3+ optimized FIR kernels with vector/intrinsic-based 2-sample processing.
- **Important symbols/configuration**:
  - Enabled under `SOF_USE_MIN_HIFI(3, FILTER)`.
  - Implements `eq_fir_2x_s16/s24/s32` using HiFi3 intrinsics (`AE_*` macros).
  - Handles ring-buffer wrap boundaries with `audio_stream_samples_without_wrap_*`.
- **Dependencies**: HiFi3 FIR core, Xtensa HiFi3 intrinsics, format-specific stream helpers.
- **Integration role**: Highest-performance FIR path on capable Xtensa DSP targets.
- **Risks**: Intrinsic-heavy code is architecture-specific and harder to audit/port; subtle shift/rounding errors would be format-sensitive.
- **Study notes**: Unlike HiFi2 file’s simpler loops, this one chunk-processes wrap-safe blocks for robust circular-buffer handling.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir_ipc3.c`
- **Purpose**: IPC3-specific runtime format dispatch and params hook.
- **Important symbols/configuration**:
  - `set_fir_func()` switches on `enum sof_ipc_frame` (`S16_LE`, `S24_4LE`, `S32_LE`) and sets kernel pointer.
  - `eq_fir_params()` is a no-op returning 0 for IPC3 path.
- **Dependencies**: IPC3 frame enums, compiled format support macros, shared dispatch helpers in header.
- **Integration role**: Bridges IPC3 stream format metadata to FIR processing function selection.
- **Risks**: Unsupported format at runtime yields `-EINVAL`; depends on coherent pipeline format negotiation.
- **Study notes**: Minimal glue layer; all heavy logic remains in core and architecture files.

## FILE: `sources/multimedia/sof/src/audio/eq_fir/eq_fir_ipc4.c`
- **Purpose**: IPC4-specific format/params handling for FIR module.
- **Important symbols/configuration**:
  - `set_fir_func()` dispatches by `valid_bit_depth` from `mod->priv.cfg.base_cfg.audio_fmt`.
  - `eq_fir_params()` converts IPC4 base config to stream params, sets period frames, updates source/sink buffer formats.
- **Dependencies**: IPC4 config helpers (`ipc4_base_module_cfg_to_stream_params`, `ipc4_update_buffer_format`), module adapter state.
- **Integration role**: Ensures runtime buffer/stream config is synchronized with IPC4 module configuration before processing.
- **Risks**:
  - Invalid/unsupported `valid_bit_depth` returns `-EINVAL`.
  - Typo in error log string (`valid_bith_depth`) is harmless but can hinder log filtering.
- **Study notes**: IPC4 path has more active parameter propagation than IPC3, so config mismatch bugs are more likely to surface here first.

