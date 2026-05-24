# Research: sources/desktop/plasma-desktop/po/be/plasma_shell_org.kde.plasma.desktop.po

Source group: `group-011950-316b9cbd6b7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/be/plasma_shell_org.kde.plasma.desktop.po`

**Purpose**
- Belarusian localization catalog for `plasma_shell_org.kde.plasma.desktop` UI strings, mostly from QML in Plasma Shell (activities, applet errors, widget explorer, panel configuration, lock screen, desktop edit mode).
- Maps source `msgid`/`msgctxt` to Belarusian `msgstr`, including pluralized forms.

**Important symbols / configuration**
- Header metadata: `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2024-11-06`, `Language: be`.
- Plural rule is explicitly set for Belarusian (`nplurals=4; ...`), critical for `msgid_plural` entries.
- Extensive use of `msgctxt` for UI semantics (`@action:button`, `@info:tooltip`, accessibility labels).
- Many entries marked `#, fuzzy`; several `msgstr` are empty for newer strings (for example “Website”, “Get Help”, “Add New”, etc.).

**Dependencies**
- GNU gettext PO format/tooling.
- KDE i18n pipeline (`kde-format` markers), with source references to QML files.
- Crowdin/Lokalize workflow (Crowdin metadata + `X-Generator: Lokalize`).

**Integration role**
- Provides runtime translations for Plasma desktop shell components and accessibility text.
- Context-specific strings help prevent ambiguous translation collisions across panel/lockscreen/explorer UIs.

**Risks**
- `fuzzy` entries may ship with stale/incorrect wording if not reviewed.
- Empty `msgstr` causes fallback to source language (likely English), yielding mixed-language UX.
- Accessibility-related strings (whatsthis/accessible labels) being fuzzy or missing can degrade assistive UX quality.
- POT newer than PO revision suggests translation lag for recently introduced UI text.

**Study notes**
- Prioritize triage of fuzzy entries in high-frequency flows: panel settings, lock screen, widget explorer.
- Validate pluralized Belarusian forms with real numeric test cases in activity/widget counts.
- Check legacy `#~` obsolete entries to confirm intentional removals vs accidental regression.

---

## `sources/desktop/plasma-desktop/po/be/plasma_toolbox_org.kde.paneltoolbox.po`

**Purpose**
- Belarusian translations for a small panel toolbox domain (`org.kde.paneltoolbox`), currently centered on panel configuration entry action text.

**Important symbols / configuration**
- Header: `POT-Creation-Date: 2026-01-08`, `PO-Revision-Date: 2024-02-11`.
- Two active strings, both marked `fuzzy`, with accessibility context:
  - “Configure Panel…”
  - “Open Panel configuration ui”

**Dependencies**
- Same gettext + KDE localization stack as other Plasma PO files.
- Source references point to `contents/ui/main.qml`.

**Integration role**
- Controls localized accessible name/description for panel toolbox UI entry point.
- Even with few strings, this is a key discoverability/accessibility touchpoint.

**Risks**
- Fuzzy status on both entries implies potential stale phrasing and inconsistent accessibility wording.
- “ui” casing/style in source may require localization style alignment.

**Study notes**
- Quick-win file: small scope, high completion potential.
- Confirm Belarusian accessibility phrasing consistency with main panel configuration catalog.

---

## `sources/desktop/plasma-desktop/po/be/plasmaactivitymanager.po`

**Purpose**
- Belarusian localization for activity manager backend/status strings from C++ (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), especially relative-time usage labels and activity switching actions.

**Important symbols / configuration**
- Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2024-02-29`.
- Core symbols are pluralized relative-time messages with contexts:
  - months/days/hours/minutes (`msgid_plural` with 4 Belarusian forms)
  - non-plural statuses like “Used some time ago”, “Used a moment ago”
  - action labels for activity switching (forward/reverse)

**Dependencies**
- Gettext plural machinery + Belarusian plural formula.
- KDE i18n integration from C++ sources (`kde-format`).

**Integration role**
- Feeds user-visible recency buckets and action labels in activity switching/management UI.
- Accurate plural and time phrasing directly affects readability and perceived polish.

**Risks**
- Any plural-form mismatch is immediately visible and grammatically wrong in time strings.
- Header shows potential lag from POT updates; newly added strings could be untranslated elsewhere.

**Study notes**
- This file is comparatively clean (no fuzzy flags shown in excerpt), useful as a reference for Belarusian plural handling quality.
- Reuse its plural phrasing patterns when reviewing similar time-relative translations in adjacent catalogs.

