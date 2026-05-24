# Research: sources/graphics/mesa/src/kosmickrisp/clc/kk_precompiled_shader.h

Source group: `group-021585-370144cb956e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/kosmickrisp/clc/kk_clc.c`

- **Purpose:** Offline compiler/generator tool (`kk_clc`) that reads an input SPIR-V OpenCL library, lowers/optimizes it through NIR, generates per-entrypoint/per-variant Metal Shading Language (MSL), and emits paired C/H precompiled shader artifacts.
- **Important symbols/configuration:**
- `spirv_options`: sets SPIR-V import for `NIR_SPIRV_OPENCL`, 62-bit generic addressing, 64-bit constant/global formats, `create_library = true`, `printf = false`.
- `optimize(nir_shader*)`: main iterative NIR optimization loop (SSA lowering, copy-prop, DCE, CSE, peephole select, algebraic/const folding, deref cleanup, loop unroll, etc.).
- `compile(...)`: end-to-end SPIR-V -> NIR lowering pipeline; handles function inlining, constant/data lowering, explicit type layouts, explicit IO lowering, texture lowering, and repeated optimization.
- `load_kernel_input(...)`: loads kernel arguments from a root descriptor pointer via `nir_load_buffer_ptr_kk(...binding=0)` plus byte offset.
- `print_shader(...)`: serializes `workgroup_size` + nul-terminated MSL text into a precompiled blob via `nir_precomp_print_blob`.
- `main(...)`: file I/O (`mmap` input), header/source generation, variant enumeration, linking/inlining per variant, NIR->MSL conversion, and program/binary map emission.
- **Dependencies:**
- Mesa NIR/SPIR-V stack (`nir*`, `nir_spirv`, `nir_precompiled`, `glsl_types`, `shader_enums`).
- KosmicKrisp MSL backend (`nir_to_msl`, `msl_lower_textures`, preprocess/opt hooks, `kk_nir_options`).
- POSIX I/O (`open/lseek/mmap/fopen`), `ralloc`, C stdlib.
- **Integration role:** Build-time shader-library compiler in the KosmicKrisp CL toolchain; outputs generated C/H used by runtime code to map logical programs/variants to embedded MSL binaries and dispatch metadata.
- **Risks:**
- Error handling is partial: `fopen` results are not checked before use.
- `mmap` length from `lseek` is not validated for negative/zero edge cases.
- Possible variable mismatch in variant loop: `msl_preprocess_nir_workarounds(nir, 0); msl_optimize_nir(nir);` acts on `nir` instead of variant shader `s`; could be intentional or a bug/regression risk.
- Address format assumptions (`62bit_generic`, `32bit_offset_as_64bit`) are backend/platform-coupled.
- **Study notes:**
- Trace generated outputs from `nir_precomp_print_*` helpers to understand runtime consumption contract.
- Verify whether preprocess/opt should target `s` in variant path.
- Confirm compatibility of workgroup metadata packing (`uint16_t[3]`) with runtime struct expectations.

## `sources/graphics/mesa/src/kosmickrisp/clc/kk_precompiled_shader.h`

- **Purpose:** Runtime-facing struct definitions for a precompiled compute shader handle.
- **Important symbols/configuration:**
- `struct kk_precompiled_info { uint16_t workgroup_size[3]; }`
- `struct kk_precompiled_shader { struct kk_precompiled_info info; mtl_compute_pipeline_state *pipeline; }`
- **Dependencies:**
- `kosmickrisp/bridge/mtl_types.h` for `mtl_compute_pipeline_state`.
- `<stdint.h>` for fixed-width types.
- **Integration role:** Bridges compile-time emitted metadata (workgroup size) with runtime Metal pipeline objects.
- **Risks:**
- `uint16_t` workgroup dimensions can overflow if upstream assumptions change.
- ABI/layout coupling with generated blob packing from `kk_clc.c` must remain stable.
- **Study notes:**
- Cross-check runtime loader/parser that consumes `nir_precomp_print_blob` output to confirm struct packing and alignment expectations.

## `sources/graphics/mesa/src/kosmickrisp/clc/meson.build`

- **Purpose:** Meson target definition for building the `kk_clc` executable.
- **Important symbols/configuration:**
- `prog_kk_clc = executable('kk_clc', ['kk_clc.c'], ...)`
- Links `libmsl_compiler`; uses include dirs `inc_include`, `inc_src`.
- Depends on `idep_vtn`, `idep_nir`, `idep_mesautil`.
- Applies shared compile/link flags (`pre_args`, `no_override_init_args`, `ld_args_build_id`).
- **Dependencies:** Mesa build graph components for NIR and SPIR-V translation plus MSL compiler library.
- **Integration role:** Registers the shader compiler tool in the build system so generated artifacts can be produced as part of KosmicKrisp pipeline setup.
- **Risks:**
- Generated-output wiring is not shown here; if no custom target invokes `kk_clc`, artifacts may not be refreshed automatically.
- Tight dependency on internal Mesa libs can break with API churn.
- **Study notes:**
- Locate the Meson custom target or script that executes `kk_clc` and consumes its generated `*.h/*.c` outputs to verify end-to-end build integration.

