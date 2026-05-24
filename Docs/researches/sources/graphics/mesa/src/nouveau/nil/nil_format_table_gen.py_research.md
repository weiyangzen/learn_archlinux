# Research: sources/graphics/mesa/src/nouveau/nil/nil_format_table_gen.py

Source group: `group-021700-4fe8590e2b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/nil/cbindgen.toml`
- **Purpose:** Configures `cbindgen` output (`nil.h`) from Rust NIL types/functions for C consumers in Mesa.
- **Key configuration:** `language = "C"`, `include_guard = "NIL_H"`, `style = "tag"`, `usize_is_size_t = true`, `autogen_warning`, and fixed C includes (`nv_device_info.h`, `u_format.h`, `drm_fourcc.h`).
- **Export policy:** Applies `nil_` prefix, then overrides many Rust names via `[export.rename]` to enforce stable C ABI names (`Descriptor -> nil_descriptor`, usage flag constants, max constants, enum/struct aliases).
- **Dependencies/integration:** Tied to `meson.build` custom target `_nil_h`; depends on Rust module public API shape and bindgen type names.
- **Risks:** Rename map is brittle against upstream symbol/name changes; comments indicate cbindgen limitations/workarounds (`rename_types` issue, bitflags expansion requirement).
- **Study notes:** This file is effectively the ABI contract layer between Rust NIL internals and C-side Nouveau code.

### `sources/graphics/mesa/src/nouveau/nil/copy.rs`
- **Purpose:** CPU-side tiled/linear image copy engine for NVIDIA block-linear layouts, mainly for host image copy paths.
- **Important symbols:** `CopyGOB`, `CopyGOBLines`, `CopyBytes`, per-layout implementations (`CopyGOBFermi`, `CopyGOBTegra`, `CopyGOBTuring2D`, `CopyGOBBlackwell2D2BPP`, `CopyGOBBlackwell2D1BPP`), pointer helpers (`BlockPointer`, `LinearPointer`), entrypoints `nil_copy_linear_to_tiled` / `nil_copy_tiled_to_linear`.
- **Core mechanics:** Hierarchical iteration tile -> GOB -> line/sector, with fast paths (`copy_whole_gob`, aligned extent iterators) and partial-boundary fallback (`copy_gob` with range clipping).
- **Dependencies:** Uses `Extent4D`/`Offset4D` math (`extent.rs`), `Tiling`/`GOBType` (`tiling.rs`), and raw pointer ops (`copy_nonoverlapping`).
- **Integration role:** Implements layout-correct memory movement for NIL images independent of GPU DMA; layout logic mirrors `GOBType` documentation in `tiling.rs`.
- **Risks:** Heavy `unsafe`; correctness depends on exact per-GOB swizzle tables, alignment assumptions, and caller-provided valid extents/strides; unsupported GOB types panic.
- **Study notes:** Key to verify with new architectures/formats: `for_each_gob_line` mapping and `X_DIVISOR` semantics.

### `sources/graphics/mesa/src/nouveau/nil/descriptor.rs`
- **Purpose:** Builds GPU texture/buffer/null descriptors across NVIDIA generations (Fermi/Maxwell+/Hopper+) from NIL `Image`/`View`.
- **Important symbols:** `Descriptor { bits: [u32; 8] }`, generation-specific fill functions (`nv9097_*`, `nvb097_*`, `nvcb97_*`), mapping helpers (`pipe_to_nv_texture_type`, sample-count converters), exported C ABI functions (`nil_image_view_descriptor`, `nil_buffer_descriptor`, `nil_null_descriptor`).
- **Dependencies:** `bitview` for bitfield packing, `nvidia_headers` register-field constants, `Format`, `Image`, `View`, sample/layout logic.
- **Integration role:** Converts NIL image model into hardware header encodings used by texture/surface pipelines; central bridge from abstract image metadata to HW packets.
- **Risks:** Many generation-specific bit constraints and asserts (address alignment, pitch bit width, view constraints); panic on invalid swizzles/layouts or unsupported classes; small spec mismatches can cause silent rendering corruption.
- **Study notes:** `normalize_extent` and `nil_rs_max_mip_level` capture subtle Vulkan/unnormalized-coordinate and MSAA-storage behavior.

