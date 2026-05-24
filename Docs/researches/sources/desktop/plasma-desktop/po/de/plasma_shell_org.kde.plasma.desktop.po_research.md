# Research: sources/desktop/plasma-desktop/po/de/plasma_shell_org.kde.plasma.desktop.po

Source group: `group-011994-6e1bc0a527bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/plasma_shell_org.kde.plasma.desktop.po`

**Purpose**
- German (`de`) gettext catalog for the Plasma desktop shell UI (`plasma_shell_org.kde.plasma.desktop`), covering many QML surfaces (activities, panel config, widget explorer, lock screen, edit mode).

**Important symbols/configuration**
- PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: de`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator`.
- Rich use of `msgctxt` for disambiguation (accessibility labels, tooltips, window titles, menu actions).
- Pluralized entries via `msgid_plural`/`msgstr[0..1]`.
- Obsolete history retained as `#~` entries (including some `#, fuzzy`).

**Dependencies**
- KDE i18n stack (gettext/PO + KI18n), QML source locations in comments (`contents/...qml`), and runtime locale loading in Plasma shell.
- Translator workflow tooling (e.g., Lokalize).

**Integration role**
- Supplies localized strings for key shell interaction paths: panel management, widget installation/removal, activity management, lock screen actions/messages, accessibility text.

**Risks**
- High churn surface: many UI modules in one catalog increases regression risk when source strings change.
- Obsolete/fuzzy backlog can hide drift and make maintenance harder.
- Accessibility text relies on context accuracy; wrong/over-short translations can degrade screen-reader clarity.

**Study notes**
- Prioritize review of accessibility-context strings (`@info:whatsthis`, accessible button labels).
- Compare active entries against current QML for recently renamed panel/visibility options.
- Periodically prune/track obsolete entries to reduce translator noise.

---

## FILE: `sources/desktop/plasma-desktop/po/de/plasma_toolbox_org.kde.paneltoolbox.po`

**Purpose**
- German catalog for the panel toolbox plugin (`plasma_toolbox_org.kde.paneltoolbox`), currently very small and focused on panel configuration entrypoints.

**Important symbols/configuration**
- Standard PO metadata with German plural rule.
- Two translated strings from `contents/ui/main.qml`, both accessibility-oriented:
  - “Configure Panel…”
  - “Open Panel configuration ui” (description text)

**Dependencies**
- Same KDE gettext/KI18n pipeline; consumed by panel toolbox QML UI.

**Integration role**
- Provides the localized accessible name/description for the panel configuration action, affecting discoverability and assistive-tech UX.

**Risks**
- Small catalog but high UX impact: if these strings are unclear, keyboard/screen-reader navigation suffers.
- Potential style inconsistency (“ui” token in source) should be handled consistently in localization guidance.

**Study notes**
- Validate phrasing with accessibility reviewers, since these are semantic labels rather than visible decorative text.
- Keep terminology aligned with main shell catalog (“Kontrollleiste”, “Einrichtung”).

---

## FILE: `sources/desktop/plasma-desktop/po/de/plasmaactivitymanager.po`

**Purpose**
- German translations for `plasmaactivitymanager` backend/user-visible status text (activity recency buckets and activity switching actions).

**Important symbols/configuration**
- Recency strings mapped to `sortedactivitiesmodel.cpp` with plural contexts:
  - months/days/hours/minutes ago, plus “some time ago” and “a moment ago”.
- Switcher action labels from `switcherbackend.cpp`:
  - forward/reverse activity walk.
- Metadata shows old revision history (`PO-Revision-Date: 2016`) against newer template date (`POT-Creation-Date: 2025-11-17`).

**Dependencies**
- C++ activity model/switcher components emitting translatable strings through KDE i18n macros.
- Runtime locale resolution in Plasma activity management UI/components.

**Integration role**
- Localizes relative-time activity usage labels and switcher action names used in menus/shortcuts/UI hints.

**Risks**
- Stale metadata suggests potential maintenance lag; newly introduced strings may be missing or not re-reviewed.
- Time-phrase naturalness and plural correctness are critical; errors are user-visible and frequent.

**Study notes**
- Audit against current POT to confirm full coverage after 2025 updates.
- Recheck consistency of temporal phrasing style versus newer Plasma German catalogs.

