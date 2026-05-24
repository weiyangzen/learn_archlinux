# Research: sources/desktop/kwin/po/sl/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011164-54f5b2d1d1d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/windowspecific/index.docbook`

- **Purpose**
  - Slovenian DocBook manual page for KDE Plasma’s KWin “Window Rules” module (`Pravila oken`).
  - Explains how users define per-window matching criteria and forced attributes (size, position, stacking, focus, appearance, etc.), including step-by-step examples and workaround recipes for misbehaving apps.

- **Important symbols/configuration**
  - DocBook root: `<book id="windowspecific" lang="&language;">` with KDE DocBook DTD `kdedbx45.dtd`.
  - Locale/entity controls: `<!ENTITY % Slovenian "INCLUDE">`, many KDE entities (`&kwin;`, `&systemsettings;`, `&FDLNotice;`, `&documentation.index;`).
  - Key rule semantics documented:
    - Rule evaluation is ordered; first matching rule wins for conflicting attributes.
    - Window matching operators: irrelevant/exact/substring/regex.
    - Attribute parameter modes: do-not-affect, apply initially, remember, force, apply-now, force-temporarily.
  - Structured chapter IDs (`window-specific`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`) are likely link anchors used in generated help.

- **Dependencies**
  - KDE documentation toolchain for DocBook + entity expansion.
  - Referenced local image assets (`*.png`) for screenshots used throughout.
  - External links: KDE UserBase, Qt regex docs, KDE bugzilla.

- **Integration role**
  - Part of localized KWin documentation tree (`po/sl/docs/...`), likely surfaced in KDE Help/System Settings for Slovenian users.
  - Serves as user-facing behavior contract for UI labels/actions in the Window Rules editor.

- **Risks / quality concerns**
  - **Staleness/version drift:** metadata says Plasma 5.8 (2016), but content references `kcmshell6`, suggesting mixed-era edits.
  - **Potential link rot / malformed URLs:** e.g., bugzilla link includes a space before `id=252314`; Qt 5 `qregexp` reference may be outdated.
  - **Localization inconsistencies/typos:** visible typos (“Nomalno”, “Normalo okno”, wording glitches) can reduce clarity.
  - **High screenshot coupling:** many instructions depend on specific screenshots/labels that may no longer match current UI.

- **Study notes**
  - Most important conceptual model: **match criteria + per-attribute enforcement mode + rule ordering**.
  - Practical usage pattern emphasized: detect window properties first, then narrow match fields only as needed.
  - Examples show two advanced patterns worth reusing:
    - Child-window specialization via stricter rule placed earlier.
    - App-specific workarounds using forced geometry/focus constraints.

