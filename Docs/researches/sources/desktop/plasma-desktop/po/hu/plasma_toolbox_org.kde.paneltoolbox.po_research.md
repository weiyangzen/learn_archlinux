# Research: sources/desktop/plasma-desktop/po/hu/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-012082-c015466cf09a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/hu/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**
  - Hungarian (`hu`) localization catalog for `plasma_shell_org.kde.plasma.desktop` UI text.
  - Covers broad Plasma shell surfaces: Activities, applet errors/configuration, panel settings, widget explorer, lock screen, desktop edit mode, accessibility labels/tooltips.

- **Important symbols/configuration**
  - PO header metadata is current and structured: `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2026-05-17`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Lokalize 26.04.0`.
  - Heavy use of `msgctxt` for disambiguation (`@action:button`, `@info:tooltip`, accessibility contexts, plural contexts).
  - Includes pluralized entries (`msgid_plural` + `msgstr[0/1]`) and many multiline strings.
  - Contains many obsolete entries prefixed with `#~` (historical translations retained in file).

- **Dependencies**
  - Runtime dependency on source identifiers from QML/C++ locations (e.g., `contents/configuration/PanelConfiguration.qml`) and KDE i18n extraction/lookup (`kde-format` markers).
  - Semantically tied to UX/accessibility conventions in upstream Plasma components.

- **Integration role**
  - Acts as the Hungarian language layer for major desktop-shell interactions and accessibility text.
  - Enables localized panel/workspace management flows, lockscreen controls, widget lifecycle actions, and admin-restricted state messaging.

- **Risks**
  - Very large surface area increases drift risk when upstream strings change.
  - Mixed lifecycle content (`active` + `#~ obsolete`) can complicate maintenance/review.
  - Translation quality risks in edge UX copy (some phrasing appears potentially inconsistent/awkward), especially in high-frequency actions and tooltips.
  - Accessibility strings are critical; any mismatch can degrade screen-reader usability.

- **Study notes**
  - Prioritize reviewing high-impact domains: panel config actions, destructive actions, lockscreen/authentication prompts, and accessibility labels.
  - Audit pluralized/action-confirmation strings for consistency with current Hungarian UX terminology.
  - Track obsolete block size over time as a maintenance signal.

---

### FILE: `sources/desktop/plasma-desktop/po/hu/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose**
  - Hungarian localization for panel toolbox plugin (`plasma_toolbox_org.kde.paneltoolbox`), currently focused on panel configuration entrypoint strings.

- **Important symbols/configuration**
  - Minimal catalog: two strings from `contents/ui/main.qml` (`Configure Panel…`, `Open Panel configuration ui`).
  - Header includes `POT-Creation-Date: 2026-01-08`, `PO-Revision-Date: 2026-03-12`, `Plural-Forms: nplurals=2; plural=(n != 1);`.

- **Dependencies**
  - Bound to panel toolbox QML IDs and KDE localization pipeline.
  - Depends on accessibility semantics (`@info:whatsthis` contexts).

- **Integration role**
  - Supplies localized label/description for opening panel configuration UI, likely shown in toolbox/assistive contexts.

- **Risks**
  - Small file but high UX visibility: wording quality directly affects discoverability/accessibility.
  - English “ui” in source may force awkward target phrasing if not normalized upstream.

- **Study notes**
  - Verify Hungarian wording consistency with the larger panel settings vocabulary used in `plasma_shell_org.kde.plasma.desktop.po`.

---

### FILE: `sources/desktop/plasma-desktop/po/hu/plasmaactivitymanager.po`

- **Purpose**
  - Hungarian localization for Activity Manager backend/status text (`plasmaactivitymanager`), mainly relative-time usage labels and activity switching action names.

- **Important symbols/configuration**
  - Strings from C++ sources: `sortedactivitiesmodel.cpp` and `switcherbackend.cpp`.
  - Includes plural forms for months/days/hours/minutes and fixed phrases like “Used some time ago”.
  - Header mismatch is notable: `POT-Creation-Date: 2025-11-17` vs very old `PO-Revision-Date: 2017-02-24` and old `Lokalize 2.0`.

- **Dependencies**
  - Depends on backend-generated relative-time categories and switcher action registrations.
  - Uses KDE i18n plural handling and format substitution (`%1`).

- **Integration role**
  - Provides localized recency buckets in activity UIs and localized names for activity traversal shortcuts/actions.

- **Risks**
  - Staleness risk is high due to very old revision metadata relative to POT date.
  - Potential missing updates/new strings not reflected in this translation state.
  - Temporal phrasing consistency may diverge from current Plasma terminology standards.

- **Study notes**
  - Treat as refresh candidate: compare against current POT to detect untranslated/fuzzy/missing entries.
  - Validate `%1` plural strings and tense consistency with modern Hungarian localization style.

