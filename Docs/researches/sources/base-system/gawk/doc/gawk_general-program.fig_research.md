# Research: sources/base-system/gawk/doc/gawk_general-program.fig

Source group: `group-002123-f95345a5296f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure2.pdf`
- **Purpose:** One-page publication PDF for the “register a new extension function” API figure.
- **Important symbols/config:** Shows `register_ext_func({ "chdir", do_chdir, 1 });`; page uses patterned slot regions and an arrow into extension memory space.
- **Dependencies:** PDF internals reference embedded `FreeMonoBold` and `FiraSans-Medium`; produced via Cairo/Inkscape metadata.
- **Integration role / risks / study notes:** Shipping-ready vector asset for docs; risk is drift from `.svg`/`.txt` siblings and hard-to-review compressed streams. Treat SVG as editable source, PDF as export.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure2.png`
- **Purpose:** Rasterized version of API figure 2 for contexts preferring PNG.
- **Important symbols/config:** Binary only in dump; semantics align with `register_ext_func`/memory-layout diagram from sibling files.
- **Dependencies:** PNG encoder output (Inkscape marker in metadata).
- **Integration role / risks / study notes:** Good for web/embed compatibility; risk is lossy editing workflow and diff noise. Regenerate from SVG when updating.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure2.svg`
- **Purpose:** Editable canonical vector for API figure 2 (“Registering a new function”).
- **Important symbols/config:** Named shapes (`main`, `extension`, `slot1..slot4`), striped `pattern` defs (`hatching1`, `hatching2`), arrow path, text `register_ext_func({ "chdir", do_chdir, 1 });`.
- **Dependencies:** SVG + Inkscape namespaces; font families `FreeMono` and `Fira Sans`; xlink pattern reuse.
- **Integration role / risks / study notes:** Best maintenance source for all derived formats; risk is font substitution and pattern-render differences. Keep this as source of truth.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure2.txt`
- **Purpose:** ASCII fallback of API figure 2.
- **Important symbols/config:** Preserves key call text and conceptual slot mapping (`x`, `O`, `X`) between main address space and extension.
- **Dependencies:** None beyond plain text rendering.
- **Integration role / risks / study notes:** Useful for terminal/manual text builds; risk is layout breakage under proportional fonts. Verify monospaced display.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.eps`
- **Purpose:** EPS for API figure 3 (“Calling the new function”).
- **Important symbols/config:** PostScript includes code snippets `BEGIN {`, `chdir("/path")`, and `(*fnptr)(1);`, plus patterned slot fills and directional arc.
- **Dependencies:** fig2dev/xfig PostScript prolog, Times/Courier fonts, custom pattern procedures.
- **Integration role / risks / study notes:** Legacy print/vector format; risk is hard-to-edit procedural PostScript and divergence from newer SVG export.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.fig`
- **Purpose:** Editable xfig source for API figure 3.
- **Important symbols/config:** Explicit geometry primitives and text objects for `BEGIN`, `chdir("/path")`, `(*fnptr)(1);`, and labels.
- **Dependencies:** xfig format 3.2.5b.
- **Integration role / risks / study notes:** Primary legacy edit source for EPS; risk if edits are made in SVG/PDF but not synced back here.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.jpg`
- **Purpose:** JPEG raster variant of API figure 3.
- **Important symbols/config:** Binary stream only; content corresponds to extension function-call flow.
- **Dependencies:** JPEG encoder; likely derived export.
- **Integration role / risks / study notes:** Broad compatibility but compression artifacts. Prefer PNG/SVG for crisp documentation.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.pdf`
- **Purpose:** One-page publication PDF for API figure 3.
- **Important symbols/config:** Same semantic elements as EPS/SVG; one page, patterned slots, arrow from extension callback to main usage path.
- **Dependencies:** Embedded `FreeMonoBold`/`FiraSans-Medium`; Cairo/Inkscape metadata.
- **Integration role / risks / study notes:** Distribution-ready vector; risk is opaque compressed object streams during review.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.png`
- **Purpose:** PNG raster export of API figure 3.
- **Important symbols/config:** Binary dump; expected to mirror SVG with code snippet and callback arrow.
- **Dependencies:** PNG encoder output.
- **Integration role / risks / study notes:** Useful for HTML-like embedding; regenerate from SVG to avoid manual raster edits.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.svg`
- **Purpose:** Editable vector for API figure 3 (“Calling the new function”).
- **Important symbols/config:** `curve` and `arrowhead` reversed relative to figure2, text spans for `BEGIN`, `chdir("/path")`, `(*fnptr)(1);`, patterned slots/regions.
- **Dependencies:** Inkscape SVG, pattern defs reused via xlink, `FreeMono` + `Fira Sans`.
- **Integration role / risks / study notes:** Canonical modern source; maintain this and regenerate PDF/PNG/JPG/TXT siblings.

### FILE: `sources/base-system/gawk/doc/gawk_api-figure3.txt`
- **Purpose:** ASCII fallback of API figure 3.
- **Important symbols/config:** Includes `BEGIN { chdir("/path") (*fnptr)(1); }` and arrow from extension back into process.
- **Dependencies:** Plain text/monospace layout.
- **Integration role / risks / study notes:** Great for terminal docs; risk of alignment drift if spacing modified.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.eps`
- **Purpose:** EPS for contiguous-array illustration.
- **Important symbols/config:** Table-like box with values `8`, `"foo"`, `""`, `30` and indices `0..3`; labels `Value`, `Index`.
- **Dependencies:** fig2dev/xfig PostScript, Times/Courier text.
- **Integration role / risks / study notes:** Legacy vector for print/manual pipelines; procedural format is hard to diff semantically.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.fig`
- **Purpose:** Editable xfig source for array-elements figure.
- **Important symbols/config:** Primitive rectangles/lines and text entries for values and indices.
- **Dependencies:** xfig 3.2.5b file structure.
- **Integration role / risks / study notes:** Authoring source for EPS; keep synchronized with SVG modernization.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.jpg`
- **Purpose:** JPEG raster variant of contiguous-array figure.
- **Important symbols/config:** Binary only; semantically same as table in SVG/TXT.
- **Dependencies:** JPEG export chain.
- **Integration role / risks / study notes:** Compatibility asset; lossy compression may blur quotes and index text.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.pdf`
- **Purpose:** One-page PDF export of array-elements figure.
- **Important symbols/config:** Small `MediaBox` page; embedded mono/sans fonts; table with four contiguous slots.
- **Dependencies:** Cairo/Inkscape export; font embedding.
- **Integration role / risks / study notes:** Portable print/vector output; verify labels remain legible at small scale.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.png`
- **Purpose:** PNG raster export of array-elements figure.
- **Important symbols/config:** Binary stream only; conveys same 4-element contiguous array mapping.
- **Dependencies:** PNG encoder.
- **Integration role / risks / study notes:** Good for web docs; maintain via regeneration from SVG to avoid manual drift.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.svg`
- **Purpose:** Editable vector canonical for contiguous-array concept.
- **Important symbols/config:** Clean rect/column paths; centered text for values/indices; metadata title “A contiguous array”.
- **Dependencies:** Inkscape SVG; `FreeMono` + `Fira Sans`.
- **Integration role / risks / study notes:** Best source for changes; note metadata `dc:source` points to `gawk_array-element.eps` (singular) which may be a naming inconsistency to verify.

### FILE: `sources/base-system/gawk/doc/gawk_array-elements.txt`
- **Purpose:** ASCII fallback of contiguous-array figure.
- **Important symbols/config:** Boxed values and index line (`0 1 2 3`) with `Value`/`Index` labels.
- **Dependencies:** Plain text.
- **Integration role / risks / study notes:** Terminal/manual-friendly; spacing assumes monospace.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.eps`
- **Purpose:** EPS for high-level “Data -> Program -> Results” flow.
- **Important symbols/config:** Left/right rounded boxes and central hexagon with horizontal arrows.
- **Dependencies:** fig2dev/xfig PostScript and Times font labels.
- **Integration role / risks / study notes:** Legacy vector; easy conceptual figure but harder maintenance than SVG.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.fig`
- **Purpose:** Editable xfig source for general program flow.
- **Important symbols/config:** Polygon coordinates for central “Program” shape, arrows, and `Data`/`Results` boxes.
- **Dependencies:** xfig 3.2 format.
- **Integration role / risks / study notes:** Source for EPS regeneration; check consistency with SVG modernization.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.jpg`
- **Purpose:** JPEG raster variant of general flow figure.
- **Important symbols/config:** Binary-only dump; matches `Data -> Program -> Results`.
- **Dependencies:** JPEG export.
- **Integration role / risks / study notes:** Compatibility-only; avoid editing directly.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.pdf`
- **Purpose:** PDF export of general flow figure.
- **Important symbols/config:** One-page vector with embedded sans font and same three-node flow.
- **Dependencies:** Cairo/Inkscape export metadata and embedded font data.
- **Integration role / risks / study notes:** Distribution artifact; may hide semantic diffs in compressed objects.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.png`
- **Purpose:** PNG raster export of general flow.
- **Important symbols/config:** Binary payload; expected to reflect same three-node topology.
- **Dependencies:** PNG export chain.
- **Integration role / risks / study notes:** Web embedding asset; regenerate from SVG after edits.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.svg`
- **Purpose:** Canonical editable SVG for “General Program Flow”.
- **Important symbols/config:** Reusable `box1` with `use` for right box, central hexagon, arrow paths, text spans.
- **Dependencies:** Inkscape SVG namespaces; `Fira Sans` text rendering.
- **Integration role / risks / study notes:** Best file for maintenance and accessibility-friendly extraction.

### FILE: `sources/base-system/gawk/doc/gawk_general-program.txt`
- **Purpose:** ASCII fallback of general flow diagram.
- **Important symbols/config:** `Data -> Program -> Results` rendered with monospace box/diamond style.
- **Dependencies:** Plain text.
- **Integration role / risks / study notes:** Useful in text-only docs; ensure spacing preserved.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.eps`
- **Purpose:** EPS for basic AWK execution loop flow.
- **Important symbols/config:** Nodes: `Initialization`, decision diamond `More Data ?`, `Process`, `Clean Up`; arrows labeled `Yes`/`No` and loop-back path.
- **Dependencies:** fig2dev/xfig PostScript and Times labels.
- **Integration role / risks / study notes:** Legacy printable vector; procedural complexity increases diff difficulty.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.fig`
- **Purpose:** Editable xfig source for process-flow.
- **Important symbols/config:** Explicit geometry of boxes/diamond/arrows and text objects for branch labels.
- **Dependencies:** xfig 3.2 file format.
- **Integration role / risks / study notes:** Primary legacy edit source; must stay in sync with SVG derivative.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.jpg`
- **Purpose:** JPEG raster export of process-flow diagram.
- **Important symbols/config:** Binary-only; conceptually same flowchart with branch loop.
- **Dependencies:** JPEG export.
- **Integration role / risks / study notes:** Use only for compatibility; branch labels can degrade under JPEG compression.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.pdf`
- **Purpose:** PDF export of process-flow figure.
- **Important symbols/config:** One-page vector document with decision loop and all labels; embedded font data.
- **Dependencies:** Cairo/Inkscape PDF generation chain.
- **Integration role / risks / study notes:** Printable/vector asset; opaque compressed streams reduce review visibility.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.png`
- **Purpose:** PNG raster export of process-flow.
- **Important symbols/config:** Binary raster representation of initialization/decision/process/cleanup loop.
- **Dependencies:** PNG export chain.
- **Integration role / risks / study notes:** Good for raster-only consumers; regenerate from SVG to keep parity.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.svg`
- **Purpose:** Canonical editable SVG for “Basic Program Steps”.
- **Important symbols/config:** Reused rounded boxes (`box1`/`use`), decision `diamond`, `u-arrow` loop path, `h-arrow`/`d-arrow`, labels `Yes`/`No`.
- **Dependencies:** Inkscape SVG features and `Fira Sans`.
- **Integration role / risks / study notes:** Preferred maintenance target; check arrowhead orientation after edits.

### FILE: `sources/base-system/gawk/doc/gawk_process-flow.txt`
- **Purpose:** ASCII fallback of process-flow logic.
- **Important symbols/config:** Textual flow with loop-back from `Process` to `More Data ?`; explicit `Yes`/`No`.
- **Dependencies:** Plain text.
- **Integration role / risks / study notes:** Enables text-only manuals; avoid proportional-font rendering.

### FILE: `sources/base-system/gawk/doc/gawk_statist.eps`
- **Purpose:** Standalone gnuplot EPS chart (not a simple shape diagram) likely for statistical example output.
- **Important symbols/config:** Gnuplot prolog/macros, axis ticks (`x: -10..10`, `y: -0.3..0.4`), two plotted series (`sample 1`, `sample 2`), and annotations `p(m1=m2)=...`, `p(v1=v2)=...`.
- **Dependencies:** Generated by `gnuplot 3.7 patchlevel 0.1`, Helvetica font, extensive line/point style macros.
- **Integration role / risks / study notes:** Integrates as evidence/visualization for statistical documentation; highest regeneration risk due to old gnuplot version and floating-point text values. Preserve the script/data path used to regenerate this exact EPS.

