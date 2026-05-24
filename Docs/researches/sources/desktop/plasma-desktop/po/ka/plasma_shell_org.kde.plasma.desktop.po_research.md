# Research: sources/desktop/plasma-desktop/po/ka/plasma_shell_org.kde.plasma.desktop.po

Source group: `group-012135-5b3c76f1d12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ka/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose:** Georgian (`ka`) localization catalog for the Plasma desktop shell QML UI (activities, panel config, widget explorer, lock screen, edit mode, accessibility text).
- **Important symbols/config:**
  - PO header defines gettext behavior and metadata: `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `POT-Creation-Date: 2026-04-29`.
  - Heavy use of `msgctxt` to disambiguate identical English strings across UI roles (`@action:button`, `@info:tooltip`, accessibility contexts).
  - Uses `%1` placeholders, plural blocks (`msgid_plural`/`msgstr[0|1]`), accelerator markers (`&`), and intentional line breaks in multi-line labels.
  - Contains many `#~` obsolete translations and one `#, fuzzy` obsolete entry, indicating historical string churn.
- **Dependencies:** KDE/Qt i18n pipeline (`kde-format`), gettext PO tooling, and source QML files referenced in comments (`contents/...qml`) for extraction and runtime lookup.
- **Integration role:** Primary locale resource for `plasma_shell_org.kde.plasma.desktop`; loaded by Plasma shell components at runtime to render Georgian UI and accessibility strings.
- **Risks:**
  - Placeholder or accelerator mismatches can break formatting or keyboard behavior.
  - Multi-line action labels and accessibility text are sensitive to truncation/semantic drift.
  - Obsolete/fuzzy legacy entries can confuse maintenance if mistaken for active strings.
  - Some translations are stylistically inconsistent (terminology variants), which may reduce UX consistency.
- **Study notes:** Prioritize review of active strings with `%1`, plural forms, and accessibility contexts; treat `#~` entries as reference-only unless resurrected upstream.

## `sources/desktop/plasma-desktop/po/ka/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose:** Georgian localization for the panel toolbox mini-UI (`Configure Panel…` and its accessible description).
- **Important symbols/config:**
  - Standard PO header with `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Two entries, both accessibility-related via `msgctxt @info:whatsthis`.
- **Dependencies:** Same gettext/KDE localization flow; strings originate from `contents/ui/main.qml`.
- **Integration role:** Supplies localized label/description in panel toolbox actions, especially for screen-reader and assistive contexts.
- **Risks:**
  - Small catalog means any typo is high-visibility.
  - Accessibility wording quality directly affects assistive usability.
- **Study notes:** Verify terminology alignment with the larger panel settings vocabulary in the main shell PO to avoid inconsistent phrasing.

## `sources/desktop/plasma-desktop/po/ka/plasmaactivitymanager.po`

- **Purpose:** Georgian localization for Activity Manager backend/status messages, mainly “last used” relative-time labels and activity switching action names.
- **Important symbols/config:**
  - Header shows `POT-Creation-Date: 2025-11-17` but `PO-Revision-Date: 2022-09-12`, suggesting the translation file may lag template updates.
  - Includes pluralized relative-time strings (`months/days/hours/minutes`) with `%1`.
  - Includes action strings for forward/reverse activity traversal.
- **Dependencies:** C++ source extraction (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), KDE i18n runtime for formatted time/status text.
- **Integration role:** Feeds localized human-readable recency labels and switcher action names in activity UIs.
- **Risks:**
  - Outdated revision date may imply missing newer msgids elsewhere in full file.
  - Relative-time grammar is error-prone across singular/plural cases and numeric substitution.
- **Study notes:** Audit plural correctness and consistency of temporal phrasing; compare against current POT to confirm no untranslated additions from post-2022 changes.

