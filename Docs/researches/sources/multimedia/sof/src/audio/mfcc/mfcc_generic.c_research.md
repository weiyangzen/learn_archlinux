# Research: sources/multimedia/sof/src/audio/mfcc/mfcc_generic.c

Source group: `group-025765-04bc531cfc21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/mfcc/CMakeLists.txt`
- **Purpose**: Build wiring for MFCC component sources, with optional loadable-extension (`llext`) path.
- **Important symbols/config**: `CONFIG_COMP_MFCC`, `CONFIG_LLEXT`, `add_subdirectory(llext ...)`, `add_local_sources(...)`.
- **Dependencies**: SOF app target (`app`), mfcc module target (`mfcc`), source files (`mfcc.c`, `mfcc_setup.c`, `mfcc_common.c`, `mfcc_generic.c`, `mfcc_hifi4.c`, `mfcc_hifi3.c`).
- **Integration role**: Chooses static inclusion vs modular build; ensures `app` depends on MFCC when built as module (`m`).
- **Risks**: Build-mode divergence (static vs llext) can hide runtime differences; dependency only added in modular branch.
- **Study notes**: Confirm `llext` subdir exports target name `mfcc` and ABI-compatible `module_interface`.

## `sources/multimedia/sof/src/audio/mfcc/Kconfig`
- **Purpose**: Defines `COMP_MFCC` feature gate and pulls required math/auditory subsystems.
- **Important symbols/config**: `config COMP_MFCC` (`tristate`), `depends on COMP_MODULE_ADAPTER`, many `select` clauses (FFT, DCT, mel filterbank, logs, sqrt, window, etc.), defaults `m`/`y`.
- **Dependencies**: Module-adapter framework and fixed-point DSP math libraries.
- **Integration role**: Central enablement point controlling compilation and transitive DSP primitives.
- **Risks**: `select` can force heavy dependencies globally; mismatch risk with docs if selected lib names drift.
- **Study notes**: Validate selected feature set against actual runtime code paths (e.g., 32-bit mel filterbank usage).

## `sources/multimedia/sof/src/audio/mfcc/README.md`
- **Purpose**: High-level MFCC architecture and configuration entry points.
- **Important symbols/config**: Pipeline stages (Window -> FFT -> Mel -> DCT), references to `COMP_MFCC`, `mfcc.toml`, topology widget UUID.
- **Dependencies**: Kconfig/CMake/topology tooling (`tools/topology/.../mfcc.conf`), tuning tool path.
- **Integration role**: Onboarding/documentation bridge between DSP code and topology/config generation.
- **Risks**: Documentation drift: README mentions `MATH_16BIT_MEL_FILTERBANK`, while Kconfig snippet selects `MATH_32BIT_MEL_FILTERBANK`.
- **Study notes**: Treat as conceptual map; verify details against current code (`mfcc_setup.c` and Kconfig).

## `sources/multimedia/sof/src/audio/mfcc/mfcc.c`
- **Purpose**: Component lifecycle and runtime glue for MFCC processing module.
- **Important symbols/config**: `mfcc_interface`, `mfcc_init/free/prepare/process/reset`, `mfcc_fm` format-function map, `mfcc_setup`, blob handlers (`comp_data_blob_*`), module registration (`DECLARE_MODULE_ADAPTER` / llext manifest).
- **Dependencies**: Module adapter framework, data blob control path, stream/buffer APIs, `mfcc_setup.c` allocation/setup, format-specific workers in `mfcc_common.c`.
- **Integration role**: IPC/config entry point + scheduler-executed process callback; selects processing function by source frame format.
- **Risks**: `mfcc_find_func()` ignores `sink_format`; format compatibility assumptions may be implicit. `process` uses manual buffer accounting (TODO references `module_update_buffer_position()`), potential drift with framework expectations.
- **Study notes**: Trace `prepare -> mfcc_setup -> mfcc_func dispatch` first; then inspect control blob format in `user/mfcc.h`.

## `sources/multimedia/sof/src/audio/mfcc/mfcc.toml`
- **Purpose**: Module manifest/topology descriptor for MFCC instance creation.
- **Important symbols/config**: `[[module.entry]]`, `name="MFCC"`, `uuid=UUIDREG_STR_MFCC`, `instance_count="40"`, `module_type="9"`, `sched_caps`, `pin`, `mod_cfg`, `LOAD_TYPE`.
- **Dependencies**: Topology/module loader toolchain macros (`UUIDREG_STR_MFCC`, `__COUNTER__`), runtime scheduler/domain model.
- **Integration role**: Supplies packaging/runtime metadata used to instantiate MFCC in firmware topology.
- **Risks**: Magic numeric fields (`pin`, `mod_cfg`, `module_type`) are opaque and easy to misconfigure; may desync with code assumptions.
- **Study notes**: Cross-check with generated topology artifacts and `mfcc` widget config in topology include files.

