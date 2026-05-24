# Research: sources/gaming/wine/dlls/d3dx9_36/effect.c

Source group: `group-018687-e8f6b00cd4b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_36/effect.c`

- **Purpose**
  - Implements most of Wine’s `ID3DXEffect` runtime for D3DX9: effect creation/loading (binary or ASCII HLSL via `D3DCompile`), parameter/technique/pass introspection, parameter setters/getters, pass application, state management, effect pools, parameter blocks, cloning, and file/resource entrypoints.
  - Also contains a mostly stubbed `ID3DXEffectCompiler` implementation.

- **Important symbols / configuration**
  - Core types: `d3dx_effect`, `d3dx_technique`, `d3dx_pass`, `d3dx_state`, `d3dx_parameter_block`, `d3dx_effect_pool`.
  - State decoding/apply backbone: `state_table[]` + `d3dx9_apply_state()` + `d3dx9_apply_pass_states()`.
  - Parser pipeline: `d3dx9_effect_init_from_binary()` → `d3dx_parse_effect()` → parse parameter/technique/pass/state/resource/object.
  - Dirty/version tracking: `set_dirty()`, `next_effect_update_version()`, `pass->update_version`.
  - Shared parameter pool: `d3dx_pool_sync_shared_parameter()` / `d3dx_pool_release_shared_parameter()`.
  - Parameter block capture/replay: `BeginParameterBlock` / `EndParameterBlock` / `ApplyParameterBlock`.
  - Flags and guards: `D3DXFX_NOT_CLONEABLE`, `D3DXFX_LARGEADDRESSAWARE`, `D3DX_SDK_VERSION` conditionals, magic-handle checks (`parameter_magic_string`, `parameter_block_magic_string`).

- **Dependencies**
  - Direct3D9 device/state APIs (`SetRenderState`, shaders/constants, textures, lights/material, state blocks).
  - D3D compiler (`D3DCompile`) for ASCII effect text.
  - Wine infra: red-black tree (`wine_rb_*`), lists, debug macros, private D3DX helpers (`d3dx_create_param_eval`, `set_number`, etc.).
  - Win32 helpers for file/resource loading paths and include handling.

- **Integration role**
  - Main D3DX9 effect engine in Wine: it is the bridge between app-level FX calls and low-level D3D9 state/shader programming.
  - Supports multiple construction paths (`CreateEffect*` from memory/file/resource) and effect pooling semantics for shared globals across effects.

- **Risks / gaps**
  - Large surface area with many ownership paths (COM refs, sampler/object data, pool-shared pointers) is error-prone.
  - Many explicit `FIXME`/`E_NOTIMPL` paths (`SetArrayRange`, large parts of `ID3DXEffectCompiler`, `OnResetDevice`, some type/class handling).
  - Behavior quirks intentionally mimic native in edge cases (e.g., array selector `-1` handling, commit behavior on out-of-bounds), so regressions are easy if refactored.
  - Handle validation mixes pointer-magic and name lookup fallback depending on `D3DXFX_LARGEADDRESSAWARE`; this is compatibility-sensitive.
  - `SetRawValue` only partially implemented (vec4 and 4x4 matrix constraints).

- **Study notes**
  - Best reading path: creation (`D3DXCreateEffectEx`) → init/parse → pass begin/apply/commit/end.
  - Track one parameter through parse (`d3dx_parse_effect_typedef/init_value/resource`) and runtime mutation (`Set*` → dirtify/version → `d3dx9_apply_state`).
  - For pool behavior, focus on pointer rebasing in `param_set_data_pointer()` and refcounted shared slots.

---

## `sources/gaming/wine/dlls/d3dx9_36/font.c`

- **Purpose**
  - Implements `ID3DXFont` for D3DX9 by rasterizing glyphs with GDI (`GetGlyphOutlineW`) into D3D9 textures and drawing via `ID3DXSprite`.
  - Provides font creation, glyph/text preloading, metrics access, and `DrawTextA/W`.

- **Important symbols / configuration**
  - Core types: `d3dx_font`, `d3dx_glyph`.
  - Glyph cache/index: `glyph_tree` (`wine_rb_tree`) keyed by glyph id.
  - Texture atlas packing: Morton/Z-order placement via `morton_decode()`.
  - Raster upload path: `ID3DXFontImpl_PreloadGlyphs()` allocates atlas textures (`D3DFMT_A8R8G8B8`, `D3DPOOL_MANAGED`) and writes alpha coverage.
  - Layout helpers: `read_line()`, `word_break()` (uses Uniscribe `ScriptBreak`), `compute_rect()`.
  - Creation path computes atlas parameters from font metrics (`glyph_size`, `texture_size`, `glyphs_per_texture`).

- **Dependencies**
  - GDI/Win32 text APIs: `CreateFontW`, `GetTextMetricsW`, `GetGlyphIndicesW`, `GetGlyphOutlineW`, `GetCharacterPlacementW`, `GetTextExtentExPointW`.
  - Uniscribe (`usp10.h`) for soft-break decisions.
  - D3D9 textures and `ID3DXSprite` for rendering.

- **Integration role**
  - Supplies D3DX-style immediate text rendering in Wine’s D3DX9 layer, including preload APIs expected by games/tools.
  - Acts as a hybrid GDI-rasterizer + D3D sprite renderer component.

- **Risks / gaps**
  - `OnLostDevice` / `OnResetDevice` are stubs; behavior may diverge for device-loss-heavy apps.
  - Complex-script shaping is limited: uses `GetCharacterPlacementW`/glyph indices and simple break logic, so advanced script layout may be imperfect.
  - Texture writes/clipping rely on computed metrics and manual bounds handling; edge glyph metrics could expose subtle off-by-one/clipping artifacts.
  - No explicit locking/thread-safety around glyph cache mutations.

- **Study notes**
  - Follow `D3DXCreateFontIndirectW()` first to understand atlas sizing and setup constraints.
  - Then trace `DrawTextW()` loop: line split → glyph run (`GetCharacterPlacementW`) → `GetGlyphData`/preload → sprite draw.
  - Morton packing comment block is key to understanding glyph placement locality and atlas growth behavior.

