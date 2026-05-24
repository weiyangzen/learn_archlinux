# Research: sources/desktop/plasma-desktop/po/fr/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-012056-66234bbfdb22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/fr/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**
  - French localization catalog for the main Plasma desktop shell UI (`plasma_shell_org.kde.plasma.desktop`), covering activities, widget explorer, panel configuration, lock screen, and edit mode strings.

- **Important symbols / configuration**
  - Standard GNU gettext PO structure: `msgid` (source), `msgstr` (French), optional `msgctxt`, plural blocks (`msgid_plural` + `msgstr[0/1]`).
  - Header metadata is current-looking: `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2026-04-18`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Uses KDE markers: `#, kde-format`, `X-Environment: kde`, `X-Accelerator-Marker: &`.
  - Contains many obsolete entries (`#~`) and some `#, fuzzy` historical translations retained for reference.

- **Dependencies**
  - Depends on source string extraction from referenced QML files (for example `contents/configuration/PanelConfiguration.qml`, `contents/lockscreen/*.qml`).
  - Consumed by KDE/Qt i18n runtime (`ki18n`/gettext-style catalogs) and translated/maintained via tools like Lokalize (`X-Generator`).

- **Integration role**
  - Provides user-visible French text for core Plasma shell workflows (panel layout/editing, widget management, lock screen controls, accessibility labels/tooltips).
  - `msgctxt` disambiguates repeated English strings (`Top`, `Close`, `About`) across different UI contexts.

- **Risks**
  - Large scope increases drift risk when upstream QML strings change frequently.
  - Obsolete/fuzzy blocks indicate prior churn; maintainers must ensure active entries still match current UX semantics.
  - A few phrasing/consistency issues are visible (for example spacing/wording anomalies), which can degrade polish/accessibility clarity.

- **Study notes**
  - Prioritize review of high-impact flows: panel configuration, lock screen auth/status text, and widget install/uninstall actions.
  - Cross-check active vs obsolete (`#~`) strings to confirm deprecated UI text is not mistakenly relied on in QA docs/screenshots.
  - Validate accelerator usage (`&`) and plural forms in real UI to avoid shortcut collisions or grammatical errors.

## `sources/desktop/plasma-desktop/po/fr/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose**
  - Very small French catalog for panel toolbox UI, currently only two accessibility/configuration strings around “Configure Panel…”.

- **Important symbols / configuration**
  - Header: `Project-Id-Version: plasma-desktop`, `POT-Creation-Date: 2026-01-08`, `PO-Revision-Date: 2026-01-09`.
  - Two entries with explicit accessibility contexts: accessible name/description for opening panel configuration UI.

- **Dependencies**
  - Bound to `contents/ui/main.qml` in the panel toolbox package.
  - Standard KDE PO toolchain (`kde-format`, Lokalize metadata).

- **Integration role**
  - Supplies French accessible labeling for the panel toolbox trigger, important for screen readers and discoverability.

- **Risks**
  - Minimal file surface means low maintenance cost, but also easy to overlook when accessibility strings change upstream.
  - If QML wording changes, stale translation can misdescribe action semantics.

- **Study notes**
  - Keep this file synchronized with panel configuration UX wording used in the larger shell catalog for consistency.
  - Accessibility-focused strings should be tested with AT output, not just visual UI.

## `sources/desktop/plasma-desktop/po/fr/plasmaactivitymanager.po`

- **Purpose**
  - French translations for activity-manager backend/status text (relative “used X ago” labels and activity switching action names).

- **Important symbols / configuration**
  - Source references are C++ (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), not QML.
  - Includes pluralized time units via `msgid_plural` for months/days/hours/minutes.
  - Header mismatch is notable: `POT-Creation-Date: 2025-11-17` but `PO-Revision-Date: 2016-11-21` (very stale translator metadata).

- **Dependencies**
  - Depends on plasma activity manager code paths emitting these status/action strings.
  - Uses KDE gettext integration for runtime translation loading.

- **Integration role**
  - Feeds labels in activity switchers/history grouping, affecting keyboard navigation/action names and recency descriptions.

- **Risks**
  - Stale revision metadata strongly suggests potential untranslated/new strings elsewhere or outdated terminology conventions.
  - Minor grammatical quality issues exist in plurals (“%1 jours/%1 heures”) though understandable; may need style refresh.

- **Study notes**
  - High-priority audit target due to age gap between template and revision metadata.
  - Re-run translation completeness checks against current POT to identify missing/obsolete entries.
  - Verify recency phrasing in UI for natural French and consistency with other Plasma time-ago strings.

