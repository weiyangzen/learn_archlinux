# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/keyboard/index.docbook

Source group: `group-012002-1e42373e98a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/keyboard/index.docbook`

- **Purpose**: German DocBook user documentation for the Plasma Keyboard settings module (`Systemeinstellungen -> Tastatur`), describing UI behavior and user-facing options.
- **Important symbols/configuration**: Uses KDE DocBook 4.5 variant DTD (`dtd/kdedbx45.dtd`), language entity toggles (`%German "INCLUDE"`), article id `keyboard`, release metadata (`Plasma 5.21`, date `2020-12-05`), translator credit, and keyword metadata (`KDE`, `Plasma`, `Systemeinstellungen`, `Tastatur`).
- **Functional content structure**: Three major sections map to UI tabs: `hardware`, `layouts`, `advanced`. Describes keyboard model selection, numlock startup state, key-hold behavior (accent popup/none/repeat), repeat delay/rate test area, layout indicator and switching policies, X.org vs Plasma shortcut handling, multi-layout management (including “additional layouts”), and XKB advanced options.
- **Dependencies**: Documentation depends on KDE DocBook toolchain/entity resolution, Plasma settings module terminology, and external technical assumptions around X11/X.org/XKB; includes external reference to freedesktop XKeyboardConfig.
- **Integration role**: This file is part of localized (`po/de`) end-user help content, aligning German UI help text with keyboard configuration features in Plasma Desktop and KCM Keyboard.
- **Risks / drift points**: Content is explicitly tied to Plasma 5.21 and heavily X11/X.org-centric; behavior or wording may drift for newer Plasma versions or Wayland-first setups. Mentions technical limits (e.g., X.Org layout switching constraints) that may change over time.
- **Study notes**: Good source for reconstructing intended UX semantics and feature boundaries of the keyboard KCM circa Plasma 5.21, especially distinctions between X.org-handled vs Plasma-handled shortcuts and per-scope layout switching (`Global`, `Fenster`, `Anwendung`, `Arbeitsfläche`).

