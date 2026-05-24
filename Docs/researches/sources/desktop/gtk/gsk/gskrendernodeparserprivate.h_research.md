# Research: sources/desktop/gtk/gsk/gskrendernodeparserprivate.h

Source group: `group-010496-c9e46972f03d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gskrendernodeparser.c`
- **Purpose:** Implements both deserialization (`gsk_render_node_deserialize_from_bytes`) and serialization (`gsk_render_node_serialize`) of GTK’s internal GSK node text format, including node graphs, textures, gradients, fonts, color states, and shader/cairo payloads.
- **Important symbols/config:** `Context` (named node/texture/color-state registries + temp fontmap), `Declaration` + `parse_declarations()` (generic key/value parser), `parse_node()` dispatch table (maps textual node names to constructors), `Printer` + `render_node_print()` (inverse serializer). Compile-time feature branches: `HAVE_DMABUF`, `GDK_WINDOWING_WIN32`, `HAVE_CAIRO_SCRIPT_INTERPRETER`, `CAIRO_HAS_SCRIPT_SURFACE`, `HAVE_PANGOFT`.
- **Dependencies:** Heavy integration with internal GSK node constructors (`gsk_*_node_new*`), GTK CSS parser internals, GDK texture/color/memory-format internals, Cairo/Pango/HarfBuzz, and GLib I/O/compression utilities.
- **Integration role:** This is the central interchange layer between in-memory `GskRenderNode` trees and the debug/test node DSL. It also handles dedup naming for shared subgraphs/assets and emits custom `@cicp` color-state rules before node bodies.
- **Risks:** Very large trusted-input surface (URLs, data URIs, gzip blobs, Cairo scripts, shader strings, font bytes). Behavior varies by build flags and platform, so round-trips are not uniformly portable. Some error strings are inconsistent (e.g., D3D12 path still references dmabuf in messages), and parser/serializer complexity makes edge-case regressions likely.
- **Study notes:** Focus on `parse_declarations()` semantics, node parser table, texture backends (`memory`/`dmabuf`/`d3d12` fallback flow), and `Printer` duplicate-tracking (`named_nodes`, `named_textures`, `named_color_states`) to understand round-trip identity and output shape.

## `sources/desktop/gtk/gsk/gskrendernodeparserprivate.h`
- **Purpose:** Private declaration for byte-based node deserialization.
- **Important symbols/config:** `gsk_render_node_deserialize_from_bytes(GBytes*, GskParseErrorFunc, gpointer)`.
- **Dependencies:** `gskrendernode.h` public types (`GskRenderNode`, parse error callback types).
- **Integration role:** Internal bridge used by GTK internals to invoke parser implementation in `gskrendernodeparser.c`.
- **Risks:** Private header; ABI/API stability is not guaranteed outside GTK internals.
- **Study notes:** Minimal surface; most behavior is in the C implementation file.

## `sources/desktop/gtk/gsk/gskrendernodeprivate.h`
- **Purpose:** Core private runtime contract for render nodes (base struct fields, class virtual methods, type registration, ref/unref internals, draw/diff/opacity/GPU hooks).
- **Important symbols/config:** `_GskRenderNode` bitfields (`preferred_depth`, `copy_mode`, `fully_opaque`, `is_hdr`, etc.), `GskRenderNodeClass` vfuncs (`draw`, `diff`, `get_children`, `replay`, `occlusion`), `GSK_DEFINE_RENDER_NODE_TYPE`, inline `_gsk_render_node_ref`.
- **Dependencies:** Cairo, GDK internal memory/color types, gradient internals, GPU private types.
- **Integration role:** Every concrete node implementation (e.g., repeat, rounded-clip, blend, text) subclasses and fills this vtable; replay/diff/draw pipelines depend on this contract.
- **Risks:** Internal ABI is tightly coupled; bitfield/layout changes can cascade. Inline ref helper assumes valid pointer/lifetime.
- **Study notes:** Treat this as the “node object model” spec; understanding these vfuncs explains nearly all per-node implementation patterns.

## `sources/desktop/gtk/gsk/gskrenderreplay.c`
- **Purpose:** Implements `GskRenderReplay`, a tree-rewrite utility for render nodes with optional node/texture/font filters.
- **Important symbols/config:** `GskRenderReplay` struct stores three filter callbacks + user data + destroy notifiers; key API methods are `gsk_render_replay_filter_node()`, `gsk_render_replay_default()`, `gsk_render_replay_filter_texture()`, `gsk_render_replay_filter_font()`.
- **Dependencies:** `gskrendernodeprivate.h` for class-level `replay` dispatch (`GSK_RENDER_NODE_GET_CLASS(node)->replay`), GLib allocation/assert helpers.
- **Integration role:** Used by node implementations’ `replay` vfuncs to recursively transform trees while preserving unchanged nodes when possible.
- **Risks:** `set_texture_filter()` / `set_font_filter()` only assign `self->*_filter` when `filter` is non-NULL, so “unset” semantics are asymmetric and easy to misuse after prior assignment.
- **Study notes:** Replay is not just traversal; it is copy-on-change tree reconstruction. Read together with concrete node replay implementations (`gsk_repeat_node_replay`, `gsk_rounded_clip_node_replay`).

