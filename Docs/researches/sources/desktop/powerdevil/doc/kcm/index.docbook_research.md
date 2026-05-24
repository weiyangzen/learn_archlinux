# Research: sources/desktop/powerdevil/doc/kcm/index.docbook

Source group: `group-013225-3a86575568d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/doc/kcm/energy.png`
- **Purpose**: Screenshot asset for the Power Management KCM docs; visually illustrates the main settings page.
- **Important metadata/symbols observed**:
  - PNG with alpha (`IHDR ... 08 06`).
  - Embedded ICC color profile (`iCCP` chunk).
  - `tEXt` comment: “Created with GIMP”.
  - Referenced caption context indicates this is the “Power Management Settings” screenshot.
- **Dependencies**:
  - Consumed by DocBook via `<imagedata fileref="energy.png" format="PNG"/>` in `index.docbook`.
  - Requires KDE DocBook build/help rendering pipeline to package/display correctly.
- **Integration role**:
  - Documentation-only binary resource; not runtime logic.
  - Part of the rendered help page for System Settings → Power Management.
- **Risks**:
  - UI screenshot can become stale as Plasma UI evolves.
  - Binary diffs are opaque; review/versioning is harder than text docs.
  - Large image assets can inflate doc package/repo size.
- **Study notes**:
  - If updating docs text for UI changes, this image likely needs synchronized refresh.
  - Verify sibling screenshot consistency (`advanced.png`) for style/version alignment.

---

### `sources/desktop/powerdevil/doc/kcm/index.docbook`
- **Purpose**: Main end-user manual page for Plasma PowerDevil KCM (Power Management module).
- **Important symbols/configuration**:
  - DocBook header uses KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
  - Language/entity wiring: `lang="&language;"`, entity toggles `addindex`, `English`.
  - Versioning metadata: `<date>2024-02-09</date>`, `<releaseinfo>&plasma; 6.0</releaseinfo>`.
  - Major sections:
    - `kcm_powerdevilconfig` (main settings behavior by AC/Battery/Low Battery).
    - `suspend-session-section`, `display-and-brightness-section`, `other-settings`, `advanced-power-settings`.
    - `powerdevilrunner` + `runnerwords` for KRunner commands.
  - Screenshot bindings: `energy.png`, `advanced.png`.
- **Dependencies**:
  - KDE DocBook entities/macros (`&plasma;`, `&krunner;`, `&eg;`, author entities).
  - Image files in same doc directory.
  - Help-center/doc build tooling that resolves KDE entities and DTD.
- **Integration role**:
  - Canonical user-facing explanation of PowerDevil options and semantics.
  - Bridges UI behavior, power-state policy, and KRunner command usage.
- **Risks**:
  - **Doc drift**: text may diverge from actual KCM options, especially hardware-gated options.
  - Contains old maintenance comment (`FIXME in 5.7`) that may indicate stale linkage assumptions.
  - Some phrasing appears copy/paste-prone (e.g., brightness sentence under power profile paragraph), worth verification.
- **Study notes**:
  - Cross-check runner keywords against current `PowerDevilRunner` implementation before relying on this as source of truth.
  - Validate all described options against current Plasma 6 UI and backend capabilities.
  - Keep screenshots and release/date metadata aligned with real module state.

