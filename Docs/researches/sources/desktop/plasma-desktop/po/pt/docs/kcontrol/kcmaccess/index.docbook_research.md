# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/kcmaccess/index.docbook

Source group: `group-012195-3380dd8d33fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/kcmaccess/index.docbook`

**Purpose**
Portuguese (`pt`) DocBook documentation page for KDE Plasma’s Accessibility KCM (`kcmaccess`). It explains end-user behavior and settings for keyboard accessibility and bell/notification features in System Settings.

**Important symbols / configuration**
- Document identity and metadata:
  - `<article id="kcmaccess" lang="&language;">`
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`
  - Release/date: `Plasma 5.3`, `2015-04-09`
- Section anchors used for internal navigation:
  - `accessibility`, `accessibility-intro`
  - `access-bell`
  - `access-modifier-keys`
  - `access-keyboard-filters`
  - `access-activation-gestures`
- UI terms mapped to feature areas:
  - Audible/visible bell, custom bell sound path, screen invert/flash, flash duration
  - Sticky Keys (`Teclas Fixas`), locking behavior
  - Slow Keys (`teclas lentas`) and Bounce/Repeat filtering (`teclas sonoras`)
  - Activation gestures (e.g., `Shift` 5x, hold `Shift` 8s), confirmation and notifications

**Dependencies**
- KDE DocBook entity/DTD infrastructure (`kdedbx45.dtd`, shared entities like `&kde;`, `&Shift;`, `&Ctrl;`, `&Alt;`, author entities).
- Translation/localization pipeline for Plasma docs under `po/pt`.
- Tied conceptually to the `kcmaccess` control module UI strings and behavior.

**Integration role**
- Serves as localized help content for KDE System Settings Accessibility module.
- Provides user-facing explanation of keyboard accessibility semantics and notification flows, likely surfaced in KDE Help/handbook contexts.
- Acts as a translation unit aligned with upstream English docs and KCM feature set.

**Risks / issues observed**
- Staleness risk: metadata targets Plasma 5.3; behavior/options may have changed in newer Plasma.
- Incomplete coverage is explicitly visible via commented TODO-style blocks (missing explanations for several options like bell on modifier state changes, locking keys notifications, acceptance/debounce details).
- Terminology consistency risk (`Piscar ecrã` vs `Piscar cor`, historical Portuguese spellings like “Activação”) may diverge from current UI strings.
- If UI labels changed upstream, link between docs and actual settings can drift.

**Study notes**
- This file is documentation, not executable logic; “symbols” are structural IDs, entities, and translated labels.
- For research continuity, cross-check against:
  - Current `kcmaccess` UI options in source/UI files.
  - English master DocBook for missing sections reflected in commented blocks.
  - Other locale files to identify translation gaps and updated phrasing.

