# Research: sources/graphics/mesa/src/microsoft/spirv_to_dxil/dxil_spirv_nir_lower_bindless.c

Source group: `group-021645-ca2024bf0be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/dxil_spirv_nir.c`
- **Purpose:** Core NIR transformation pipeline for SPIR-V→DXIL in Vulkan environment; prepares NIR, links stages, lowers Vulkan/sysval semantics, and normalizes IR for `nir_to_dxil`.
- **Important symbols/configuration:**
  - `spirv_caps`, `spirv_to_nir_options`: declares supported SPIR-V capabilities and address/alignment policy.
  - `dxil_spirv_nir_prep()`: early canonicalization (inline, lower initializers, dead var cleanup, clip/cull merge, XFB info).
  - `dxil_spirv_nir_passes()`: main pass scheduler; handles sysvals, subgroup lowering, push constants, shared/global IO lowering, point-size removal, Y/Z flip, optimization loops, texture/image lowering, driver-location assignment.
  - `dxil_spirv_nir_link()`: cross-stage link fixes (varyings, tess metadata/signature padding, driver locations).
  - Runtime-data helpers: `add_runtime_data_var()`, system-value lowering callbacks, Y/Z flip lowering.
- **Dependencies:** heavy use of Mesa NIR pass APIs and DXIL-specific helpers (`dxil_nir_*`), plus SPIR-V/NIR interfaces and Vulkan descriptor-style intrinsics.
- **Integration role:** bridge layer between `spirv_to_nir` and `nir_to_dxil`; enforces DXIL-compatible IR and tracks runtime metadata (`requires_runtime_data`, `needs_draw_sysvals`).
- **Risks:**
  - Pass order is critical; many comments indicate correctness depends on sequencing.
  - Hard-coded alignment/offset assumptions (`align_mul=256`, static_assert for viewport transform packing).
  - `merge_ubos_and_ssbos()` merges same set/binding vars; alias/type reconciliation could hide descriptor declaration mismatches.
- **Study notes:** Read this in three slices: prep (`dxil_spirv_nir_prep`), stage linking (`dxil_spirv_nir_link`), monolithic lowering (`dxil_spirv_nir_passes`). Track when metadata bits are set and when hidden UBO vars are injected.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/dxil_spirv_nir.h`
- **Purpose:** Internal interface for DXIL SPIR-V NIR preparation/lowering/linking passes.
- **Important symbols/configuration:**
  - Public pass entrypoints: `dxil_spirv_nir_get_spirv_options`, `dxil_spirv_nir_prep`, `dxil_spirv_nir_link`, `dxil_spirv_nir_passes`.
  - Bindless lowering API/options: `dxil_spirv_nir_lower_bindless_options`, remap callback, dynamic binding slot.
  - `dxil_spirv_bindless_entry`: packed descriptor payload format (idx + offset/sampler).
- **Dependencies:** `spirv_to_dxil.h` runtime/config types and Mesa `nir.h`.
- **Integration role:** contract between top-level compiler (`spirv_to_dxil.c`) and NIR transform implementations.
- **Risks:** callback-driven remapping is flexible but easy to misconfigure; `~0` sentinel semantics must be honored consistently.
- **Study notes:** pair with `dxil_spirv_nir_lower_bindless.c` and `dxil_spirv_nir.c` to map each declaration to implementation and pass placement.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/dxil_spirv_nir_lower_bindless.c`
- **Purpose:** Lowers descriptor deref-based image/texture/SSBO access to bindless handle/index form; also lowers buffer device address global derefs into descriptor-backed SSBO derefs.
- **Important symbols/configuration:**
  - `descriptor_size = sizeof(dxil_spirv_bindless_entry)`.
  - `dxil_spirv_nir_lower_bindless()`: main bindless rewrite, dead var cleanup, hidden bindless-data SSBO injection per used descriptor set.
  - `lower_deref_to_index()`, `lower_vulkan_resource_index()`, `lower_bindless_tex*()`, `lower_bindless_image_intr()`: core rewrites.
  - `dxil_spirv_nir_lower_buffer_device_address()`: rewrites global pointer deref chains via `nir_load_vulkan_descriptor`.
- **Dependencies:** NIR builder/deref/intrinsic APIs, `dxil_nir_guess_image_formats`, callback remap contract from header.
- **Integration role:** optional pre-DXIL lowering stage used to represent resources via runtime descriptor heaps.
- **Risks:**
  - Uses original `var->data.descriptor_set` for SSBO fetch even after remap callback; behavior depends on remap policy details.
  - Descriptor-set tracking uses bitmask in `unsigned`; large set indices would be problematic if ever passed.
  - Device-address lowering assumes specific 64-bit pointer packing and masking (`0xffffff` index bits).
