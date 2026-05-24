# Research: sources/desktop/kwin/po/sv/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011185-b95117cbe03b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sv/docs/kcontrol/windowbehaviour/index.docbook`

**Purpose**
- Swedish (`sv`) DocBook user documentation for KDE Plasma/KWin “Window Behavior” settings.
- Describes end-user semantics for focus, titlebar/window mouse actions, moving/snapping behavior, and advanced placement/shading options.

**Important symbols / configuration surface**
- Doc root and metadata:
  - `<article id="windowbehaviour" ...>`, `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - Swedish language entity enablement in DOCTYPE preamble (`<!ENTITY % Swedish "INCLUDE">`).
- Key section IDs map to settings domains:
  - `action-focus`, `action-focus-focuspolicy`, `action-focus-focusstealin`, `action-focus-raisingwindow`
  - `titlebar-actions`, `window-actions`, `action-moving`, `action-advanced`
- Enumerated UX policy values documented for:
  - Focus policy (6 modes, including click-to-focus and mouse-focus variants)
  - Focus-stealing prevention levels (`Ingen`, `Låg`, `Normal`, `Hög`, `Extrem`)
  - Click/wheel behaviors on inactive windows and titlebar/frame
  - Placement policy (`Minimal överlappning`, `Kaskad`, `Slumpmässig`, `Centrerad`, `I övre vänstra hörnet`)
  - Snap zone controls (screen edge, window edge, center, overlap-only snapping)

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE doc entity set usage (`&kwin;`, `&plasma;`, author entities, key symbols like `&Alt;`).
- Functional dependency is explicit: settings only apply when KWin is the active window manager.

**Integration role**
- Part of localization tree `po/sv/docs/...`: this is translated help content tied to KWin/KCM UI strings and behavior.
- Serves as behavior contract/documented expectations for users configuring the Window Behavior module in System Settings.

**Risks / quality flags**
- Contains multiple `FIXME` comments indicating incomplete or outdated coverage (missing action variants for raise/lower, shade, opacity, desktop switching, etc.).
- Potential drift risk: text references Plasma 5.20 era behavior; runtime UI/options may evolve beyond this documentation.
- Translation-specific risk: terminology consistency across Swedish UI/docs may affect discoverability and supportability.

**Study notes**
- Useful as a matrix source for mapping UI options to expected behavior during QA of KWin settings.
- Section IDs are good anchors for traceability between docs and corresponding KCM pages.
- When auditing behavior regressions, prioritize options explicitly called out as limited/incompatible (e.g., strict mouse-focus implications for focus-stealing prevention and Alt+Tab flow).

