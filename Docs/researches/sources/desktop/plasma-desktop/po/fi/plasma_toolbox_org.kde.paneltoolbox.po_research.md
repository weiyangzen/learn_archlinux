# Research: sources/desktop/plasma-desktop/po/fi/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-012053-d73b504787b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/fi/plasma_shell_org.kde.plasma.desktop.po`

**Purpose**
- Finnish (`fi`) localization catalog for `plasma_shell_org.kde.plasma.desktop`, covering Plasma shell QML UI: activities, widget/applet errors, configuration dialogs, panel settings, widget explorer, lock screen, and edit mode UI.

**Important Symbols / Configuration**
- Standard PO metadata: `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2025-10-12`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Heavy use of `msgctxt` for UI role disambiguation (`@action:button`, `@info:tooltip`, accessibility-only labels).
- Many entries flagged `#, fuzzy` (translation needs review after source string/context updates).
- Includes obsolete historical entries as `#~` comments for removed/changed strings.

**Dependencies**
- Gettext PO pipeline and KDE i18n (`kde-format` markers).
- Source references point to many QML files under `contents/...` in plasma-desktop.

**Integration Role**
- Loaded at runtime for Finnish locale to render translated shell strings, including accessibility text and lock screen prompts.

**Risks**
- `fuzzy` entries can be semantically stale.
- Some new strings appear untranslated (`msgstr ""`), causing fallback behavior.
- Potential meaning drift: e.g., undo/irreversibility wording changed in source but older Finnish wording may invert meaning if not fully updated.

**Study Notes**
- Prioritize review of `fuzzy` and empty `msgstr` entries, especially accessibility contexts and security/lock-screen wording.
- Verify changed panel-management strings where legacy `#~` entries show prior semantics.

---

### FILE: `sources/desktop/plasma-desktop/po/fi/plasma_toolbox_org.kde.paneltoolbox.po`

**Purpose**
- Finnish localization for panel toolbox UI component (`org.kde.paneltoolbox`), currently a very small catalog with panel configuration accessibility strings.

**Important Symbols / Configuration**
- Metadata shows large lag: `POT-Creation-Date: 2026-01-08` vs `PO-Revision-Date: 2022-02-11`.
- Both visible entries are `fuzzy` and tied to `contents/ui/main.qml`.

**Dependencies**
- Gettext/KDE translation flow; consumed by panel toolbox QML UI.

**Integration Role**
- Provides localized accessible name/description for “Configure Panel…” action in toolbox UI.

**Risks**
- High staleness risk due to old revision date and fuzzy state.
- Accessibility phrasing may be outdated or inconsistent with current UI terminology.

**Study Notes**
- Low volume file, high maintenance leverage: quick full review/update likely feasible.
- Confirm whether “ui” capitalization/style should follow current KDE wording.

---

### FILE: `sources/desktop/plasma-desktop/po/fi/plasmaactivitymanager.po`

**Purpose**
- Finnish localization for plasma activity manager backend messages from C++ (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), mainly relative “last used” time buckets and activity-switch actions.

**Important Symbols / Configuration**
- `POT-Creation-Date: 2025-11-17`, but `PO-Revision-Date: 2016-05-01` indicates very old translation state.
- Correct pluralized entries for Finnish with `msgid_plural` + `msgstr[0/1]` and contextual tags like `msgctxt "amount in months"`.

**Dependencies**
- KDE i18n in C++ backend (not just QML), activity sorting/switching logic modules.

**Integration Role**
- Text shown in activity switchers/models for recency labels and “Walk through activities” actions.

**Risks**
- Very old revision increases chance of untranslated new strings not shown in this partial excerpt.
- Relative-time phrasing may no longer match current UX style guidelines.

**Study Notes**
- Audit against current POT for missing entries since 2016.
- Keep plural/context handling intact when updating, since these strings are numerically sensitive.

