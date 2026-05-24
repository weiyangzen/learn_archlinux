# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/keyboard/index.docbook

Source group: `group-012271-b2153fdd5097`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/keyboard/index.docbook`

### Purpose
Slovenian DocBook translation of KDE Plasma keyboard settings documentation (`id="keyboard"`), describing user-facing behavior of the Keyboard KCM in System Settings for Plasma 5.21 (dated 2020-12-05).

### Important symbols/configuration
- Doc metadata:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook variant).
  - Language entity toggle: `% Slovenian "INCLUDE"` and `lang="&language;"`.
  - `releaseinfo`: `Plasma 5.21`.
- Main structural sections:
  - `<sect1 id="hardware">` (hardware/repeat/NumLock/hold-key behavior).
  - `<sect1 id="layouts">` (layouts, indicator, switching policy/shortcuts, spare layouts).
  - `<sect1 id="advanced">` (XKB advanced options UI guidance).
- UI labels documented (translated) include:
  - Keyboard model, NumLock on Plasma startup, key repeat delay/speed, test area.
  - Layout indicator, switching policy (`Globalno`, `Namizje`, `Aplikacija`, `Okno`), switching shortcuts.
  - Layout configuration and “spare layouts” concept (up to 8 via Plasma-managed extras over X.org’s 4-layout switching limit).

### Dependencies
- KDE documentation toolchain for DocBook (`kdedbx45.dtd`, entity resolution like `&plasma;`, `&X11;`, `&GUI;`).
- Runtime behavior references external platform components:
  - X server / X.org keyboard handling.
  - XKB (`XKeyboardConfig`) and freedesktop documentation link.

### Integration role
- Acts as localized end-user help content for Plasma keyboard settings module.
- Bridges UI controls to behavior constraints from X11/XKB, helping users understand which options are Plasma-managed vs X.org-managed.

### Risks
- Version drift risk: text targets Plasma 5.21; UI labels/behavior may differ in newer Plasma releases.
- Platform scope risk: heavily X11/X.org/XKB-oriented wording may be incomplete or misleading for non-X11 sessions.
- Terminology consistency risk in translation (e.g., “rezervne/proste postavitve”) can affect user comprehension if UI strings differ.

### Study notes
- Useful anchor IDs for cross-reference/testing docs rendering: `hardware`, `layouts`, `advanced`.
- Key conceptual split to retain in future updates:
  - Hardware/repeat behavior may depend on device/X server support.
  - Layout switching has mixed ownership: some shortcuts/policies by X.org, alternative path by Plasma.
- External canonical concept source explicitly cited: freedesktop XKeyboardConfig relations section.

