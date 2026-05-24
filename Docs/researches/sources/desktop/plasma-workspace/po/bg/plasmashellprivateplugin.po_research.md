# Research: sources/desktop/plasma-workspace/po/bg/plasmashellprivateplugin.po

Source group: `group-012716-7de1ba3ad73f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/bg/plasmashellprivateplugin.po`

- **Purpose**: Bulgarian localization catalog for `plasmashellprivateplugin` UI strings in Plasma Workspace (calendar, battery labels, widget explorer, session settings, timezone selector, compatibility warnings).
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: plasma-workspace`, `Language: bg`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Uses `msgctxt` heavily to disambiguate same text across UI contexts (e.g., agenda section titles, applet categories, tooltip labels).
  - Contains pluralized message pair (`%1 event` / `%1 events`) with `msgstr[0]/msgstr[1]`.
  - Several entries are marked `#, fuzzy` in `shellprivate/plasmaappletitemmodel.cpp` compatibility messages, signaling review-needed translations.
- **Dependencies**:
  - Consumed by KDE i18n/gettext runtime (`kde-format` markers).
  - Source references span C++ and QML modules: `batterycontrol`, `calendar/qml`, `sessionsprivate`, `shellprivate`, `timezoneselector`.
- **Integration role**:
  - Provides user-facing Bulgarian text for shell-private plugin surfaces and controls, including widget install/filter flows and timezone picker UX.
  - Bridges backend/session config labels (`kscreenlockersettings.kcfg`) to localized UI text.
- **Risks**:
  - `fuzzy` entries may ship with outdated wording versus upstream source intent.
  - Translation drift possible: `POT-Creation-Date` (2026-04-24) is newer than `PO-Revision-Date` (2025-11-09), so new/changed strings may be under-reviewed.
  - Placeholder integrity is critical (`%1`, plural forms); any mismatch can break runtime formatting.
- **Study notes**:
  - Prioritize auditing fuzzy compatibility-warning strings first (high user impact during widget loading errors).
  - Validate contextual consistency for category labels and filter terms used in `widgetexplorer`.
  - Check QML accessibility-facing strings (`@info`, `@label:listbox`, `@action:button`) for clarity and terminology consistency.

### `sources/desktop/plasma-workspace/po/bg/plasmawindowed.po`

- **Purpose**: Bulgarian translations for the `plasmawindowed` executable and windowed plasmoid runtime UI/CLI descriptions.
- **Important symbols/configuration**:
  - CLI/help-related messages from `main.cpp`:
    - App name (`Plasma Windowed`)
    - Debug flag (“Enable QML Javascript debugger”)
    - Shell plugin forcing
    - Applet target and passthrough arguments
  - Runtime behavior description from `plasmawindowedcorona.cpp` (keep plasmoid alive in notification area after window close).
  - Window action text from `plasmawindowedview.cpp` (`Close %1`).
- **Dependencies**:
  - KDE gettext localization pipeline and Plasma Windowed code paths (`main.cpp`, corona/view classes).
- **Integration role**:
  - Localizes command/help and runtime UI strings for standalone windowed plasmoid usage.
- **Risks**:
  - `POT-Creation-Date` (2026-02-05) is later than `PO-Revision-Date` (2024-06-04), suggesting potential lag for newer/modified messages.
  - Placeholder `%1` in close action must remain intact for window/applet naming.
- **Study notes**:
  - Verify terminology consistency for “plasmoid/applet/shell plugin” in Bulgarian technical UI.
  - Recheck translation currency against newer POT due to large date gap.

### `sources/desktop/plasma-workspace/po/bg/session-shortcuts-kded.po`

- **Purpose**: Bulgarian localization for session-management shortcut actions exposed by the `session-shortcuts-kded` component.
- **Important symbols/configuration**:
  - Action strings from `main.cpp` for:
    - Logout screen display
    - Log out / shut down / reboot
    - No-confirmation variants for each critical action
  - Includes action context marker `msgctxt "@action"` for at least one entry.
- **Dependencies**:
  - KDE daemon module (`kded`) session shortcut registration and gettext localization runtime.
- **Integration role**:
  - Supplies localized labels for global/session shortcut actions likely shown in settings, action lists, and invocation feedback.
- **Risks**:
  - `POT-Creation-Date` (2025-11-17) newer than `PO-Revision-Date` (2024-07-24); updates may be missing or stale.
  - No-confirmation actions are safety-critical; ambiguous wording could increase accidental destructive actions.
- **Study notes**:
  - Confirm imperative phrasing clearly distinguishes confirmed vs unconfirmed shutdown/logout/reboot actions.
  - Check consistency with other Plasma session/power-management translation domains.

### `sources/desktop/plasma-workspace/po/bg/soliduiserver.po`

- **Purpose**: Bulgarian translation for a `soliduiserver` authentication prompt string when accessing protected resources/devices.
- **Important symbols/configuration**:
  - Single key message from `soliduiserver.cpp:63` with `%1` placeholder for target resource name.
  - Standard PO metadata and Bulgarian plural form definition (though not used by this single string).
- **Dependencies**:
  - Solid UI server component and KDE localization runtime.
- **Integration role**:
  - Localizes password prompt text in device/resource access workflow.
- **Risks**:
  - Placeholder `%1` must be preserved and correctly quoted to avoid malformed prompts.
  - Catalog is minimal; any source-string changes can easily invalidate this translation if not refreshed.
- **Study notes**:
  - Validate tone/politeness level against other authentication prompts for consistent security UX.
  - Check punctuation/quoting style compatibility with broader Bulgarian KDE translations.

