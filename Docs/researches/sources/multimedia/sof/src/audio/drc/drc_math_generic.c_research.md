# Research: sources/multimedia/sof/src/audio/drc/drc_math_generic.c

Source group: `group-025749-5f9f21fe4a03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/drc/CMakeLists.txt`
- **Purpose:** Build wiring for DRC sources, including modular (`llext`) vs built-in compilation paths.
- **Important config/symbols:** `CONFIG_COMP_DRC`, `CONFIG_LLEXT`; conditional inclusion of `drc_log.c` when DRC is not `"n"`.
- **Dependencies:** SOF build helpers (`add_local_sources`, `add_subdirectory`, `add_dependencies`).
- **Integration role:** Decides whether runtime-loadable DRC module is built or static sources are linked into `sof`.
- **Risks/study notes:** Build behavior diverges significantly between modular and static modes; logging file inclusion is independent from SIMD source choice.

### `sources/multimedia/sof/src/audio/drc/Kconfig`
- **Purpose:** Exposes DRC feature flag and runtime buffer sizing knob.
- **Important config/symbols:** `COMP_DRC` (`tristate`), `DRC_MAX_PRE_DELAY_FRAMES` (default `512`, intended `2^N`).
- **Dependencies:** Selects `CORDIC_FIXED`, `MATH_LUT_SINE_FIXED`, `NUMBERS_NORM`, `MATH_EXP`, `COMP_BLOB`; includes `Kconfig.simd`.
- **Integration role:** Governs whether DRC is compiled and constrains memory/latency via pre-delay frame cap.
- **Risks/study notes:** `DRC_MAX_PRE_DELAY_FRAMES` validity (power-of-two) is documented but not strongly enforced here; wrong values can break ring-mask logic in code.

### `sources/multimedia/sof/src/audio/drc/Kconfig.simd`
- **Purpose:** Chooses DRC SIMD optimization target.
- **Important config/symbols:** Choice `DRC_SIMD_LEVEL_SELECT` with `DRC_HIFI_MAX/5/4/3/NONE`; default `DRC_HIFI_MAX`.
- **Dependencies:** Depends on `COMP_DRC`.
- **Integration role:** Controls which architecture-specialized implementation paths are active.
- **Risks/study notes:** Mismatch between selected level and actual core/toolchain capabilities can reduce performance or alter compiled code paths.

### `sources/multimedia/sof/src/audio/drc/README.md`
- **Purpose:** High-level architecture and configuration map for DRC subsystem.
- **Important config/symbols:** References `COMP_DRC`, `DRC_MAX_PRE_DELAY_FRAMES`, source split, topology UUID/control hooks, tuning scripts.
- **Dependencies:** Points to topology configs and MATLAB tuning artifacts.
- **Integration role:** Serves as onboarding document across build, topology, control, and tuning layers.
- **Risks/study notes:** Some details are descriptive and may drift from source over time; verify against current code/Kconfig when debugging.

### `sources/multimedia/sof/src/audio/drc/drc.c`
- **Purpose:** Main module lifecycle and runtime orchestration (`init/prepare/process/config/reset/free`).
- **Important config/symbols:** `drc_reset_state`, `drc_init_pre_delay_buffers`, `drc_set_pre_delay_time`, `drc_setup`; IPC4 switch control (`SOF_DRC_CTRL_INDEX_ENABLE_SWITCH`); function pointer `cd->drc_func`.
- **Dependencies:** SOF module adapter, blob handler API, stream/buffer APIs, IPC control structures, algorithm headers.
- **Integration role:** Bridges config blob and control inputs into selected processing function; maintains pre-delay state and pass-through switching.
- **Risks/study notes:** `drc_process` assumes `cd->drc_func` valid after prepare; pre-delay allocation depends on `channels * CONFIG_DRC_MAX_PRE_DELAY_FRAMES * sample_bytes`; config changes mid-stream trigger re-setup and potential behavioral jumps.

### `sources/multimedia/sof/src/audio/drc/drc.h`
- **Purpose:** Core DRC public/internal definitions for state, function mapping, and constants.
- **Important config/symbols:** `struct drc_state`, `struct drc_comp_data`, `drc_func`, `drc_proc_fnmap`; masks based on `CONFIG_DRC_MAX_PRE_DELAY_FRAMES`; `DRC_DIVISION_FRAMES=32`.
- **Dependencies:** SOF generic module types, platform channel limits, user config struct (`drc_user.h`).
- **Integration role:** Shared ABI between lifecycle/control code and architecture-specific processing implementations.
- **Risks/study notes:** Ring-buffer masking assumes power-of-two pre-delay length; `CONFIG_LIBRARY` fallback hardcodes `512` for test/library builds.

### `sources/multimedia/sof/src/audio/drc/drc.toml`
- **Purpose:** Module manifest-style topology description for DRC module instantiation.
- **Important config/symbols:** Entry `"DRC"`, `uuid`, `instance_count=40`, `module_type=9`, pin and `mod_cfg` arrays.
- **Dependencies:** Topology generation pipeline/macros (`UUIDREG_STR_DRC`, `LOAD_TYPE`, `__COUNTER__`).
- **Integration role:** Defines how firmware/topology manager sees DRC capabilities and default scheduling/buffer config.
- **Risks/study notes:** Dense numeric fields are easy to misconfigure; comments are minimal semantic guardrails.

### `sources/multimedia/sof/src/audio/drc/drc_algorithm.h`
- **Purpose:** Declares algorithm-stage APIs used by multiple implementations.
- **Important config/symbols:** Detector/envelope/compression update functions and setup helpers.
- **Dependencies:** `drc_user.h`, `drc.h`, fixed-point parameter types.
- **Integration role:** Contract between module orchestration and architecture-specific DSP kernels.
- **Risks/study notes:** Cross-file consistency is critical; signature drift would break generic/HIFI variants.

