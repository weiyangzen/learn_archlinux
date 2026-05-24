# Research: sources/desktop/kwin/po/ca/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-010972-a1bb19a59ede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ca/docs/kcontrol/windowbehaviour/index.docbook`

### Purpose
Catalan DocBook user documentation for KDE Plasma/KWin “Window Behavior” settings. It explains how each tab and option in the System Settings module affects focus, titlebar/window mouse actions, movement snapping, and advanced placement/desktop behavior.

### Important symbols/configuration
- Document metadata:
  - `<article id="windowbehaviour" ...>`
  - `<date>31 d'agost de 2022</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`
  - DocBook DTD: `kdedbx45.dtd`
- Key section IDs used as anchors:
  - `focus`, `focus-focuspolicy`, `focus-focusstealing`, `focus-multiscreen`
  - `titlebar-actions`, `actions-titlebar`, `actions-titlebar-frame`, `actions-maximize-button`
  - `window-actions`, `actions-inactive-inner-window`, `actions-inner-window-titlebar-frame`
  - `movement`
  - `advanced`, `advanced-unshading`, `advanced-placement`, `advanced-remember-positions`, `advanced-special-windows`, `advanced-virtual-desktop-behavior`
- High-impact option matrices documented:
  - 6 focus policies
  - Focus stealing prevention levels (`Cap`, `Baix`, `Mitjà`, `Alt`, `Extrem`)
  - Mouse bindings for titlebar/frame/window interior and wheel actions
  - Window placement policies and virtual desktop behavior policies
- Explicit platform caveat: remembered window positions are noted as **X11-only**, not Wayland.

### Dependencies
- KDE documentation entity system (`&kwin;`, `&plasma;`, `&Alt;`, `&Tab;`, translator/author entities).
- KDE System Settings module taxonomy and related modules referenced by name:
  - Notifications
  - Screen Edges
  - Window Rules
- Assumes runtime behavior of KWin; note says settings are ineffective with non-KWin window managers.

### Integration role
Acts as localized end-user help content for the KWin configuration UI. The many `id`/`linkend` anchors suggest it is consumed by KDE help tooling for in-app/manual navigation and cross-references between subsections.

### Risks
- Version drift risk: content targets Plasma 5.26 (2022); UI labels/behavior may differ in newer Plasma/KWin releases.
- Wayland parity risk: text calls out X11-only behavior; if platform support changed, docs can mislead.
- Localization quality risk: minor wording/grammar inconsistencies and at least one empty `<guilabel>` near mouse-wheel text can degrade clarity.
- Behavioral nuance risk: focus policies and stealing-prevention interactions are complex; stale wording can create user confusion.

### Study notes
- Treat this file as a behavior reference map: each `sect3` corresponds to a concrete settings subgroup.
- For audits/updates, verify:
  - UI label parity with current KCM pages
  - X11/Wayland notes for placement memory
  - Cross-link integrity (`advanced-unshading`, `focus-multiscreen`, `advanced-remember-positions`)
- Good candidate for structured extraction into option tables (policy name → effect → caveats).