- **Study notes:** validate assumptions against runtime descriptor table layout and remap callback behavior; this file is highly ABI-sensitive.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/meson.build`
- **Purpose:** Build definition for `spirv_to_dxil` library (shared+static) and `spirv2dxil` CLI tool.
- **Important symbols/configuration:**
  - `both_libraries('spirv_to_dxil', ...)` includes core sources + `sha1_h`.
  - `.def` export file (`spirv_to_dxil.def`) wired via `vs_module_defs`.
  - Dependencies: `idep_nir`, `idep_vtn`, `idep_libdxil_compiler`, and for CLI `idep_getopt`.
- **Dependencies:** Mesa build system dependency graph for NIR/SPIR-V and DXIL backend.
- **Integration role:** packaging boundary for embeddable compiler API and standalone test utility.
- **Risks:** none obvious in logic; build dependency drift is the main maintenance risk.
- **Study notes:** this file is the quickest map of deliverables and link-time dependencies.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/spirv2dxil.c`
- **Purpose:** Standalone tool to compile SPIR-V binaries to DXIL via same NIR path as library, with optional debug dump and validation.
- **Important symbols/configuration:**
  - `compile_shader()`: read file, `spirv_to_nir`, `dxil_spirv_nir_prep`, `dxil_spirv_nir_passes`.
  - Default runtime conf: runtime-data space 31, push-constant space 30, shader model 6.2, read-only images as SRV enabled.
  - CLI options: stage/entry/output/validate/debug/shadermodel/validatorver.
  - Pipeline linking loop calls `dxil_spirv_nir_link()` between present adjacent stages.
- **Dependencies:** NIR+SPIR-V front-end, DXIL backend, optional Windows validator.
- **Integration role:** diagnostics/regression utility mirroring library behavior.
- **Risks:**
  - Non-Windows `--validate` always reports unsupported.
  - Stage defaults to fragment unless overridden.
  - `conf.first_vertex_and_base_instance_mode` switches with shader model (>=6.8 native); behavior changes by CLI flag.
- **Study notes:** useful reference for minimal end-to-end call sequence and practical runtime config defaults.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/spirv_to_dxil.c`
- **Purpose:** Public library implementation for single-module SPIR-V→DXIL compile, metadata propagation, and binary ownership handling.
- **Important symbols/configuration:**
  - `spirv_to_dxil()`: validates stage, builds NIR compiler options from `conf`, applies specialization constants, runs prep+passes, invokes `nir_to_dxil`.
  - `nir_options.lower_base_vertex` tied to `first_vertex_and_base_instance_mode`.
  - `spirv_to_dxil_get_version()`: extracts numeric suffix from `MESA_GIT_SHA1`.
- **Dependencies:** `dxil_spirv_nir` internals, SPIR-V frontend, DXIL backend/blob utilities.
- **Integration role:** primary C API entrypoint consumed by external callers.
- **Risks:**
  - Caller must provide valid `conf`, `logger`, and `debug_options` pointers; function dereferences them.
  - API deliberately rejects `NONE`/`KERNEL` stages.
- **Study notes:** compare directly with CLI path; behavior should stay in lockstep except multi-stage link handling done only by CLI workflow.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/spirv_to_dxil.def`
- **Purpose:** Windows export list for shared library.
- **Important symbols/configuration:** exports exactly `spirv_to_dxil`, `spirv_to_dxil_free`, `spirv_to_dxil_get_version`.
- **Dependencies:** consumed by MSVC/Windows link flow.
- **Integration role:** constrains public ABI surface.
- **Risks:** export list must stay synchronized with intended API evolution.
- **Study notes:** use as authoritative ABI list for Windows consumers.

## `sources/graphics/mesa/src/microsoft/spirv_to_dxil/spirv_to_dxil.h`
- **Purpose:** Public C API and runtime configuration contract for SPIR-V→DXIL library users.
- **Important symbols/configuration:**
  - API functions: `spirv_to_dxil`, `spirv_to_dxil_free`, `spirv_to_dxil_get_version`.
  - Public enums/types mirroring Mesa internals (`dxil_spirv_shader_stage`, specialization const union).
  - Runtime ABI structs: `dxil_spirv_compute_runtime_data`, `dxil_spirv_vertex_runtime_data`, Y/Z flip masks/modes, sysval handling modes, `dxil_spirv_runtime_conf`.
  - Output struct includes metadata flags and DXIL binary buffer.
- **Dependencies:** `dxil_versions.h`, C stdint/stddef/stdbool.
- **Integration role:** stable boundary for embedding the compiler outside Mesa internals.
- **Risks:**
  - Header notes copied internal types; drift risk if internal definitions change.
  - Runtime data struct layout is ABI-critical for lowered sysval accesses.
  - `DXIL_SPIRV_MAX_VIEWPORT` and mask packing assumptions must match shader lowering logic.
- **Study notes:** treat this as the external contract; cross-check every field used in `dxil_spirv_nir.c` offset-based loads.

