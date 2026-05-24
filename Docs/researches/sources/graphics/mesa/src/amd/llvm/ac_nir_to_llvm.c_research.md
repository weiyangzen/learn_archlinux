# Research: sources/graphics/mesa/src/amd/llvm/ac_nir_to_llvm.c

Source group: `group-020739-a360e4d43552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/llvm/ac_nir_to_llvm.c`

- **Purpose:** Core AMD backend lowering pass from NIR SSA/intrinsics/tex/image/control-flow into LLVM IR, with many AMDGPU-specific intrinsic selections and hardware-generation workarounds.
- **Important symbols/config:**
  - `struct ac_nir_context`: translation state (`ac_llvm_context`, ABI callbacks/flags, SSA map, LDS/scratch/const pointers, block/phi maps).
  - `visit_alu`, `visit_intrinsic`, `visit_tex`, `visit_block`, `visit_cf_list`: main dispatch layers.
  - `enter_waterfall` / `exit_waterfall`: divergent descriptor handling loop for non-uniform resource accesses.
  - `ac_nir_translate`: top-level entry; allocates SSA table, sets scratch/constant/GDS state, walks CFG, resolves phi incomings.
  - Heavy gating by `ctx->ac.gfx_level`, `LLVM_VERSION_MAJOR/MINOR`, and ABI booleans (`robust_buffer_access`, `clamp_div_by_zero`, `kill_ps_if_inf_interp`, etc.).
- **Dependencies:** Uses LLVM-C IR builders plus AMD helper layers (`ac_llvm_build.h`, `ac_llvm_util.h`, `ac_shader_abi.h`, `ac_nir.h`) and NIR IR (`nir/nir.h`), with GPU register/format constants from `sid.h`.
- **Integration role:** This is the bridge between generic NIR and AMDGPU LLVM IR. It relies on `ac_shader_abi` callbacks to stay driver-agnostic (shared by radeonsi/radv style frontends) while still emitting target-specific intrinsics/metadata.
- **Risks/hotspots:**
  - Very large opcode/intrinsic switches: coverage gaps surface as runtime “Unknown … instr” failures.
  - Correctness depends on many architecture/version conditionals (GFX6..GFX12, LLVM bugs/workarounds).
  - Waterfall/phi/control-flow interactions are subtle and easy to regress under optimization changes.
  - Atomics/memory ordering behavior uses explicit scopes/orderings/metadata; mistakes can become silent race bugs.
  - Inline asm path for `nir_intrinsic_ordered_add_loop_gfx12_amd` is brittle (manual register/clobber contract).
- **Study notes:**
  - Read in this order: `ac_nir_translate` → `visit_cf_list`/`visit_block` → `visit_alu` + `visit_intrinsic` + `visit_tex`.
  - Track where values stay integer-typed vs float-typed (`ac_to_float`, `ac_to_integer`, bitcasts).
  - Build a map of “resource path” handlers: SSBO/UBO/global/shared/image/tex each has dedicated entry helpers and waterfall usage.

### FILE: `sources/graphics/mesa/src/amd/llvm/ac_nir_to_llvm.h`

- **Purpose:** Public interface for NIR→LLVM translation unit.
- **Important symbols/config:**
  - `ac_llvm_reg_index_soa(index, chan)`: SOA register slot mapping (`index * 4 + chan`).
  - `ac_nir_translate(...)`: exported translation API.
- **Dependencies:** Forward declarations for `nir_shader`, `ac_llvm_context`, `ac_shader_abi`, `ac_shader_args`; includes LLVM Core C API and `stdbool`.
- **Integration role:** Lightweight boundary header consumed by AMD LLVM backend callers; avoids pulling full internal implementation.
- **Risks:** Minimal file, but SOA channel indexing convention is implicit contract; mismatches elsewhere would corrupt IO/register addressing.
- **Study notes:** Treat as API anchor; pair with `ac_shader_abi.h` to understand required caller-provided callbacks and options.

### FILE: `sources/graphics/mesa/src/amd/llvm/ac_shader_abi.h`

- **Purpose:** Defines the backend ABI contract used during shader lowering so multiple drivers can share AMD LLVM codegen.
- **Important symbols/config:**
  - `struct ac_shader_abi`:
    - Output storage: `outputs[]`, `is_16bit[]`.
    - Callback hooks: `load_tess_varyings`, `load_ubo`, `load_ssbo`, `load_sampler_desc`.
    - Policy flags: `clamp_shadow_reference`, `robust_buffer_access`, `kill_ps_if_inf_interp`, `clamp_div_by_zero`, `disable_aniso_single_level`.
- **Dependencies:** `ac_shader_util.h`, shader enums, LLVM-C Core, assert.
- **Integration role:** Critical inversion-of-control layer: translator emits generic backend logic while ABI owner provides descriptor fetches, varying access, and policy toggles.
- **Risks:** Callback semantics are strict (descriptor meaning, uniformity/write hints, type expectations i16/i32). Mis-implementation in driver side can produce valid IR with wrong runtime behavior.
- **Study notes:** Cross-check every ABI field against its call sites in `ac_nir_to_llvm.c` to understand which flags alter codegen versus runtime descriptor contents.

### FILE: `sources/graphics/mesa/src/amd/llvm/meson.build`

- **Purpose:** Build definition for AMD common LLVM static library.
- **Important symbols/config:**
  - `amd_common_llvm_files`: compilation unit list including `ac_nir_to_llvm.c/.h` and ABI/helper files.
  - `libamd_common_llvm = static_library('amd_common_llvm', ...)`.
  - Includes: `inc_include`, `inc_src`, `inc_amd`, `inc_amd_common`.
  - Dependencies: LLVM, thread, elf, libdrm_amdgpu, valgrind, NIR/generated headers.
  - `gnu_symbol_visibility : 'hidden'`.
- **Dependencies:** Meson targets `libamd_common`, external `dep_llvm` and platform libs.
- **Integration role:** Packages this translator and companion helpers into a reusable static backend library linked by AMD Gallium/Vulkan compiler paths.
- **Risks:** Dependency/version drift (especially LLVM) can break compile-time guards/workarounds in `ac_nir_to_llvm.c`; hidden visibility also means API exposure must be deliberate.
- **Study notes:** Use this file to identify the exact backend compilation unit set before tracing cross-file helpers.