## `sources/desktop/gtk/gsk/gskrenderreplay.h`
- **Purpose:** Public API declaration for replay/filter facility (since 4.22).
- **Important symbols/config:** Filter callback typedefs (`GskRenderReplayNodeFilter`, `...TextureFilter`, `...FontFilter`) and replay lifecycle/filter methods.
- **Dependencies:** Public GSK type layer (`gsktypes.h`), GObject availability/version macros.
- **Integration role:** Exposes customizable render-tree rewriting for applications/tools (redaction, instrumentation, texture replacement, font substitution).
- **Risks:** Callback ownership/transfer rules must be followed carefully (`transfer full` returns expected for replacement objects).
- **Study notes:** The docs/examples imply intended usage: user callback calls `gsk_render_replay_default()` to recurse selectively.

## `sources/desktop/gtk/gsk/gskrepeatnode.c`
- **Purpose:** Concrete `GskRepeatNode` implementation that repeats one child across bounds with repeat modes `NONE`, `PAD`, `REPEAT`, `REFLECT`.
- **Important symbols/config:** `GskRepeatNode` fields (`child`, `child_bounds`, `repeat`), draw paths (`gsk_repeat_node_draw_none/pad/repeat/reflect`), geometry helpers (`compute_rect_for_pad`, `compute_rect_for_reflect`), constructor `gsk_repeat_node_new2`.
- **Dependencies:** Render-node private base/vtable, replay API, rect utilities, Cairo/GDK cairo helpers.
- **Integration role:** Used by parser (`repeat` node) and general scene rendering. Also participates in diffing and replay infrastructure via vfuncs.
- **Risks:** Tiling math is branch-heavy and sensitive to floating-point edge cases. Offscreen-surface tiling can be expensive. Child bounds with degenerate dimensions can stress division/loop logic if not validated upstream.
- **Study notes:** Compare each draw mode’s strategy: clipping-only (`NONE`), padded sub-rect tiling (`PAD`), hybrid/manual tiling (`REPEAT`), mirrored placement math (`REFLECT`). Constructor flags (`fully_opaque`, `needs_blending`) affect renderer optimization.

## `sources/desktop/gtk/gsk/gskrepeatnode.h`
- **Purpose:** Public API for repeat node creation and inspection.
- **Important symbols/config:** `gsk_repeat_node_new()`, `gsk_repeat_node_get_child()`, `gsk_repeat_node_get_child_bounds()`, `GSK_TYPE_REPEAT_NODE`.
- **Dependencies:** Public GSK types.
- **Integration role:** Stable user-facing constructor/getters for repeat behavior; defaults to `GSK_REPEAT_REPEAT` via public constructor.
- **Risks:** Public API does not expose repeat-mode selection directly; alternate modes require internal/private path (`new2`) or deserialization routes.
- **Study notes:** Keep in mind this header is intentionally minimal; behavior details live in private API and implementation.

## `sources/desktop/gtk/gsk/gskrepeatnodeprivate.h`
- **Purpose:** Private extensions for repeat node features not exposed publicly.
- **Important symbols/config:** `gsk_repeat_node_new2(..., GskRepeat repeat)`, `gsk_repeat_node_get_repeat()`, and geometry helpers for pad/reflect draw planning.
- **Dependencies:** `gskgradientprivate.h` for `GskRepeat` enum.
- **Integration role:** Enables internal parser/serializer and renderer codepaths to configure/query non-default repeat modes.
- **Risks:** Private header coupling to gradient internals can propagate enum/layout changes.
- **Study notes:** Geometry helper APIs are useful for unit tests and renderer consistency checks across backends.

## `sources/desktop/gtk/gsk/gskroundedclipnode.c`
- **Purpose:** Concrete `GskRoundedClipNode` implementation that clips one child with a rounded rectangle.
- **Important symbols/config:** `GskRoundedClipNode` fields (`child`, `clip`), core vfuncs (`draw`, `diff`, `render_opacity`, `replay`, `occlusion`), constructor `gsk_rounded_clip_node_new`.
- **Dependencies:** Render-node private base, replay API, rect/rounded-rect internals, GPU occlusion helper.
- **Integration role:** Standard clip primitive in the node graph; participates fully in CPU draw, diff tracking, opacity propagation, and GPU occlusion planning.
- **Risks:** Diff/opacity correctness depends on geometric helper accuracy (`largest_cover`, subtraction/coverage). Rounded clipping may force blending/coverage complexity compared to axis-aligned clips.
- **Study notes:** Good exemplar of a “well-integrated” node: constructor computes derived bounds/flags, plus complete implementations for draw/diff/replay/occlusion/opacity hooks.

