# Research: sources/desktop/kwin/po/de/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-010986-a96acadfaef4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/de/docs/kcontrol/kwintabbox/index.docbook`

### Purpose
German DocBook user documentation for KWin’s application switcher (`Alt+Tab`) settings page in KDE System Settings. It explains behavior and configuration for window switching, including visual style, shortcuts, sorting, and filtering.

### Important symbols / configuration surfaced
- Doc metadata:
  - `article id="kwintabbox"`, German localization via `<!ENTITY % German "INCLUDE">`
  - Date/release: `2020-12-31`, `&plasma; 5.21`
- Main structure:
  - `sect1 id="windows-navigating"` (window switching overview)
  - `sect2` blocks: `visualization`, `shortcuts`, `content`, `filter-windows-by`
- Key user-facing options documented:
  - Two profile tabs: `Allgemein` and `Alternativ` (separate settings + shortcut sets)
  - Visualization plugins/themes (default `Breeze`, also 3D variants, downloadable switchers)
  - Shortcut scopes: all windows vs current application; forward/backward bindings
  - Content controls: sort order (`Stapel-Reihenfolge` vs `Kürzlich verwendete`), show-desktop entry, one-window-per-app
  - Filters: virtual desktops, activities, screens, minimized/visible state

### Dependencies
- DocBook KDE DTD: `dtd/kdedbx45.dtd`
- KDE doc entity system (`&plasma;`, `&systemsettings;`, `&Alt;`, `&Tab;`, etc.)
- Cross-manual link dependency: `help:/kcontrol/kwinscreenedges/index.html`
- Runtime feature assumptions referenced in docs: compositing availability, virtual desktops, activities, multi-screen support

### Integration role
- Localization artifact in `po/de` documentation tree, contributing German help content for KWin configuration module.
- Aligns UI labels and behavior descriptions with the KWin tabbox settings interface and KDE help system.

### Risks
- Potential doc/UI drift: labels and option semantics may change after Plasma 5.21.
- Translation quality/consistency issues visible (repetition/typos), which can reduce clarity.
- Feature-availability caveat (compositing off) may become outdated if rendering/fallback behavior changes.

### Study notes
- Treat this as user-facing behavior spec, not implementation logic.
- For code correlation, map each documented option to KWin tabbox config keys and System Settings UI controls.
- Verify whether `Allgemein/Alternativ` dual-profile and eight-shortcut model still matches current KWin versions.

