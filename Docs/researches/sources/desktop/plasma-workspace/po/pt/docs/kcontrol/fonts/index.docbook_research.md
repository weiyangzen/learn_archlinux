# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/fonts/index.docbook

Source group: `group-012948-e8f5dfb31722`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/fonts/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook end-user documentation for KDE/Plasma Fonts control module (`kcm_fonts`).
- Explains how users configure font families/styles/sizes globally and per UI area, plus anti-aliasing and DPI behavior.

**Important symbols / configuration**
- Doc metadata: `<article id="fonts">`, date `2015-04-08`, release `Plasma 5.3`.
- Localization wiring: `<!ENTITY % Portuguese "INCLUDE">` and translated UI strings in Portuguese.
- Main sections and anchors:
- `sect1 id="kcm_fonts"`: font category selection and “Adjust All Fonts”.
- `sect2 id="fonts-aa"`: anti-aliasing options (`System Settings` / `Disabled` / `Enabled`, plus range exclusion and rendering method).
- `sect2 id="fonts-dpi"`: forced font DPI (`Forçar o DPI dos tipos de letra`), with terminal hint `xdpyinfo | grep resolution`.
- Screenshot assets referenced: `main.png`, `adjust-all.png`, `anti-aliasing.png`.

**Dependencies**
- KDE DocBook DTD variant: `dtd/kdedbx45.dtd`.
- KDE/DocBook entities (`&kde;`, author entities, `&Qt;`, etc.) resolved by the KDE docs build system.
- Runtime concepts documented depend on X11/X server font pipeline and Qt font rendering support (as described in the note).

**Integration role**
- Serves as localized help content for Plasma Workspace/KControl fonts module.
- Binds UI labels and behavior descriptions to translated documentation, including screenshot-backed guidance.

**Risks / maintenance concerns**
- Version staleness risk: content targets Plasma 5.3 (2015) and may diverge from modern Plasma UI/options.
- Technical staleness: X11-centric guidance (`xdpyinfo`, X font server assumptions) may be less applicable on Wayland-first setups.
- Asset drift risk: screenshot filenames must stay synchronized with docs packaging.
- Known documentation gap is explicitly marked by `FIXME` for beginner hinting/AA explanation.

**Study notes**
- Useful file to map legacy KDE font UX terminology in Portuguese to internal config concepts.
- Anchors (`kcm_fonts`, `fonts-aa`, `fonts-dpi`) are key for cross-referencing from other docs/help indexers.
- Good candidate for audit against current Plasma behavior and Wayland-era rendering/DPI guidance.