## `sources/multimedia/sof/src/audio/mfcc/mfcc_common.c`
- **Purpose**: Core MFCC runtime algorithm path plus sink output framing for s16/s24/s32.
- **Important symbols/config**: `mfcc_stft_process`, `mfcc_fill_fft_buffer`, `mfcc_s16_default`, `mfcc_s24_default`, `mfcc_s32_default`, `MFCC_MAGIC`, mel-only vs cepstral branch, dynamic `mmax` logic.
- **Dependencies**: FFT execution (`fft_execute_32`), mel filterbank (`psy_apply_mel_filterbank_32`), matrix ops (`mat_multiply`), lifter matrix, stream wrap helpers.
- **Integration role**: Converts buffered PCM to feature vectors and writes packetized output (magic + payload + zero-fill) constrained by period.
- **Risks**: Fixed-point scaling is delicate (multiple Q formats); output packing differs by format/mode and can be regression-prone. First-output gating (`waiting_fill`) affects latency behavior.
- **Study notes**: Map Q-format transitions (Q9.23 <-> Q9.7 <-> Q9.15) and per-format packing rules before making changes.

## `sources/multimedia/sof/src/audio/mfcc/mfcc_generic.c`
- **Purpose**: Portable (non-HIFI-ISA) implementations for input copy/pre-emphasis, overlap handling, and windowing.
- **Important symbols/config**: `mfcc_source_copy_s16/s24/s32`, `mfcc_fill_prev_samples`, `mfcc_apply_window`, compile guard `MFCC_GENERIC`.
- **Dependencies**: Stream/buffer circular APIs, fixed-point macros (`Q_SHIFT*`, saturation), state fields (`emph`, `source_channel`).
- **Integration role**: Backend selected by build/arch macros; feeds common STFT path with normalized int16 samples.
- **Risks**: Comment notes potential overflow concern in `mfcc_apply_window` (TODO). Sample-format conversion/shifts must match expectations in downstream math.
- **Study notes**: Compare behavior against HIFI3/HIFI4 variants to ensure algorithmic equivalence, not just performance difference.

## `sources/multimedia/sof/src/audio/mfcc/mfcc_hifi3.c`
- **Purpose**: Xtensa HiFi3-optimized backend for source copy, overlap extraction, and windowing.
- **Important symbols/config**: `MFCC_HIFI3`, intrinsics (`AE_*`), circular setup (`set_circular_buf0`), optimized `mfcc_source_copy_*`, `mfcc_fill_prev_samples`, `mfcc_apply_window`.
- **Dependencies**: Xtensa HiFi3 TIE intrinsics/header, SOF stream/buffer primitives, same `mfcc_state` contract as generic path.
- **Integration role**: Architecture-specific acceleration drop-in for generic helpers.
- **Risks**: ISA-specific pointer/circular semantics are brittle; comment flags unexpected aligned-load behavior workaround. Harder to debug portability issues.
- **Study notes**: Validate numerical parity with generic for all formats and pre-emphasis enabled/disabled cases.

## `sources/multimedia/sof/src/audio/mfcc/mfcc_hifi4.c`
- **Purpose**: Xtensa HiFi4-optimized backend, similar responsibilities to HiFi3 with dual circular-buffer setup.
- **Important symbols/config**: `MFCC_HIFI4`, `set_circular_buf0/1`, `AE_S16_0_XC1`, format-specific `mfcc_source_copy_*`, optimized window/prev-sample routines.
- **Dependencies**: HiFi4 intrinsics/header, direct use of `source->r_ptr/addr/end_addr`, MFCC state/buffer structures.
- **Integration role**: Fast-path implementation for HiFi4 DSP targets; shares common downstream processing (`mfcc_common.c`).
- **Risks**: Assumes circular buffer boundaries are correctly configured; direct pointer arithmetic can amplify integration bugs. Needs strict alignment with framework buffer invariants.
- **Study notes**: Focus review on circular-buffer correctness under wraparound and channel-stride edge cases.

## `sources/multimedia/sof/src/audio/mfcc/mfcc_setup.c`
- **Purpose**: Validates config blob and allocates/initializes all MFCC runtime state (buffers, FFT, mel filterbank, DCT, lifter).
- **Important symbols/config**: `mfcc_setup`, `mfcc_free_buffers`, `mfcc_get_window`, `mfcc_get_cepstral_lifter`, checks on `sof_mfcc_config` fields, mel-only mode (`num_ceps == 0`), hop output-capacity guard.
- **Dependencies**: Blob-provided `sof_mfcc_config`, FFT planner, mel filterbank builder, DCT initializer, matrix allocator, window generators.
- **Integration role**: Converts control blob + stream params into executable DSP plan; called during `prepare`.
- **Risks**: Large function with many ownership edges; TODO acknowledges hard-coded feature limitations. Failure-path cleanup must stay synchronized with allocations. Strict config constraints may reject otherwise valid user configs.
- **Study notes**: This is the key contract file; track each config field from validation to state usage, then verify free-path symmetry with `mfcc_free_buffers()`.

