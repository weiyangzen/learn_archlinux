# Research: sources/multimedia/sof/src/audio/stft_process/stft_process-generic.c

Source group: `group-025811-6a6e998d3c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/stft_process/CMakeLists.txt`
- **Purpose:** Build wiring for the STFT process component, including either built-in sources or LLEXT module flow.
- **Important symbols/config:** `CONFIG_COMP_STFT_PROCESS`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_4`, `add_local_sources(...)`, `add_subdirectory(llext ...)`.
- **Dependencies:** SOF build macros/functions; optional `llext` subdir target `stft_process`.
- **Integration role:** Decides static-in-firmware vs external module build path; includes IPC4 handler source only when IPC4 is enabled.
- **Risks:** Build behavior changes materially with `CONFIG_COMP_STFT_PROCESS=="m"` and `CONFIG_LLEXT`; missing/mis-set config can silently choose wrong artifact type.
- **Study notes:** This file is the top switchboard for which implementation units are compiled.

### FILE: `sources/multimedia/sof/src/audio/stft_process/Kconfig`
- **Purpose:** Declares the STFT component feature gate and optional magnitude/phase processing.
- **Important symbols/config:** `COMP_STFT_PROCESS` (tristate), `STFT_PROCESS_MAGNITUDE_PHASE`, selected libs `MATH_FFT`, `MATH_32BIT_FFT`, `MATH_FFT_MULTI`.
- **Dependencies:** FFT/math library configs; includes SIMD choice via `rsource "Kconfig.simd"`.
- **Integration role:** Controls whether the component exists at all and whether frequency-domain representation conversion runs.
- **Risks:** Enabling `STFT_PROCESS_MAGNITUDE_PHASE` adds extra conversion/symmetry steps and compute cost.
- **Study notes:** This is the canonical feature enable point; SIMD specifics are delegated to `Kconfig.simd`.

### FILE: `sources/multimedia/sof/src/audio/stft_process/Kconfig.simd`
- **Purpose:** Lets builds choose generic C vs HiFi3 optimized path (or toolchain-selected max level).
- **Important symbols/config:** `COMP_STFT_PROCESS_HIFI_MAX`, `COMP_STFT_PROCESS_HIFI_3`, `COMP_STFT_PROCESS_HIFI_NONE`.
- **Dependencies:** `depends on COMP_STFT_PROCESS`; compile-time ISA macro checks in code (`SOF_USE_*HIFI*`).
- **Integration role:** Determines which implementation (`stft_process-generic.c` vs `stft_process-hifi3.c`) is active.
- **Risks:** Wrong SIMD selection can cause performance loss or ISA incompatibility.
- **Study notes:** Runtime does not switch SIMD path; this is compile-time selection.

### FILE: `sources/multimedia/sof/src/audio/stft_process/README.md`
- **Purpose:** High-level architecture summary and config/topology pointers.
- **Important symbols/config:** Mentions `COMP_STFT_PROCESS`, `STFT_PROCESS_MAGNITUDE_PHASE`, `STFTPROC`, UUID references.
- **Dependencies:** Documents relation to topology include and TOML module definition.
- **Integration role:** Orientation doc connecting source, build config, and topology/module registration.
- **Risks:** Potential doc drift vs code (always verify against CMake/Kconfig/current sources).
- **Study notes:** Useful entry point before tracing data-path code.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process-generic.c`
- **Purpose:** Generic (non-HiFi SIMD) implementations of windowing and overlap-add.
- **Important symbols/config:** `SOF_USE_HIFI(NONE, COMP_STFT_PROCESS)`, `stft_process_apply_window`, `stft_process_overlap_add_ifft_buffer`, `state->gain_comp`.
- **Dependencies:** Q-format macros (`Q_MULTSR_32X32`, `sat_int32`), ring-buffer helpers from header.
- **Integration role:** Core hot-path math fallback when SIMD optimizations are not selected.
- **Risks:** Assert-protected loops depend on correct buffer state; misuse can hit assertion/infinite-loop guard.
- **Study notes:** Real-only windowing (imag untouched) and saturating overlap-add semantics are defined here for generic path.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process-hifi3.c`
- **Purpose:** HiFi3 intrinsic-optimized versions of the same hot-path helpers.
- **Important symbols/config:** `SOF_USE_MIN_HIFI(3, COMP_STFT_PROCESS)`, Xtensa intrinsics (`AE_*`), same function names as generic file.
- **Dependencies:** `<xtensa/tie/xt_hifi3.h>`, alignment/even-count assumptions.
- **Integration role:** Drops in for performance-critical windowing and overlap-add on supported cores.
- **Risks:** Strong preconditions (`fft_size % 4 == 0`, even sample chunks, alignment comments); correctness relies on setup enforcing these.
- **Study notes:** Code processes packed `{real,imag}` data and updates only real lane for windowing.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process-ipc4.c`
- **Purpose:** IPC4 configuration handler for the module.
- **Important symbols/config:** `stft_process_set_config`, `stft_process_get_config`, `SOF_IPC4_*_CONTROL_PARAM_ID`, `sof_stft_process_config`.
- **Dependencies:** module adapter alloc helpers (`mod_alloc`), safe copy (`memcpy_s`), SOF logging/errors.
- **Integration role:** Accepts binary config blob from IPC4 control path and stores it in component private data.
- **Risks:** Strict fragment-size equality check rejects fragmented/variant payload sizes; illegal param IDs hard-fail.
- **Study notes:** `get_config` is stubbed to success/no data for IPC4 usage model.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process.c`
- **Purpose:** Main module lifecycle and runtime dispatch (init/prepare/process/reset/free + module registration).
- **Important symbols/config:** `stft_process_interface`, `stft_process_prepare`, `stft_process_process`, `stft_process_setup`, `stft_process_find_proc_func`, `CONFIG_COMP_STFT_PROCESS_MODULE`.
- **Dependencies:** module_adapter APIs, source/sink frame queries, UUID/trace macros, IPC4 config handlers.
- **Integration role:** Bridges scheduler callbacks to STFT engine; selects per-format processing function after setup.
- **Risks:** `prepare` fails hard without prior config blob; reset zeroes component state after buffer free (requires proper lifecycle order).
- **Study notes:** Supports both LLEXT manifest build and built-in module registration paths.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process.h`
- **Purpose:** Public/internal contract for STFT component data structures, enums, and function prototypes.
- **Important symbols/config:** `sof_stft_process_config`, `stft_process_state`, `stft_process_fft`, `stft_comp_data`, buffer wrap helpers, IPC4 function prototypes.
- **Dependencies:** SOF math (`fft`, `dct`, auditory), module adapter, platform channel limits.
- **Integration role:** Shared ABI between setup/common/IPC/SIMD units; defines config blob layout and processing interfaces.
- **Risks:** Config struct is `packed`; any producer/consumer mismatch is high-impact. Enum includes `STFT_POVEY_WINDOW` but setup code support must be validated.
- **Study notes:** Inline ring-buffer helpers are central to all data movement paths.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process.toml`
- **Purpose:** Topology/module template entry for `STFTPROC`.
- **Important symbols/config:** `module.entry`, `uuid = UUIDREG_STR_STFT_PROCESS`, `instance_count = "40"`, `mod_cfg`, `pin`, `load_type`.
- **Dependencies:** UUID registry macro expansion and topology tooling pipeline.
- **Integration role:** Declares module instance characteristics, scheduling caps, pins, and default module config footprint.
- **Risks:** `mod_cfg`/pin constants are opaque; incorrect values break topology-module contract at runtime.
- **Study notes:** Acts as deployment metadata rather than DSP algorithm code.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process_common.c`
- **Purpose:** Main STFT processing pipeline: source/sink format adapters, FFT/IFFT flow, optional polar conversion, zero-fill behavior.
- **Important symbols/config:** `stft_process_source_*`, `stft_process_sink_*`, `stft_do_fft_ifft`, `stft_process_find_proc_func`, `CONFIG_STFT_PROCESS_MAGNITUDE_PHASE`.
- **Dependencies:** source/sink circular-buffer APIs, FFT execution (`fft_multi_execute_32`), math conversion helpers (`sofm_icomplex32_to_polar`, etc.), ring-buffer helpers.
- **Integration role:** Implements runtime data-path from PCM input to PCM output with overlap-add reconstruction.
- **Risks:** Format function map is conditionally compiled under `#if CONFIG_FORMAT_S16LE` while also listing S32 handler; build-config combinations may exclude S32 mapping unintentionally.
- **Study notes:** Before first completed FFT/IFFT, output is explicitly zeroed to handle startup latency.

### FILE: `sources/multimedia/sof/src/audio/stft_process/stft_process_setup.c`
- **Purpose:** Validates config and allocates/initializes all buffers, window, and FFT/IFFT plans.
- **Important symbols/config:** `stft_process_setup`, `stft_process_free_buffers`, `STFT_MAX_ALLOC_SIZE`, `stft_process_get_window`, `mod_fft_multi_plan_new`.
- **Dependencies:** component allocator (`mod_balloc_align`), FFT planner, window generation functions, config from IPC.
- **Integration role:** One-time preparation stage used by `prepare`; establishes all state invariants required by processing paths (including SIMD assumptions).
- **Risks:** Window selector does not implement all enum values (e.g., unsupported window types return `-EINVAL`); hard allocation cap can reject large channel/frame configs.
- **Study notes:** Enforces `fft_size % 4 == 0` and `hop % 2 == 0`, matching HiFi3 path constraints and preventing misaligned processing.

