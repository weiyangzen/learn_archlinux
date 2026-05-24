# Research: sources/graphics/mesa/docs/drivers/panfrost/benchmarking.rst

Source group: `group-020594-9483b0b32015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/drivers/panfrost/benchmarking.rst`

- **Purpose**: Practical guide for getting reproducible Panfrost benchmark timings on Mali SoCs by reducing thermal/frequency/scheduling variance.
- **Important symbols/configuration**:  
  `min_freq`, `max_freq` sysfs devfreq nodes; `cpupower frequency-set -d/-u`; `taskset` CPU affinity masks (example `0x04` on RK3588); benchmark command example `glmark2-es2-wayland`.
- **Dependencies**: Root access for sysfs writes; `linux-cpupower`; knowledge of board core topology (especially big.LITTLE); adequate cooling.
- **Integration role**: Experimental methodology doc for validating driver/perf changes; complements benchmark tooling by standardizing runtime conditions.
- **Risks**: Wrong freq/core settings can shift bottleneck CPU↔GPU and skew conclusions; insufficient cooling still causes throttling; shell redirection with `sudo` alone can fail.
- **Study notes**: Reproducibility strategy is layered: thermal control → fixed GPU clocks → fixed CPU clocks → pinned core. Especially important for short runs and heterogeneous CPUs.

## `sources/graphics/mesa/docs/drivers/panfrost/drm-shim.rst`

- **Purpose**: Explain Panfrost `drm-shim` usage to emulate Mali DRM interface on non-Mali Linux hosts for compiler/driver testing.
- **Important symbols/configuration**:  
  Build flags `-Dgallium-drivers=panfrost`, `-Dtools=drm-shim`; preload library `build/src/panfrost/drm-shim/libpanfrost_noop_drm_shim.so`; env vars `LD_PRELOAD`, `PAN_GPU_ID`, `MIDGARD_MESA_DEBUG`, `BIFROST_MESA_DEBUG`, `PAN_MESA_DEBUG`, `EGL_PLATFORM=surfaceless`; GPU ID table (e.g., `7212` G52, `720` T720); `pan_model_list` in `src/panfrost/model/pan_model.c`.
- **Dependencies**: Mesa build with shim tool; shader-db or dEQP/CTS; Linux dynamic loader behavior; optional surfaceless CTS setup.
- **Integration role**: Key for CI-like offline repro and cross-machine compiler analysis without physical Mali hardware; enables architecture-targeted testing via `PAN_GPU_ID`.
- **Risks**: Shim can reproduce compiler/some driver behavior but not full hardware execution/perf realities; wrong GPU ID or debug flags may mislead triage.
- **Study notes**: Distinguish use-cases: shader compilation inspection (`*_MESA_DEBUG=shaders`) vs deeper trace/dump runs (`PAN_MESA_DEBUG=trace,dump`). Surfaceless config mirrors CI to reduce window-system noise.

## `sources/graphics/mesa/docs/drivers/panfrost/instancing.rst`

- **Purpose**: Document Mali/Panfrost instancing math and descriptor programming needed to map linear thread IDs to vertex/instance semantics efficiently.
- **Important symbols/configuration**:  
  `linear_id`, `num_vertices`, `num_instances`, `padded_num_vertices`; hardware-supported divisors via `1,3,5,7,9 * 2^n`; fields `shift`, `extra_flags`, `magic_divisor`; mode taxonomy: direct, modulo, divide-by-constant, magic-divide path.
- **Dependencies**: Exact replication of hardware padding algorithm; GL instance divisor; driver constant-division synthesis (Ridiculous Fish-inspired but hardware-specific).
- **Integration role**: Core correctness/perf contract for attribute fetch with instancing; used when encoding attribute descriptor behavior and divisor handling in backend codegen/state setup.
- **Risks**: Any mismatch with hardware `padded_num_vertices` algorithm breaks per-vertex/per-instance addressing; incorrect magic constants/flags produce subtle data corruption.
- **Study notes**: Critical invariant: software must mirror hardware’s padded-vertex selection and divider encoding exactly. Mali variant differs from generic reference algorithm (no pre-shift path, implicit high bit constraints).

## `sources/graphics/mesa/docs/drivers/panfrost/texcomp.rst`

- **Purpose**: Describe compressed texture format support expectations and how to verify actual SoC capabilities.
- **Important symbols/configuration**:  
  Supported classes: ASTC, ETC, BCn family; Meson option `-Dtools=panfrost`; tool path `src/panfrost/tools/panfrost_texfeatures`.
- **Dependencies**: Build tool enabled in Mesa; execution on target device; executable permissions and transfer to target.
- **Integration role**: Field diagnostic step for compatibility issues (especially desktop games) when advertised architecture support differs from SoC wiring/features.
- **Risks**: Assuming architecture-level support equals platform-level support causes runtime format failures or degraded paths.
- **Study notes**: Treat `panfrost_texfeatures` output as source of truth per device; useful before debugging app-level texture issues.

## `sources/graphics/mesa/docs/drivers/panfrost/tiling.rst`

- **Purpose**: Explain Panfrost u-interleaved tiling layout and where it fits versus AFBC.
- **Important symbols/configuration**:  
  DRM modifier `DRM_FORMAT_MOD_ARM_16X16_BLOCK_U_INTERLEAVED`; tile sizes: 16x16 regular, 4x4 for block-compressed formats; bit pattern with XORed interleaving; reference code `src/panfrost/shared/test/test-tiling.cpp`; optimized code `src/panfrost/shared/pan_tiling.c`.
- **Dependencies**: Format/block characteristics; shared usage by Panfrost and Lima; hardware generation (Utgard vs newer Mali with AFBC).
- **Integration role**: Memory layout fallback path for non-AFBC/compression-ineligible formats; correctness-critical for cross-driver shared tiling routines.
- **Risks**: Mis-implementing XOR-twisted Morton mapping causes addressing corruption; assumptions from intuitive 16x16 equivalence can fail for formats like ASTC with larger blocks.
- **Study notes**: Keep reference and optimized implementations aligned; understand this as reordering-only (no compression), with performance/cache implications tied to tile geometry.

## `sources/graphics/mesa/docs/drivers/panfrost/varyings.rst`

- **Purpose**: Define Panfrost/Mali varying/attribute semantics across Midgard, Bifrost, Valhall, and document type/layout challenges between VS/FS.
- **Important symbols/configuration**:  
  Descriptor types `AttributeDescriptor`, `BufferDescriptor`; instruction families `LD_ATTR`, `ST_ATTR`, `LEA_ATTR`, `ST_CVT`, `LD_VAR`, `LD_VAR_SPECIAL`, `LD_VAR_FLAT`, `LEA_BUF`, `LD_VAR_BUF`; register format constraints (`.f16`, `.f32`, `src_flat16/src_flat32`); NIR pass `nir_opt_varying`; IDVS assumption on Valhall.
- **Dependencies**: Shader linking model (linked vs separate compile), immediate field size limits, stage-specific type knowledge, architecture generation behavior.
- **Integration role**: Governs descriptor emission, load/store opcode choice, layout ownership (VS-driven), and cross-stage type recovery strategy in compiler/backend.
- **Risks**: Type mismatches and precision-loss edge cases (`intBitsToFloat`/`floatBitsToInt`, highp flattening) can silently corrupt results; incorrect float/int conservatism is lossy.
- **Study notes**: Practical rules prioritize correctness over nominal type declarations: FS owns smoothness truth, be conservative about float classification, and recover highp handling with U32/F32 policies per stage/smoothness.

