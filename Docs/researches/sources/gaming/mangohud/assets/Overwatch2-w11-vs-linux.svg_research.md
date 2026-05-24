# Research: sources/gaming/mangohud/assets/Overwatch2-w11-vs-linux.svg

Source group: `group-017890-41226c49bb38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/assets/Overwatch2-w11-vs-linux.svg`

- **Purpose**: Static benchmark visualization comparing **Overwatch 2** FPS on **Linux vs Windows 11** at **low-graphics 540p**. The x-axis is FPS (`0` to `700`), and each OS row shows four metrics: `0.1%`, `1%`, `50%`, and `Average`.
- **Important symbols/configuration**:  
  - Matplotlib-generated SVG (`dc:creator` = Matplotlib v3.7.1, timestamp `2023-05-30`).  
  - Canvas/view settings: `width="574.56pt"`, `height="185.76pt"`, `viewBox="0 0 574.56 185.76"`.  
  - Plot area clipped via `clipPath` `#pbc7af41cf1`.  
  - Metric markers are vertical `line2d_*` strokes (`#35260f`, `#6e4503`, `#0967ba`, `#003a6e`) matching legend entries (`0.1%`, `1%`, `50%`, `Average`).  
  - Includes a large embedded `data:image/png;base64,...` layer plus many embedded Lato glyph path defs.
- **Dependencies**: Self-contained SVG 1.1 asset using `xmlns`, `xmlns:xlink`, embedded font outlines, and embedded raster data URI. No external image/font file required at render time.
- **Integration role**: Repository documentation/media artifact for gaming performance comparison (likely referenced in README/docs/posts under MangoHud-related content). It is presentation output, not runtime logic.
- **Risks/maintenance concerns**:  
  - High churn/large diffs due Matplotlib-exported verbosity and embedded base64 content.  
  - Hard to hand-edit safely (many generated IDs/glyph paths).  
  - Accessibility is limited (no `<title>`/`<desc>`).  
  - Benchmark context (hardware/driver/game build/method) is not encoded in the asset, so interpretation can drift over time.
- **Study notes**:  
  - Prefer regenerating from source plotting script/data instead of manual SVG edits.  
  - FPS values can be approximated from x positions; plotted markers suggest Linux row is higher than Windows row across all four metrics (inference from marker placement).

