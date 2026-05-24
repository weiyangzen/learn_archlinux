# Research: sources/graphics/mesa/src/panfrost/vulkan/bifrost/panvk_vX_meta_desc_copy.c

Source group: `group-021752-b3c93b3db9a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/graphics/mesa/src/panfrost/vulkan/bifrost/panvk_vX_meta_desc_copy.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/panfrost/vulkan/bifrost/panvk_vX_meta_desc_copy.c)

- **Purpose**
  - Implements PanVK Bifrost “meta” descriptor copy: builds a cached internal compute shader (NIR -> internal shader/RSD) and emits a compute job that copies descriptor payloads from bound descriptor sets into per-stage runtime descriptor tables (`UBO`, `IMG`, `TEXTURE`, `SAMPLER`), including image/texel-buffer attribute translation.

- **Important symbols/configuration**
  - `struct pan_nir_desc_copy_info`: push-constant ABI carrying source set pointers/counts, destination table pointers, image attribute table pointer, copy-handle table pointer, cumulative table limits, and attribute-buffer index offset.
  - `get_array_entry(...)`: loads push-constant array entries via a LUT+bit-select tree (avoids dynamic-offset push-constant loads).
  - `extract_desc_info_from_handle(...)`: decodes packed 32-bit handle (`high bits` table/set index, low 28 bits descriptor index).
  - `set_to_table_copy(...)`: generic copy/zero-fill for out-of-range source descriptors.
  - `set_to_table_img_copy(...)`: special image path, splitting texel-buffer vs image encoding into `ATTRIBUTE` + `ATTRIBUTE_BUFFER` layouts.
  - `single_desc_copy(...)`: per-invocation routing across descriptor classes using cumulative `limits[]`.
  - `panvk_meta_desc_copy_rsd(...)`: lazy-creates and caches internal compute shader object keyed by `PANVK_META_OBJECT_KEY_COPY_DESC_SHADER`.
  - `panvk_per_arch(meta_get_copy_desc_job)(...)`: prepares push constants, allocates job descriptors/TLS, and emits `COMPUTE_JOB`.

- **Dependencies**
  - NIR builder/runtime (`nir.h`, `nir_builder.h`) for shader generation.
  - Panfrost packing/encoding (`pan_encoder.h`, `pan_shader.h`, `genxml` macros, `pan_size(...)`, packed descriptor structs).
  - PanVK command/meta infrastructure (`panvk_cmd_alloc.h`, `panvk_cmd_buffer.h`, `panvk_meta.h`, `panvk_shader.h`, device/mempool helpers).
  - Vulkan meta object cache and internal shader lifecycle APIs.

- **Integration role**
  - Bridges descriptor binding state (`panvk_descriptor_state`) and shader-specific descriptor remap info (`shader->desc_info.others.*`) at command recording time.
  - Produces a GPU-side copy pass so runtime descriptor tables are materialized in device memory before shader execution.
  - Uses per-dispatch `copy_count` derived from cumulative descriptor counts to size compute invocation dimensions.

- **Risks / fragile points**
  - Packed-handle layout is hard-coupled (`>>28`, `0xfffffff`); producer/consumer mismatch would silently corrupt indexing.
  - Correctness depends on cumulative `limits[]` ordering and consistency with descriptor table enums/counts.
  - Image copy path has subtle bitfield manipulations (`fmt`, type bits, buffer index offset); easy place for hardware-format regressions.
  - `copy_count` assertion uses `copy_count - 1`; if a non-null copy table ever coexists with zero total descriptors, debug builds could trip.
  - Alignment arguments in zero-fill image else-path look asymmetric (`align_mul` differs between attrib/attrib_buf stores), worth extra scrutiny in future audits.

- **Study notes**
  - This file is a good example of Mesa’s “meta shader” pattern: generate small NIR compute on-demand, cache it, then drive it with push constants.
  - The push-constant LUT selector (`get_array_entry`) is key to understanding how variable indexing is handled safely/portably here.
  - Descriptor-class routing is range-based (cumulative limits), not switch-by-type per handle; reading `limits[]` construction clarifies dispatch behavior.