### `sources/multimedia/sof/src/audio/drc/drc_generic.c`
- **Purpose:** Generic C implementation of DRC DSP and format-specific delay/process loops.
- **Important config/symbols:** `volume_gain`, `drc_update_detector_average`, `drc_update_envelope`, `drc_compress_output`; `drc_s16_default/s24_default/s32_default`; `drc_proc_fnmap`.
- **Dependencies:** Fixed-point math helpers (`drc_math.*`, `sofm_exp_fixed`), SOF stream copy/wrap/sample access APIs.
- **Integration role:** Fallback and portable execution path, also provides `drc_default_pass`.
- **Risks/study notes:** Heavy fixed-point arithmetic with multiple Q formats is error-prone; division-fragment logic depends on alignment to `DRC_DIVISION_FRAMES`; S24 path uses scaling/packing conversions that merit targeted tests.

### `sources/multimedia/sof/src/audio/drc/drc_hifi3.c`
- **Purpose:** HiFi3-optimized implementation of core DRC math/compression stages.
- **Important config/symbols:** Same algorithm surface as generic but using Xtensa intrinsics; enabled by `SOF_USE_HIFI(3, DRC)`.
- **Dependencies:** `xtensa/tie/xt_hifi3.h`, shared `drc_math` helpers, SOF types.
- **Integration role:** Performance-tuned kernel for HiFi3 targets; plugs into same state/config model.
- **Risks/study notes:** Intrinsic-heavy code increases maintenance complexity; numeric equivalence with generic path should be regression-tested across corner cases.

### `sources/multimedia/sof/src/audio/drc/drc_hifi4.c`
- **Purpose:** HiFi4+ optimized DRC including intrinsic-based ring-buffer and sample movement paths.
- **Important config/symbols:** `SOF_USE_MIN_HIFI(4, DRC)`, many precomputed `LSHIFT_*` constants, circular buffer helpers (`AE_SETCBEGIN/END`).
- **Dependencies:** `xtensa/tie/xt_hifi4.h`, shared algorithm/math headers, SOF stream APIs.
- **Integration role:** High-performance implementation for HiFi4-class cores, including optimized delay-line I/O.
- **Risks/study notes:** Circular buffer register usage is architecture-specific and fragile; fixed shift constants must stay consistent with Q-format assumptions.

### `sources/multimedia/sof/src/audio/drc/drc_log.c`
- **Purpose:** Registers DRC logging UUID/module context and exports log symbols.
- **Important config/symbols:** `SOF_DEFINE_REG_UUID(drc)`, `LOG_MODULE_REGISTER`, `DECLARE_TR_CTX`.
- **Dependencies:** SOF trace/logging subsystem, optional runtime filtering.
- **Integration role:** Enables traceability for DRC component across firmware logging.
- **Risks/study notes:** Low algorithm risk; mostly build/link/log visibility plumbing.

### `sources/multimedia/sof/src/audio/drc/drc_math.h`
- **Purpose:** Shared fixed-point math interface and inline helpers used by DRC DSP paths.
- **Important config/symbols:** `drc_sin_fixed`, optional `DRC_USE_CORDIC_ASIN`, `drc_mult_lshift`/`drc_get_lshift` for HiFi, prototypes for `drc_lin2db_fixed/log/pow/inv/asin`.
- **Dependencies:** SOF math LUT/trig/numbers; Xtensa intrinsics for HiFi branches.
- **Integration role:** Normalizes math primitives across generic and SIMD implementations.
- **Risks/study notes:** Compile-time `asin` path switch changes numeric behavior/precision; Q-domain documentation is essential for safe modifications.

### `sources/multimedia/sof/src/audio/drc/drc_math_generic.c`
- **Purpose:** Generic fixed-point implementations of log/db/asin/inverse/pow operations.
- **Important config/symbols:** Polynomial approximations (`log10_fixed`, `drc_asin_fixed`, `drc_inv_fixed`), normalization helper `rexp_fixed`.
- **Dependencies:** SOF exp/trig/decibel math utilities.
- **Integration role:** Functional math backend for non-HiFi DRC and shared routines like `drc_pow_fixed`.
- **Risks/study notes:** Approximation error bounds are commented but still sensitive to input ranges and scaling; negative/zero input handling returns sentinel values that affect control dynamics.

### `sources/multimedia/sof/src/audio/drc/drc_math_hifi3.c`
- **Purpose:** HiFi3/HiFi4 intrinsic-optimized math backend for key DRC transforms.
- **Important config/symbols:** Hardcoded fixed-point coefficients/macros; optimized `log10_fixed`, `drc_lin2db_fixed`, `drc_log_fixed`, `drc_asin_fixed`, `drc_inv_fixed`.
- **Dependencies:** `xtensa/tie/xt_hifi3.h`, shared `drc_math.h`.
- **Integration role:** Supplies faster math primitives used by SIMD DRC paths.
- **Risks/study notes:** Coefficient correctness and shift-index integrity are critical; subtle intrinsic rounding differences can alter compressor behavior.

### `sources/multimedia/sof/src/audio/drc/drc_user.h`
- **Purpose:** Defines packed user/configuration ABI for DRC blobs.
- **Important config/symbols:** `SOF_DRC_MAX_SIZE`, `struct sof_drc_params`, `struct sof_drc_config`.
- **Dependencies:** Consumed by runtime blob loader and tuning/tooling outputs.
- **Integration role:** Contract between external tuning/config producers and firmware runtime parser.
- **Risks/study notes:** `__attribute__((packed))` ABI must remain stable; any field/order/scale change is compatibility-sensitive across tools/topologies/firmware.

