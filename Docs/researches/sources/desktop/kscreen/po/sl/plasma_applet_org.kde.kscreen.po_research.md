# Research: sources/desktop/kscreen/po/sl/plasma_applet_org.kde.kscreen.po

Source group: `group-010867-255533124aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kscreen/po/sl/hdrcalibrator.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sl/hdrcalibrator.po)
- **Purpose:** Slovenian localization for the standalone HDR calibration flow (`hdrcalibrator.cpp` + `Main.qml`), including wizard navigation, accessibility labels, luminance guidance, and completion text.
- **Important symbols/configuration:** Uses gettext placeholders like `%1` for luminance values; includes translator metadata, `Plural-Forms` for Slovenian (`nplurals=4`), and many `msgctxt` markers for UI semantics (`@action:button`, `@info`, etc.).
- **Dependencies:** Bound to source string IDs from QML/C++ (`Main.qml`, `hdrcalibrator.cpp`); relies on KDE i18n tooling (`kde-format`) and runtime substitution for numeric values/units (`cd/m²`).
- **Integration role:** Provides user-facing text for HDR setup UX, especially calibration safety/quality warnings and Windows-HDR compatibility toggle explanation.
- **Risks:** Placeholder/spacing consistency issues can break readability (`%1cd/m²` vs `%1 cd/m²` patterns); obsolete commented messages indicate recently changed calibration model and potential drift if source evolves.
- **Study notes:** Compare with English POT when auditing HDR behavior changes; validate that accessibility descriptions remain aligned with button actions after QML flow updates.

## [sources/desktop/kscreen/po/sl/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sl/kcm_kscreen.po)
- **Purpose:** Main Slovenian translation catalog for KScreen KCM (display settings module), covering display topology, scaling, HDR/EDR, color management, brightness, refresh, and error/status dialogs.
- **Important symbols/configuration:** Heavy use of `%1..%4` placeholders, plural blocks (`msgid_plural`), rich UI context tags, and KUIT markup (`<nl/>`) in tooltips; locale-specific plural rule is declared in header.
- **Dependencies:** Maps directly to multiple source files (`kcm.cpp`, `output_model.cpp`, many QML files under `ui/`); depends on KDE translation extraction pipeline and runtime value formatting (Hz, percentages, bit depth, resolutions).
- **Integration role:** This is the primary language layer for almost all Display Settings UX in Plasma, including safety prompts (revert timer), hardware capability constraints, and advanced color/HDR options.
- **Risks:** High placeholder density increases risk of interpolation mistakes; subtle technical strings (HDR, ICC, dock fallback to 8-bit, X11 scaling tradeoffs) can become semantically incorrect if upstream logic changes; older removed strings suggest rapid feature churn.
- **Study notes:** Prioritize audits on strings tied to conditional logic/tooltips because they encode policy-level behavior; cross-check newly added source strings after each POT bump to avoid partially localized advanced controls.

## [sources/desktop/kscreen/po/sl/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sl/kscreen_common.po)
- **Purpose:** Shared Slovenian strings for common KScreen actions, mainly OSD display-switch modes and generic naming like “Built-in Screen.”
- **Important symbols/configuration:** Small catalog with action labels from `osdaction.cpp` and `utils.cpp`; includes standard PO header and Slovenian plural formula though plural entries are not active here.
- **Dependencies:** Consumed by components that present quick display-mode switches (external only, mirror, extend left/right, unchanged).
- **Integration role:** Provides consistent wording across modules that trigger/describe display-layout changes, likely reused by OSD and shortcuts workflows.
- **Risks:** Because strings are short and action-oriented, mistranslation directly changes user interpretation of mode selection; commented fuzzy/obsolete history indicates prior wording ambiguity for OSD states.
- **Study notes:** Verify terminology consistency with KCM and applet catalogs (“mirror/replica/clone”, “built-in/internal”) to reduce cross-surface confusion.

## [sources/desktop/kscreen/po/sl/kscreen_osd.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sl/kscreen_osd.po)
- **Purpose:** Slovenian localization for KScreen OSD module, currently containing a tooltip to open detailed display configuration.
- **Important symbols/configuration:** Minimal catalog; one contextualized tooltip string from `qml/OsdSelector.qml`.
- **Dependencies:** Used by OSD quick selector UI; depends on shared KScreen/Plasma i18n loading.
- **Integration role:** Bridges lightweight OSD interactions to full settings UI (“configure in more detail” path).
- **Risks:** Sparse catalog can hide missing coverage if additional OSD strings were added but not merged; low revision latency should still be monitored with POT updates.
- **Study notes:** Treat as a sentinel file: if OSD feature scope grows, this file should expand; compare against upstream POT for completeness.

## [sources/desktop/kscreen/po/sl/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sl/plasma_applet_org.kde.kscreen.po)
- **Purpose:** Slovenian strings for Plasma’s KScreen applet, especially presentation mode messaging and quick screen-layout selection text.
- **Important symbols/configuration:** Includes pluralized app-enforcement messages with two placeholders (`%1`, `%2`) and contextual strings describing presentation-mode enforcement reasons.
- **Dependencies:** Bound to applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`); interacts conceptually with power management/presentation inhibition status.
- **Integration role:** User-facing shell entry point for quick display actions and presentation mode toggling without opening full KCM.
- **Risks:** `PO-Revision-Date` (2024-02-20) is much older than `POT-Creation-Date` (2026-05-04), indicating likely untranslated or stale entries relative to current source; plural/placeholder order errors would be user-visible in active notifications.
- **Study notes:** Highest maintenance priority in this group due to date skew; run msgmerge/completeness checks and verify applet behavior strings after recent Plasma changes.