### `sources/graphics/mesa/src/nouveau/nil/extent.rs`
- **Purpose:** Typed 4D geometry/unit conversion layer (`Pixels`, `Samples`, `Elements`, `Bytes`, `Tiles`, `GOBs`) for image layout math.
- **Important symbols:** `Extent4D<U>`, `Offset4D<U>`, conversion APIs (`to_sa`, `to_el`, `to_B`, `to_tl`), alignment helpers, C exports (`nil_extent4d_*`, `nil_offset4d_*`), `Minify` impl for mip scaling.
- **Dependencies:** `Format`, `SampleLayout`, `Tiling`, `GOBType`, `Minify` trait from `lib.rs`.
- **Integration role:** Shared foundational math used by tiling, image layout, and copy code to avoid unit-mixing bugs.
- **Risks:** Arithmetic/rounding semantics (`div_ceil` vs floor) are critical; misuse of `array_len` semantics can mis-size allocations; many assumptions are asserted, not error-returned.
- **Study notes:** The unit-typed approach is a strong safety pattern despite runtime asserts and generic casts.

### `sources/graphics/mesa/src/nouveau/nil/format.rs`
- **Purpose:** Wraps `pipe_format` with NIL capability logic and hardware-specific support checks.
- **Important symbols:** `Format` newtype, `TryFrom<pipe_format>`, support predicates (`supports_texturing/filtering/buffer/storage/render/blending/depth_stencil`), conversion exports.
- **Dependencies:** Generated/bound data (`nil_format_table`, `util_format_description`, util-format helpers), device info (`nv_device_info`), hardware class constants.
- **Integration role:** Gatekeeper for valid format usage across descriptors, image creation, and modifier selection.
- **Risks:** Reliance on generated tables and external util-format metadata; incorrect flags propagate broadly; panics in `nil_format_to_*` wrappers if input invalid.
- **Study notes:** Includes special cases for ETC/ASTC (SoC + class thresholds) and stencil support deltas (`PIPE_FORMAT_S8_UINT` needs Maxwell B).

### `sources/graphics/mesa/src/nouveau/nil/image.rs`
- **Purpose:** Defines NIL image model and computes memory layout (linear/tiled/sparse/video/modifier-aware), level offsets, strides, and PTE kinds.
- **Important symbols:** `Image`, `ImageInitInfo`, `ImageLevel`, `ImageDim`, `SampleLayout`, usage bits (`IMAGE_USAGE_*`), constructors (`new_linear`, `new_tiled`, `new`), view helpers (`image_for_level`, `_3d_level_as_2d_array`, `level_as_uncompressed`), PTE-kind selectors per architecture.
- **Dependencies:** `Extent4D` conversions, `Tiling`, DRM modifier helpers, format support, NVIDIA class constants/MMU kind enums.
- **Integration role:** Core allocator/layout policy engine used by descriptor creation, copy logic, modifiers, and storage-image metadata.
- **Risks:** Many hard asserts and panic-based validation; compressed/tiling/miptail edge cases are complex; subtle alignment logic (array stride, sparse, imported linear stride) can break ABI/hardware access if wrong.
- **Study notes:** Critical behavior pivots on usage bits, modifier presence, and architecture class; this is the highest-impact file for memory correctness.

### `sources/graphics/mesa/src/nouveau/nil/lib.rs`
- **Purpose:** NIL crate root wiring modules and shared utility traits.
- **Important symbols:** Module declarations (`copy`, `descriptor`, `extent`, etc.), `ILog2Ceil` for `u32`, `Minify` trait + `u32` implementation.
- **Dependencies:** External crates `nil_rs_bindings`, `nvidia_headers`.
- **Integration role:** Minimal glue; provides common traits used in layout/tiling math.
- **Risks:** Low direct risk; trait behavior (`minify` clamps to 1) affects mip extent logic globally.
- **Study notes:** Very small file but semantically important utility primitives.

