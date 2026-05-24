# Research: sources/desktop/plasma-desktop/po/ie/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012105-b9cfe9551cd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ie/kcm_keyboard.po`
- **Purpose:** Interlingue (`ie`) localization for the Keyboard KCM (`kcm_keyboard`) and related QML dialogs (`LayoutDialog`, `Switching`, `KeyBindings`) plus keyboard preview tool text.
- **Important symbols/config:** PO header has `Plural-Forms: nplurals=2; plural=(n != 1);`; many entries use semantic `msgctxt` for accessibility/UI role clarity (`@action:button`, `@label:checkbox`, etc.); several entries are marked `#, fuzzy`; multiple new strings have empty `msgstr`.
- **Dependencies:** Consumed by KDE i18n/gettext pipeline; string keys map to C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`) and QML UI files.
- **Integration role:** Drives user-facing text for layout switching, NumLock/repeat behavior, shortcuts, and policy scope in Plasma keyboard settings.
- **Risks:** Fuzzy/empty translations likely cause fallback to source language; accessibility-specific labels may become inconsistent if not fully translated; old `PO-Revision-Date` vs newer `POT-Creation-Date` indicates lag.
- **Study notes:** Prioritize untranslated/fuzzy entries in `ui/*.qml` and long error/help text in `tastenbrett/main.cpp`; verify shortcut/policy terminology consistency across related applet PO files.

### `sources/desktop/plasma-desktop/po/ie/kcmkclock.po`
- **Purpose:** Interlingue localization for Date & Time KCM (date/time, timezone, and error states for setting time/NTP/timezone).
- **Important symbols/config:** Header includes standard plural rule; active strings include key operational failures (`Unable to change NTP settings`, `Unable to set current time/timezone`); many legacy strings are obsolete (`#~`).
- **Dependencies:** Bound to Qt UI (`dateandtime.ui`) and C++ backend (`dtime.cpp`, `main.cpp`) through gettext/KI18n.
- **Integration role:** Supplies both normal settings UI labels and privileged-operation failure messages that appear when system-level changes fail.
- **Risks:** Some active strings have empty translations, which may degrade non-English experience during critical error handling; obsolete block suggests historical NTP flow divergence.
- **Study notes:** Review untranslated active strings in `dtime.cpp` help text and privilege explanation; check if obsolete NTP server strings remain intentionally removed upstream.

### `sources/desktop/plasma-desktop/po/ie/kcmmouse.po`
- **Purpose:** Interlingue localization for Mouse/Pointer KCM, including backend/device lifecycle errors and QML controls for buttons, acceleration, and scrolling.
- **Important symbols/config:** Includes runtime/backend error text from `kcm.cpp` and `kwin_wl_backend.cpp`; UI contexts are detailed (`@option:check`, `@info:whatsthis`); several strings are fuzzy or empty.
- **Dependencies:** Tied to Wayland backend handling (`kwin_wl_backend.cpp`), device management logic (`kcm.cpp`), and QML pages (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** Localizes both configuration UI and operational diagnostics for pointer devices, including dynamic connect/disconnect messaging.
- **Risks:** Untranslated error messages reduce debuggability for Interlingue users; ambiguity in fuzzy strings around binding workflow could confuse input remapping; stale PO revision suggests drift.
- **Study notes:** Focus on missing translations for failure paths and accessibility/tooltips; validate terminology consistency for “pointer,” “scrolling,” and “binding.”

### `sources/desktop/plasma-desktop/po/ie/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout Plasma applet configuration UI.
- **Important symbols/config:** Small file; key contexts include configuration group title, display style selector, “No flag available,” and “Configure…” action launching keyboard KCM.
- **Dependencies:** QML config files (`qml/config.qml`, `qml/configGeneral.qml`) and shared keyboard KCM workflow.
- **Integration role:** Bridges applet-level display preferences with deeper system layout configuration.
- **Risks:** Fuzzy status on core labels (“General”, “Display style”, “Layouts”) can cause inconsistent wording with `kcm_keyboard.po`.
- **Study notes:** Harmonize vocabulary between applet and KCM (“layout(s)”, “configure”) for cross-surface UX consistency.

### `sources/desktop/plasma-desktop/po/ie/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash Plasma widget status and context-menu actions.
- **Important symbols/config:** Covers status states (`Emptying…`, `One item`/plural, `Empty`) and menu actions (`Open`, `Empty`, `Trash Settings…`) with contextual meanings.
- **Dependencies:** QML applet (`main.qml`) and plural handling via gettext.
- **Integration role:** Provides concise, high-frequency status/action text in panel/desktop widget interactions.
- **Risks:** Fuzzy entries on all active strings increase chance of fallback English or inconsistent verb/noun forms (notable for “Empty” action vs status).
- **Study notes:** Verify imperative vs state translations are distinct and natural in Interlingue; confirm plural text formatting in compact widget layouts.

### `sources/desktop/plasma-desktop/po/ie/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and runtime placeholders.
- **Important symbols/config:** Extensive option matrix: active-app display mode, hover-open delay, filtering scope (desktop/activity/screen/minimized), sorting modes; includes pluralized `ms` suffix entries.
- **Dependencies:** QML config/runtime files (`ConfigGeneral.qml`, `main.qml`) and panel/desktop context behavior.
- **Integration role:** Controls discoverability and behavior of window switching/listing UI across panel and desktop placements.
- **Risks:** Many untranslated empty `msgstr` entries in active options can significantly reduce usability; tooltip/usagetip text may fall back and become inconsistent with translated surrounding UI.
- **Study notes:** Prioritize option labels and sort/filter entries first (highest interaction frequency); review plural/accessibility strings for spinbox delay labeling.

### `sources/desktop/plasma-desktop/po/ie/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox accessibility name/description around “Configure Panel…”.
- **Important symbols/config:** Minimal file with two accessibility-focused strings (`@info:whatsthis accessible name/description`) from `contents/ui/main.qml`.
- **Dependencies:** Panel toolbox QML and accessibility metadata consumption.
- **Integration role:** Improves screen-reader and assistive-tech clarity for panel configuration entry point.
- **Risks:** Fuzzy markers on both active strings may weaken accessibility quality if not finalized.
- **Study notes:** Ensure translated accessible name/description align with actual action semantics and broader panel terminology used elsewhere.

