# Research: sources/desktop/kscreen/po/en_GB/plasma_applet_org.kde.kscreen.po

Source group: `group-010833-fe0b72ace2f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kscreen/po/en_GB/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/en_GB/kcm_kscreen.po)
- **Purpose:** British English localization catalog for the KScreen display settings KCM (System Settings module), covering C++ backend messages and QML UI text.
- **Important symbols/configuration:**
  - PO header metadata (`Language: en_GB`, `Plural-Forms: nplurals=2; plural=n != 1;`, `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2024-11-16`).
  - Source-linked entries from `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` files.
  - `msgctxt` is heavily used to disambiguate UI meaning.
  - `#, fuzzy` marks uncertain/outdated translations; `#~` marks obsolete historical strings.
  - Several `msgstr ""` entries indicate untranslated strings.
- **Dependencies:** GNU gettext PO toolchain + KDE i18n/`kde-format` handling; tightly coupled to KScreen KCM source string IDs and contexts.
- **Integration role:** Provides locale-specific strings for display configuration UX (arrangement, scaling, refresh, HDR/EDR, color profile, brightness, adaptive features). If missing, UI falls back to source text.
- **Risks:**
  - Translation drift: POT is newer than PO revision; many new strings are untranslated/fuzzy.
  - Terminology/style inconsistency (`Color` vs `Colour`, punctuation/quotes modernization, sentence-final periods) may create mixed UI tone.
  - Sensitive settings text (HDR calibration, color resolution tradeoffs, DDC/CI brightness) must stay precise; fuzzy entries increase misunderstanding risk.
- **Study notes:** This file is a strong signal of ongoing KScreen feature expansion (HDR pipeline, color accuracy/performance tradeoffs, dock-related color-depth constraints). Prioritize reviewing fuzzy/empty strings around those newer capabilities.

### [sources/desktop/kscreen/po/en_GB/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/en_GB/kscreen_common.po)
- **Purpose:** Shared British English translations for common KScreen components, especially OSD display-switch actions and utility labels.
- **Important symbols/configuration:**
  - Header shows `POT-Creation-Date: 2025-11-17` vs `PO-Revision-Date: 2023-02-26` (stale).
  - Active source refs: `osdaction.cpp` and `utils.cpp`.
  - Contains fuzzy and empty translations for key actions (external-only, built-in-only, mirror, extend-left/right).
  - Obsolete legacy strings retained under `#~`.
- **Dependencies:** Gettext/KDE localization pipeline; consumed by KScreen OSD/action code paths.
- **Integration role:** Drives user-facing text when toggling display modes via shortcut/hardware display key and related OSD flows.
- **Risks:**
  - Critical interaction strings are untranslated/fuzzy, so en_GB may partially fall back to source wording.
  - OSD wording must be short and unambiguous; drift can hurt usability in quick-switch scenarios.
- **Study notes:** Small file but high UX impact because it covers immediate action labels; good candidate for fast translation quality pass.

### [sources/desktop/kscreen/po/en_GB/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/en_GB/plasma_applet_org.kde.kscreen.po)
- **Purpose:** British English localization for the Plasma KScreen applet (tray/panel UI), focused on presentation mode and quick display-layout actions.
- **Important symbols/configuration:**
  - Header: `POT-Creation-Date: 2026-05-04`, `PO-Revision-Date: 2022-01-01` (old revision date).
  - Entries map to `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement messages with context-aware variants.
- **Dependencies:** Gettext + KDE/Plasma i18n in QML applet runtime.
- **Integration role:** Supplies applet strings for presentation-mode toggles, explanatory warnings, and display settings entrypoints.
- **Risks:**
  - Revision is old relative to POT date; even if visible entries are translated, newer upstream strings may be missing in later updates.
  - Presentation-mode explanatory text affects power-management expectations; wording accuracy matters.
- **Study notes:** Domain appears narrower and cleaner than KCM catalog; check for newly added applet features not yet reflected in this PO revision.

