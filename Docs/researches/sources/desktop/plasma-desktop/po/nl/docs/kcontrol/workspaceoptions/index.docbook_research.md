# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/workspaceoptions/index.docbook

Source group: `group-012178-ce74d5fc6939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/workspaceoptions/index.docbook`

- **Purpose:** Dutch DocBook help page for KDE Plasma’s **Workspace Behavior** settings module (`kcontrol/workspaceoptions`). It documents user-visible behavior toggles in System Settings.
- **Important symbols/configuration:**
  - Doc metadata: `<article id="workspaceoptions">`, date `2023-01-30`, release `Plasma 5.27`.
  - Localization wiring via entities and language include (`<!ENTITY % Dutch "INCLUDE">`).
  - UI-facing option labels are encoded as `<guilabel>`, `<guimenu>`, `<guimenuitem>` entries in a `<variablelist>`.
  - Covered options include tooltips, OSD popups, animation speed, single vs double click behavior, scrollbar click mode, middle-click paste, and tablet mode states (auto/always/never).
- **Dependencies:**
  - KDE DocBook DTD: `dtd/kdedbx45.dtd`.
  - Shared KDE entity set (e.g., `&plasma;`, author entities like `&Burkhard.Lueck;`), resolved from the broader KDE documentation build environment.
- **Integration role:** Acts as localized end-user documentation consumed by KDE help tooling/manual generation for the Plasma desktop settings UI.
- **Risks / quality concerns:**
  - **Version drift:** Content is tied to Plasma `5.27`; behavior/UI labels may differ in newer releases.
  - **Translation consistency:** A visible text artifact (`"kunt u can"`) suggests possible untranslated or accidental insertion.
  - **UI-string mismatch risk:** If actual control labels change, this doc can become misleading despite valid XML structure.
- **Study notes:**
  - Compare against the canonical English `workspaceoptions` DocBook source to spot translation divergence.
  - Validate that each documented option still exists in current Plasma settings and that wording matches live UI labels.
  - Useful file for mapping UX behavior defaults and legacy interaction conventions (single-click navigation, scrollbar semantics, X11-style middle-click paste).

