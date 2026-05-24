# Research: sources/desktop/kscreen/po/ro/plasma_applet_org.kde.kscreen.po

Source group: `group-010863-36848d973f10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ro/hdrcalibrator.po`
- **Purpose:** Romanian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration:** PO header metadata; Romanian plural rule (`nplurals=3`); contextual keys (`@title:window`, `@action:button`, accessibility descriptions); runtime placeholders like `%1cd/m²`.
- **Dependencies:** KDE i18n pipeline (`kde-format`/KI18n), QML/C++ source message IDs, Lokalize-generated PO workflow.
- **Integration role:** Supplies translated strings for HDR wizard steps, brightness guidance, Windows calibration compatibility option, and completion/cancel actions.
- **Risks:**  
  - Placeholder and unit formatting must remain exact (`%1`, `cd/m²`).  
  - Old/obsolete (`#~`) entries indicate recent text evolution; potential drift if source logic changed again.  
  - Slight wording quality risk in long guidance text (naturalness/consistency).
- **Study notes:** Compare with current `Main.qml` to confirm all HDR tooltip/help variants are still mapped and no untranslated additions exist.

## `sources/desktop/kscreen/po/ro/kcm_kscreen.po`
- **Purpose:** Main Romanian localization file for the Display Configuration KCM UI (core display settings, scaling, HDR/EDR, color, brightness, arrangement).
- **Important symbols/configuration:**  
  - High-density msgctxt usage for UI semantics/tooltips/accessibility.  
  - Plurals (`msgid_plural`) for revert countdown and app-count messages.  
  - Many `%1` substitutions (`Hz`, `%`, bits per color, errors).  
  - Includes obsolete/fuzzy historical entries (`#~`, `#, fuzzy`).
- **Dependencies:** KScreen backend state (`kcm.cpp`, `output_model.cpp`) plus many QML views (`ui/*.qml`), KDE KUIT markup (`<nl/>`), KI18n formatting behavior.
- **Integration role:** End-user-facing text for nearly all monitor configuration behaviors, including validation errors and advanced color/HDR controls.
- **Risks:**  
  - Stale or fuzzy legacy entries may mask incomplete refreshes during upstream string churn.  
  - Formatting breakage risk with KUIT tags, no-break spaces, and `%1` placeholders.  
  - Terminology consistency risk across overlapping concepts (HDR/EDR/color accuracy/scaling).  
- **Study notes:** Prioritize QA on dynamic strings (countdowns, tooltips with markup, hardware capability conditionals) and verify plural grammar in live UI states.

## `sources/desktop/kscreen/po/ro/kscreen_common.po`
- **Purpose:** Shared Romanian strings for common display-switch actions and labels used outside the full KCM.
- **Important symbols/configuration:** Action labels from `osdaction.cpp` and generic naming from `utils.cpp`; Romanian plural header present though file mostly singular strings.
- **Dependencies:** Common KScreen libraries/utilities that feed OSD or quick switching flows.
- **Integration role:** Provides concise action text for “external only / built-in only / mirror / extend / unchanged” and “Built-in Screen”.
- **Risks:**  
  - If action semantics changed upstream, short labels can become misleading quickly.  
  - Obsolete entries (`#~`) show prior UX naming patterns; risk of terminology divergence with current OSD/KCM wording.
- **Study notes:** Cross-check consistency with OSD and applet terms so users see the same phrases for identical actions.

## `sources/desktop/kscreen/po/ro/kscreen_osd.po`
- **Purpose:** Romanian localization for OSD module text.
- **Important symbols/configuration:** Single tooltip string (`qml/OsdSelector.qml`) plus standard PO metadata.
- **Dependencies:** OSD QML selector component and KDE translation loading.
- **Integration role:** Gives localized “configure in more detail” affordance linking quick OSD to full display settings.
- **Risks:** Extremely small file; easy to overlook when upstream adds new OSD strings.
- **Study notes:** Track POT updates closely; low volume means any missing translation is immediately user-visible.

## `sources/desktop/kscreen/po/ro/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Romanian localization for the Plasma KScreen applet (presentation mode + quick layout actions).
- **Important symbols/configuration:** Applet strings in `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`; pluralized enforcement messages with `%1/%2`.
- **Dependencies:** Plasma applet QML, KScreen presentation-mode state, KDE plural handling.
- **Integration role:** Localizes tray/applet interactions for presentation mode toggling, reasons, and opening display settings.
- **Risks:**  
  - **High staleness signal:** `PO-Revision-Date` is 2022-02-04 while `POT-Creation-Date` is 2026-05-04; likely untranslated or outdated newer strings.  
  - Placeholder ordering in plural/context messages must stay intact to avoid runtime confusion.
- **Study notes:** Run a freshness pass against current POT and applet sources first; this file is the strongest candidate for translation debt.

