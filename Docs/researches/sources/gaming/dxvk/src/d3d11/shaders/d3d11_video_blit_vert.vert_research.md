# Research: sources/gaming/dxvk/src/d3d11/shaders/d3d11_video_blit_vert.vert

Source group: `group-017802-ca00d22d2da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/d3d11/shaders/d3d11_video_blit_frag.frag`

- **Purpose:** Fragment shader for D3D11 video blit/composite. It samples source video surfaces, optionally converts planar Y+CbCr to RGB-ish intermediate space via matrix, performs manual bilinear filtering within a clamped source rect, then exports either RGBA, Y, or CbCr packing.
- **Important symbols/configuration:**  
  - `EXPORT_RGBA`, `EXPORT_Y`, `EXPORT_CbCr` control output packing via `export_mode`.  
  - `ubo_t` (`std140`, set 0 binding 0): color transform rows (`color_matrix_r1..r3`), coordinate transform columns (`coord_matrix_c1..c3`), source crop (`src_offset`, `src_extent`), luma normalization (`y_min`, `y_max`), `is_planar`, `export_mode`.  
  - Textures: `s_inputY` (binding 1), `s_inputCbCr` (binding 2), using `texelFetch` and `textureSize`.  
  - Requires `GL_EXT_samplerless_texture_functions`.
- **Dependencies:** Relies on host-side descriptor setup and UBO packing consistency, plus matching texture formats/chroma resolution (via `size_factor = abs_size_c / abs_size_y`).
- **Integration role:** Core pixel path for video processing in DXVK D3D11 path; likely paired with fullscreen-triangle vertex shader and used in passes that emit either full-color or split planes.
- **Risks / edge cases:**  
  - `std140` + `bool` in UBO can be ABI-sensitive across host/shader packing if not mirrored carefully.  
  - `y_max - y_min` can approach zero; shader assumes valid range.  
  - If `export_mode` is invalid, `o_color` is not explicitly written in final branch set.  
  - Manual filtering clamps to `src_lo/src_hi`, preventing bleed but changing edge interpolation behavior.  
  - Chroma sampling assumes simple scale ratio; unusual subsampling layouts could misalign.
- **Study notes:**  
  - Verify CPU-side uniform struct layout/alignment for `bool`/`uint`.  
  - Trace where `color_matrix_*` and `coord_matrix_*` are generated (rotation, CSC standards like BT.601/709/full vs limited range).  
  - Confirm expected channel mapping conventions: planar path uses `color.g = Y`, `color.rb = CbCr(.gr)` before matrix; export path maps `Y->g`, `CbCr->br`.

## FILE: `sources/gaming/dxvk/src/d3d11/shaders/d3d11_video_blit_vert.vert`

- **Purpose:** Minimal fullscreen-triangle/quad-style vertex shader generating clip-space positions and passthrough texture coordinates from `gl_VertexIndex` (no vertex buffers).
- **Important symbols/configuration:**  
  - Output `o_texcoord` at location 0.  
  - Uses bit ops on `gl_VertexIndex` to synthesize `coord` and then `gl_Position`.
- **Dependencies:** Requires draw call using vertex IDs compatible with this pattern (typically 3 or 4 procedural vertices depending pipeline expectations).
- **Integration role:** Front-end stage feeding `i_texcoord` in the fragment shader for video blit sampling/transform.
- **Risks / edge cases:**  
  - Correctness depends on exact draw topology/vertex count chosen by host code.  
  - Coordinate generation is compact but non-obvious; misuse in a different topology can produce wrong coverage.
- **Study notes:**  
  - Cross-check actual draw call and primitive topology in D3D11 video blit pass setup.  
  - Validate texture coordinate convention aligns with fragment shader’s `coord_matrix` transform and half-pixel adjustment.