### `sources/graphics/mesa/src/nouveau/nil/meson.build`
- **Purpose:** Build orchestration for NIL Rust + generated C artifacts + bindings + tests + C header generation.
- **Important configuration:** Requires `cbindgen >= 0.25`, Rust `paste` dependency, custom generation of `nil_format_table.[hc]`, Rust bindgen target `nil_rs_bindings`, static libs (`libnil_format_table`, `nil_rs_bindings`, `nil`), test linker workaround for `-lm`.
- **Dependencies:** Meson Rust integration, Python generator, Mesa include dirs, NVIDIA headers, bitview, bindgen config.
- **Integration role:** Defines full pipeline: CSV -> generated format table -> bindgen -> Rust library -> cbindgen C header.
- **Risks:** Toolchain-version sensitivity; linker workaround comments indicate fragile sanitizer/Coverity interactions; generated artifact dependency chains must stay consistent.
- **Study notes:** Good map of source-of-truth boundaries (generated vs authored files).

### `sources/graphics/mesa/src/nouveau/nil/modifiers.rs`
- **Purpose:** Encodes/decodes/validates NVIDIA DRM format modifiers and chooses/selects best modifiers per format/device.
- **Important symbols:** `BlockLinearModifier`, enums (`GOBKindVersion`, `SectorLayout`, `CompressionType`), constants (`DRM_FORMAT_MOD_LINEAR`, `DRM_FORMAT_MOD_INVALID`, `MAX_DRM_FORMAT_MODS`), selection APIs (`drm_format_mods_for_format`, `drm_format_mod_is_supported`, `select_best_drm_format_mod`).
- **Dependencies:** `bitview`, `GOBType`/`Tiling`, `Image::choose_pte_kind`, `Format` capability checks.
- **Integration role:** Negotiation layer between NIL tiling model and Linux DRM modifier ecosystem.
- **Risks:** Bitfield-layout assumptions are strict; reserved-bit checks can reject future variants; hardcoded scoring heuristic may not match optimal runtime behavior for all workloads.
- **Study notes:** Modifier legality depends on exact gob kind/sector/pte-kind match to current device+format policy.

### `sources/graphics/mesa/src/nouveau/nil/nil_bindings.h`
- **Purpose:** Small C umbrella header used as bindgen input boundary for Rust `nil_rs_bindings`.
- **Important symbols/config:** Includes `nil_format_table.h`, `u_format.h`, `nv_device_info.h`; include guard `NIL_RS_BINDINGS_H`.
- **Dependencies:** Generated format table header and Mesa/Nouveau headers.
- **Integration role:** Controls which C types/functions/constants become available to Rust bindgen.
- **Risks:** Narrow header surface is intentional; missing include additions can silently block required bindings.
- **Study notes:** Keep this minimal to reduce bindgen churn.

### `sources/graphics/mesa/src/nouveau/nil/nil_format_table_gen.py`
- **Purpose:** Generates `nil_format_table.h` and `.c` from `nil_formats.csv`.
- **Important symbols:** Mako templates (`TEMPLATE_H`, `TEMPLATE_C`), mapping tables (`CT_FORMAT_PREFIX`, `ZT_FORMAT_PREFIX`, `TCS_PREFIX`, `DATA_TYPES`, `V2_DATA_TYPES`, `SOURCES`, `SUPPORT_FLAGS`), `Format` parser class, `reader()` skipping comments/blanks.
- **Dependencies:** Python `mako`, CSV schema conventions, NVIDIA macro namespaces in generated C.
- **Integration role:** Source-of-truth compiler from declarative CSV into runtime format capability table consumed by Rust/C.
- **Risks:** CSV schema coupling is rigid; mapping dictionaries and swizzle/data-type inference can fail/assert on malformed rows; generator errors break both C and Rust build paths.
- **Study notes:** `src()` logic for constant-one swizzle is subtle and format-type dependent.

