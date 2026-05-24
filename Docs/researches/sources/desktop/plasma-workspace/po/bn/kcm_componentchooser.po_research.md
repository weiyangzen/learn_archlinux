# Research: sources/desktop/plasma-workspace/po/bn/kcm_componentchooser.po

Source group: `group-012717-0097f4849a94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/bn/kcm_componentchooser.po`
- **Purpose:** Bengali localization for the Plasma “Default Applications / Component Chooser” KCM (browser, mail, terminal, file manager, media apps, map, etc.).
- **Important symbols/configuration:** `msgctxt`-scoped UI strings for categories (`Internet`, `Multimedia`, `Documents`, `Utilities`), MIME mismatch warnings, and action labels like `Open All in %1`, `Force All to Open in %1`.
- **Dependencies:** Tied to C++ chooser classes (`componentchooser*.cpp`) and QML UI (`ui/main.qml`, `ComponentOverlay.qml`); uses KDE i18n formatting (`kde-format`, placeholders `%1`, `%2`).
- **Integration role:** Provides runtime strings for choosing default handlers and displaying MIME compatibility warnings in Plasma settings.
- **Risks:** Many untranslated `msgstr ""`, many `#, fuzzy` entries, very old `PO-Revision-Date` (2012) vs 2026 POT; potential mixed-language UI and mistranslated semantics.
- **Study notes:** Verify placeholder preservation and context-sensitive labels; review old obsolete entries (`#~`) separately from active strings.

## `sources/desktop/plasma-workspace/po/bn/kcm_fonts.po`
- **Purpose:** Bengali localization for Fonts KCM (font families, anti-aliasing, hinting, sub-pixel rendering, DPI).
- **Important symbols/configuration:** KConfig keys surfaced via strings: `forceFontDPI`, `font`, `fixed`, `smallestReadableFont`, toolbar/menu/window-title fonts; rendering modes (`RGB/BGR/Vertical`), hinting levels, scale guidance/warnings.
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, and QML (`ui/main.qml`, `FontWidget.qml`).
- **Integration role:** Localized text for system font tuning UX, including warnings about display fonts, tiny/huge sizes, and scaling best practices.
- **Risks:** Stale translation metadata (2004), many new untranslated strings/tooltips; mislocalized typography warnings could mislead users.
- **Study notes:** High-value validation targets are long explanatory tooltips (`kde-kuit-format`) and units/plurals (`%1 pt`).

## `sources/desktop/plasma-workspace/po/bn/kcm_icons.po`
- **Purpose:** Bengali localization for Icons KCM (theme selection/install/remove).
- **Important symbols/configuration:** Theme install flow strings (`Install from File…`, `Get New…`, archive validation/download errors), delete constraints (“cannot delete active/system theme”), theme archive filters.
- **Dependencies:** `iconssettingsbase.kcfg`, `main.cpp`, and `ui/main.qml`.
- **Integration role:** Supports icon theme lifecycle UI and error feedback during install/removal.
- **Risks:** Old PO revision (2006) with newer strings missing; user-facing error messages may fall back to English; fuzzy mappings may carry wrong meaning.
- **Study notes:** Check correctness of failure-path translations and ellipsis style consistency (`…`).

## `sources/desktop/plasma-workspace/po/bn/kcm_style.po`
- **Purpose:** Bengali localization for Application Style KCM (Qt style + GNOME/GTK style + icon/toolbar presentation options).
- **Important symbols/configuration:** `stylesettings.kcfg` labels (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes), GTK theme archive install strings, style config error strings.
- **Dependencies:** C++ (`kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`), Qt UI (`stylepreview.ui`), QML pages (`ui/main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`).
- **Integration role:** Bridges style settings UX across Qt and GTK app appearance integration.
- **Risks:** Significant fuzzy/untranslated content; old revision (2006) can cause inconsistent terminology for modern Plasma/GTK wording.
- **Study notes:** Validate option labels that map to enum-like behavior (`None`, `Text only`, `Beside icons`, `Below icon`) to avoid inverted UX meaning.

## `sources/desktop/plasma-workspace/po/bn/kfontinst.po`
- **Purpose:** Bengali localization for font management stack: installer, viewer, printer, KCM font manager, KIO fonts backend, and Unicode/font metadata presentation.
- **Important symbols/configuration:** Personal vs system install prompts, enable/disable/move/delete flows, duplicate scan UI, backend/daemon error taxonomy, print-size presets, Unicode block/script names, font weight/width/slant constants.
- **Dependencies:** Broad module coverage: `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`; integrates with Fontconfig/KIO and likely privileged backend operations.
- **Integration role:** Core localization layer for operational font management workflows and diagnostics.
- **Risks:** Very large file with mixed quality; many fuzzy/legacy machine-translated segments and some suspicious plural/text mismatches; high chance of broken placeholders or awkward admin/error prompts.
- **Study notes:** Prioritize QA on destructive-action confirmations, plural forms, and backend errors; this file has highest blast radius due to workflow breadth.

## `sources/desktop/plasma-workspace/po/bn/klipper.po`
- **Purpose:** Bengali localization for Klipper (clipboard manager): history, actions, regex-based commands, QR code view, editing/star/filter UX.
- **Important symbols/configuration:** `klipper.kcfg` options (`MaxClipItems`, `SyncClipboards`, `IgnoreSelection`, `IgnoreImages`, action popup timing), command output modes (ignore/replace/append), action/match pattern management.
- **Dependencies:** C++ config and runtime (`configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`) plus QML applet pages (`ClipboardMenu.qml`, `BarcodePage.qml`, etc.).
- **Integration role:** Localizes both classic settings dialogs and modern Plasma applet UI for clipboard operations.
- **Risks:** Old translation base (2010) with many newly added strings untranslated/fuzzy; regex/help text mis-translation can cause user misconfiguration.
- **Study notes:** Carefully validate `%` placeholders (`%s`, `%0..%9`), shortcut markers, and confirmation dialogs for history clearing/starred-item deletion.

## `sources/desktop/plasma-workspace/po/bn/ksmserver.po`
- **Purpose:** Bengali localization for Plasma session manager (`ksmserver`) startup/logout/session restoration messages.
- **Important symbols/configuration:** Startup access checks (`No read/write access to '%1'`), Plasma start failure messaging, XSMP description, session exit status, resource exhaustion notifications for misbehaving apps.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`; tied to session lifecycle and X11 session management protocol messaging.
- **Integration role:** User-visible diagnostics during session start/end and restoration fault handling.
- **Risks:** Sparse active translations and very old revision (2004); critical failure notifications may remain English during login/logout paths.
- **Study notes:** High-priority strings are startup failure and resource-exhaustion notices since they appear in high-stress troubleshooting moments.

