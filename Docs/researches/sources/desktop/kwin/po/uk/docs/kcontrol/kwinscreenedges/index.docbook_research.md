# Research: sources/desktop/kwin/po/uk/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011212-b66e6cf053b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/uk/docs/kcontrol/kwinscreenedges/index.docbook`

- **Purpose**
  - Ukrainian DocBook page for KWin/KCM “Screen Edges” settings.
  - Explains how users assign actions/effects to screen edges/corners, and how timing/fullscreen behavior affects triggering.

- **Important symbols/configuration**
  - Root: `<article id="kwinscreenedges" lang="&language;">`
  - Metadata: date `30 січня 2023 року`, release `Плазма 5.27`, translator credit.
  - Core user-facing options documented:
    - Edge/corner action assignment via context menu (blue = assigned, gray = none).
    - `Максимізувати...`, `Мозаїка...`, `Вмикання чвертинної мозаїчності...` (window snapping/tiling behaviors).
    - `Лишатися активним, якщо вікна розгорнуто на увесь екран` (whether edges stay active in fullscreen).
    - `Перемикати стільниці на краю` (desktop switching on edge).
    - `Затримка дії` and `Затримка реактивації` (activation/retrigger timing).

- **Dependencies and cross-references**
  - DocBook KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`.
  - Uses entities (`&Mike.McBride;`, `&language;`) from shared doc entity sets.
  - Links to related modules:
    - `help:/kcontrol/kwineffects/index.html` (Desktop Effects / Workspace).
    - Tip references “Window Behavior” → “Movement” tab for window snapping zones.

- **Integration role in repo**
  - Part of `po/uk` localized documentation tree for KWin.
  - Provides end-user guidance aligned with KCM UI labels; serves as translation-layer content, not runtime logic.

- **Risks / maintenance concerns**
  - **Version drift**: mentions Plasma 5.27; labels/options may change in Plasma 6+.
  - **Localization consistency**: UI strings must match actual translated KCM labels, or docs become misleading.
  - **Cross-module coupling**: relies on options existing in other KCM pages (“Desktop Effects”, “Window Behavior”).

- **Study notes**
  - This page documents both **edge-triggered effects** and **window-tiling edge behavior**, so it bridges multiple interaction models.
  - Timing controls (`Затримка дії`, `Затримка реактивації`) are key to understanding accidental-trigger mitigation.
  - Fullscreen suppression toggle is an important UX safeguard for games/video apps.

