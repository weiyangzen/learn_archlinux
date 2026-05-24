# Research: sources/gaming/wine/dlls/dwrite/layout.c

Source group: `group-018804-1f50d098151c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dwrite/layout.c`

### Purpose
Implements Wine’s DirectWrite text layout engine (`IDWriteTextLayout4`) plus related `IDWriteTextFormat3`, analysis sink/source, and `IDWriteTypography` objects.  
It owns the full pipeline from attributed text to shaped runs, line breaking, bidi reordering, drawing callbacks, metrics, overhang, and partial hit-testing.

### Important Symbols And Configuration
- Core state: `struct dwrite_textlayout`.
- Attribute range model:
  - `layout_range_attr_kind`, `layout_range_kind`
  - range structs: `layout_range`, `layout_range_bool`, `layout_range_iface`, `layout_range_spacing`
  - mutation engine: `set_layout_range_attr()` with split/merge of contiguous ranges.
- Run model:
  - nominal runs: `layout_run` (`LAYOUT_RUN_REGULAR` / `LAYOUT_RUN_INLINE`)
  - drawable runs: `layout_effective_run` (post-splitting, line assignment, bidi/alignment-ready)
  - line container: `layout_line`.
- Recompute cache flags: `enum layout_recompute_mask` (`RECOMPUTE_CLUSTERS`, `RECOMPUTE_LINES`, `RECOMPUTE_OVERHANGS`, etc.).
- Pipeline entrypoints:
  - shaping/cluster stage: `layout_compute()` / `layout_compute_runs()`
  - line/effective-run stage: `layout_compute_effective_runs()`
  - rendering: `dwritetextlayout_Draw()`.
- Bidi ordering uses a Pango-style recursive reorder (`layout_reorder_runs_recursive()`).

### Dependencies
- DirectWrite COM interfaces: `IDWriteTextAnalyzer2`, `IDWriteFontFallback`, `IDWriteTextRenderer`, `IDWriteInlineObject`, font-face/format interfaces.
- Wine internal helpers from `dwrite_private.h` and `scripts.h`:
  - text analyzer acquisition, font matching/fallback helpers, line-break helpers, list primitives, glyph bbox/origin utilities.
- Heavy reliance on COM refcount discipline (`AddRef/Release`) and manual heap allocations.

### Integration Role
- Central execution path for any Wine client using `IDWriteFactory::CreateTextLayout` equivalent.
- Bridges format-level settings and per-range overrides into actual shaped glyph runs.
- Feeds renderer callbacks in expected DWrite order:
  1. glyph runs
  2. inline objects
  3. underlines
  4. strikethroughs.
- Exposes metrics APIs (`GetMetrics`, `GetLineMetrics`, `GetClusterMetrics`, `DetermineMinWidth`, `GetOverhangMetrics`) backed by cached recomputation flags.

### Risks / Gaps
- Multiple stubs remain: `HitTestPoint`, `HitTestTextRange`, number substitution, vertical glyph analysis callbacks, per-range font axis APIs.
- `maxBidiReorderingDepth` is hardcoded (`FIXME`), so reported bidi metadata is incomplete.
- Many position lookups are linear scans over lists (ranges/runs), which can degrade on heavily fragmented attributed text.
- Complex range split/merge plus COM ownership makes this area regression-prone (leaks/use-after-free risk if touched incorrectly).
- Trimming sign placement has an explicit TODO around reordering semantics.
- Fallback behavior is layered (custom fallback → system fallback → hardcoded last resort `"Tahoma"`), which may diverge from native edge cases.

### Study Notes
- Best mental model is a 3-stage flow:
  1. **Itemize + font resolve + shape** into nominal runs/clusters.
  2. **Wrap + split + reorder** into effective runs per line.
  3. **Align + render/measure** with optional pixel snapping.
- If debugging layout bugs, inspect in this order:
  - `layout_itemize()` output (`runs`)
  - `layout_set_cluster_metrics()` / breakpoints
  - `layout_add_line()` + `layout_reorder_runs()`
  - `dwritetextlayout_Draw()` pointer fixups for run-local glyph slices.
- Attribute mutation correctness hinges on `set_layout_range_attr()`; most downstream recompute behavior depends on it setting `layout->recompute` appropriately.

