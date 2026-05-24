# Research: sources/desktop/kwin/doc/moveresizerestriction/moveresizerestriction.tex

Source group: `group-010928-bee909fdce46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/doc/moveresizerestriction/moveresizerestriction.pdf`

- **Purpose:** Rendered slide deck explaining the KWin `moveResize` restriction algorithm visually (struts, available region, anchor candidates, closest-point selection).
- **Important symbols/configuration:** PDF metadata shows title `moveResize restriction algorithm`, producer `pdfTeX-1.40.26`, creator `LaTeX with Beamer class`, creation/modification timestamp `2025-02-01 10:14:16 -08:00`.
- **Dependencies:** Built artifact of LaTeX/Beamer/TikZ pipeline (not hand-editable source).
- **Integration role:** Documentation output for humans (review/discussion/reference); not executable logic.
- **Risks:** Easy for artifact drift if `.tex` changes but PDF is not regenerated; binary diffs are noisy in reviews; difficult to inspect semantic changes from PDF alone.
- **Study notes:** Treat as presentation output only; use the `.tex` as canonical editable source and regenerate PDF to verify doc updates.

## `sources/desktop/kwin/doc/moveresizerestriction/moveresizerestriction.tex`

- **Purpose:** Source presentation that documents the `moveResize` restriction algorithm step-by-step using overlays (`\only<...>`) and TikZ diagrams.
- **Important symbols/configuration:** Defines `\questionMark` marker; uses Beamer `8pt`; uses TikZ `patterns`; key conceptual variables in narrative are `requiredPixels`, `titlebarHeight`, `availableRegion`, `availableRect`, `windowLeft/Right/Bottom`, and anchor/closest-point.
- **Dependencies:** `beamer`, `tikz`, `\usetikzlibrary{patterns}`; compiles with TeX Live/pdfTeX environment.
- **Integration role:** Primary explainer for KWin window move/resize constraints; likely used for developer onboarding/design communication rather than runtime behavior.
- **Algorithm content captured:**  
  - Builds forbidden zone from struts plus titlebar visibility constraints.  
  - Derives `availableRegion` then `availableRect` decomposition (via QRegion rectangle splitting).  
  - Shows transform rules from visible-titlebar top-left candidates to window anchor candidates for `Move`, `Resize Left`, and `Resize Top Right`.  
  - Chooses closest candidate to proposed anchor, with axis restriction in resize-left case (horizontal only).
- **Risks:** Hardcoded geometry in figure coordinates can obscure generality; slides demonstrate selected resize modes only; terminology must stay consistent with implementation to avoid doc-code mismatch.
- **Study notes:** Best reading order is overlay progression 1→10; if mapping to code, extract per-mode “clip” and “convert-to-anchor” rules as separate transformation stages, then compare against KWin move/resize handlers.

