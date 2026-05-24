# Research: sources/graphics/mesa/src/asahi/layout/meson.build

Source group: `group-020800-1cae8bbae1fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/layout/README`
- **Purpose**: Defines `ail`’s conceptual unit system for AGX image/buffer layout math, aligned with (but not identical to) Mesa `isl` conventions.
- **Important symbols/configuration**:
  - Units: `B` (bytes), `sa` (samples), `px` (pixels), `el` (elements/compression blocks), `tiles`.
  - Core invariant: no multisampled block-compressed layouts, so `pixels` map to either `samples` or `elements`.
- **Dependencies**: Conceptual dependency on Mesa `isl` docs (`mesa/docs/isl`, especially `units.rst`).
- **Integration role**: Serves as the semantic contract behind the APIs/fields in `layout.h` and calculations in `layout.c`/`tiling.cc`.
- **Risks**:
  - Any caller mixing units (`px` vs `el` vs `sa`) can introduce subtle address/stride bugs.
  - Minor doc typo (“emmory”) suggests careful cross-checking with code is still needed.
- **Study notes**: Keep a quick mapping table when reading code: API-facing dimensions start in `px`; storage math often converts to `el`; compression metadata uses sample-derived dimensions.

## `sources/graphics/mesa/src/asahi/layout/formats.c`
- **Purpose**: Static format capability/mapping table from Gallium `PIPE_FORMAT_*` to AGX-facing decomposed format properties.
- **Important symbols/configuration**:
  - `AIL_FMT(...)` macro populates `ail_pixel_format[]` entries (`channels`, `type`, `texturable`, `renderable`).
  - `AIL_ISA_FORMAT__` mapped to `PIPE_FORMAT_NONE` for non-renderable formats via `_`.
  - Coverage includes normalized/int/float formats, depth/stencil, legacy L/A/I, and block-compressed families (ETC2/ASTC/BCn).
  - Special comments:
    - `Z24*` must be lowered to `Z32F + S8`.
    - `R32G32B32_*` marked texture-buffer emulated.
    - `R10G10B10A2_SINT` intentionally non-renderable due to observed issues.
- **Dependencies**: `agx_pack.h` (AGX channel/type enums), `layout.h`, Gallium `PIPE_FORMAT_*`.
- **Integration role**: Source of truth for format validation/compression/view-compat/renderability logic used inline in `layout.h` (`ail_can_compress`, `ail_formats_compatible`, etc.).
- **Risks**:
  - Table drift vs hardware/compiler ABI can silently break rendering or compression compatibility.
  - Non-obvious exceptions (emulated formats, disabled renderability) are easy to regress.
- **Study notes**: Treat this as policy data, not algorithmic code; verify any new format across texturing, rendering, compression, and view compatibility paths.

## `sources/graphics/mesa/src/asahi/layout/layout.c`
- **Purpose**: Constructs AGX miptree layout state (`offsets`, `strides`, `tile sizes`, `layer/page alignment`, compression metadata, sparse table sizing).
- **Important symbols/configuration**:
  - Initializers by tiling mode:
    - `ail_initialize_linear`
    - `ail_initialize_gpu_tiled`
    - `ail_initialize_twiddled`
  - `ail_get_max_tile_size(blocksize_B)`: tile dimensions chosen so one tile fits a 16KB page.
  - `ail_get_block_size_B`: enforces no multisample+block-compression combination.
  - Compression path: `ail_initialize_compression` creates metadata buffer (8 bytes per 16x16 compression tile).
  - Sparse support: `ail_initialize_sparse_table` computes folios/table size.
  - Entry point: `ail_make_miptree` validates invariants, normalizes mip level count, dispatches by tiling, finalizes `size_B`.
- **Dependencies**: `layout.h`, `util/format/u_format.h`, `util/u_math.h`.
- **Integration role**: Central allocator/planner consumed by upload/download (`tiling.cc`), render/image usage rules, and sparse binding logic.
- **Risks**:
  - Complex GPU tiling split (large miptree vs POT miptree) has edge-case risk around non-power-of-two and compressed textures.
  - Twiddled path has explicit TODO for `mip_tail_first_lod` (`0` placeholder), so sparse-tail semantics may be conservative/incomplete.
  - Alignment behavior depends on writable/renderable/depth flags; wrong flagging can break PBE/ZLS assumptions.
- **Study notes**: Follow dataflow in order: validate -> normalize `levels` -> per-tiling allocation -> optional compression -> sparse table -> final alignment.

