# Research: sources/graphics/mesa/src/asahi/clc/meson.build

Source group: `group-020791-32f07886825d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/asahi/clc/asahi_clc.c`

**Purpose**
- Host-side precompile tool that ingests OpenCL SPIR-V, lowers/optimizes via NIR, compiles Asahi GPU kernels, and emits C/header blobs/maps for `libagx` internal shaders.

**Important symbols/configuration**
- `targets[] = {"g13g", "g13x"}` with `foreach_target` macro: build outputs per GPU target.
- `spirv_options`: OpenCL-oriented SPIR-V import settings (`NIR_SPIRV_OPENCL`, 62-bit generic addr formats, `create_library = true`, `printf = true`).
- `optimize(nir_shader*)`: repeated canonical NIR optimization loop (copy-prop, DCE, CSE, algebraic, constant folding, deref cleanup, loop unroll, etc.).
- `compile(...)`: main SPIR-V->NIR lowering pipeline; key stages include:
  - builtin/system-value lowering
  - function inlining and exported-symbol pruning
  - constant/initializer lowering and vec3-to-vec4 conversion
  - explicit type lowering for CL layout sizing
  - explicit IO lowering for constant/uniform/mem_shared paths
  - AGX texture/image lowering (`agx_nir_lower_texture_*`)
- `gather_atomic_info(...)`: detects atomic intrinsics.
- `remap_variant(...)`: if variant has no atomics, `g13x` request is remapped to `g13g` to avoid redundant binaries.
- `load_kernel_input(...)`: preamble argument loader at 16-bit granularity.
- `print_shader(...)`: packs `agx_precompiled_kernel_info` + binary and prints blob via `nir_precomp_print_blob`.
- `main(...)`: CLI `asahi_clc [input spir-v] [output header] [output C]`; mmaps input, compiles library entrypoints/variants, emits enum/dispatch macros and per-target binary maps.

**Dependencies**
- Mesa NIR stack (`nir.h`, builder/opcodes/intrinsics, `nir_spirv`, `nir_precompiled`).
- Asahi compiler passes and backend (`agx_nir_*`, `agx_compile_shader_nir`).
- GLSL type layout helper (`glsl_get_cl_type_size_align`).
- POSIX/file APIs (`open`, `lseek`, `mmap`, `fopen`), `ralloc`.

**Integration role**
- Build-time generator in Mesa/Asahi pipeline: produces precompiled internal compute/library shaders consumed as static C artifacts (`libagx_shaders.h` + C blob map output) keyed by program enum, variant, and target.

**Risks / sharp edges**
- Assumes valid SPIR-V length (`%4==0`) and successful mmap/file IO; error handling exists but minimal.
- Variant tracking uses `pass_flags` bitmask capped at 32 variants (`assert(variant < 32)`).
- Multiple ordering-sensitive lowering steps are documented; reordering may break library-call semantics or initializer placement.
- Asserts enforce no spill for internal shaders; backend changes could trip build-time failures.
- `remap_variant` target collapsing may hide unintended target-specific differences if atomic detection is incomplete.

**Study notes**
- Good file to trace end-to-end OpenCL library precompilation in Mesa: SPIR-V import -> NIR canonicalization -> variant materialization -> AGX codegen -> C emission.
- The atomic-driven `g13x` gating is a key optimization policy worth checking against runtime coherency requirements.

---

### FILE: `sources/graphics/mesa/src/asahi/clc/asahi_clc.h`

**Purpose**
- Tiny shared header defining fixed compile-time addresses/sizes for libagx printf/abort buffering.

**Important symbols/configuration**
- `LIBAGX_PRINTF_BUFFER_ADDRESS (1ull << 36)`
- `LIBAGX_PRINTF_BUFFER_SIZE (16384)`

**Dependencies**
- None beyond preprocessor usage.

**Integration role**
- Central constant definition likely consumed by Asahi OpenCL/libagx codegen/runtime contract for debug/abort output buffer placement.

**Risks / sharp edges**
- Fixed address model is simple but rigid; mismatch with runtime memory mapping assumptions could break printf/abort behavior.
- Size is hard-coded; overflow/verbosity scenarios depend on downstream handling.

**Study notes**
- Treat as ABI-like constant surface: changing values likely requires coordinated runtime/compiler updates.

---

### FILE: `sources/graphics/mesa/src/asahi/clc/meson.build`

**Purpose**
- Meson logic selecting how `asahi_clc` is obtained for build-time precompilation: system tool vs locally built executable.

**Important symbols/configuration**
- `get_option('precomp-compiler') == 'system'`:
  - uses `find_program('asahi_clc', native: true)`.
- Else:
  - builds `executable('asahi_clc', ['asahi_clc.c'], ...)`
  - links `libasahi_compiler`
  - includes Mesa headers (`inc_include`, `inc_src`)
  - deps: `idep_vtn`, `idep_nir`, `idep_mesautil`
  - `native : not meson.can_run_host_binaries()` for cross-build behavior
  - optional install controlled by `install-precomp-compiler`.

**Dependencies**
- Meson options/toolchain state (`precomp-compiler`, host-binary executability).
- Mesa internal libs/deps for the compiled tool path.

**Integration role**
- Ensures precompiler availability during build regardless of cross/native constraints, which is required for generating precompiled shader artifacts.

**Risks / sharp edges**
- Cross-compilation path can fail if host/target execution assumptions are wrong.
- System-tool mode depends on external `asahi_clc` version compatibility with source expectations.

**Study notes**
- Key for reproducibility: local build path ties tool version to source tree; system path trades control for convenience.

