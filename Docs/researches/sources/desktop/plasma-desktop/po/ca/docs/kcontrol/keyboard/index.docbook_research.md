# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/keyboard/index.docbook

Source group: `group-011969-7839271343d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/keyboard/index.docbook`

### Purpose
Catalan DocBook user documentation for the KDE Plasma Keyboard System Settings module (`kcontrol/keyboard`). It explains end-user behavior and options across three tabs: Hardware, Layouts, Advanced.

### Important Symbols / Configuration Surface
- Document metadata:
  - `<article id="keyboard" lang="&language;">`
  - Date/version: `5 de desembre de 2020`, `Plasma 5.21`
- Structural sections:
  - `<sect1 id="hardware">`
  - `<sect1 id="layouts">`
  - `<sect1 id="advanced">`
- Key UI option labels documented (Catalan):
  - Hardware: keyboard model, NumLock at startup, key-hold behavior (`accent popup`, `do nothing`, `repeat key`), repeat delay/speed, test area.
  - Layouts: layout indicator, switching policy (`Application/Window/Global/Desktop`), switching shortcuts, layout list management, spare layouts.
  - Advanced: enable keyboard options (XKB-oriented advanced toggles).
- External reference:
  - Freedesktop XKeyboardConfig link (`https://www.freedesktop.org/wiki/Software/XKeyboardConfig`).

### Dependencies
- KDE DocBook toolchain and KDE DTD variant:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE entity sets/macros used in text (e.g., `&plasma;`, `&X11;`, translator/author entities).
- Runtime feature semantics described depend on `X.org`/`XKB` capabilities.

### Integration Role
- Part of localized (`po/ca`) desktop documentation for Plasma.
- Maps UI controls in Keyboard KCM to user-facing help text; acts as guidance layer rather than executable config.
- Helps align expectations for behavior split between X.org-managed and Plasma-managed switching mechanisms.

### Risks / Maintenance Concerns
- Version drift risk: text states Plasma 5.21 behavior; current UI/behavior may have changed.
- Platform backend assumptions: heavy X11/X.org framing may be incomplete for Wayland-first environments.
- Potential confusion points:
  - Mixed shortcut handling ownership (X.org vs Plasma) and limitations.
  - “Up to 8 layouts” explanation relies on technical implementation details that may evolve.
- Localization quality risk:
  - Some phrasing/typo artifacts (`d'arbre`, etc.) could reduce clarity for users.

### Study Notes
- When reviewing related code/docs, verify:
  1. Whether current Keyboard KCM still exposes identical tabs/options.
  2. Whether backend notes (X.org limits, spare layout behavior) remain accurate under present session types.
  3. If entity references and DTD macros resolve cleanly in doc build pipelines.
- Cross-check with corresponding source-language doc to detect translation drift.