## `sources/graphics/mesa/src/asahi/layout/layout.h`
- **Purpose**: Public API and inline helpers for AGX layout representation, addressing math, compression policy helpers, format compatibility, DRM modifier bridging, and sparse table indexing.
- **Important symbols/configuration**:
  - Constants: `AIL_CACHELINE` (`0x80`), `AIL_PAGESIZE` (`0x4000`), `AIL_MAX_MIP_LEVELS` (`16`).
  - `struct ail_layout`: full layout contract (dimensions, tiling/compression flags, offsets/strides, mip-tail, sparse metadata, usage constraints).
  - Address helpers: `ail_get_layer_offset_B`, `ail_get_level_offset_B`, `ail_get_level_size_B`, `ail_get_linear_pixel_B`, `ail_get_twiddled_block_B`.
  - Compression helpers: `ail_can_compress`, logical/allocated compression level checks, mode constants (`AIL_COMP_*`), tile-mode replication.
  - Format ABI helpers: `enum ail_isa_format`, `ail_isa_format_supports_mask`, `ail_formats_compatible`, `ail_is_view_compatible`.
  - DRM interop: `ail_drm_modifier_to_tiling`, `ail_is_drm_modifier_compressed`.
  - Sparse constants/indexing: folio/page table sizing and `ail_page_to_sparse_index_el`.
- **Dependencies**: DRM fourcc modifiers, Gallium format utilities, Mesa macro/math utilities.
- **Integration role**: Defines stable interface used by layout computation (`layout.c`), tiling copy routines (`tiling.cc`), and higher-level driver components.
- **Risks**:
  - Many helpers assert preconditions rather than recover; misuse in callers becomes hard failures.
  - `uint32_t` return types for some offset helpers (`layer_stride_B` is `uint64_t`) can be dangerous for very large resources.
  - Inline policy logic tightly couples to `formats.c` table correctness.
- **Study notes**: Read struct field comments first; most inline helpers assume caller already chose valid tiling/level/format combinations.

## `sources/graphics/mesa/src/asahi/layout/meson.build`
- **Purpose**: Build wiring for `asahi_layout` static library and optional gtest-based unit tests.
- **Important symbols/configuration**:
  - Library sources: `formats.c`, `layout.c`, `tiling.cc`.
  - `static_library('asahi_layout', ...)`, hidden symbol visibility, `build_by_default: false`.
  - Dependencies: `idep_mesautil`, `idep_agx_pack`.
  - Tests gated by `with_tests`; test binary includes layout/generated/twiddling tests and links `libasahi_layout`.
- **Dependencies**: Meson build system, Mesa internal deps/test infra (`idep_gtest`).
- **Integration role**: Establishes compilation boundary and test entry points for this subsystem.
- **Risks**:
  - `build_by_default: false` means this unit may be skipped unless explicitly pulled in.
  - Missing/disabled `with_tests` reduces regression coverage for edge-case layout math.
- **Study notes**: For research/verification, enabling `with_tests` is the shortest path to validate assumptions in tiling and mip layout behavior.

## `sources/graphics/mesa/src/asahi/layout/tiling.cc`
- **Purpose**: Implements detiling/tiling copies between linear memory and AGX twiddled/tiled memory using Morton/Z-order bit interleaving.
- **Important symbols/configuration**:
  - `ail_space_mask` and `ail_space_bits` (from header) drive interleaved-coordinate stepping.
  - Templated `memcpy_small<T, is_store>` performs element-wise transfer for block sizes 1/2/4/8/16 bytes.
  - `TILED_UNALIGNED_TYPES` macro dispatches by block size.
  - Public entry points: `ail_detile` and `ail_tile`, both validate bounds/level and require `ail_is_level_twiddled_uncompressed`.
  - `ail_uint128_t` packed helper supports 16-byte block copies.
- **Dependencies**: `layout.h`, Mesa utility macros/math/format helpers.
- **Integration role**: Data movement engine for CPU-side upload/readback paths where layouts are twiddled (non-linear) but uncompressed at target level.
- **Risks**:
  - Preconditions are strict; calling on compressed/tiled-incompatible levels is invalid.
  - Algorithm relies on power-of-two tile invariants and correct `stride_el/tilesize_el` prepared by `layout.c`.
  - `linear_pitch_B` element conversion assumes pitch divisible by element size.
- **Study notes**: Understand this as coordinate transform + typed copy; correctness mostly depends on upstream layout metadata and format block geometry.