### `sources/graphics/mesa/src/nouveau/nil/nil_formats.csv`
- **Purpose:** Declarative capability and encoding matrix for `pipe_format` support in NIL.
- **Important content:** Per-format columns for render/depth target enum mapping, TIC component sizes/types/swizzles, v2 data type, support bits (`CTBZASD`), optional minimum hardware generation.
- **Dependencies:** Consumed exclusively by `nil_format_table_gen.py`; semantically tied to NVIDIA class macros and Mesa format enums.
- **Integration role:** Central policy database driving format support checks and descriptor encoding metadata.
- **Risks:** Manual table errors have wide blast radius (format availability, render correctness, descriptor fields); comments show intentionally disabled or special-case formats.
- **Study notes:** Hardware-generation column is key for ETC/ASTC/depth/stencil nuances.

### `sources/graphics/mesa/src/nouveau/nil/su_info.rs`
- **Purpose:** Defines and populates Kepler-era storage-image descriptor surrogate (`SuInfo`) used by compiler lowering, not directly by hardware texture headers.
- **Important symbols:** `SuInfo` struct fields, format mapping table function `format_info`, clamp encoders (`encode_clamp_block_linear`, `encode_clamp_pitch_linear`), `compute_ms_table`, exports (`nil_fill_su_info`, `nil_buffer_fill_su_info`, `nil_fill_null_su_info`).
- **Dependencies:** `bitview`, `Format`, `Image`/`View`, sample layout math, nil bindings types.
- **Integration role:** Provides metadata for `nak_nir_lower_image_addrs` to compute storage image/buffer addresses on older hardware paths.
- **Risks:** Hardcoded format map is incomplete by design; asserts on alignment and view constraints; encoding bit semantics are delicate and architecture-specific.
- **Study notes:** `extra` field multiplexing (MSAA table vs buffer low address bits) is easy to misuse.

### `sources/graphics/mesa/src/nouveau/nil/tiling.rs`
- **Purpose:** Models NVIDIA GOB/tile layout, selects tiling per device/usage, and defines sparse tile block sizing.
- **Important symbols:** `GOBType` enum with detailed swizzle docs, `Tiling` (`gob_type`, `x/y/z_log2`), selectors (`GOBType::choose`, `Tiling::choose`, `Tiling::sparse`), helpers (`clamp`, `extent_B`, `size_B`, sparse extent functions).
- **Dependencies:** `Format`, `ImageDim`, usage flags, `SampleLayout`, `Extent4D`, device class/type.
- **Integration role:** Canonical tiling policy used by image layout, copy code, and DRM modifier mapping.
- **Risks:** Architecture branching and format-classification errors can corrupt memory interpretation; clamping/max-tile logic assumptions affect performance and compatibility.
- **Study notes:** The long in-file documentation is essential context for understanding `copy.rs` line-order implementations.

### `sources/graphics/mesa/src/nouveau/nil/zcull.rs`
- **Purpose:** Computes ZCULL metadata layout/allocation heuristics for depth culling resources.
- **Important symbols:** `ZCull` struct, `ZCull::new`, constants (`MAX_SUBREGIONS`), heuristic subregion allocation using `SetZcullSubregionAllocation*` enums, extensive reference-driven tests.
- **Dependencies:** `nv_zcull_device_info`, `nvidia_headers` method bit encoders, proprietary-behavior reverse engineering references in comments.
- **Integration role:** Produces region/subregion configuration and memory sizing/alignments for depth cull state setup.
- **Risks:** Heuristic intentionally approximate vs proprietary driver; adaptive/static assignment differences acknowledged; incorrect sizing/allocation could hurt depth performance or correctness.
- **Study notes:** Test corpus is large and valuable; for changes, preserving reference behavior is critical.

