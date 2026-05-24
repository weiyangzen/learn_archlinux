# Research: sources/graphics/mesa/src/imagination/pco/uscgen/meson.build

Source group: `group-021439-e6e39452d79e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/pco/uscgen/meson.build`

**Purpose**
- Defines how the `uscgen` precompilation toolchain is built/executed and how generated USC program artifacts are produced and packaged into a static library.

**Important symbols / configuration**
- `get_option('precomp-compiler')`:
  - `system`: uses external `pco_clc` via `find_program`.
  - otherwise: builds local `pco_clc` executable from `pco_clc.c`.
- `native : not meson.can_run_host_binaries()`:
  - Handles cross-build nuance so host-runnable compiler is built appropriately.
- `get_option('imagination-uscgen-devices')`:
  - Enumerates target devices; validated by checking `${pvr_device_info_dir}/${device}.h`.
- `custom_target('pco_uscgen_programs', ...)`:
  - Input: `pco_usclib_spv`.
  - Outputs: `pco_uscgen_programs.h`, `pco_uscgen_programs.c`.
  - Command includes device list; sets env `PCO_DEBUG=no_pred_cf`.
- Declared deps:
  - `idep_pco_uscgen_programs_headers` and `idep_pco_uscgen_programs` expose generated files.
- `static_library('powervr_uscgen', [pco_uscgen_programs], ...)` packages generated source into a linkable library.

**Dependencies**
- Internal libs: `libpowervr_compiler`, `libpowervr_common`.
- Mesa compiler infra deps: `idep_vtn`, `idep_nir`, `idep_mesautil`.
- Include dirs: `inc_imagination`, `inc_include`, `inc_src`.

**Integration role**
- Sits between SPIR-V usclib input and final static USC precompiled binary mappings used by the Imagination compiler stack.

**Risks**
- Missing device headers causes hard Meson `error`.
- Cross-compilation behavior depends on `can_run_host_binaries`; misconfiguration can break tool execution.
- `PCO_DEBUG` env is forced for generation, which may subtly affect generated output assumptions.

**Study notes**
- Device list is a build-time contract: adding/removing supported device variants is controlled here.
- Generated outputs are consumed as both headers and compilation units through Meson declared dependencies.

---

## `sources/graphics/mesa/src/imagination/pco/uscgen/pco_clc.c`

**Purpose**
- Implements `pco_clc`, a precompile utility that:
  1. loads OpenCL SPIR-V library input,
  2. lowers/optimizes to NIR,
  3. builds per-entrypoint/per-variant/per-device PCO binaries,
  4. emits C header/source containing binary blobs, dispatch maps, and serialized NIR.

**Important symbols / configuration**
- Naming/constants:
  - `CLC_PREFIX="pco_usclib"`, stage prefixes `vs_`, `fs_`, `cs_`, common shader suffix `_common`.
- `pvr_device_info_common`:
  - Synthetic “common” device profile for shared variants.
- Core pipeline functions:
  - `optimize(nir_shader*)`: repeated standard NIR optimization loop.
  - `spv_to_nir(...)`: SPIR-V→NIR with OpenCL environment and extensive lowering.
  - `build_shader(...)`: PCO preprocess/lower/postprocess/translate/process/encode pipeline.
- Stage and variant routing:
  - `get_shader_stage(func->name)` derives stage from function-name prefix.
  - `is_shader_common(...)` + `remap_variant(...)` map `_common` functions to `COMMON_DEVICE`.
- CLI contract:
  - `pco_clc <input SPIR-V> <output header> <output source> [device(s...)]`.

**Dependencies**
- Mesa/NIR/SPIR-V stack (`nir_*`, `spirv_to_nir`, `nir_precompiled` helpers).
- Imagination compiler internals (`pco_*`, `pvr_device_info*` APIs).
- POSIX I/O/mmap for file handling.
- `ralloc` memory context management.

**Integration role**
- Acts as generator invoked by Meson custom target.
- Produces `pco_uscgen_programs.[hc]`, later compiled into `libpowervr_uscgen`.
- Encodes target enum maps, binary maps, dispatch macros, and retained NIR for non-common entrypoints.

**Risks**
- Shader stage inference is name-prefix based; unexpected naming hits `UNREACHABLE`.
- Assumes SPIR-V file length multiple of 4 (`assert`), and many transform assumptions are assert-driven.
- Common-device mechanism relies on `_common` suffix discipline.
- Uses `malloc` for binary blob assembly without explicit OOM handling.
- File/mmap errors are handled, but partial generation failures return generic nonzero without granular diagnostics.

**Study notes**
- The tool intentionally strips constant data and aggressively lowers explicit types/IO to fit backend constraints.
- Variant generation path:
  - `nir_precompiled_build_variant` → link/inline/cleanup → per-device clone → PCO encode → emit blob.
- After binary emission, common entrypoints are removed before NIR serialization, reducing redundant retained IR.

